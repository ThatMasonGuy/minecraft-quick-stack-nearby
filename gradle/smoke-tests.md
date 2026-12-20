# Launcher checks

Use [the toolchain guide](version-profiles/README.md) and run from the root.
Use disposable instances, worlds and accepted test EULAs. Never point these
tests at a player's launcher profile, server, rules or world. The automated
launcher uses an offline test identity and binds its server to loopback.
Windows and Linux use isolated APPDATA or XDG_DATA_HOME directories.
The installed NeoForge harness supports x64 Windows and Linux.

## Fabric

The default group is `26.x`. A focused check on 26.1.2 builds the group
jar once, then launches Minecraft 26.1.2 with the exact runtime pins.

```powershell
.\gradlew.bat smokeTestSelected "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1.2" --no-daemon --console=plain
.\gradlew.bat smokeTestSelectedClients "-Pquickstacknearby_smoke_profiles=26.4-26.4.1" "-Pquickstacknearby_smoke_game_versions=26.4.1" --no-daemon --console=plain
.\gradlew.bat smokeTestSelectedServers "-Pquickstacknearby_smoke_profiles=1.20.5-1.21.8" "-Pquickstacknearby_smoke_game_versions=1.21.2" --no-daemon --console=plain
```

Omit the game filter to run all games for a group. The two install sets
are `quick-stack-nearby-client-only` and `quick-stack-nearby-server-only`.
They describe isolated launch processes. Multiplayer needs the mod on both
ends. `ciValidation` is the expensive local Fabric matrix. Reserve it for
explicit full local checks.

`modules/smokelaunch` is a separate Loom project. The sole entry in
`build/smoke-mod-lists/<profile_id>/<game>/<install-set>.txt` is the
packaged mod. Fabric loads it via `fabric.addMods`. A separate named
test jar under `build/probes` supplies the assertions. Check the logs in
`build/smoke-logs/<profile_id>/<game>/`.

- The client must print `QUICKSTACKNEARBY_SCREEN_COMPAT_PASS` followed
  by `QUICKSTACKNEARBY_SMOKE_TEST_PASS`. It verifies the inventory mixin,
  mouse callback, hit box and screen transitions before the tick gate.
- The server must print `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS` with
  `selfTestItemsMoved=48`. The checks cover item identity, hotbar and
  locked slots, keep counts, compound chests, capacity and repeat requests.
  The early 1.21 adapter also links the real interaction permission method.
  For 26.4 check `permissionProbe=pass` for the command and argument checks.
- Confirm exact game, group and install-set fields. Compare the logged
  `QUICKSTACKNEARBY_SHA512` to the jar and upload plan. Gradle checks for
  replacement during the launch. An exit code alone cannot pass the gate.

## NeoForge

Build the range with ModDevGradle. Prepare exact client and server installs
with the pin in `modules/neoforge/profiles.json`. Preparation downloads
vanilla libraries, assets and NeoForge installers into `build/neo-matrix`.
Allow enough free space and use a filesystem with hard links. Use an
accepted EULA file at `build/neo-matrix/eula.txt` or supply `--eula`.

```powershell
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=1.20.5-1.21.8" --no-daemon --console=plain
python -B modules/neoforge/prepare.py --games 1.21.1 1.21.2
python -B modules/neoforge/smoke.py 1.20.5-1.21.8 --games 1.21.1 1.21.2 --jobs 1
```

To exercise a complete enabled **release** group, use the following
sequence. Avoid running several local compilers while clients are open.

```powershell
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=26.4-26.4.1" -Pneo_release=true --no-daemon --console=plain
python -B modules/neoforge/prepare.py --profile 26.4-26.4.1 --jobs 2
python -B modules/neoforge/smoke.py 26.4-26.4.1 --release --jobs 2
```

Release mode refuses a side or game filter. Check both console logs in
`build/neo-matrix/smoke-*/<game>/<side>/`. The report records the jar and
probe SHA-256, exact pins and each side result. A successful release run
also exports logs and report to `build/smoke-logs/neoforge-<range>/`.

- `QUICKSTACKNEARBY_NEOFORGE_CLIENT_PASS inventory=true click=true button=true`
  confirms client injection and hit testing.
- `QUICKSTACKNEARBY_NEOFORGE_SERVER_PASS selfTestItemsMoved=48 chest=22 repeat=0 range=6x3`
  adds a real world chest, request encoding, server configuration and
  protected slots to the shared engine checks.
- [Run the connected 1.21.1 test](neoforge-porting.md#check-the-actual-release-build-on-1211)
  when changing networking, the inventory action or persistence. This
  exercises actual in-game callbacks, the client-to-server packet and
  reconnect behavior. The other launcher pairs run separately.

## Hosted selection and evidence

Use a pushed branch for candidate tests. The workflow has no store secrets.
Blank selection runs all supported and candidate Fabric groups. Use the
`neoforge-` prefix for other groups and omit install filters for those jobs.

```powershell
$branch = git branch --show-current
gh workflow run candidate-smoke-validation.yml --ref $branch -f "smoke_profiles=26.4-26.4.1,neoforge-26.4-26.4.1" -f "smoke_game_versions=26.4.1"
gh run view <run-id> --json headSha,conclusion,jobs,url
gh run download <run-id> -D build/candidate-<run-id>
```

On failure read the first relevant exception and the matching side's log.
Separate dependency download failures from missing injections, linkage
errors and behavior failures. Compare with an isolated clean install when
loader behavior is unclear. Offline authentication and Realms errors can
coexist with a clean exit and complete checks. Investigate missing markers,
crash reports, wrong pins, conflicting mixins and unexpected hashes.

[Fabric promotion records](smoke-tests.json) are historical evidence.
The [two-store workflow](modrinth-publishing.md) revalidates all selected
release jars on fresh Ubuntu workers under Xvfb before planning uploads.

## Optional headless diagnostics

This opt-in init script runs shared move checks, named-item isolation and
a payload round trip with the real game libraries. Only 26.3 also exercises
SDL secondary click without a live client. On 26.4 and 26.4.1 that widget
requires Minecraft's initialized input state. Always run the launcher
checks before claiming support.

```powershell
foreach ($game in '26.3','26.4','26.4.1') {
    .\gradlew.bat --init-script scripts/direct-probe.gradle directProbe "-Pminecraft_version_profile=$game" --no-daemon --console=plain
    if ($LASTEXITCODE) { throw "Diagnostic failed for $game" }
}
```
