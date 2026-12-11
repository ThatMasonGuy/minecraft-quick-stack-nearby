# Smoke Tests

Stable Minecraft 26.3 and 26.4 passed exact packaged client and dedicated-server validation on 2026-12-11. Promoted 26.3,26.4 to supported release profiles for 0.4.1; scoped publish validation and upload remain pending. Evidence: 26.3: https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/48721607708; 26.4: https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/48721607708.

Quick Stack Nearby has scaffold smoke hooks for both client and dedicated-server
launches.

## Markers

- Client marker: `QUICKSTACKNEARBY_SMOKE_TEST_PASS`
- Client screen-compat marker: `QUICKSTACKNEARBY_SCREEN_COMPAT_PASS`
- Server marker: `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS`

## Focused Commands

```powershell
.\gradlew.bat smokeTestSelected "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1.2" --no-daemon --console=plain
.\gradlew.bat smokeTestSelectedClients "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1.2" --no-daemon --console=plain
.\gradlew.bat smokeTestSelectedServers "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1.2" --no-daemon --console=plain
```

Focused 26.1.2 smoke uses release profile `26.x` because the packaged 26.x jar
is the supported artifact, then launches the exact `26.1.2` runtime.

## GitHub Workflow

The manual `candidate smoke validation` workflow mirrors the Bigger Boats
testing shape. With no filters it runs `smokeTestValidation` across supported
and candidate profiles. With filters it runs `smokeTestSelected`, preserving
both client and dedicated-server install sets unless `smoke_install_sets` narrows
the run.

## Matrix Policy

`gradle/smoke-tests.json` records pass evidence for every exact runtime claimed
by the supported compatibility-group profiles. The original full GitHub
Actions candidate smoke pass is recorded for the older `0.3.0` compatibility
promotion; the `0.3.1` 26.x refresh records local selected client and
dedicated-server smoke for `26.1`, `26.1.1`, `26.1.2`, `26.2`, and
`26.3-snapshot-1`.

A profile can only move to `supported_minecraft_version_profiles` after every
listed exact game version has a `pass` record with a date, method, and
evidence.

The publish workflow should be treated as the authoritative full-matrix gate
once the real implementation is ready.

## Stable 26.3 and 26.4 candidates

The exact profiles are supported after passing focused packaged functional
client and server launch tests for both:

```bash
./gradlew smokeTestSelected -Pquickstacknearby_smoke_profiles=26.3,26.4 \
  -Pquickstacknearby_smoke_game_versions=26.3,26.4 \
  -Pquickstacknearby_smoke_xvfb=true --no-daemon --console=plain
```

When the full launcher is unavailable, a source-file probe can supplement
compilation against exact official game and Fabric dependencies. With the
compiled mod classes and the corresponding real game libraries on the Java
classpath, run:

```bash
java -cp "$COMPILED_CLASSES:$MINECRAFT_CLASSPATH" scripts/QuickStackDirectProbe.java
```

The probe bootstraps vanilla's world/reloadable registries and item component
initialisers, then invokes the production move engine (including locked and
keep-count slots, compound chests, capacity, hotbar protection and repeated
requests) and round-trips the request payload using Minecraft's actual
FriendlyByteBuf, including a component-name isolation assertion. On 26.3 only,
add `--button-probe` to test the native SDL right-click callback headlessly.
On 26.4 widget hit testing requires the actual initialized client.
The direct source probe is **not** a Fabric loader, mixin, in-world interaction,
or GUI validation, and cannot replace the packaged launch gates or promote
a compatibility claim.
