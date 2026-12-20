"""Plan and publish complete sets of Gradle-validated jars with the Python standard library."""

import argparse
import hashlib
import http.client
import io
import json
import os
import secrets
import subprocess
import tomllib
import zipfile
from pathlib import Path

from mod_properties import properties

LOADERS = {"fabric": "Fabric", "neoforge": "NeoForge"}


def neo_profiles():
    return json.loads(Path("modules/neoforge/profiles.json").read_bytes())


def profiles(config, selected):
    supported = {}
    for name in config["supported_minecraft_version_profiles"].split(","):
        supported[name] = dict(properties(f"gradle/version-profiles/{name}.properties"), loader="fabric")
    for label, profile in neo_profiles().items():
        if profile.get("release") is not True:
            continue
        key = f"neoforge-{label}"
        if key in supported or profile["anchor"] not in profile["runtimes"]:
            raise ValueError(f"Invalid NeoForge profile {key}")
        supported[key] = dict(profile, loader="neoforge", profile_id=key, range=label,
                              modrinth_game_versions=",".join(profile["runtimes"]))
    names = [s.strip() for s in selected.split(",")] if selected.strip() else list(supported)
    if len(names) != len(set(names)) or not set(names) <= supported.keys():
        raise ValueError(f"Select each supported profile at most once from {list(supported)}")
    return {name: supported[name] for name in names}


def token(store):
    value = os.environ.get(store.upper() + "_TOKEN", "").strip()
    if not value:
        raise ValueError(f"Missing {store.upper()}_TOKEN")
    return value


def request(store, path, content_type=None, body=None, *, public=False):
    headers = {"User-Agent": "ThatMasonGuy/minecraft-quick-stack-nearby (GitHub Actions)"}
    if public and (store != "modrinth" or body is not None):
        raise ValueError("Only Modrinth reads can be public")
    if store == "curseforge":
        host = "minecraft.curseforge.com"
        headers["X-Api-Token"] = token(store)
    else:
        host = "api.modrinth.com"
        if not public:
            headers["Authorization"] = token(store)
    if content_type:
        headers["Content-Type"] = content_type
    conn = http.client.HTTPSConnection(host, timeout=120)
    try:
        # Do not follow redirects with credentials or automatically repeat an upload.
        conn.request("POST" if body is not None else "GET", path, body, headers)
        response = conn.getresponse()
        raw = response.read()
        if not 200 <= response.status < 300:
            detail = raw.decode("utf-8", "replace")[:500]
            if not public:
                detail = detail.replace(token(store), "***")
            raise RuntimeError(f"{store} {path} returned HTTP {response.status}: {detail}")
        return json.loads(raw)
    finally:
        conn.close()


def curseforge_ids(catalog, versions, loaders=("fabric",)):
    labels = {"Client", "Server", *versions, *(LOADERS[loader] for loader in loaders)}
    found = {}
    for item in catalog:
        name = item["name"]
        # The upload catalog repeats Minecraft labels in two cross-version
        # categories. Mods use the separate type for each Minecraft line.
        if name not in labels or item["gameVersionTypeID"] in {1, 615}:
            continue
        if name in found:
            raise ValueError(f"Ambiguous CurseForge label {name}")
        found[name] = int(item["id"])
    missing = labels - found.keys()
    if missing:
        raise ValueError(f"Missing CurseForge labels {sorted(missing)}")
    return found


def curseforge_target(profile, games):
    # The upload catalog has no 26.3-snapshot-1 (preflight 50648540241).
    # Keep testing it and retain the original Modrinth profile. Never
    # substitute a stable 26.3 label, which belongs to a different jar.
    if profile == "26.1-26.3-snapshot-1":
        if games != ["26.1", "26.1.1", "26.1.2", "26.2", "26.3-snapshot-1"]:
            raise ValueError("Review CurseForge coverage for the changed 26.x profile")
        return "26.1-26.2", games[:-1]
    return profile, games


