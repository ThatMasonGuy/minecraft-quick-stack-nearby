"""Launch installed NeoForge with a packaged mod and a separate test probe."""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

MODULE = Path(__file__).resolve().parent
ROOT = MODULE.parents[1]
WORK = ROOT / "build/neo-matrix"
PROFILES = json.loads((MODULE / "profiles.json").read_bytes())
WINDOWS = sys.platform == "win32"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def java_for(game):
    version = 25 if game.startswith("26.") else 17 if game in {"1.20.2", "1.20.3", "1.20.4"} else 21
    return Path(os.environ[f"JAVA_HOME_{version}_X64"]) / ("bin/java.exe" if WINDOWS else "bin/java")


def wanted(lib):
    system = "windows" if WINDOWS else "linux"
    if lib.get("rules") and {"action": "allow", "os": {"name": system}} not in lib["rules"]:
        return False
    return not lib["name"].endswith(("windows-arm64", "windows-x86"))


def client_args(folder, install, mc, nf):
    version = install / "versions" / mc
    game = json.loads((version / f"{mc}.json").read_bytes())
    loader = f"neoforge-{nf}"
    neo = json.loads((install / f"versions/{loader}/{loader}.json").read_bytes())
    if neo["inheritsFrom"] != mc or neo["id"] != loader:
        raise RuntimeError(f"Wrong installed NeoForge client for {mc}")
    libs = install / "libraries"
    paths = [libs / lib["downloads"]["artifact"]["path"] for lib in neo["libraries"]]
    replaced = {tuple(lib["name"].split(":")[:2]) for lib in neo["libraries"]}
    for lib in game["libraries"]:
        if tuple(lib["name"].split(":")[:2]) in replaced or not wanted(lib):
            continue
        paths.append(WORK / "mc-libs" / lib["downloads"]["artifact"]["path"])
    paths.append(version / f"{mc}.jar")
    for path in paths:
        if not path.is_file():
            raise FileNotFoundError(path)
    jvm = [arg.replace("${library_directory}", str(libs)).replace("${classpath_separator}", os.pathsep)
           .replace("${version_name}", mc) for arg in neo["arguments"]["jvm"]]
    if mc.startswith("26."):
        jvm.extend(["--enable-native-access=ALL-UNNAMED", "--add-exports", "java.base/jdk.internal.misc=ALL-UNNAMED"])
    (folder / "options.txt").write_text("""version:3955
onboardAccessibility:false
pauseOnLostFocus:false
enableVsync:false
soundCategory_master:0.0
maxFps:30
renderDistance:2
mipmapLevels:0
""")
    return [*jvm, "-cp", os.pathsep.join(map(str, paths)), neo["mainClass"], *neo["arguments"]["game"],
            "--version", loader, "--gameDir", str(folder), "--assetsDir", str(WORK / "assets"),
            "--assetIndex", game["assetIndex"]["id"], "--accessToken", "0", "--username", "QuickStackTest",
            "--uuid", "6ee05260df2831edb159f560d7c510af", "--width", "520", "--height", "320"]


def server_args(folder, install, nf, eula):
    if "eula=true" not in eula.read_text().splitlines():
        raise RuntimeError("Provide an accepted EULA from the disposable test server")
    shutil.copyfile(eula, folder / "eula.txt")
    shutil.copytree(install / "libraries", folder / "libraries", copy_function=os.link)
    (folder / "server.properties").write_text("""server-ip=127.0.0.1
server-port=0
online-mode=false
enforce-secure-profile=false
difficulty=peaceful
spawn-protection=0
view-distance=3
simulation-distance=3
sync-chunk-writes=false
level-type=minecraft:flat
generate-structures=false
generator-settings={"layers":[{"block":"minecraft:bedrock","height":1},{"block":"minecraft:grass_block","height":1}],"biome":"minecraft:plains"}
""")
    args = "win_args.txt" if WINDOWS else "unix_args.txt"
    return [f"@libraries/net/neoforged/neoforge/{nf}/{args}", "nogui"]


