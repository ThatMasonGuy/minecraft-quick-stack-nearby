"""Shared copy, credentials and CLI for the two store listings."""

import argparse
import hashlib
import http.client
import json
import os
import re
import sys
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
COPY = ROOT / "gradle/modrinth-project-pages.md"
AGENT = "ThatMasonGuy/minecraft-quick-stack-nearby (project page)"


def properties(path):
    # The release inputs use simple key=value lines without escapes or continuations.
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return dict(line.strip().split("=", 1) for line in lines
                if "=" in line and not line.lstrip().startswith(("#", "!")))


def get_json(host, path, headers):
    conn = http.client.HTTPSConnection(host, timeout=30)
    try:
        conn.request("GET", path, headers={"User-Agent": AGENT, "Accept": "application/json", **headers})
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError(f"{host} returned HTTP {response.status}")
        result = json.load(response)
        if not isinstance(result, dict):
            raise ValueError(f"Unexpected project response from {host}")
        return result
    finally:
        conn.close()


class Page(NamedTuple):
    summary: str
    body: str


def page_fields(markdown):
    parts = re.split(r"^## (Summary|Description|Live Update Record)[ \t]*\r?$", markdown, flags=re.MULTILINE)
    if parts[1::2] != ["Summary", "Description", "Live Update Record"]:
        raise ValueError("Expected one Summary, Description and Live Update Record in that order")
    summary, body = parts[2].strip(), parts[4].strip()
    if not summary or len(summary) > 256 or "\n" in summary or not body:
        raise ValueError("Expected a one-line summary up to 256 characters and a nonempty description")
    return Page(summary, body)


def read_page():
    page = page_fields(COPY.read_text(encoding="utf-8"))
    body = page.body
    # Both stores reference these existing gallery previews. Verify local selectors
    # against their published content IDs before resolving any URLs.
    gallery = ROOT / "gallery/QuickStackNearby"
    for name, digest in {
        "01_quick_stack_nearby.png": "9bf5876a6ed648d6fbe75748fa961333a43cd5f1",
        "02_quick_stack_nearby.png": "374e633ee26a4f0c218d2e8e6319e74345dfaa83",
    }.items():
        selector = f"modrinth-gallery://QuickStackNearby/{name}"
        if body.count(selector) != 1 or any(hashlib.sha1(path.read_bytes()).hexdigest() != digest
                                           for path in (gallery / name, gallery / "description_images" / name)):
            raise ValueError(f"Review the gallery selector and published URL for {name}")
        body = body.replace(selector, f"https://cdn.modrinth.com/data/5Hu4HCfZ/images/{digest}_350.webp")
    if "modrinth-gallery://" in body:
        raise ValueError("Unresolved gallery placeholder")
    return Page(page.summary, body)


def project_token(name):
    value = os.environ.get(name, "").strip()
    if not value and (ROOT / ".env").is_file():
        for line in (ROOT / ".env").read_text(encoding="utf-8-sig").splitlines():
            key, _, raw = line.partition("=")
            if key.strip() == name:
                value = raw.strip().strip("\"'")
                break
    if not value:
        raise ValueError(f"Set {name} in the environment or the ignored .env file")
    if not value.isascii() or not value.isprintable() or " " in value:
        raise ValueError(f"Invalid {name} format")
    return value


def run_cli(sync, description):
    cli = argparse.ArgumentParser(description=description, allow_abbrev=False)
    cli.add_argument("--apply", action="store_true", help="Write changed supported fields and check the result")
    try:
        sys.exit(sync(cli.parse_args().apply))
    except (OSError, http.client.HTTPException) as error:
        # A malformed server response may include request headers. Do not log it.
        sys.exit(f"Project page sync failed: {type(error).__name__}. Check the listing before retrying.")
    except (KeyError, ValueError, RuntimeError) as error:
        sys.exit(f"Project page sync failed: {error}")