def curseforge_metadata(data, ids, fabric_api_id, profile):
    [loader] = data["loaders"]
    profile, games = curseforge_target(profile, data["game_versions"])
    labels = [*games, LOADERS[loader], "Client", "Server"]
    display = profile if loader == "fabric" else f"NeoForge {profile.removeprefix('neoforge-')}"
    metadata = {
        "displayName": f"Quick Stack Nearby {data['version_number'].split('+')[0]} ({display})",
        "gameVersions": [ids[name] for name in labels],
        "releaseType": data["version_type"],
        "changelog": data["changelog"],
        "changelogType": "markdown",
    }
    if loader == "fabric":
        metadata["relations"] = {"projects": [{
            "slug": "fabric-api", "projectID": int(fabric_api_id), "type": "requiredDependency"
        }]}
    return metadata


def multipart(field, metadata, filename, jar):
    boundary = secrets.token_hex(24)
    body = b"\r\n".join((
        f"--{boundary}".encode(),
        f'Content-Disposition: form-data; name="{field}"'.encode(),
        b"Content-Type: application/json",
        b"", json.dumps(metadata).encode(),
        f"--{boundary}".encode(),
        f'Content-Disposition: form-data; name="file"; filename="{filename}"'.encode(),
        b"Content-Type: application/java-archive",
        b"", jar,
        f"--{boundary}--".encode(), b"",
    ))
    return f"multipart/form-data; boundary={boundary}", body


def release_notes(config, loader="fabric"):
    version = config["mod_version"]
    path = Path(f"gradle/release-notes/{version}.md")
    # A newly added loader can have different install instructions from an already shipped file.
    override = path.parent / "neoforge" / path.name
    if loader == "neoforge" and override.is_file():
        path = override
    notes = path.read_text(encoding="utf-8").strip()
    if not notes:
        raise ValueError("Empty release notes")
    return notes


def check_jar(archive, pid):
    entries = archive.namelist()
    if any("SmokeTest" in p or "/smoke/" in p or "/installed/" in p or "/loopback/" in p for p in entries):
        raise ValueError(f"Test probe in {pid}")
    mixins = json.loads(archive.read("quick-stack-nearby.mixins.json"))
    if not mixins.get("required") or not {"QuickStackInventoryScreenMixin", "QuickStackInventoryMouseClickedMixin",
                                         "InventoryRecipeBookMixin"} <= set(mixins["client"]):
        raise ValueError(f"Missing inventory mixins in {pid}")


def check_fabric(profile, version, folder, jar, digest):
    pid = profile["profile_id"]
    games = profile["modrinth_game_versions"].split(",")
    dependency = profile["minecraft_dependency"]
    if dependency == "exact":
        dependency = ["=" + game for game in games]
    with zipfile.ZipFile(io.BytesIO(jar)) as archive:
        check_jar(archive, pid)
        metadata = json.loads(archive.read("fabric.mod.json"))
        if (metadata["id"] != "quick-stack-nearby" or metadata["version"] != version
                or metadata["environment"] != "*" or "quick-stack-nearby.mixins.json" not in metadata["mixins"]
                or metadata["depends"] != {"fabricloader": ">=" + profile["loader_version"], "minecraft": dependency,
                                           "java": ">=" + profile["java_version"], "fabric-api": "*"}):
            raise ValueError(f"Unexpected Fabric metadata for {pid}")
    for game in games:
        for side, marker, behavior in (
            ("client", "QUICKSTACKNEARBY_SMOKE_TEST_PASS", "QUICKSTACKNEARBY_SCREEN_COMPAT_PASS"),
            ("server", "QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS", "selfTestItemsMoved=48"),
        ):
            install = f"quick-stack-nearby-{side}-only"
            log = (folder / "smoke-logs" / pid / game / f"{install}.log").read_text(errors="replace")
            expected = f"{marker} minecraftProfile={game} gameVersion={game} releaseProfile={pid} installSet={install} "
            if (expected not in log or behavior not in log or f"QUICKSTACKNEARBY_SHA512 {digest}" not in log
                    or any(key in log for key in ("InvalidMixinException", "InjectionError", "Mixin apply failed"))):
                raise ValueError(f"Missing or mismatched Fabric {side} smoke results for {pid} on {game}")


