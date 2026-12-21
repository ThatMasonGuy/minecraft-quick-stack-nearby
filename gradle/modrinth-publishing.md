# Publishing Quick Stack Nearby jars

Use the manual **Publish Modrinth and CurseForge** workflow in
`.github/workflows/modrinth-publish.yml`. It defaults to a rehearsal.
The separate [project page guide](modrinth-project-pages.md) owns descriptions
and the existing PowerShell gallery preview. Neither path uploads a jar.

See the [0.5.0 release record](verification/0.5.0-release.md) for
the source commit, workflow, validation jobs, store files and SHA-512 values.

## Release inputs

Use the root `mod_version` and one concise player changelog at
`gradle/release-notes/<mod_version>.md`. For 0.5.0 both loaders use
[these notes](release-notes/0.5.0.md). Only add a matching
`gradle/release-notes/neoforge/` override if installation advice differs.
Keep engineering details in CHANGELOG.md.

| Store | Project | Fabric dependency | NeoForge dependency |
| --- | --- | --- | --- |
| [Modrinth](https://modrinth.com/mod/quick-stack-nearby) | 5Hu4HCfZ | P7dR8mSH required | None |
| [CurseForge](https://www.curseforge.com/minecraft/mc-mods/quick-stack-nearby) | 1866983 | fabric-api, 306612 required | None |

Both sides need the mod for multiplayer. CurseForge requires the client,
server, loader and exact game labels from the upload catalog. Modrinth
takes one loader and the tested games. Fabric retains `+mc<profile_id>`.
NeoForge uses `+neoforge-mc<range>`. CurseForge adds a Minecraft suffix to
the Fabric filename. The bytes are identical to the tested Modrinth file.

Both plans must include the same exact games for a given jar. The
Fabric `26.x` selection builds `26.1-26.2` and covers 26.1, 26.1.1,
26.1.2 and 26.2. Stable 26.3 has a separate jar. Missing or ambiguous
CurseForge labels stop the run before any uploads.

## Rehearse without uploads

The [0.5.0 dry run](verification/0.5.0-dry-run.md) includes the
26.2 anchor, validation job links and hashes for both store plans.

```powershell
python -B -m unittest discover -s scripts
gh workflow run modrinth-publish.yml --ref main -f dry_run=true -f destination=both
gh workflow run modrinth-publish.yml --ref main -f dry_run=true -f destination=both -f release_profiles=26.3,neoforge-26.3
gh run view <run-id> --json headSha,conclusion,jobs,url
gh run download <run-id> -D build/inspection-<run-id>
```

Use a reviewed branch name in place of main for a test. An empty selection
means every supported Fabric profile file and every NeoForge range with
`release: true`. Select one group or comma-separated groups for a patch
release. Use file keys such as `26.x`, even when profile_id differs.
A `neoforge-` prefix selects the other loader. Choose `destination` from
`both`, `modrinth` or `curseforge`. Use `version_type` release, beta or
alpha. Keep `requested_status=listed` unless targeting Modrinth alone.

1. The plan job runs offline tests and validates the selection. Only the
   catalog step receives CURSEFORGE_TOKEN for its read when needed.
   CURSEFORGE_CORE_API_KEY is unrelated.
2. Independent workers build once per group. Each runs the exact client
   and dedicated server for every declared game, including mixin and move
   checks. No store token is available to these builds. Look for
   `validated-<profile>` or `failed-<profile>-<attempt>` artifacts.
3. The release job independently checks every selected plan, jar, exact
   runtime, log, loader dependency and hash before a possible first POST.
   Review `release-report-<attempt>`. Compare both plans' SHA-512 with
   `Get-FileHash -Algorithm SHA512 <jar>`. Confirm profile labels, notes,
   project, loader, visibility and dependencies. A rehearsal must skip
   the publish step and have no `uploaded.txt`.

Local Fabric checks remain available. `publishValidation` builds and runs
the selected launcher matrix, `prepareModrinthUploads` writes
`build/modrinth/upload-plan.json` and `publishModrinthDryRun` prints it.

```powershell
.\gradlew.bat publishModrinthDryRun "-Pmodrinth_release_profiles=26.3" --no-daemon --console=plain
```

Use the [NeoForge guide](neoforge-porting.md) for installed tests.
The original local `publishModrinth` still requires a token and
`-Pmodrinth_confirm_publish=true`. Reserve it for an explicit local request.

## Keep release files in sync

For an authorized release, use Git and `gh` from the repository root.
Keep source changes on focused branches and verify the remote after each
push. Use `gh pr view` to check the head commit and `gh pr checks` to
follow CI. Merge only with approval.

1. Before upload, reconcile `gradle.properties`, the player notes,
   profiles, launcher records, README, COMPATIBILITY, TODO, CHANGELOG and
   the [listing source](modrinth-project-pages.md). Preserve past release
   notes. Check both public pages. Prepare any wording changes in Git.
2. Fetch the approved merge, check the working tree and verify the source
   commit on GitHub. A clean checkout on the same commit as `origin/main`
   avoids publishing from an unexpected revision.

   ```powershell
   git fetch origin
   git status --short --branch
   git rev-parse HEAD origin/main
   gh api repos/ThatMasonGuy/minecraft-quick-stack-nearby/git/ref/heads/main --jq .object.sha
   ```

3. Dispatch the authorized file workflow using `gh workflow run`. Match
   `gh run view <run-id> --json headSha,conclusion,url` to the approved
   commit. Download the report with `gh run download`. Compare file IDs,
   labels, notes and SHA-512 values with the actual store files. Check
   CurseForge approval separately.
4. For a successful release, publish the annotated tag with Git and use
   `gh release create` with `--verify-tag` and a reviewed notes file.
   Confirm the tag resolves to the released commit and the GitHub release
   has links to both stores and no jar attachments.
5. Sync separately authorized listing changes with the [listing CLI](modrinth-project-pages.md#sync-the-listings).
   The CurseForge short summary is the only browser exception. Recheck
   both pages with the read-only commands. Use Git and `gh` to commit,
   push and review the final release status in the README, compatibility
   guide, changelog, TODO and evidence records. Keep the release tag on
   the source commit even when documenting results later.

## Future authorized release and recovery

Only after separate authorization, dispatch the same workflow on the
current main commit with `dry_run=false`. A fresh dispatch is required.
The live workflow includes all validation. Avoid a redundant rehearsal
immediately before an approved upload. The release step gets only the
destination tokens (MODRINTH_TOKEN and/or CURSEFORGE_TOKEN). Never paste
them into commands, logs, workflow inputs or the repo.

If validation fails before uploading, inspect the first failing job and
repeat only the affected checks. Retry a transient validation failure on
a rehearsal with `gh run rerun <run-id> --failed`. For a real run use a
fresh dispatch after the cause is fixed. On an ambiguous POST stop and
check the receipts, project files and approval queue before any retry.
Every successful upload is recorded by store, profile and file ID.

If Modrinth succeeded but CurseForge is missing a file, select only the
missing groups and use the successful validation artifacts from main.
Rehearse with the original release channel and listed visibility.

```powershell
gh workflow run modrinth-publish.yml --ref main -f dry_run=true -f destination=curseforge -f release_profiles=<missing-groups> -f modrinth_run_id=<main-run-id>
```

Recovery checks the repository, workflow, main SHA changes, successful
jobs and the live Modrinth primary file's name and SHA-512 before using
the archived jar. Expired evidence or a mismatch stops the operation.
After separate authorization repeat the verified selection with
`dry_run=false`. Use Modrinth-only selection for the reverse case and
verify the new plan matches the already uploaded file. Never repeat a
successful destination to recover the other.

After an authorized release verify store IDs, public visibility and
CurseForge review status. Tag the released source commit with an annotated
`v<mod_version>` and create the GitHub release linking both projects,
uploaded version pages, source and workflow. Keep jar assets on the stores.
