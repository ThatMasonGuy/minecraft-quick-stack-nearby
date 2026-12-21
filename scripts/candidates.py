"""Resolve manual candidate jobs, including profiles that must stay out of uploads."""
import json
import os
from pathlib import Path

from mod_properties import properties


def split(value):
    return [word.strip() for word in value.split(",") if word.strip()]


def matrix(selected, games, installs):
    root = properties("gradle.properties")
    choices = {}
    for key in ("supported_minecraft_version_profiles", "candidate_minecraft_version_profiles"):
        for name in split(root[key]):
            profile = properties(f"gradle/version-profiles/{name}.properties")
            choices[name] = split(profile["modrinth_game_versions"])
    fabric = list(choices)
    for name, profile in json.loads(Path("modules/neoforge/profiles.json").read_bytes()).items():
        choices[f"neoforge-{name}"] = list(profile["runtimes"])
    # Retain the original Fabric default. NeoForge is an explicit selection.
    names = split(selected) or fabric
    if len(names) != len(set(names)) or not set(names) <= choices.keys():
        raise ValueError(f"Select distinct profiles from {list(choices)}")
    requested = set(split(games))
    if not requested <= {game for name in names for game in choices[name]}:
        raise ValueError("A game is outside the selected profiles")
    if installs and any(name.startswith("neoforge-") for name in names):
        raise ValueError("Install-set filters are Fabric only")
    return [{"profile": name, "games": " ".join(game for game in choices[name]
                                                if not requested or game in requested)}
            for name in names if not requested or requested.intersection(choices[name])]


if __name__ == "__main__":
    print(json.dumps(matrix(os.environ["PROFILES"], os.environ["GAMES"], os.environ["INSTALLS"])))