def neoforge_plan(config, profile, folder, channel, status):
    """Check the release build on the worker and again from the downloaded artifact."""
    pid, label = profile["profile_id"], profile["range"]
    version = config["mod_version"]
    filename = f"{config['archives_base_name']}-neoforge-mc{label}-{version}.jar"
    jar = (folder / "release" / pid / filename).read_bytes()
    logs = folder / "smoke-logs" / pid
    report = json.loads((logs / "report.json").read_bytes())
    checks = [{"minecraft": mc, "neoforge": pin, "side": side, "passed": True}
              for mc, pin in profile["runtimes"].items() for side in ("server", "client")]
    if (report["profile"] != label or report["sha256"] != hashlib.sha256(jar).hexdigest()
            or report["checks"] != checks):
        raise ValueError(f"Missing or mismatched NeoForge smoke results for {pid}")
    for check in checks:
        side, game = check["side"], check["minecraft"]
        log = (logs / f"{game}-{side}.log").read_text(errors="replace")
        expected = ("selfTestItemsMoved=48 chest=22 repeat=0 range=6x3" if side == "server"
                    else "inventory=true click=true button=true")
        if f"QUICKSTACKNEARBY_NEOFORGE_{side.upper()}_PASS {expected}" not in log:
            raise ValueError(f"Missing {side} pass marker for {pid} on {game}")

    games = list(profile["runtimes"])
    with zipfile.ZipFile(io.BytesIO(jar)) as archive:
        check_jar(archive, pid)
        packaged = []
        if "fabric.mod.json" in archive.namelist():
            raise ValueError(f"Unexpected Fabric metadata in {pid}")
        for path in ("META-INF/neoforge.mods.toml", "META-INF/mods.toml"):
            if path not in archive.namelist():
                continue
            metadata = tomllib.loads(archive.read(path).decode())
            [mod] = metadata["mods"]
            if mod["modId"] != "quickstacknearby" or mod["version"] != version:
                raise ValueError(f"Wrong mod or version in {pid}")
            deps = {d["modId"]: d["versionRange"] for d in metadata["dependencies"]["quickstacknearby"]}
            if set(deps) != {"minecraft", "neoforge"}:
                raise ValueError(f"Wrong dependencies in {pid}")
            legacy = path.endswith("/mods.toml")
            group = [game for game in games if (game in {"1.20.2", "1.20.3", "1.20.4"}) == legacy]
            if not group or [f"[{game}]" for game in group] != deps["minecraft"].split(","):
                raise ValueError(f"Unexpected Minecraft versions in {path}")
            if any(f"[{profile['runtimes'][game]}," not in deps["neoforge"] for game in group):
                raise ValueError(f"Wrong NeoForge loader pins in {path}")
            if any(d.get("side") != "BOTH" or d.get("type") != "required"
                   for d in metadata["dependencies"]["quickstacknearby"]):
                raise ValueError(f"Wrong side or optional dependency in {path}")
            if metadata["mixins"] != [{"config": "quick-stack-nearby.mixins.json"}]:
                raise ValueError(f"Missing mixin configuration in {path}")
            packaged.extend(deps["minecraft"].split(","))
        if sorted(packaged) != sorted(f"[{game}]" for game in games):
            raise ValueError(f"Unexpected Minecraft versions in {pid}")

    data = {
        "name": f"Quick Stack Nearby {version} for Minecraft {label} (NeoForge)",
        "version_number": f"{version}+neoforge-mc{label}",
        "project_id": config["modrinth_project_id"],
        "game_versions": games, "loaders": ["neoforge"], "dependencies": [],
        "changelog": release_notes(config, "neoforge"), "version_type": channel, "requested_status": status,
        "featured": False, "file_parts": ["file"], "primary_file": "file",
    }
    plan = {"profile_id": pid, "metadata": data, "file": filename, "sha512": hashlib.sha512(jar).hexdigest()}
    return plan, jar


def validated(config, selection, root, channel, status):
    version = config["mod_version"]
    notes = release_notes(config)
    jars = []
    for name, profile in selection.items():
        folder = root / f"validated-{name}"
        [plan] = json.loads((folder / "modrinth/upload-plan.json").read_text(encoding="utf-8"))
        pid = profile["profile_id"]
        if profile["loader"] == "neoforge":
            expected, jar = neoforge_plan(config, profile, folder, channel, status)
            if plan != expected:
                raise ValueError(f"Unexpected NeoForge upload plan for {pid}")
            jars.append((pid, plan["metadata"], plan["file"], jar))
            continue
        filename = f"{config['archives_base_name']}-{version}.jar"
        jar = (folder / "release" / pid / filename).read_bytes()
        data = plan["metadata"]
        if hashlib.sha512(jar).hexdigest() != plan["sha512"]:
            raise ValueError(f"SHA-512 mismatch for {pid}")
        expected = {
            "version_number": f"{version}+mc{pid}",
            "name": f"Quick Stack Nearby {version} for Minecraft {pid}",
            "featured": False, "file_parts": ["file"], "primary_file": "file",
            "project_id": config["modrinth_project_id"],
            "game_versions": profile["modrinth_game_versions"].split(","),
            "version_type": channel,
            "requested_status": status,
            "loaders": ["fabric"],
            "changelog": notes,
            "dependencies": [{"project_id": config["modrinth_fabric_api_project_id"],
                              "dependency_type": "required"}],
        }
        if plan["profile_id"] != pid or data != expected:
            raise ValueError(f"Unexpected upload metadata for {pid}")
        check_fabric(profile, version, folder, jar, plan["sha512"])
        jars.append((pid, data, filename, jar))
    return jars