def launch(game, side, profile, jar, probe, eula, run, digest, probe_digest):
    nf = profile["runtimes"][game]
    install = WORK / "installed" / game
    folder = run / game / side
    mods = folder / "mods"
    mods.mkdir(parents=True)
    staged = Path(shutil.copy(jar, mods))
    staged_probe = Path(shutil.copy(probe, mods))
    if sha(staged) != digest or sha(staged_probe) != probe_digest:
        raise RuntimeError("Artifact changed while staging")
    args = (server_args(folder, install, nf, eula) if side == "server"
            else client_args(folder, install, game, nf))
    log = folder / "console.log"
    env = {k: v for k, v in os.environ.items()
           if k not in ("JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS", "JDK_JAVA_OPTIONS", "CLASSPATH")}
    env.update(APPDATA=str(folder), XDG_DATA_HOME=str(folder))
    if side == "server":
        config = folder / ("TempestStudios/QuickStackNearby" if WINDOWS else "tempest-studios/quick-stack-nearby")
        config.mkdir(parents=True)
        (config / "server_config.json").write_text(json.dumps(
            {"version": 1, "horizontalRadius": 6, "verticalRadius": 3}))
    with log.open("wb") as output:
        result = subprocess.run([java_for(game), "-Xmx2G", "-XX:ActiveProcessorCount=4",
                                 "-Dquickstacknearby.installedTest=true", *args],
                                cwd=folder, stdin=subprocess.DEVNULL, stdout=output, stderr=subprocess.STDOUT,
                                timeout=180, env=env)
    text = log.read_text(errors="replace")
    marker = f"QUICKSTACKNEARBY_NEOFORGE_{side.upper()}_PASS"
    passed = (result.returncode == 0 and marker in text and sha(staged) == digest
              and sha(staged_probe) == probe_digest)
    expected = ("selfTestItemsMoved=48 chest=22 repeat=0 range=6x3" if side == "server"
                else "inventory=true click=true button=true")
    passed &= f"{marker} {expected}" in text
    for line in text.splitlines():
        if "Error loading class:" in line and "/screens/inventory/" in line:
            passed = False
        if "quickstacknearby" in line.lower().replace("-", "") and any(key in line for key in
                ["@Mixin target", "Mixin apply failed", "Mixin apply for mod quickstacknearby failed",
                 "InvalidMixinException", "InjectionError", "Failed to select mixin config"]):
            passed = False
    if not passed:
        print(game, side, f"exit={result.returncode} marker={marker in text} log={log}", flush=True)
    return passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=PROFILES)
    parser.add_argument("--release", action="store_true",
                        help="Test the complete release profile and export its report and console logs")
    parser.add_argument("--games", nargs="+", help="Subset of exact game labels")
    parser.add_argument("--side", choices=["server", "client", "both"], default="both")
    parser.add_argument("--eula", type=Path, default=WORK / "eula.txt")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    profile = PROFILES[args.profile]
    games = args.games or list(profile["runtimes"])
    if set(games) - profile["runtimes"].keys() or len(set(games)) != len(games):
        parser.error("Expected distinct game labels from the selected profile")
    output = MODULE / "build" / args.profile
    if args.release:
        if profile.get("release") is not True or args.games or args.side != "both":
            parser.error("Release smoke requires an enabled profile, all games and both sides")
        key = f"neoforge-{args.profile}"
        directory = ROOT / "build/release" / key
        [jar] = directory.glob("*.jar")
        if not jar.name.startswith(f"quick-stack-nearby-neoforge-mc{args.profile}-") or jar.name.endswith("-candidate.jar"):
            parser.error(f"Expected the NeoForge release jar in {directory}")
        evidence = ROOT / "build/smoke-logs" / key
        evidence.mkdir(parents=True, exist_ok=True)
        (evidence / "report.json").unlink(missing_ok=True)
    else:
        [jar] = (output / "libs").glob(f"quick-stack-nearby-neoforge-mc{args.profile}-*-candidate.jar")
    digest = sha(jar)
    probe = output / "probes/quick-stack-nearby-installed-test.jar"
    probe_digest = sha(probe)
    sides = ["server", "client"] if args.side == "both" else [args.side]
    run = Path(tempfile.mkdtemp(prefix="smoke-", dir=WORK))
    print(run, jar.name, digest, flush=True)

    def check(pair):
        game, side = pair
        try:
            ok = launch(game, side, profile, jar, probe, args.eula, run, digest, probe_digest)
        except (OSError, subprocess.TimeoutExpired, RuntimeError) as exc:
            print(game, side, str(exc)[:300], flush=True)
            ok = False
        log = run / game / side / "console.log"
        if args.release and log.exists():
            shutil.copyfile(log, evidence / f"{game}-{side}.log")
        print(time.strftime("%H:%M:%S"), game, side, "PASS" if ok else "FAIL", flush=True)
        return {"minecraft": game, "neoforge": profile["runtimes"][game], "side": side, "passed": ok}

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(check, [(game, side) for game in games for side in sides]))
    report = {"profile": args.profile, "sha256": digest, "probe_sha256": probe_digest, "checks": results}
    (run / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    if sha(jar) != digest or sha(probe) != probe_digest or not all(item["passed"] for item in results):
        raise SystemExit(1)
    if args.release:
        shutil.copyfile(run / "report.json", evidence / "report.json")


if __name__ == "__main__":
    main()
