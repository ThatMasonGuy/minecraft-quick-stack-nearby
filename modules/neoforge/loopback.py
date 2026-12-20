"""Exercise the actual inventory callbacks, network and saved rules twice on an isolated 1.21.1 server."""
import argparse
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import time

from smoke import MODULE, ROOT, WORK, PROFILES, client_args, java_for, server_args, sha

GAME = "1.21.1"
PLAYER = "QuickStackTest"


def wait_for(process, path, marker, timeout=150):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if marker in path.read_text(errors="replace"):
            return
        if process.poll() is not None:
            break
        time.sleep(1)
    raise RuntimeError(f"Missing {marker} in {path}")


def send(server, *commands):
    for command in commands:
        server.stdin.write((command + "\n").encode())
    server.stdin.flush()


def launch(folder, args, log, flags=()):
    env = dict(os.environ, APPDATA=str(folder), XDG_DATA_HOME=str(folder))
    with log.open("wb") as out:
        return subprocess.Popen([java_for(GAME), "-XX:ActiveProcessorCount=4", "-Xmx2G", *flags, *args],
                                cwd=folder, stdin=subprocess.PIPE, env=env, stdout=out, stderr=subprocess.STDOUT)


def stop(process):
    if process and process.poll() is None:
        process.kill()
        process.wait()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=[key for key, p in PROFILES.items() if p["anchor"] == GAME])
    parser.add_argument("--release", action="store_true", help="Exercise the local release jar instead of the candidate")
    parser.add_argument("--eula", type=Path, default=WORK / "eula.txt")
    args = parser.parse_args()
    pin = PROFILES[args.profile]["runtimes"][GAME]
    output = MODULE / "build" / args.profile
    if args.release:
        if PROFILES[args.profile].get("release") is not True:
            parser.error("Select an enabled release range")
        [jar] = (ROOT / "build/release" / f"neoforge-{args.profile}").glob("*.jar")
        if not jar.name.startswith(f"quick-stack-nearby-neoforge-mc{args.profile}-") or jar.name.endswith("-candidate.jar"):
            parser.error("Expected a single Quick Stack Nearby release build")
    else:
        [jar] = (output / "libs").glob("*-candidate.jar")
    digest = sha(jar)
    run = Path(tempfile.mkdtemp(prefix="connected-", dir=WORK))
    print(run, digest, flush=True)
    client, server = run / "client", run / "server"
    for folder in (client, server):
        (folder / "mods").mkdir(parents=True)
        shutil.copy(jar, folder / "mods")
    shutil.copy(output / "probes/quick-stack-nearby-loopback.jar", client / "mods")
    installation = WORK / "installed" / GAME
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    address = f"127.0.0.1:{port}"
    dedicated = server_args(server, installation, pin, args.eula)
    props = server / "server.properties"
    props.write_text(props.read_text().replace("server-port=0", f"server-port={port}"))
    game = client_args(client, installation, GAME, pin) + ["--quickPlayMultiplayer", address]
    for attempt in (1, 2):
        sl, cl = server / f"{attempt}.log", client / f"{attempt}.log"
        host = launch(server, dedicated, sl)
        player = None
        try:
            wait_for(host, sl, "Done (")
            if attempt == 1:
                send(host, "qsn range 6 3")
            else:
                send(host, "qsn range")
                wait_for(host, sl, "range: horizontal 6, vertical 3")
            player = launch(client, game, cl, [f"-Dquickstacknearby.loopback={address}",
                                               f"-Dquickstacknearby.rejoin={str(attempt == 2).lower()}"])
            wait_for(player, sl, PLAYER + " joined the game")
            send(host, "forceload add 0 0", "setblock 0 79 0 minecraft:stone",
                 f"tp {PLAYER} 0.5 80 0.5", "setblock 1 80 0 minecraft:chest",
                 "item replace block 1 80 0 container.0 with minecraft:dirt 12",
                 f"item replace entity {PLAYER} hotbar.0 with minecraft:dirt 5",
                 f"item replace entity {PLAYER} inventory.0 with minecraft:dirt 12",
                 f"item replace entity {PLAYER} inventory.1 with minecraft:dirt 7",
                 f"item replace entity {PLAYER} inventory.2 with minecraft:stick 9")
            wait_for(player, cl, "QUICKSTACKNEARBY_CONNECTED_PASS", timeout=75)
            send(host, "execute if data block 1 80 0 Items[{Slot:0b,count:22,id:\"minecraft:dirt\"}] run say QSN_CHEST_22")
            wait_for(host, sl, "[Server] QSN_CHEST_22", timeout=15)
            send(host, "stop")
            if host.wait(timeout=60) or player.wait(timeout=45):
                raise RuntimeError("Unclean shutdown")
            if any(sha(folder / "mods" / jar.name) != digest for folder in (client, server)):
                raise RuntimeError("Staged jar changed")
            print("Connected pass", attempt, flush=True)
        finally:
            stop(player)
            stop(host)


if __name__ == "__main__":
    main()