def preflight(selection, stores):
    ids = {}
    if "curseforge" in stores:
        games = []
        for profile in selection.values():
            versions = profile["modrinth_game_versions"].split(",")
            label, supported = curseforge_target(profile["profile_id"], versions)
            if versions != supported:
                print(f"CurseForge {label} covers {supported}. Modrinth also retains 26.3-snapshot-1.")
            games.extend(supported)
        loaders = {profile["loader"] for profile in selection.values()}
        ids = curseforge_ids(request("curseforge", "/api/game/versions"), games, loaders)
        print("Resolved CurseForge labels", ids)
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as outputs:
        print("profiles=" + json.dumps(list(selection)), file=outputs)
        print("curseforge_ids=" + json.dumps(ids), file=outputs)


def check_source(run_id, selection):
    if not run_id.isascii() or not run_id.isdecimal():
        raise ValueError("Expected a numeric Modrinth publish run ID")
    repo = os.environ["GITHUB_REPOSITORY"]
    path = f"repos/{repo}/actions/runs/{run_id}"
    run = json.loads(subprocess.check_output(["gh", "api", path]))
    workflow = ".github/workflows/modrinth-publish.yml"
    if (run["path"] != workflow or run["event"] != "workflow_dispatch"
            or run["head_repository"]["full_name"] != repo or run["head_branch"] != "main"
            or run["status"] != "completed" or run["conclusion"] not in {"success", "failure"}):
        raise ValueError("Recovery requires a completed main publish run in this repository")
    changes = subprocess.check_output(
        ["git", "diff", "--name-only", run["head_sha"], "HEAD"], text=True).splitlines()
    allowed = {workflow, "scripts/publish.py", "scripts/test_publish.py", "scripts/test_neoforge_publishing.py",
               "gradle/modrinth-publishing.md", "TODO.md", "CHANGELOG.md"}
    if set(changes) - allowed:
        raise ValueError("Only publisher and release documentation changes are allowed for recovery")
    jobs = json.loads(subprocess.check_output(["gh", "api", path + "/jobs?per_page=100"]))
    passed = {j["name"] for j in jobs["jobs"] if j["conclusion"] == "success"}
    if not {f"validate ({name})" for name in selection} <= passed:
        raise ValueError("Missing successful profile validation in the source run")
    print(f"Verified source run {run_id} at {run['head_sha']} for {list(selection)}")


def check_listed(config, jars):
    versions = request("modrinth", f"/v2/project/{config['modrinth_project_id']}/version", public=True)
    for pid, data, filename, jar in jars:
        matches = [v for v in versions if v["version_number"] == data["version_number"]
                   and v["status"] == "listed" and v["version_type"] == data["version_type"]
                   and v["loaders"] == data["loaders"] and sorted(v["game_versions"]) == sorted(data["game_versions"])]
        if len(matches) != 1:
            raise ValueError(f"Expected one listed Modrinth release for {pid}")
        [primary] = [f for f in matches[0]["files"] if f["primary"]]
        if primary["filename"] != filename or primary["hashes"]["sha512"] != hashlib.sha512(jar).hexdigest():
            raise ValueError(f"Modrinth file mismatch for {pid}")
        print(f"Verified {pid} against Modrinth {matches[0]['id']}")


