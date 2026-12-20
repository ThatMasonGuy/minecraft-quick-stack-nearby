# Minecraft profiles and toolchains

See [the matrix](../../COMPATIBILITY.md) for all anchors, runtime
versions and reasons for each split. One group produces one jar per
loader. The launcher injects that jar into each exact game.

## Local prerequisites

Run the root wrapper with JDK 25. Expose the JDK paths in
`JAVA_HOME_17_X64`, `JAVA_HOME_21_X64` and `JAVA_HOME_25_X64`. Set
`JAVA_HOME` to the Java 25 installation. GitHub uses Temurin 17 and 25
and Microsoft 21. On Linux use `./gradlew`.

```powershell
.\gradlew.bat --version
.\gradlew.bat javaToolchains --no-daemon --console=plain
.\gradlew.bat -p modules/neoforge javaToolchains --no-daemon --console=plain
.\gradlew.bat printVersionProfile listVersionProfiles --no-daemon --console=plain
```

Through 1.20.4 use Java 17. Games from 1.20.5 through 1.21.11 use 21.
The 26.x line uses 25. Confirm the compiler, bytecode and launcher
separately. NeoForge's anchor determines its compile classpath and
`java` controls production bytecode. Its smoke launcher chooses the JDK
for each actual game. Keep local installation paths out of Git.

## Fabric

`gradle.properties` supplies the mod version, default `26.x` profile and
the supported, candidate and required smoke lists. They contain **file
stems**.

| Key | Purpose |
| --- | --- |
| `profile_id` | Release folder and Modrinth suffix. `26.x` emits `26.1-26.3-snapshot-1`. |
| `minecraft_version` | Single compile anchor. |
| `modrinth_game_versions` | Comma-separated exact launcher labels, in release order. |
| `minecraft_dependency` | Fabric predicate. `exact` expands to an array of equality predicates. Preserve prerelease syntax. |
| `compat_group` | Selects `src/compat/<group>`. The UI also selects `graphics` or `extractor`. |
| `java_version`, `loader_version`, `fabric_api_version`, `loom_version` | Java and dependency pins. Use Fabric API matching the selected game. |
| `unobfuscated_minecraft` | True for 26.x. Earlier games use Mojang mappings and the remapped jar. |

Each label has an exact runtime file with the right Loom, Loader,
API and Java pins. A single-game group may be its own runtime file.
`26.4.properties` and `26.4.1.properties` are smoke inputs for
`26.4-26.4.1`. For `26.x`, keep 26.1, 26.1.1, 26.1.2, 26.2 and the retained
26.3-snapshot-1 runtime. 26.2-pre-3 is retired. Use the Minecraft dependency
from the exact prerelease Fabric API and the Modrinth spelling for
its public label.

```powershell
.\gradlew.bat buildAllMods "-Pminecraft_version_profile=26.4-26.4.1" --no-daemon --console=plain
.\gradlew.bat buildAllVersions verifySmokeTestMatrix --no-daemon --console=plain
.\gradlew.bat buildValidationVersions --no-daemon --console=plain
```

`buildAllVersions` builds supported Fabric profiles.
`buildValidationVersions` includes candidates. Metadata checks use
`build/release/<profile_id>/quick-stack-nearby-<mod_version>.jar`.
Select uploads from the validated plans. A local build directory may
also contain superseded files.

## NeoForge

The independent [ModDevGradle project](../../modules/neoforge/build.gradle)
uses the same wrapper, gameplay and root mod version. Its
[profiles.json](../../modules/neoforge/profiles.json) maps each range to
an anchor, Java bytecode target, compat directory, exact Minecraft to
NeoForge version pairs and a release flag. Include the anchor in the pins.
The 20.2–20.4 range requires the legacy network adapter, mods.toml and
pack metadata. Newer groups use the typed payload adapter and
neoforge.mods.toml. Minecraft dependencies enumerate the listed
games. The loader ranges start at the tested pins.

```powershell
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=26.4-26.4.1" --no-daemon --console=plain
```

The selector here is the raw range. GitHub and the publisher use
`neoforge-26.4-26.4.1`. Candidate jars end in `-candidate.jar` under
`modules/neoforge/build/<range>/libs`. With `-Pneo_release=true` only
enabled profiles can emit release jars under `build/release/neoforge-<range>`.
Installed and loopback probes stay in the profile's `probes` directory.

## Promotion

First test an extension with the old anchor. Keep supported profiles
unchanged while testing a prospective replacement. Add a distinct
candidate with pending Fabric records in [smoke-tests.json](../smoke-tests.json)
or a NeoForge range with `release: false`. Run both sides for **every**
declared game and retain the actual hash and successful job links.
See [launcher checks](../smoke-tests.md). If a split is needed, record
the incompatible API, minimum dependency or failing runtime.

After evidence review update both Fabric support lists, clear promoted
candidates and record their passes. For NeoForge enable only verified
groups. Update `scripts/test_release_coverage.py` to reflect deliberately
changed support. Remove superseded groups from selection. Rerun the
supported builds, tests and [release rehearsal](../modrinth-publishing.md).
