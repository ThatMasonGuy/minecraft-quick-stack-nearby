# Quick Stack Nearby

Press **B** to put matching items from your main inventory into nearby
containers. Hold the key to repeat, or click the button in your survival
inventory. A chest with cobblestone can receive more cobblestone.
A completely empty chest stays empty.

## Downloads

[Modrinth](https://modrinth.com/mod/quick-stack-nearby/versions) ·
[CurseForge](https://www.curseforge.com/minecraft/mc-mods/quick-stack-nearby/files) ·
[Compatibility and test evidence](COMPATIBILITY.md)

[Quick Stack Nearby 0.5.0](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.5.0)
supports Fabric and NeoForge through Minecraft Java 26.4.1. Choose one
file for your Minecraft version and loader.

| Loader | Stable Minecraft versions | Also install |
| --- | --- | --- |
| Fabric | 1.20 through 26.4.1 | Fabric API for your Minecraft version |
| NeoForge | 1.20.2 through 26.4.1 | No extra mod required |

For multiplayer install the matching file on the server and each
participating client. In singleplayer install it once in the client.
The integrated server handles item movement. Inventory Sort, Inventory
Search and Inventory Catalogue are optional. The mod uses the Inv+ slot
API when available and has its own button placement otherwise.

## What moves

- Containers must be loaded, accessible, within range and already hold the
  matching item and components. Nearby containers get priority. The server
  fills partial stacks and then empty slots in eligible containers.
- Right-click the button to lock a slot or choose how many items to keep.
  The hotbar, armor, offhand and items inside carried shulker boxes stay put.
- You can rebind **B** in Controls. Key repeats run while no screen is open.

## Commands and saved settings

Operators can use `/qsn` as an alias for `/quickstacknearby`.

```text
/quickstacknearby range
/quickstacknearby range <horizontal> <vertical>
/quickstacknearby reload
```

The default scan extends 8 blocks horizontally and 4 vertically.
The accepted radii are 0–32 and 0–16 respectively. Existing
`server_config.json` and `quick_stack_rules.json` retain their paths
and format. Client rules are scoped by singleplayer instance and world or
by multiplayer server and account.

| Platform | Data directory |
| --- | --- |
| Windows | `%APPDATA%\TempestStudios\QuickStackNearby` |
| macOS | `$HOME/Library/Application Support/TempestStudios/QuickStackNearby` |
| Linux | `$XDG_DATA_HOME/tempest-studios/quick-stack-nearby`, defaulting to `$HOME/.local/share/tempest-studios/quick-stack-nearby` |

## Build

Run the wrapper from the repository root with Java 25 and expose the
[17, 21 and 25 toolchains](gradle/version-profiles/README.md). Python
3.11 or newer runs the automation with the standard library.

```powershell
.\gradlew.bat buildAllMods --no-daemon --console=plain
.\gradlew.bat buildAllVersions verifySmokeTestMatrix --no-daemon --console=plain
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=1.20.5-1.21.8" --no-daemon --console=plain
python -B -m unittest discover -s scripts
```

The first command builds the default Fabric `26.x` jar. The second builds
all supported Fabric groups. The third builds a NeoForge candidate and its
separate checks. See [launcher tests](gradle/smoke-tests.md) and
[connected multiplayer](gradle/neoforge-porting.md) for gameplay checks.

## Store descriptions

Check the [shared listing source](gradle/modrinth-project-pages.md#sync-the-listings)
without author tokens. File publishing follows the separate
[two-store workflow](gradle/modrinth-publishing.md).

```powershell
python -B scripts/sync_modrinth_page.py
python -B scripts/sync_curseforge_page.py
```