def deliver(config, jars, stores, ids, publish):
    uploads = []
    for pid, data, filename, jar in jars:
        if "modrinth" in stores:
            uploads.append(("modrinth", pid, "/v2/version", "data", data, filename, jar))
        if "curseforge" in stores:
            cf = curseforge_metadata(data, ids, config["curseforge_fabric_api_project_id"], pid)
            route = f"/api/projects/{config['curseforge_project_id']}/upload-file"
            label, _ = curseforge_target(pid, data["game_versions"])
            cf_name = filename if data["loaders"] == ["neoforge"] else f"{filename[:-4]}-mc{label}.jar"
            uploads.append(("curseforge", pid, route, "metadata", cf, cf_name, jar))

    output = Path("release-report")
    output.mkdir(exist_ok=True)
    for store, pid, route, field, metadata, filename, jar in uploads:
        plan = {"path": route, "file": filename, "sha512": hashlib.sha512(jar).hexdigest(),
                "metadata": metadata}
        (output / f"{store}-{pid}.json").write_text(json.dumps(plan, indent=2), encoding="utf-8")
        print(f"Planned {store} {pid} {filename} SHA512 {plan['sha512']}", flush=True)
    if not publish:
        return
    for store in stores:
        token(store)
    if "modrinth" in stores:
        existing = request("modrinth", f"/v2/project/{config['modrinth_project_id']}/version")
        duplicates = {v["version_number"] for v in existing} & {data["version_number"] for _, data, _, _ in jars}
        if duplicates:
            raise ValueError(f"Already on Modrinth: {sorted(duplicates)}. Select only missing uploads.")
    for store, pid, route, field, metadata, filename, jar in uploads:
        print(f"Uploading {store} {pid}", flush=True)
        result = request(store, route, *multipart(field, metadata, filename, jar))
        if not result.get("id"):
            raise ValueError(f"Missing file ID from {store} for {pid}. Check the project before retrying.")
        receipt = f"Published {store} {pid} ID {result['id']}"
        print(receipt, flush=True)
        with (output / "uploaded.txt").open("a", encoding="utf-8") as receipts:
            print(receipt, file=receipts)
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
                print("- " + receipt, file=summary)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["check-source", "preflight", "plan-neoforge", "dry-run", "publish"])
    args = parser.parse_args()
    config = properties("gradle.properties")
    if (config["modrinth_project_id"], config["curseforge_project_id"]) != ("5Hu4HCfZ", "1866983"):
        raise ValueError("Wrong Quick Stack Nearby project")
    selection = profiles(config, os.environ["RELEASE_PROFILES"])
    destination = os.environ["DESTINATION"]
    if destination not in {"both", "modrinth", "curseforge"}:
        raise ValueError("Invalid destination")
    stores = ["modrinth", "curseforge"] if destination == "both" else [destination]
    source = os.environ.get("MODRINTH_RUN_ID", "")
    if source and destination != "curseforge":
        raise ValueError("Recovery from Modrinth requires destination=curseforge")
    if args.command == "check-source":
        check_source(source, selection)
        return
    status = os.environ["REQUESTED_STATUS"]
    channel = os.environ["VERSION_TYPE"]
    if status not in {"listed", "draft", "unlisted"} or channel not in {"release", "beta", "alpha"}:
        raise ValueError("Invalid release channel or visibility")
    if "curseforge" in stores and status != "listed":
        raise ValueError("For draft and unlisted uploads, select Modrinth only.")
    if args.command == "preflight":
        release_notes(config)
        if any(p["loader"] == "neoforge" for p in selection.values()):
            release_notes(config, "neoforge")
        preflight(selection, stores)
        return
    if args.command == "plan-neoforge":
        profile = selection[os.environ["PROFILE"]]
        if profile["loader"] != "neoforge" or source:
            raise ValueError("Expected a new NeoForge validation worker")
        plan, _ = neoforge_plan(config, profile, Path("build"), channel, status)
        output = Path("build/modrinth/upload-plan.json")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps([plan], indent=2) + "\n", encoding="utf-8")
        print(f"Verified {plan['file']} SHA512 {plan['sha512']}")
        return
    if args.command == "publish" and os.environ.get("DRY_RUN") != "false":
        raise ValueError("Real uploads require explicit dry_run=false")
    jars = validated(config, selection, Path("validated"), channel, status)
    if source:
        check_listed(config, jars)
    deliver(config, jars, stores, json.loads(os.environ["CURSEFORGE_IDS"]), args.command == "publish")


if __name__ == "__main__":
    main()
