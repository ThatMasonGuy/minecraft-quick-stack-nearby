# Compatibility release playbook

Use this sequence for the next game update. The same approach works for
another mod after replacing the runtime tests, dependency model, IDs and
store copy with that project's own requirements.

## 1. Inventory the two loaders

Check GitHub, local changes, Java homes and the wrapper. Read
[the latest evidence](../COMPATIBILITY.md) and [profile rules](version-profiles/README.md).
Record the current anchor, runtime pins, player jar hash and game behavior
before changing them. Check the new stable release in the official
[Mojang manifest](https://piston-meta.mojang.com/mc/game/version_manifest_v2.json),
[Fabric metadata](https://meta.fabricmc.net/v2/versions/game),
[Fabric API versions](https://modrinth.com/mod/fabric-api/versions) and
[NeoForge Maven](https://maven.neoforged.net/releases/net/neoforged/neoforge/maven-metadata.xml).
Verify the actual API, loader, mappings and JDK for each exact game.

## 2. Extend a group first

Keep stable release inputs available while testing. Reuse a working anchor
and overlay whenever possible. Give a candidate a distinct key. In a
NeoForge candidate copy, add the exact new game and pin and set
`release: false`. For Fabric, add the exact runtime file, a candidate
profile, pending launcher records and the candidate key. Keep candidate
files outside the publisher selection.

Check instrumented and installed launches separately. A client startup
alone missed the player permission signature change in 1.21.2. A genuine
single-jar extension must pass on old games as well as the new one. Check
for an inherited method changing its return type, an inlined input value
changing meaning, an optional target becoming required or an overload
matching the wrong render callback. Keep game adapters shared where the
contract is the same. Split only when compatibility evidence warrants it.

## 3. Verify the packaged files

Use [focused launcher commands](smoke-tests.md) for iteration. Retain
runtime pins, hashes, logs and the source commit. Check a clean loader
when isolating an upstream issue. Run the complete candidate range under
the [candidate workflow](../.github/workflows/candidate-smoke-validation.yml)
or in disposable local installs. A filtered check cannot qualify a range.

For Quick Stack Nearby check screen and button behavior, matching stacks,
locked and keep-count slots, capacity, protected containers and zero repeat
movement. Include the [connected restart check](neoforge-porting.md)
for changes to networking and saved state. Another mod should test its
own defining action, rejection case and relevant lifecycle.

Before promotion check both loaders' packaged metadata, including exact
dependencies, mod IDs, environment, Java class versions, assets, mixins,
licenses and absence of probes. Review the proposed group count, update
the coverage tests and remove superseded release keys. Run the full
supported builds. Keep historical runs distinct from current release
evidence.

## 4. Review and release

1. Stage a shared mod version and concise player notes. Preserve released
   versions for tooling-only changes.
2. Verify the [guarded workflow](modrinth-publishing.md) selects exactly
   the intended groups. A patch that touches one existing range per loader
   needs only those ranges and all their exact runtimes.
3. Inspect all store plans, including matching hashes, side labels, release
   types and dependencies. Only the isolated catalog step needs a store
   secret before live upload. Keep the build and launcher workers clean.
4. Open the reviewed branch as a draft PR. Merging, upload and listing
   changes are separate decisions. See the publishing guide for authorized
   release, receipt checks, tags and partial recovery.
5. Recheck the [project listings](modrinth-project-pages.md) separately.
   Keep text edits, gallery replacement and release files independent.
   Record the exact SHA, run and visible result for each completed action.

Update TODO.md, CHANGELOG.md and the relevant evidence at each stage.
Leave enough information to distinguish a reproduced bug from a dependency
outage or an unverified assertion.
