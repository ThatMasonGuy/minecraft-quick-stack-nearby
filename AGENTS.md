# Quick Stack Nearby

## Start here

Read the following before making changes.

1. This file and `TODO.md` for the current checkpoint, evidence and next work.
2. `README.md` and `COMPATIBILITY.md` for the player contract and release groups.
3. `gradle/version-profiles/README.md` and `modules/neoforge/profiles.json`
   for toolchains, overlays, runtime pins and promotion rules.
4. `gradle/smoke-tests.md` and `gradle/neoforge-porting.md` for launcher
   gates, separate probes and connected multiplayer.
5. `gradle/modrinth-publishing.md` for packaging, gated store plans and recovery.
6. `gradle/modrinth-project-pages.md` and `gallery/README.md` for listing
   sources, gallery assets and authorized updates.
7. `docs/README.md` and `gradle/compatibility-release-playbook.md`.
8. Read `docs/button-slot-api.md` and `docs/inventory-plus-integration.md`
   for inventory button placement, interoperability or slot reservations.

Check `git remote -v`, fetch origin, compare the current branch and default
branch and inspect `git status --short`. Work on a focused branch. Preserve
unrelated changes. Check status before editing and committing. Verify the
local wrapper and JDKs against GitHub before diagnosing a compatibility issue.

## Work in checkpoints

For each major change, update `TODO.md` and `CHANGELOG.md`, run the appropriate
checks, inspect the staged patch and commit before starting another stage.
Examples include changing loader boundaries, compatibility, Gradle packaging,
workflow gates and store tools. Keep separate changes focused.

Before any release rehearsal or publish for a new `mod_version`, write
`gradle/release-notes/<mod_version>.md`. Update it for player-facing changes
only. Keep internal CI, adapter, refactor and documentation work in the broad
changelog and checkpoint log. Preserve old notes.

## Architecture and compatibility

Maintain one mod and one version in the root properties. The matching
loader jar must work without another Tempest Studios mod. Both sides are
needed for multiplayer. The client sends rules and the server decides
which items and containers it may change. Preserve slot reservations,
permission checks, configuration paths and serialized formats.

- Share gameplay in `src/main` and UI in `src/client`. Keep Fabric startup
  in `src/fabric`, Minecraft overlays in `src/compat` and NeoForge startup
  in `modules/neoforge`. Keep the Loom and ModDevGradle projects independent
  behind the same wrapper. No test driver belongs in a player jar.
- Keep the fewest proven jars per loader. Try extending an existing group
  before splitting. Require compile, packaged metadata, actual gameplay
  markers and both sides of every claimed game using the same jar.
- Fabric support lists contain profile filenames without extensions.
  `profile_id` determines output folders and version suffixes. Keep `26.x`
  as the default. Compile `26.1-26.2` on 26.2 and declare only 26.1,
  26.1.1, 26.1.2 and 26.2. Keep Minecraft release groups stable-only.
  Stable 26.3 needs SDL input and 26.4–26.4.1 needs its new GUI and
  command APIs. Use the same game list on both stores.
- NeoForge groups use the profile key locally and the `neoforge-` prefix
  in workflows. Keep `release` false for candidates. Check the exact loader
  pin, bytecode, TOML dependencies and the matching report before promotion.
- Update the coverage regression test, compatibility guide, launcher records
  and release notes when support changes. Retain evidence of any real gaps.

## Verification

Use `git diff --check` and `git diff --cached --check` for every change.
For scripts and workflows run `python -B -m unittest discover -s scripts`
and lint changed Actions YAML. Run the relevant packaged checks below.

```powershell
.\gradlew.bat buildAllMods --no-daemon --console=plain
.\gradlew.bat buildAllMods "-Pminecraft_version_profile=26.4-26.4.1" --no-daemon --console=plain
.\gradlew.bat buildAllVersions verifySmokeTestMatrix --no-daemon --console=plain
.\gradlew.bat smokeTestSelected "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1.2" --no-daemon --console=plain
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=1.20.5-1.21.8" --no-daemon --console=plain
```

Use `buildAllVersions` when profiles, overlays, shared code or packaging
change. Check affected NeoForge groups separately. See the test guide for
installed runs, filtered sides and connected checks. Use full local Fabric
`ciValidation` only when explicitly needed. Prefer the manual GitHub matrix
under Xvfb with Java 17, 21 and 25. Push and PR CI builds both loaders and
runs offline tests.

## Releases and listings

At release time, keep all release files and evidence in sync with
GitHub using Git and the GitHub CLI. Follow the [release checklist](gradle/modrinth-publishing.md#keep-release-files-in-sync).
Use the CLI for both store descriptions and the Modrinth summary. The only
browser exception is the CurseForge short summary when an authorized edit
is needed. Compare the public result with the committed source.

Use `modrinth-publish.yml` for both stores. Rehearsals default to
`dry_run=true`. Live uploads require separate authorization and a fresh
manual run on current main. The live workflow already validates all jars.
Avoid a duplicate rehearsal immediately before an approved live run.
Use the local Modrinth publisher only on explicit request. Never commit,
print or copy author credentials between projects.

After a successful authorized real Modrinth release, create an annotated
`v<mod_version>` tag on the released commit and a GitHub release without
jar attachments. Link both store pages, uploaded versions, source and
successful run. Check CurseForge approval separately.

Keep jar publishing independent of listings. Check both pages with
`python -B scripts/sync_modrinth_page.py` and
`python -B scripts/sync_curseforge_page.py`. Keep public copy in the
Summary and Description sections. Use `sync-store-pages.yml` for manual
checks with `apply=false`. Live changes need explicit authorization.
Read back each store and record evidence in Live Update Record.

Preview gallery and metadata work with
`.\scripts\sync-modrinth-project-pages.ps1 -DryRun`. Only root gallery files
are upload candidates. Keep `banner/` and `description_images/` as
selectors. Reserve `-ReplaceGallery` for a separately authorized full
replacement.
