# TODO

## 0.5.0 released · 2026-12-21

[Quick Stack Nearby 0.5.0](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.5.0)
shipped from `4896be7a7ab40e3d3765571ba7c16bebc68598f6`.
[Publish run 50706728443](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50706728443) passed all 100 launches
and returned 14 file IDs per store. The [release record](gradle/verification/0.5.0-release.md)
links each file to its validation job and SHA-512.

All 28 store downloads matched the tested jars. Modrinth lists every
version and matches the shared copy. Both summaries match. The public
CurseForge feed still showed the previous files and description at 12:18
Brisbane time. Confirm the 14 file IDs and rendered description with
read-only checks. Do not repeat uploads or the description submission.

Check the [listing record](gradle/modrinth-project-pages.md#live-update-record)
before any follow-up.
Keep `v0.5.0` on the upload commit. For a future version, start with
[the compatibility playbook](gradle/compatibility-release-playbook.md)
and [the release checklist](gradle/modrinth-publishing.md#keep-release-files-in-sync).

## Migration history

The dated entries below record what was known at each step. The newest checkpoint above takes precedence.

### 0.5.0 release preparation · 2026-12-21

[PR #6](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/pull/6)
merged at 5aef677. The [read-only listing checks](gradle/modrinth-project-pages.md#live-update-record)
passed on that commit. The shared installation note now distinguishes the
two loaders. Both short summaries already match.

The owner authorized the 0.5.0 release to both stores, GitHub tag and
release, and both listing updates. Use the guarded main workflow once,
check file receipts before any recovery and keep the annotated tag on
the exact upload source. Verify the descriptions separately and record
the public readbacks.

### Stable 0.5.0 release candidate verified · 2026-12-21

[Draft PR #6](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/pull/6) includes the stable-only
[rehearsal](gradle/verification/0.5.0-dry-run.md) at 895af32. All 100 launches passed and all
28 plans matched the 14 jars. The working release version remains 0.5.0.
No store uploads or listing edits were made.

After a separately approved merge, run the two read-only listing workflows
and record their URLs, main SHA and step results in the
[Live Update Record](gradle/modrinth-project-pages.md#live-update-record).
Confirm the CurseForge-only run skips the Modrinth read.

When the release is approved, follow the [file checklist](gradle/modrinth-publishing.md#keep-release-files-in-sync)
and [listing checklist](gradle/modrinth-project-pages.md#release-checklist).
Clarify that only Fabric needs Fabric API in the installation text. Keep
files and release records in sync with GitHub via Git and `gh`. Use the
CLI for listing changes except for the CurseForge short summary, which
can use the browser if it needs changing.

### Stable Minecraft releases only · 2026-12-21

Replaced the snapshot anchor with 26.2. The `26.x` selection now
publishes as `26.1-26.2`. One packaged jar passed the client and dedicated
server checks on 26.1, 26.1.1, 26.1.2 and 26.2. See the [launcher
records](gradle/smoke-tests.json) for the times and matching SHA-512.
No NeoForge or gameplay code changed.

The earlier rehearsal is historical. Verify a fresh both-store dry run
from the branch before updating [draft PR #6](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/pull/6).
Expect 14 jars, 100 launches and 28 plans with identical game coverage
per jar. Keep merging, publishing and live edits separate.

### First 0.5.0 rehearsal · 2026-12-21

The [first rehearsal](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/blob/a10844a498afe5a6ea886f31361be3029928e805/gradle/verification/0.5.0-dry-run.md) on af6feee
passed all 102 client and server launches. Downloaded all 14 jars and
matched both plans per jar to each SHA-512. No files or listings changed
on either store. The only follow-up changes were optional diagnostics
and documentation. Review the draft from branch `codex/multiloader-store-sync`.

After a separately approved merge, run both read-only dispatches in the
[listing guide](gradle/modrinth-project-pages.md#verify-the-result) and
record the main SHA, run URLs and step results. Confirm the CurseForge-only
run skips the live Modrinth step. The two public listings still say Fabric
API is required. Review that wording separately for NeoForge. Keep release
authorization, live listing edits and merging separate.

### Operating guides and verification · 2026-12-21

The root instructions and guides now cover a single mod with independent
Fabric and NeoForge builds. The local 14-jar builds and 54 offline tests
passed. The hosted build at af6feee passed. Review the manual both-store
dry run 50649855708, including the release report and every validated
artifact, before opening the draft. After a separately approved merge
perform the two listing checks in gradle/modrinth-project-pages.md.
No listing edits, release uploads, tags or merges have been requested.

### Release diagnostics · 2026-12-21

The 1.21.1 NeoForge 0.5.0 release jar passed two actual multiplayer
sessions after one FML configuration error during early display startup.
Use the release option described in gradle/neoforge-porting.md. The
optional direct probe now uses the extracted checks. Engine, component
and codec tests passed on 26.3, 26.4 and 26.4.1, plus the 26.3 SDL click.
The normal release build is unchanged. Continue inspecting 50649855708.

### Seven jars per loader · 2026-12-21

Promoted seven groups on each loader after checking the candidate
artifacts and runtime logs. The two new Fabric groups passed in jobs
156280836547 and 156280836612. Five NeoForge groups passed there. The
two corrected candidates passed locally, including all 22 checks on one
1.20.5-1.21.8 jar. Removed two duplicate overlays and three old profile
files. See COMPATIBILITY.md for the matrix. Next rehearse both stores from
this commit, inspect all 28 plans and retain the run evidence. No uploads.

### Plugin download reliability · 2026-12-21

GitHub jobs 156280836571 and 156284634450 received Maven Central 429s
while resolving Gson 2.10.1 for the NeoForge plugin. Use the existing
NeoForge repository first for that group only. Both POMs were available
and the jar checksum matched Central. The 1.20.2-1.20.4 local build,
metadata and installedTestJar passed. Recheck on a clean hosted worker
during the next full dry run.

### CurseForge snapshot exception · 2026-12-21

Hosted preflight 50648540241 verified that the catalog lacks the
26.3-snapshot-1 label. Retain the complete tested 26.x group on Fabric
and Modrinth. Only the CurseForge label list and filename use 26.1-26.2.
53 offline tests pass, including refusal of missing stable labels. Inspect
both hosted plans for this group during the full dry run.

### Runtime corrections · 2026-12-21

Candidate run 50647322004 showed a NoSuchMethodError at the server's
access check on 1.21.2 through 1.21.8. 50647603344 reproduced a client
mixin failure on 1.21.11 after an initial Maven HTTP 429. Both errors have
focused local passes. All 11 Fabric validation builds passed. See
gradle/neoforge-porting.md. Verify all 22 checks
for the middle group under build/neo-matrix/smoke-etawntub and the Fabric
matrix before promotion. Release preflight 50648540241 correctly refused
a missing CurseForge label for 26.3-snapshot-1. Keep that runtime on Fabric
and Modrinth, and plan the four stable versions on CurseForge.

### Guarded two-store planner · 2026-12-21

All 52 offline tests and actionlint passed. The Fabric 26.3 local
publishModrinthDryRun passed both sides. Revalidating its actual jar,
logs and Gradle metadata with mock catalog IDs produced matching plans
(SHA-512 b8b3d834...ee0ffa8). Both connected NeoForge runs passed after
probe extraction. Use the manual workflow to verify real catalog labels.
Complete the candidate evidence review before changing release flags.
See gradle/modrinth-publishing.md for recovery and authorization rules.

### Isolated probes · 2026-12-21

Fabric 1.21.1 passed on both sides using the separate named smoke jar.
Both launch logs match SHA-512 58d5dd62...8988758. NeoForge 26.3 passed
both sides with the same extracted move checks and a 0ce438b1...a3615
player jar. All nine Fabric builds passed. Both connected NeoForge
1.21.1 sessions passed again in connected-nmj1p5hg. The player jars
reject test classes. Candidate run
50647322004 is still underway (retry 50647603344 for the Maven Central
429 on 1.21.11). Keep the promotion gate closed until the affected jobs
pass. Next wire the separate release planner to the smoke evidence.

### Candidate matrix · 2026-12-21

Keep all seven NeoForge groups and the two new Fabric groups in
validation only. Test the same 1.21.1 build on 1.20.5 through 1.21.8,
and 26.4 on 26.4.1. NeoForge 1.20.2, 1.20.3 and 1.20.4 passed both
installed sides locally with the legacy network adapters. The first
26.4 client exposed a split Minecraft package. The drawing adapter now
lives under our own namespace. The earlier parallel Windows run exhausted
available memory, so disregard its timeouts. Use the manual candidate
matrix on separate workers before promoting any group. All 27 offline
checks and actionlint passed. Next review each job and its logs.

### 1.21.1 prototype · 2026-12-21

Prepared 0.5.0 with shared gameplay, rules, UI, config and a new
[NeoForge candidate](gradle/neoforge-porting.md). All nine Fabric profiles
built. Focused Fabric 1.21.1 also passed on 0.5.0 including the new inventory
checks. The installed NeoForge 21.1.268 test and both connected sessions
passed after fixing a shared right-click crash. See the guide for hashes
and log directories. Next test adjacent installed runtimes, including
legacy networking and the 26.4.1 patch. Keep candidate jars out of uploads.

### Store listing checks · 2026-12-21

Started from origin/main f703725 (0.4.1). The two stores match, including
the two images and existing Fabric installation text. All 24 offline tests,
the PowerShell gallery preview, live read checks and simulated main/ref/attempt
guards passed. No live writes. After merge run the two read-only workflows
in gradle/modrinth-project-pages.md and record the run links and skipped steps.
Next prove the Fabric baseline and NeoForge 1.21.1 candidate.

Modrinth listing copy: use the page’s existing compatibility list and Versions tab instead of duplicating them. The description links to GitHub for version requests and feature suggestions.

Icon checkpoint (2026-12-16): Point the Modrinth sync at the shipped plain-type Fabric icon instead of the old root artwork. Existing mod files and gallery are unchanged.

Updated the canonical Modrinth summary and opening copy; compatibility links are preserved.

Stable Minecraft 26.3 and 26.4 passed exact packaged client and dedicated-server validation on 2026-12-11. Promoted 26.3,26.4 to supported release profiles for 0.4.1; scoped publish validation and upload succeeded (run `48728657008`); the release is live on Modrinth and CurseForge. Evidence: 26.3: https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/48721607708; 26.4: https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/48721607708.

Hosted validation checkpoint (2026-12-11): prior packaged build completed,
but the first virtual-display client launch stalled until the workflow timeout.
Use SDL3 EGL, Mesa software rendering and a time-bounded smoke task with
a longer client tick window; verify exact candidates and both clean exits.

## Historical Fabric checkpoint

- Stable Minecraft `26.3` and `26.4` candidate profiles prepared with
  Fabric Loader 0.20.1, Loom 1.19.7, exact Fabric API builds and Java 25;
  direct source compilation against verified official game and Fabric
  dependencies passed for both versions. Added separate SDL/26.4 renderer
  overlays and upgraded the Gradle wrapper distribution to 9.8.0.
  Existing support remains unchanged; packaged client and dedicated-server
  smoke, plus legacy regression checks after the wrapper upgrade, remain
  required before release.
- Actual Fabric 26.3 diagnostic server reached the move-engine pass marker
  and exited cleanly. The 26.4 server isolated two registration breakpoints
  (arbitrary permission predicates and raw Brigadier integer arguments);
  adapted to vanilla serializable APIs, and both final sources compile.
  Both final diagnostic dedicated servers then passed on actual Fabric
  0.20.1 worlds and exited 0, with selfTestItemsMoved=48. The 26.4 smoke also
  passed permission and command argument bounds checks. The separate source
  probe exercises item component isolation and request payload roundtrip.
  26.3 additionally accepts a real SDL secondary-click event headlessly;
  26.4 hit testing requires an initialized graphical client. Normal Loom
  packaging and gameplay/UI interaction remain unverified.

- Project scaffold follows the InventorySort workflow philosophy.
- `AGENTS.md` is copied word-for-word from
  `D:\Cloud\Development\MinecraftMods\InventorySort\inventory-sort`.
- The Gradle skeleton is adapted from the single-mod profile-driven pattern
  used by Bigger Boats, with InventorySort's button-oriented profile groups as
  candidates.
- The testing workflow now follows Bigger Boats more closely: push/PR runs
  `buildAllVersions`, manual candidate smoke runs client and dedicated-server
  launches, and the Modrinth workflow captures smoke artifacts.
- Modrinth project id `5Hu4HCfZ` is recorded in `gradle.properties`.
- Authenticated Modrinth readback on 2026-06-19 confirmed the project is
  `quick-stack-nearby`, titled `Quick Stack Nearby`, with required
  client/server metadata, LGPL-3.0-or-later licensing, source/issues URLs, the
  root source icon, and one gallery image synced from source control.
- The supplied `quick-stack-nearby.jpg` remains at the repo root as the source
  image.
- A downscaled `256x256` packaged icon is generated at
  `src/main/resources/assets/quick-stack-nearby/icon.jpg`.
- Default-profile `buildAllMods` passed on 2026-06-19 and produced
  `build/release/1.21.11/quick-stack-nearby-0.1.0.jar` at `48342` bytes.
- Modrinth project page dry-run passed on 2026-06-19 with one gallery image and
  one description image selector.
- `buildAllVersions` falls back to the active profile while no supported
  profiles exist, preventing the push build from silently passing without a jar.
- The first playable 1.21.11 implementation now has a survival-inventory quick
  stack button, an empty C2S request packet, server-side nearby-container item
  movement, optional Inv+ slot API reflection, and a local slot-placement
  fallback copied from the InventorySort pattern.
- The first implementation moves matching main-inventory stacks only; hotbar,
  armor, offhand, and carried shulker contents are intentionally untouched.
- Compatibility compile probes have been run for every candidate group from
  `1.20-1.20.4` through `26.x`; breakpoints and the shim plan are documented in
  `docs/compatibility-research.md`.
- The `1.21.11` profile is promoted as the only supported profile for the
  public `0.1.0` review release.
- Modrinth page copy now describes the implemented `0.1.0` behavior instead of
  scaffold-only plans, and project metadata includes required client/server
  sides, LGPL license id, source/issues URLs, and the root source icon.
- The `0.1.0` publish dry run writes one listed Fabric upload plan for Modrinth
  project `5Hu4HCfZ`, profile `1.21.11`, game version `1.21.11`, and release
  jar `quick-stack-nearby-0.1.0.jar`.
- Live `0.1.0` publishing succeeded from release branch `release/v0.1.0` at
  source commit `4d95b7a5e5da68f942381f54cf8fd42cc21afd05`.
- GitHub Actions run `27824441279` uploaded Modrinth version `tO7OxI85` for
  project `5Hu4HCfZ` as a listed Fabric `1.21.11` release.
- Annotated tag `v0.1.0` points to
  `4d95b7a5e5da68f942381f54cf8fd42cc21afd05`, and GitHub Release
  `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.1.0`
  is published without jar assets.
- The working tree is now on `0.3.0` release prep after the exact-runtime
  compatibility smoke pass. The first client UI slice
  replaces the tiny quick-stack glyph with a chest-and-arrow icon and adds the
  InventorySort-style recipe-book render bridge for button repositioning.
- The server config slice now creates
  `TempestStudios/QuickStackNearby/server_config.json` and exposes op-only
  `/quickstacknearby range`, `/quickstacknearby range <horizontal> <vertical>`,
  and `/quickstacknearby reload` commands, with `/qsn` aliases.
- The client rule slice now creates
  `TempestStudios/QuickStackNearby/quick_stack_rules.json`, scoped by
  singleplayer instance/world or multiplayer server/account, and opens an
  InventorySort-style slot rules screen from right-clicking the quick-stack
  button.
- Slot rules currently apply to the same main-inventory source slots that quick
  stack unloads today. Locked slots are skipped, and keep counts leave the
  configured number of items in that slot while still allowing the rest to move.
- The `0.2.0` UI pass replaced the colored chest/green-arrow quick-stack glyph
  with a monochrome inventory-out arrow, widened the rules modal, gave the side
  panel real vertical breathing room, shortened crowded labels, and clamps text
  button labels inside their own bounds.
- The first compatibility implementation slice now routes identifiers, C2S
  packets, player feedback, server-level access, item-stack identity, custom
  button rendering/click handling, window handles, and singleplayer server
  directory paths through version-specific adapters.
- Compatibility compile checks now pass for `1.20-1.20.4`,
  `1.20.5-1.20.6`, `1.21-1.21.5`, `1.21.6-1.21.8`,
  `1.21.9-1.21.10`, `1.21.11`, and `26.x`.
- The legacy `1.20-1.20.4` compatibility slice now compiles with Fabric's old
  `FabricPacket`/`PacketType` networking API, NBT-era item-stack identity, the
  no-argument container max-stack limit, and old widget bounds/render hooks.
- The `26.x` compatibility slice now compiles with `serverboundPlay`
  networking, `Identifier` resources, server system-message feedback, and a
  `GuiGraphicsExtractor` bridge that lets the existing rules/button UI render
  through the 26.x extractor pass.
- `buildValidationVersions` now builds release jars for every validation
  profile: `1.20-1.20.4`, `1.20.5-1.20.6`, `1.21-1.21.5`,
  `1.21.6-1.21.8`, `1.21.9-1.21.10`, `1.21.11`, and `26.x`.
- Selected anchor client and dedicated-server smoke passed for `1.20`,
  `1.20.5`, `1.21`, `1.21.6`, `1.21.9`, `1.21.11`, and `26.2-pre-3`; every
  server smoke reported `selfTestItemsMoved=48`.
- GitHub Actions candidate smoke validation run `27922347858` passed on
  2026-06-22 at source commit `e547e00c52ba67b7c859337dc551d6d97bbe95cc`.
  Artifact logs captured 23 client pass markers, 23 dedicated-server pass
  markers, and 23 dedicated-server self-tests reporting
  `selfTestItemsMoved=48`.
- `gradle/smoke-tests.json` now records pass evidence for every exact runtime
  from Minecraft `1.20` through `26.x`.
- `gradle.properties` now promotes `1.20-1.20.4`, `1.20.5-1.20.6`,
  `1.21-1.21.5`, `1.21.6-1.21.8`, `1.21.9-1.21.10`, `1.21.11`, and `26.x`
  to supported publish metadata for `0.3.0`.
- GitHub push CI run `27923577574` passed on the `0.3.0` promotion commit
  `0be077d08495b0aba4dfa3ec2a5d4b41964e53e2`.
- GitHub Actions `modrinth publish` dry-run workflow run `27923580593` passed
  on commit `0be077d08495b0aba4dfa3ec2a5d4b41964e53e2` and prepared seven
  listed Fabric upload plans.
- GitHub Actions `modrinth publish` live workflow run `27924627691` passed on
  commit `0be077d08495b0aba4dfa3ec2a5d4b41964e53e2` and uploaded listed
  Modrinth versions `7yQysNA6`, `DP3nAUdg`, `zgSJNefs`, `KmN9ax8w`,
  `FRX31oZm`, `uLPA9zwU`, and `lYiTZ1J6`.
- Authenticated Modrinth readback on 2026-06-22 confirmed the project remains
  `draft` with requested status `approved`, public unauthenticated readback
  still returns `404 Not Found`, and all seven `0.3.0` versions are `listed`.
- Annotated tag `v0.3.0` points to
  `0be077d08495b0aba4dfa3ec2a5d4b41964e53e2`, and GitHub Release
  `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.3.0`
  is published without jar assets.
- Modrinth project page dry-run and live sync completed on 2026-06-22 with the
  `0.3.0` project-page copy, required side metadata, LGPL license, source/issues
  URLs, root icon, and one gallery image.
- Modrinth project page/gallery refresh later on 2026-06-22 replaced the live
  gallery with four source-controlled images, added the rules screenshot to the
  main description, and mentioned that more UI improvements are planned.
- The local `0.2.0` package has been rebuilt and focused-smoked on 1.21.11
  client and dedicated-server launches. Smoke used a workspace-local `APPDATA`
  override so TempestStudios config creation was exercised without touching the
  real user app-data folder.
- The working tree is now on `0.3.1` release prep. The quick-stack inventory
  button now catches right-clicks before container slot handling and opens the
  slot rules screen reliably.
- Clean client builds now explicitly compile against the common source-set
  output, matching the existing client references to shared payload and storage
  classes.
- `0.3.1` `buildAllVersions` passed locally on 2026-06-24 for the existing
  supported profile set from `1.20-1.20.4` through `26.x`.
- Official Mojang and Fabric metadata checked on 2026-06-26 confirmed
  Minecraft `26.2` final, `26.3-snapshot-1`, Fabric Loader `0.19.3`,
  Fabric API `0.153.0+26.2`, and Fabric API `0.153.1+26.3`.
- The `26.x` release profile now compiles from `26.3-snapshot-1`, keeps the
  compatibility dependency bounded to `>=26.1 <26.3`, publishes as profile id
  `26.1-26.3-snapshot-1`, and lists Modrinth game versions `26.1`,
  `26.1.1`, `26.1.2`, `26.2`, and `26.3-snapshot-1`.
- Exact smoke runtime profiles now exist for `26.2` and `26.3-snapshot-1`.
  Older 26.x smoke runtime profiles now launch with Fabric Loader `0.19.3` so
  they can test the `0.3.1` jar's loader dependency.
- `26.2-pre-3` is retired from the current `0.3.1` target set now that
  Minecraft `26.2` is final; the runtime-only smoke profile file was removed.
- Local selected 26.x client and dedicated-server smoke passed on 2026-06-26
  for `26.1`, `26.1.1`, `26.1.2`, `26.2`, and
  `26.3-snapshot-1`; every client emitted `QUICKSTACKNEARBY_SMOKE_TEST_PASS`
  and every server emitted `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS` with
  `selfTestItemsMoved=48`.
- `gradle/smoke-tests.json` now records pass evidence for the `0.3.1`
  `26.1-26.3-snapshot-1` release profile.
- The local generated release output was cleaned and rebuilt; `build/release`
  now contains only current release folders and no `26.1-26.2-pre-3` output.
- GitHub Actions `modrinth publish` live workflow run `28210280858` passed on
  commit `66bc853c11b28d9b274d1f4e0b2eaadb3fe35b31`; the `dry_run` workflow
  step was skipped, the live publish step completed successfully, and artifact
  `7895125816` captured the upload plan, release jars, smoke logs, and smoke
  mod lists.
- The `0.3.1` live upload created seven listed Modrinth versions:
  `x1nAvyq4`, `JttULl22`, `YrIXIJOl`, `ceu7PvOI`, `u9hnkQE8`, `xqbkC9P3`, and
  `6Nu2Lq2r`.
- The `0.3.1` 26.x Modrinth version `6Nu2Lq2r` lists only `26.1`, `26.1.1`,
  `26.1.2`, `26.2`, and `26.3-snapshot-1`; `26.2-pre-3` is not in the live
  upload plan or authenticated version readback.
- Live publish logs captured 24 client smoke markers and 24 dedicated-server
  smoke markers. Every dedicated-server smoke reported `selfTestItemsMoved=48`.
- Annotated tag `v0.3.1` points to
  `66bc853c11b28d9b274d1f4e0b2eaadb3fe35b31`, and GitHub Release
  `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.3.1`
  is published without jar assets.
- Modrinth project page live sync completed on 2026-06-26. Authenticated
  readback confirmed project status `processing`, requested status `approved`,
  required client/server metadata, LGPL-3.0-or-later license, four gallery
  images, and the `0.3.1` support text in the body. Public unauthenticated
  readback still returns `404 Not Found` while the project is not publicly
  approved/listed.
- `AGENTS.md` now records that agents should not run a separate
  `modrinth publish` dry run immediately before an already-approved live
  publish because the live guarded workflow runs the same validation gate before
  upload.
- The working tree is now on `0.3.2` patch prep because the first `0.3.1`
  right-click fix still depended on raw GLFW/window mouse state and did not
  open the rules screen reliably in live testing.
- The right-click path now uses profile-specific
  `QuickStackInventoryMouseClickedMixin` shims for both the legacy
  `mouseClicked(double, double, int)` API and the newer `MouseButtonEvent` API,
  then calls one shared `QuickStackRulesButtonScreen` handler before inventory
  slot handling can consume the click.
- Local agent test builds now default to the supported `26.x` release profile.
  Supported publish profiles remain unchanged, and focused 26.1.2 smoke should
  select release profile `26.x` with game version `26.1.2`.
- The remaining 26.1.2 rules-screen opener failure was caused by API drift
  inside the 26.x compatibility group: the `26.3-snapshot-1` compile anchor uses
  `client.gui.setScreen(...)`, while the exact `26.1.2` runtime still needs the
  older `Minecraft.setScreen(...)` route. `ClientScreenCompat` now probes both
  screen setter locations at runtime.
- Client smoke now opens and closes a smoke-only rules-screen base through
  `ClientScreenCompat` and prints `QUICKSTACKNEARBY_SCREEN_COMPAT_PASS`, so the
  focused 26.1.2 client smoke exercises the same bridge used by right-clicking
  the quick-stack button.
- The nearby-container scan now treats a double chest as one combined target
  instead of two half-chest targets. Matching stacks found in either half can
  fill available slots across the full double chest, and the scan skips the
  second half after resolving the pair.
- The double-chest server smoke self-test now fills the first half before
  moving items, proving the combined target can place matching items into the
  other half instead of depending on left-half empty-slot order.
- The client now registers a `B`-by-default quick-stack keybind. Holding it in
  the world repeats quick-stack requests on a short cooldown, while any open UI
  screen drains queued presses and blocks the hotkey so recipe-book or InvSearch
  text entry cannot dump the player's inventory.
- The quick-stack inventory button now uses a compact downward-arrow into tray
  icon for the active `0.4.0` release prep.
- The active release prep version is now `0.4.0`; Gradle metadata, current
  compatibility/docs copy, Modrinth project-page source copy, and
  `gradle/release-notes/0.4.0.md` point at that version.
- GitHub Actions `modrinth publish` live workflow run `28499947134` passed on
  commit `49dfdccd6aac4cbc38539a4bcce0d7eef2a9f6e1`, after the earlier
  failed run `28499165028` proved the compound-container smoke assertion needed
  tightening before upload.
- The `0.4.0` live upload created seven listed Modrinth versions:
  `UKjx6R1w`, `Re7AHjT9`, `iuQy1z5l`, `JC7eZ3Nh`, `eDFaKb5P`, `BT20h7x2`, and
  `snE5O0Gh`.
- Live publish logs captured the full supported client/server smoke matrix and
  artifact `8003418474` with the upload plan, release jars, smoke logs, smoke
  mod lists, and smoke run directories.
- Annotated tag `v0.4.0` points to
  `49dfdccd6aac4cbc38539a4bcce0d7eef2a9f6e1`, and GitHub Release
  `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.4.0`
  is published without jar assets.
- Modrinth project page live sync completed on 2026-07-01 with the `0.4.0`
  project-page copy, required client/server metadata, LGPL-3.0-or-later
  license, source/issues URLs, root icon, and four gallery images.

## Research Conclusions

- Quick Stack Nearby should run as a regular Fabric mod with
  `environment="*"` because multiplayer needs server authority and the client
  needs UI entrypoints.
- Remote multiplayer should require the server component for item movement.
  Client-only remote installs can later show disabled UI or omit the button.
- Offline singleplayer can work from a client install because the integrated
  server runs the common entrypoint in the client process.
- UI/container button drift should follow InventorySort's candidate profile
  groups until proven otherwise.
- `0.3.0` is publishable for the supported profile groups from Minecraft
  `1.20` through `26.x`; no active candidate profiles remain queued.

## Historical implementation backlog

1. Watch Modrinth review for the draft project moving from requested
   `approved` to publicly approved/listed, then confirm the public project and
   version URLs resolve without authentication.
2. Add richer result feedback or sounds if the first playtest feels too quiet.
3. Decide whether a later release should include hotbar stacks, carried
   shulker-box contents, or a config toggle for those behaviors.
4. Decide whether a later release should add a server world-identity profile
   handshake for multiplayer servers that rotate worlds behind one address,
   matching the optional InventorySort profile refinement.

## Verification Log

- Passed on GitHub Actions: manual `modrinth publish` live workflow run
  `28499947134` on `main`, source commit
  `49dfdccd6aac4cbc38539a4bcce0d7eef2a9f6e1`, completed successfully in the
  live publish step after skipping the dry-run step.
- Live publish artifact/log readback: run `28499947134` uploaded seven listed
  Fabric release entries for project `5Hu4HCfZ`, captured artifact
  `8003418474`, and uploaded Modrinth versions `UKjx6R1w`, `Re7AHjT9`,
  `iuQy1z5l`, `JC7eZ3Nh`, `eDFaKb5P`, `BT20h7x2`, and `snE5O0Gh`.
- Passed release readback: `v0.4.0` targets
  `49dfdccd6aac4cbc38539a4bcce0d7eef2a9f6e1`, and GitHub Release
  `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.4.0`
  is published with no jar assets attached.
- Passed before live page sync: `.\scripts\sync-modrinth-project-pages.ps1 -DryRun`;
  parsed four gallery images, two description images, required client/server
  metadata, LGPL license, source/issues URLs, and the root icon without
  Modrinth API writes.
- Passed after live page sync: `.\scripts\sync-modrinth-project-pages.ps1`;
  synced `quick-stack-nearby` with four gallery images, required side metadata,
  LGPL license, source/issues URLs, and the root icon.
- Failed live guarded publish workflow run `28499165028` on commit `b9c2028`
  before any Modrinth upload; the first `1.20` dedicated-server smoke row
  failed because the compound-container self-test expected right-half placement
  without first filling the left half.
- Passed after forcing the compound-container self-test to move into the second
  half:
  `.\gradlew.bat smokeTestSelectedServers "-Pquickstacknearby_smoke_profiles=1.20-1.20.4" "-Pquickstacknearby_smoke_game_versions=1.20" "-Pquickstacknearby_smoke_install_sets=quick-stack-nearby-server-only" --no-daemon --console=plain`;
  emitted `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS` with
  `selfTestItemsMoved=48`.
- Passed after the compound-container self-test correction:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; rebuilt and
  verified all seven supported `0.4.0` release jars from `1.20-1.20.4`
  through `26.1-26.3-snapshot-1`.
- Passed after refreshing the quick-stack inventory button icon:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; rebuilt and
  verified all seven supported `0.4.0` release jars from `1.20-1.20.4`
  through `26.1-26.3-snapshot-1`.
- Passed: `git diff --check`.
- Failed while checking whether the 26.x right-click screen opener could simply
  use `Minecraft.setScreen(...)` again:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain`; the
  `26.3-snapshot-1` compile anchor no longer has that method, so the 26.x lane
  needs a runtime bridge across both setter locations.
- Passed after adding the 26.x screen-opening bridge and smoke marker:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain`; built and
  verified
  `build/release/26.1-26.3-snapshot-1/quick-stack-nearby-0.3.2.jar`.
- Passed after adding the 26.x screen-opening bridge and shared smoke marker:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; rebuilt and
  verified all seven supported release jars from `1.20-1.20.4` through
  `26.1-26.3-snapshot-1`.
- Passed after adding the 26.x screen-opening bridge:
  `.\gradlew.bat compileJava compileClientJava "-Pminecraft_version_profile=26.1.2" --no-daemon --console=plain`.
- Passed after adding the 26.x screen-opening bridge:
  `.\gradlew.bat buildAllMods "-Pminecraft_version_profile=26.1.2" --no-daemon --console=plain`;
  built and verified
  `build/release/smoke-26.1.2/quick-stack-nearby-0.3.2.jar`.
- Passed focused 26.1.2 client smoke after adding the bridge:
  `.\gradlew.bat smokeTestSelectedClients "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1.2" "-Pquickstacknearby_smoke_install_sets=quick-stack-nearby-client-only" --no-daemon --console=plain`;
  the client emitted both `QUICKSTACKNEARBY_SCREEN_COMPAT_PASS` and
  `QUICKSTACKNEARBY_SMOKE_TEST_PASS`.
- Failed before widening the double-chest scan comparator for 26.x coordinates:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain`; the
  `Comparator.comparingInt(BlockPos::getX)` method reference no longer matched
  the 26.x `BlockPos` coordinate type.
- Passed after resolving double chests as one combined target:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain`; built and
  verified
  `build/release/26.1-26.3-snapshot-1/quick-stack-nearby-0.3.2.jar`.
- Passed after adding the hold-to-repeat quick-stack keybind:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain`; built and
  verified
  `build/release/26.1-26.3-snapshot-1/quick-stack-nearby-0.3.2.jar`.
- Passed after adding the hold-to-repeat quick-stack keybind:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; rebuilt and
  verified all seven supported release jars from `1.20-1.20.4` through
  `26.1-26.3-snapshot-1`.
- Passed focused 26.1.2 client smoke after adding the keybind:
  `.\gradlew.bat smokeTestSelectedClients "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1.2" "-Pquickstacknearby_smoke_install_sets=quick-stack-nearby-client-only" --no-daemon --console=plain`;
  the client emitted both `QUICKSTACKNEARBY_SCREEN_COMPAT_PASS` and
  `QUICKSTACKNEARBY_SMOKE_TEST_PASS`.
- Passed after updating the `0.3.2` project-page source copy for the keybind:
  `.\scripts\sync-modrinth-project-pages.ps1 -DryRun`; parsed four gallery
  images, two description images, required client/server metadata, LGPL
  license, source/issues URLs, and the root icon without Modrinth API writes.
- Passed after bumping the active release prep version to `0.4.0`:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; rebuilt and
  verified all seven supported release jars from `1.20-1.20.4` through
  `26.1-26.3-snapshot-1`, including
  `build/release/26.1-26.3-snapshot-1/quick-stack-nearby-0.4.0.jar`.
- Passed after bumping the active release prep version to `0.4.0`:
  `.\scripts\sync-modrinth-project-pages.ps1 -DryRun`; parsed four gallery
  images, two description images, required client/server metadata, LGPL
  license, source/issues URLs, and the root icon without Modrinth API writes.
- Failed before adding the 26.x screen-opening bridge, while checking whether
  the exact runtime-only `26.1.2` profile could be used as the direct build
  target:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain`; `26.1.2` still
  lacked the newer `Gui.setScreen(Screen)` API used by the shared `26.x` client
  compat shim at that point.
- Passed after changing the local agent test default:
  `.\gradlew.bat -q printVersionProfile --no-daemon --console=plain`;
  Gradle resolved active profile `26.x`, profile id
  `26.1-26.3-snapshot-1`, compat group `26.x`, Java release `25`, and
  Modrinth game versions including `26.1.2`.
- Passed after changing the local agent test default:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain`; built and
  verified
  `build/release/26.1-26.3-snapshot-1/quick-stack-nearby-0.3.2.jar`.
- Passed while correcting the `0.3.2` right-click event shim:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain`.
- Passed after bumping to `0.3.2` and cleaning `build/release`:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; rebuilt only
  current `0.3.2` release jars for `1.20-1.20.4`, `1.20.5-1.20.6`,
  `1.21-1.21.5`, `1.21.6-1.21.8`, `1.21.9-1.21.10`, `1.21.11`, and
  `26.1-26.3-snapshot-1`.
- Passed targeted client runtime smoke for the `0.3.2` right-click shim:
  `.\gradlew.bat smokeTestSelectedClients "-Pquickstacknearby_smoke_profiles=1.20-1.20.4,1.21.11,26.x" "-Pquickstacknearby_smoke_game_versions=1.20,1.21.11,26.3-snapshot-1" "-Pquickstacknearby_smoke_install_sets=quick-stack-nearby-client-only" --no-daemon --console=plain`;
  all three client launches emitted `QUICKSTACKNEARBY_SMOKE_TEST_PASS`.
- Passed after updating the `0.3.2` project-page source copy:
  `.\scripts\sync-modrinth-project-pages.ps1 -DryRun`; parsed four gallery
  images, two description images, required client/server metadata, LGPL
  license, source/issues URLs, and the root icon without Modrinth API writes.
- Passed after the `0.3.1` right-click rules fix and split source-set classpath
  correction: `.\gradlew.bat buildAllMods --no-daemon --console=plain`; built
  and verified `build/release/1.21.11/quick-stack-nearby-0.3.1.jar`.
- Passed after the `0.3.1` right-click rules fix and split source-set classpath
  correction: `.\gradlew.bat buildAllVersions --no-daemon --console=plain`;
  built and verified release jars for `1.20-1.20.4`, `1.20.5-1.20.6`,
  `1.21-1.21.5`, `1.21.6-1.21.8`, `1.21.9-1.21.10`, `1.21.11`, and
  `26.1-26.2-pre-3`.
- Failed before updating older 26.x runtime smoke profiles:
  `.\gradlew.bat smokeTestSelected "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1,26.1.1,26.1.2,26.2-pre-3,26.2,26.3-snapshot-1" --no-daemon --console=plain`;
  the `26.1` client launch rejected the `0.3.1` jar because the smoke profile
  launched Fabric Loader `0.19.2` while the release jar requires
  Fabric Loader `0.19.3`.
- Passed after updating 26.x runtime smoke profiles to Fabric Loader `0.19.3`:
  `.\gradlew.bat smokeTestSelected "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1,26.1.1,26.1.2,26.2-pre-3,26.2,26.3-snapshot-1" --no-daemon --console=plain`;
  all six client launches emitted `QUICKSTACKNEARBY_SMOKE_TEST_PASS`, all six
  dedicated-server launches emitted `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS`,
  and each server self-test reported `selfTestItemsMoved=48`.
- Passed after the 26.2 final and 26.3 snapshot support refresh:
  `.\gradlew.bat listVersionProfiles verifySmokeTestMatrix --no-daemon --console=plain`;
  Gradle listed seven supported profiles, no candidates, and verified the
  `26.1-26.3-snapshot-1` smoke matrix entries.
- Passed after the 26.2 final and 26.3 snapshot support refresh:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; built and
  verified release jars for `1.20-1.20.4`, `1.20.5-1.20.6`,
  `1.21-1.21.5`, `1.21.6-1.21.8`, `1.21.9-1.21.10`, `1.21.11`, and
  `26.1-26.3-snapshot-1`.
- Passed after the 0.3.1 project-page copy refresh:
  `.\scripts\sync-modrinth-project-pages.ps1 -DryRun`; parsed four gallery
  images, two description images, required client/server metadata, LGPL license,
  source/issues URLs, and the root icon without Modrinth API writes.
- Passed after retiring `26.2-pre-3` from the current target set:
  `.\gradlew.bat listVersionProfiles verifySmokeTestMatrix --no-daemon --console=plain`.
- Passed after cleaning `build/release` and retiring `26.2-pre-3`:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; rebuilt only
  the current release folders and verified `26.x` Modrinth game versions
  `26.1`, `26.1.1`, `26.1.2`, `26.2`, and `26.3-snapshot-1`.
- Passed after retiring `26.2-pre-3`:
  `.\gradlew.bat smokeTestSelected "-Pquickstacknearby_smoke_profiles=26.x" "-Pquickstacknearby_smoke_game_versions=26.1,26.1.1,26.1.2,26.2,26.3-snapshot-1" --no-daemon --console=plain`;
  all five client launches emitted `QUICKSTACKNEARBY_SMOKE_TEST_PASS`, all five
  dedicated-server launches emitted `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS`,
  and each server self-test reported `selfTestItemsMoved=48`.
- Passed after retiring `26.2-pre-3`:
  `.\scripts\sync-modrinth-project-pages.ps1 -DryRun`; parsed four gallery
  images, two description images, required client/server metadata, LGPL license,
  source/issues URLs, and the root icon without Modrinth API writes.
- Cancelled intentionally: GitHub Actions `modrinth publish` dry-run workflow
  run `28209311625`, after deciding not to double-run the full release
  validation when live publish approval had already been given.
- Passed on GitHub Actions: manual `modrinth publish` live workflow run
  `28210280858` on `main`, source commit
  `66bc853c11b28d9b274d1f4e0b2eaadb3fe35b31`, completed successfully in the
  live publish step after skipping the dry-run step.
- Live publish artifact readback: upload plan requested seven listed Fabric
  release entries for project `5Hu4HCfZ`, excluded `26.2-pre-3`, and captured
  24 client smoke markers plus 24 dedicated-server smoke markers with
  `selfTestItemsMoved=48`.
- Passed release readback: authenticated Modrinth version readback confirmed
  listed `0.3.1` versions `x1nAvyq4`, `JttULl22`, `YrIXIJOl`, `ceu7PvOI`,
  `u9hnkQE8`, `xqbkC9P3`, and `6Nu2Lq2r`.
- Passed release readback: `v0.3.1` resolves to
  `66bc853c11b28d9b274d1f4e0b2eaadb3fe35b31`, and GitHub Release
  `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.3.1`
  is published with no jar assets attached.
- Passed after live page sync:
  `.\scripts\sync-modrinth-project-pages.ps1` completed and authenticated
  Modrinth readback showed required client/server metadata, LGPL license,
  source/issues URLs, four gallery images, and the `0.3.1` support text in the
  body.
- Passed: `.\scripts\sync-modrinth-project-pages.ps1 -DryRun`.
- Passed: `.\gradlew.bat buildAllMods --no-daemon --console=plain`.
- Passed after pipeline correction:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`.
- Passed: `.\gradlew.bat buildRelease --no-daemon --console=plain`.
- Passed: `.\gradlew.bat smokeTestSelectedServers '-Pquickstacknearby_smoke_profiles=1.21.11' '-Pquickstacknearby_smoke_install_sets=quick-stack-nearby-server-only' --no-daemon --console=plain`
  with `selfTestItemsMoved=48`.
- Passed: `.\gradlew.bat smokeTestSelectedClients '-Pquickstacknearby_smoke_profiles=1.21.11' '-Pquickstacknearby_smoke_install_sets=quick-stack-nearby-client-only' --no-daemon --console=plain`.
- Passed after final bridge hardening:
  `.\gradlew.bat smokeTestSelected '-Pquickstacknearby_smoke_profiles=1.21.11' --no-daemon --console=plain`.
- Research probe: every candidate profile was compiled with
  `.\gradlew.bat compileJava compileClientJava "-Pminecraft_version_profile=<profile>" --no-daemon --console=plain`;
  all non-1.21.11 candidate failures are documented in
  `docs/compatibility-research.md`.
- Passed after release-profile promotion:
  `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\sync-modrinth-project-pages.ps1 -DryRun`;
  parsed required client/server metadata, LGPL license id, source/issues URLs,
  and root icon `quick-stack-nearby.jpg` at `140258` bytes.
- Passed after release-profile promotion:
  `.\gradlew.bat publishModrinthDryRun --no-daemon --console=plain` with a
  workspace-local Gradle cache/temp path for sandbox compatibility; built the
  `1.21.11` release jar, ran supported client and dedicated-server smoke,
  reported `selfTestItemsMoved=48`, and wrote
  `build/modrinth/upload-plan.json`.
- Passed after starting `0.2.0`:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain` with workspace-local
  Gradle cache/temp paths for sandbox compatibility; built and verified
  `build/release/1.21.11/quick-stack-nearby-0.2.0.jar`.
- Passed after adding server range config and commands:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain` with workspace-local
  Gradle cache/temp paths for sandbox compatibility; built and verified
  `build/release/1.21.11/quick-stack-nearby-0.2.0.jar`.
- Passed after adding the slot-rule UI and keep-count packet path:
  `.\gradlew.bat compileJava compileClientJava --no-daemon --console=plain`
  with workspace-local Gradle cache/temp paths for sandbox compatibility.
- Passed after adding the slot-rule UI and keep-count packet path:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain` with
  workspace-local Gradle cache/temp paths for sandbox compatibility; built and
  verified `build/release/1.21.11/quick-stack-nearby-0.2.0.jar`.
- Passed after final `0.2.0` packaging:
  `.\gradlew.bat smokeTestSelected "-Pquickstacknearby_smoke_profiles=1.21.11" --no-daemon --console=plain`
  with workspace-local Gradle cache/temp paths and `APPDATA` redirected to
  `.smoke-appdata`; emitted both `QUICKSTACKNEARBY_SMOKE_TEST_PASS` and
  `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS`, with
  `selfTestItemsMoved=48`.
- Passed after `0.2.0` UI polish:
  `.\gradlew.bat compileJava compileClientJava --no-daemon --console=plain`
  with workspace-local Gradle cache path; first attempt timed out while Gradle
  held the Fabric Loom cache lock, and the longer rerun completed successfully.
- Passed after `0.2.0` UI polish:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain` with
  workspace-local Gradle cache path; rebuilt and verified
  `build/release/1.21.11/quick-stack-nearby-0.2.0.jar`.
- Passed during the first compatibility implementation slice:
  `.\gradlew.bat compileJava compileClientJava --no-daemon --console=plain`
  with workspace-local Gradle cache path for the active `1.21.11` profile.
- Passed during the first compatibility implementation slice:
  `.\gradlew.bat compileJava compileClientJava "-Pminecraft_version_profile=1.21.9-1.21.10" --no-daemon --console=plain`.
- Passed during the first compatibility implementation slice:
  `.\gradlew.bat compileJava compileClientJava "-Pminecraft_version_profile=1.21.6-1.21.8" --no-daemon --console=plain`.
- Passed during the first compatibility implementation slice:
  `.\gradlew.bat compileJava compileClientJava "-Pminecraft_version_profile=1.21-1.21.5" --no-daemon --console=plain`.
- Passed during the first compatibility implementation slice:
  `.\gradlew.bat compileJava compileClientJava "-Pminecraft_version_profile=1.20.5-1.20.6" --no-daemon --console=plain`.
- Passed during the first compatibility implementation slice:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain` with
  workspace-local Gradle cache path; rebuilt and verified the supported
  `1.21.11` release jar while leaving candidate profiles non-publishable.
- Passed after adding legacy 1.20 compatibility adapters:
  `.\gradlew.bat compileJava compileClientJava "-Pminecraft_version_profile=1.20-1.20.4" --no-daemon --console=plain`.
- Passed after adding legacy 1.20 compatibility adapters:
  `.\gradlew.bat buildAllMods --no-daemon --console=plain` with
  workspace-local Gradle cache path; rebuilt and verified the supported
  `1.21.11` release jar while candidate profiles remained non-publishable.
- Passed after adding 26.x and UI extractor compatibility:
  `.\gradlew.bat compileJava compileClientJava "-Pminecraft_version_profile=26.x" --no-daemon --console=plain`.
- Passed after completing the compile/build compatibility pass:
  `.\gradlew.bat buildValidationVersions --no-daemon --console=plain`; built
  validation release jars for `1.20-1.20.4`, `1.20.5-1.20.6`,
  `1.21-1.21.5`, `1.21.6-1.21.8`, `1.21.9-1.21.10`, `1.21.11`, and `26.x`.
- Passed anchor runtime smoke after completing the compatibility pass:
  `.\gradlew.bat smokeTestSelected "-Pquickstacknearby_smoke_profiles=1.20-1.20.4,1.20.5-1.20.6,1.21-1.21.5,1.21.6-1.21.8,1.21.9-1.21.10,1.21.11,26.x" "-Pquickstacknearby_smoke_game_versions=1.20,1.20.5,1.21,1.21.6,1.21.9,1.21.11,26.2-pre-3" --no-daemon --console=plain`
  with `APPDATA` redirected to `.smoke-appdata`; each selected client emitted
  `QUICKSTACKNEARBY_SMOKE_TEST_PASS`, and each selected dedicated server
  emitted `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS` with
  `selfTestItemsMoved=48`.
- Passed exact-runtime GitHub candidate smoke validation: workflow run
  `27922347858` on `main` at commit
  `e547e00c52ba67b7c859337dc551d6d97bbe95cc` completed successfully in
  37m16s; artifacts contained 23 client pass markers, 23 dedicated-server pass
  markers, and 23 server self-tests reporting `selfTestItemsMoved=48`.
- Passed after `0.3.0` profile promotion:
  `.\gradlew.bat listVersionProfiles verifySmokeTestMatrix --no-daemon --console=plain`;
  Gradle listed seven supported profiles, no candidates, and verified pass
  records for every supported exact runtime in `gradle/smoke-tests.json`.
- Passed after `0.3.0` profile promotion:
  `.\gradlew.bat buildAllVersions --no-daemon --console=plain`; built and
  verified release jars for `1.20-1.20.4`, `1.20.5-1.20.6`,
  `1.21-1.21.5`, `1.21.6-1.21.8`, `1.21.9-1.21.10`, `1.21.11`, and
  `26.1-26.2-pre-3`.
- Passed on GitHub Actions: push build run `27923577574` on `main`, source
  commit `0be077d08495b0aba4dfa3ec2a5d4b41964e53e2`, completed successfully.
- Passed on GitHub Actions: manual `modrinth publish` dry-run workflow run
  `27923580593` on `main`, source commit
  `0be077d08495b0aba4dfa3ec2a5d4b41964e53e2`, completed successfully and
  prepared seven listed Fabric upload plans for Modrinth project `5Hu4HCfZ`.
- Passed on GitHub Actions: manual `modrinth publish` live workflow run
  `27924627691` on `main`, source commit
  `0be077d08495b0aba4dfa3ec2a5d4b41964e53e2`, completed successfully and
  uploaded Modrinth versions `7yQysNA6`, `DP3nAUdg`, `zgSJNefs`, `KmN9ax8w`,
  `FRX31oZm`, `uLPA9zwU`, and `lYiTZ1J6`.
- Live publish artifact readback: upload plan requested seven listed Fabric
  release entries for project `5Hu4HCfZ`, and captured 23 client smoke markers,
  23 dedicated-server smoke markers, and 23 server self-tests reporting
  `selfTestItemsMoved=48`.
- Passed after live page sync:
  `.\scripts\sync-modrinth-project-pages.ps1 -DryRun` and
  `.\scripts\sync-modrinth-project-pages.ps1` completed with the `0.3.0`
  project-page copy, required client/server metadata, LGPL-3.0-or-later
  license, source/issues URLs, root icon, and one gallery image.
- Authenticated release readback: project `5Hu4HCfZ` remains `draft` with
  requested status `approved`, public unauthenticated readback still returns
  `404 Not Found`, and all seven `0.3.0` versions are `listed`.
- Passed release readback: `v0.3.0` resolves to
  `0be077d08495b0aba4dfa3ec2a5d4b41964e53e2`, and GitHub Release
  `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.3.0`
  is published with no jar assets attached.
- Passed after gallery refresh:
  `.\scripts\sync-modrinth-project-pages.ps1 -DryRun -ReplaceGallery` parsed
  four gallery images, two description images, required client/server metadata,
  LGPL-3.0-or-later license, source/issues URLs, and the root icon.
- Passed after gallery refresh:
  `.\scripts\sync-modrinth-project-pages.ps1 -ReplaceGallery` completed and
  authenticated Modrinth readback confirmed four gallery images, featured
  `Quick Stack Result`, and the main body note that more UI improvements are
  planned.
- Passed on GitHub Actions: manual `modrinth publish` workflow run
  `27824441279` on branch `release/v0.1.0`, source commit
  `4d95b7a5e5da68f942381f54cf8fd42cc21afd05`, completed successfully and
  uploaded Modrinth version `tO7OxI85`.
- Publish artifact readback: upload plan requested listed release
  `quick-stack-nearby-0.1.0.jar` for Fabric `1.21.11`; captured client smoke
  marker `QUICKSTACKNEARBY_SMOKE_TEST_PASS` and dedicated-server marker
  `QUICKSTACKNEARBY_SERVER_SMOKE_TEST_PASS` with `selfTestItemsMoved=48`.
- Passed after live page sync: `.\scripts\sync-modrinth-project-pages.ps1`
  completed and authenticated Modrinth readback showed required client/server
  metadata, LGPL-3.0-or-later license, source/issues URLs, icon, and one gallery
  image.
- Passed release readback: `v0.1.0` resolves to
  `4d95b7a5e5da68f942381f54cf8fd42cc21afd05`, and GitHub Release
  `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/releases/tag/v0.1.0`
  is published with no jar assets attached.
