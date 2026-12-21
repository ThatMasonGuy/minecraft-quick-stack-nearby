# Quick Stack Nearby project listings

Keep the summary and description in sync on [Modrinth](https://modrinth.com/mod/quick-stack-nearby)
(`5Hu4HCfZ`) and [CurseForge](https://www.curseforge.com/minecraft/mc-mods/quick-stack-nearby)
(`1866983`). The [file workflow](modrinth-publishing.md) publishes the
jars and their changelogs. Listing changes use a separate
[manual workflow](../.github/workflows/sync-store-pages.yml). The project
icon is `src/main/resources/assets/quick-stack-nearby/icon.jpg`.

## Quick Stack Nearby

### Project Metadata

- Client side: `required`
- Server side: `required`
- License ID: `LGPL-3.0-or-later`
- Source URL: `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby`
- Issues URL: `https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/issues`
- Icon: `src/main/resources/assets/quick-stack-nearby/icon.jpg`

### Gallery images

Keep the two gallery selectors in the Markdown. The listing commands use the
verified Modrinth CDN URLs for those files, also used by CurseForge. They never
upload images. If a selector changes, verify its new URL after a separately
approved gallery sync before updating the mapping in the parser. The existing
PowerShell gallery tool also writes metadata and text in live mode. Preview it
separately with .\scripts\sync-modrinth-project-pages.ps1 -DryRun and reserve
-ReplaceGallery for an explicitly approved replacement of the full gallery.

## Sync the listings

Use the Summary and Description below as the source for both stores.
The [shared parser](../scripts/store_page.py) requires exactly one Summary,
Description and Live Update Record heading, in that order. The short summary
fits on one line of up to 256 characters. The body includes everything
after Description up to Live Update Record, including the feedback link.
Keep instructions here and verification history below the public copy.

From the repository root, check the working tree with Python 3.11 or newer.
These commands need no author credentials. They exit zero on a match and
report differences or errors with a nonzero exit code.

```powershell
python -B scripts/sync_modrinth_page.py
python -B scripts/sync_curseforge_page.py
```

If a listing differs, check the project identity and review the difference.
For a requested edit, update the copy here first. Check version claims against
[the compatibility table](../COMPATIBILITY.md) and get the change committed
and reviewed. Local commands include uncommitted edits.

### Release checklist

Use Git and `gh` to keep this file and the [release records](modrinth-publishing.md#keep-release-files-in-sync)
in sync with GitHub. Check the installation text against the files
and dependencies for each loader. Commit the copy for review before any
live change.

Use the CLI for both descriptions and the Modrinth summary. The only
browser exception is an authorized change to the CurseForge short summary.
If it already matches, leave it alone. Otherwise copy the Summary from the
reviewed commit into General and verify the public result using the CLI.
Record the source SHA, run links and readback under Live Update Record.

### Push the CurseForge description

**Check first.** With the reviewed copy on `main`, run the following from
this checkout using the GitHub CLI. This selects only project `1866983`.

```powershell
gh workflow run sync-store-pages.yml --ref main -f destination=curseforge -f apply=false
```

[Verify this run](#verify-the-result). Stop if it matches, the identity
check fails or the read fails. The short summary is check-only. If only
that field differs, report it separately. An authorized summary edit uses
[General in the author portal](https://authors.curseforge.com/#/projects/1866983/general).

**Authorized description push only.** Use this command only when the owner
has requested a live update and the long description differs as expected.
It leaves the short summary, Modrinth, files and version notes untouched.

```powershell
gh workflow run sync-store-pages.yml --ref main -f destination=curseforge -f apply=true
```

**Local alternative for the same authorized push.** From a clean checkout
matching `origin/main`, run `python -B scripts/sync_curseforge_page.py --apply`
in place of the GitHub dispatch. Choose one write path. Always verify the result.

### Run both commands from GitHub

The [manual workflow](../.github/workflows/sync-store-pages.yml) defaults
to checking both stores. For Modrinth alone use `destination=modrinth`.

```powershell
gh workflow run sync-store-pages.yml --ref main -f destination=both -f apply=false
```

GitHub [requires the workflow on the default branch](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch).
It runs the offline tests first. Both read checks run even if Modrinth
reports drift. Pushes, PRs and releases never dispatch this workflow.

For a separately authorized update, select only the affected stores and
set `apply=true`. Writes require a new dispatch on the current `main` commit.
Modrinth runs first when both are selected. Its failure stops the CurseForge
write. If the second store fails, the first change may already be live.
For an authorized Modrinth-only edit from a clean checkout of `origin/main`,
the local alternative is `python -B scripts/sync_modrinth_page.py --apply`.

### Verify the result

Use the exact run URL printed by `gh workflow run`. Replace `<run-id>` with
the numeric ID in that URL. Check the commit and inspect the logs even when
a check fails.

```powershell
gh run watch <run-id> --exit-status
gh run view <run-id> --json headSha,conclusion,url,jobs
gh run view <run-id> --log
```

- Confirm the expected SHA. Check that the chosen steps ran and the others
  were skipped. A CurseForge-only run should skip Modrinth. Look for
  `CurseForge 1866983 summary and rendered description match modrinth-project-pages.md`
  and, when selected, `Modrinth 5Hu4HCfZ summary and body match modrinth-project-pages.md`.
- After an edit, repeat the read-only check for both stores. A successful
  HTTP response alone cannot verify an edit. A verified description with
  a different short summary still produces a failed CurseForge check.
  Record the date, commit, run URL and result under Live Update Record.
- After a timeout, rejection or stale read, check the live state before
  doing anything else. [CFWidget](https://cfwidget.com/) can cache a
  response for an hour. Public visibility can take longer, as the
  [0.5.0 record](#live-update-record) shows. Allow for moderation.
  Recheck with `apply=false` or a direct read key. Never replay a write
  to verify it.
  Resolve any remaining drift before a new authorized dispatch for just
  the affected store.

### Credentials and request details

| Command | Compares | Authorized changes | Author secret |
| --- | --- | --- | --- |
| [Modrinth](../scripts/sync_modrinth_page.py) | Exact summary and Markdown | [PATCH](https://docs.modrinth.com/api/operations/modifyproject/) changed fields only | `MODRINTH_TOKEN` |
| [CurseForge](../scripts/sync_curseforge_page.py) | Summary and rendered HTML | Long description only | `CURSEFORGE_TOKEN` |

Each store step receives its own author secret only for a requested write.
Locally the scripts consult the environment, then the ignored root `.env`,
only when a supported field needs writing. Keep secrets out of command
arguments, logs and Git. Neither script follows redirects or retries writes.

The default CurseForge read uses CFWidget without credentials. To use
[direct reads](https://docs.curseforge.com/rest-api/#get-mod-description),
set `CURSEFORGE_CORE_API_KEY` in the environment or as a separate Actions
secret. This read key goes only to `api.curseforge.com`. The comparison
checks level-two headings, paragraphs, bullets, bold text, inline code and
link targets, image sources and alt text. Test new formatting offline.

The [community-tested description endpoint](https://github.com/btwonion/mc-readme-sync/actions/runs/34520295906)
is undocumented in the [CurseForge upload guide](https://support.curseforge.com/support/solutions/articles/9000197321-curseforge-upload-api).
The command sends one `POST` to
`https://minecraft.curseforge.com/api/projects/1866983/update-project`
with `X-Api-Token` and one multipart field named `metadata`. Its JSON contains
only `description` (the Markdown body) and `descriptionType` (`markdown`).
The command reads the rendered result back and reports summary drift separately.

## Summary

Quick stack matching items from your inventory into nearby chests with a button or keybind.

## Description

![Quick Stack Nearby](modrinth-gallery://QuickStackNearby/01_quick_stack_nearby.png)

Quick Stack Nearby brings Terraria-style quick stacking to Minecraft Java.
Press the inventory button or the default `B` key to deposit matching items
into nearby chests and other containers that already hold those items.

## Features

- Adds a quick-stack button to the player inventory.
- Adds a `B`-by-default quick-stack keybind that can be held while moving
  around the world, and ignores the key while any UI screen is open.
- Moves matching main-inventory stacks into nearby containers that already hold
  those item types.
- Lets players right-click the button to lock main-inventory slots or keep a
  chosen count behind while quick stacking.
- Fixes right-clicking the quick-stack button so the slot rules screen opens
  correctly before inventory slot handling can consume the click.
- Adds server-operator commands for inspecting, changing, and reloading the
  nearby-container scan range.
- Keeps item movement server-authoritative for multiplayer.
- Uses the Inv+ button-slot API when an Inventory Mods companion is installed.
- Falls back to a local InventorySort-style button placement when Inv+ is not
  installed.

![Quick Stack Nearby rules](modrinth-gallery://QuickStackNearby/02_quick_stack_nearby.png)

## Install Note

Multiplayer quick stacking requires Quick Stack Nearby on both the server and
client. If the client is installed without the server mod, the button shows a
clear unavailable message instead of moving items.

Offline singleplayer works from a client install because the integrated server
runs the common mod logic in the same process.

Hotbar, armor, offhand, and carried shulker contents are intentionally left alone.

Choose the file for your Minecraft version and loader. On Fabric, install Fabric API too. NeoForge needs no additional mod.

## Feedback and feature requests

Is your Minecraft version missing, or is there a feature you’d like to see?
[Open a GitHub issue](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/issues/new). Include the mod name and Minecraft version so I can look into it.

## Live Update Record

- 2026-12-21 at 13:17 Brisbane time. The [final read-only check](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50720104877)
  passed on `6bb899c0a1593eeba75b7c11a0c6a33babdb96ea` with
  `destination=both` and `apply=false`. The 24 offline tests passed,
  the write guard was skipped and both store steps passed. Both local
  commands also matched the summaries, Modrinth Markdown and rendered
  CurseForge description, including the two gallery previews. The public
  file lists contained all [14 releases per store](verification/0.5.0-release.md#files-on-both-stores).
  The CurseForge update was visible about 96 minutes after submission.
  No second write was needed.

- 2026-12-21 Brisbane. The [authorized sync](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50709062848)
  used `destination=both` and `apply=true` on
  `4896be7a7ab40e3d3765571ba7c16bebc68598f6`. Both summaries matched
  before the edit. The only change was the loader-specific installation note.
  The 24 offline tests and main guard passed. Modrinth updated its body
  and verified the exact Markdown. CurseForge accepted one description
  submission. Its immediate public read still returned the previous
  text, so the workflow failed verification.
- The [12:18 read-only check](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50713281808)
  at the same commit skipped the write guard, passed the Modrinth check
  and still saw the previous CurseForge description. Local checks agreed.
  The [12:42 read-only check](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50716136159)
  on `6bb899c` had the same result. Both summaries matched throughout.
  Neither the short summaries nor the gallery needed edits.

- 2026-12-21 Brisbane. After [PR #6](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/pull/6)
  merged at `5aef677dc3c1af97334a9fa4a802ef461911855c`, the
  [both-store check](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50706494998)
  passed both public reads. The [CurseForge-only check](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50706498858)
  passed its live read and skipped the Modrinth step. Each ran 24 offline
  tests and skipped the write guard with `apply=false`. These checks used
  the original installation text before the 0.5.0 update.

- 2026-12-21 Brisbane. After updating the release checklist, the two public
  read checks matched again. The parsed summary and description were
  unchanged. The gallery preview completed without writes.

- 2026-12-21 Brisbane. Local read-only checks matched Modrinth and CFWidget
  including both gallery previews. Original source fields compared equal
  before and after the guide change. Direct Core API reads and write paths used mocks.


- 2026-06-19: Authenticated Modrinth readback confirmed project id `5Hu4HCfZ`,
  slug `quick-stack-nearby`, title `Quick Stack Nearby`, status `draft`,
  client/server metadata `unknown`, and license `LicenseRef-Unknown`.
- 2026-06-22: Live page sync completed after the `0.3.0` publish; authenticated
  readback confirmed project status `draft`, requested status `approved`,
  required client/server metadata, LGPL-3.0-or-later license, source/issues
  URLs, and seven listed `0.3.0` Modrinth versions.
- 2026-06-22: Live gallery refresh replaced the Modrinth gallery from local
  source with four images, kept `Quick Stack Result` featured, added the rules
  screenshot to the description, and authenticated readback confirmed the UI
  improvements note in the body.
- 2026-06-26: Live page sync completed after the `0.3.1` publish; authenticated
  readback confirmed project status `processing`, requested status `approved`,
  required client/server metadata, LGPL-3.0-or-later license, four gallery
  images, the `0.3.1` support text in the body, and seven listed `0.3.1`
  Modrinth versions.
