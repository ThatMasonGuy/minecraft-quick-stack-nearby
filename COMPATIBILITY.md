# Compatibility

## Prepared release 0.5.0

These are the release inputs for this branch. Download only a file listed
for your exact game and loader. See [store downloads](README.md#downloads)
for published versions. Install on both ends of a multiplayer connection.
Fabric requires Fabric API. NeoForge has no extra mod dependency.

Each row uses one jar per loader. A range includes every stable release
between its endpoints. The only snapshot is listed explicitly.

| Minecraft | Fabric profile and anchor | NeoForge profile and anchor | Java |
| --- | --- | --- | --- |
| 1.20 through 1.20.4 | `1.20-1.20.4` on 1.20 | `1.20.2-1.20.4` on 1.20.4, starting at 1.20.2 | 17 |
| 1.20.5 through 1.21.8 | `1.20.5-1.21.8` on 1.21.1 | `1.20.5-1.21.8` on 1.21.1 | 21 |
| 1.21.9 and 1.21.10 | `1.21.9-1.21.10` on 1.21.9 | `1.21.9-1.21.10` on 1.21.10 | 21 |
| 1.21.11 | `1.21.11` | `1.21.11` | 21 |
| 26.1, 26.1.1, 26.1.2, 26.2 | `26.x` on 26.3-snapshot-1, also tested on that snapshot | `26.1-26.2` on 26.1.2 | 25 |
| 26.3 | `26.3` | `26.3` | 25 |
| 26.4 and 26.4.1 | `26.4-26.4.1` on 26.4 | `26.4-26.4.1` on 26.4 | 25 |

That is 26 stable Fabric games plus one snapshot, 24 stable NeoForge
games and 102 client and dedicated-server launches across 14 jars.
There is no NeoForge claim for 1.20 or 1.20.1. Some exact NeoForge
pins are beta builds, including both 26.4 games. See
[NeoForge pins](modules/neoforge/profiles.json) and the
[Fabric profiles](gradle/version-profiles/README.md).

The Fabric `26.x` profile keeps ID `26.1-26.3-snapshot-1`. The
[CurseForge catalog](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50648540241)
lacks that snapshot label. Its plan therefore lists only the four stable
games for that file. Modrinth retains all five. Both use the same bytes.

## Why these boundaries exist

- **1.20.5** introduces Java 21, component-based item matching and typed
  payloads. For earlier games the NeoForge 20.4 anchor also compiles the
  isolated 20.2/20.3 SimpleChannel adapter from the 20.2 API. Only the
  matching network implementation is loaded. Early NeoForge uses mods.toml.
- **1.20.5 through 1.21.8** shares the 1.21.1 compiled jar despite changes
  to the server directory return type, player level accessor and interaction
  permission signature. Use the shared adapter and keep checking both
  positions of a double chest. The old three Fabric groups are retired.
- **1.21.9** changes mouse input to an event object, the key mapping
  category and window access. The click mixin and button callbacks must
  match their actual descriptors.
- **1.21.11** changes the widget override from renderWidget to
  renderContents and the named resource type to Identifier. The client
  also has an unrelated static extractRenderState overload.
- **26.1** moves to Java 25, unobfuscated Minecraft and the GUI extractor.
  Fabric no longer needs intermediary remapping. Drawing wrappers live
  under our own package to avoid a split module with Minecraft.
- **26.3** replaces GLFW key polling and KEYSYM with SDL key values,
  KEYBOARD and the one-argument InputConstants.isKeyDown. This affects
  the default hotkey and right-click handling.
- **26.4** uses single-argument GUI extraction and native serializable
  command permissions and integer arguments. The same jar covers 26.4.1.

## Evidence and limits

The [full 0.5.0 rehearsal](gradle/verification/0.5.0-dry-run.md) passed
all 102 launches on 14 jars. Both store plans matched the tested SHA-512
for each group. The earlier candidate failures below are resolved.

The [0.4.1 release validation](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/48728657008)
preceded this migration. On 2026-12-21 the
[candidate matrix](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50647322004)
passed both new Fabric groups and five NeoForge groups. The overall run
was red. The 1.21.11 worker hit a dependency rate limit and its
[retry](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50647603344)
revealed a mixin failure. The middle NeoForge jar failed real server
transfers from 1.21.2. See the [fixes and hashes](gradle/neoforge-porting.md).
Local installed retests passed all 22 sides in smoke-etawntub and both
1.21.11 sides in smoke-cp1oor5i. Fabric promotion records are in
[smoke-tests.json](gradle/smoke-tests.json).

The [test guide](gradle/smoke-tests.md) distinguishes the automated
launcher checks from the connected inventory and restart test. No claim
is made for every possible mod combination, different loader pins,
vanilla peers, cross-loader connections or unlisted prereleases.
