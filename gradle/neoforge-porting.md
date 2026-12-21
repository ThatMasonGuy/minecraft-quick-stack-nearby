# Quick Stack Nearby on NeoForge

## Loader boundary

Use one mod on both sides in multiplayer. The server alone owns the scan,
checks access and moves items. The client sends only per-slot rules on
quick-stack-nearby:quick_stack. No custom block, entity or save conversion
is involved. The Fabric ID remains quick-stack-nearby. The NeoForge mod ID
is quickstacknearby because the loader forbids hyphens. Both compile the
same main, client and Minecraft compatibility sources, including the Inv+
reservation bridge, local fallback, translations and button mixins.
The Fabric bootstrap lives under src/fabric. The launcher loads a
separate named probe from build/probes, compiled from src/smoke/fabric
and the shared move checks in src/smoke/java. Only the packaged mod goes
through fabric.addMods. NeoForge compiles the same checks into its separate
installed test jar. The
independent ModDevGradle build uses the root wrapper and version. Its
physical client registers the mapping and handles ticks. The dedicated
entry point never initializes the screen code.

Do not change the TempestStudios/QuickStackNearby data directory or its
server_config.json and quick_stack_rules.json formats. Linux uses
$XDG_DATA_HOME/tempest-studios/quick-stack-nearby or the existing home
fallback. Test instances override APPDATA and XDG_DATA_HOME.

## Reproduce 1.21.1 on the shared candidate

From the root with Java 25 running Gradle, expose JAVA_HOME_17_X64,
JAVA_HOME_21_X64 and JAVA_HOME_25_X64. Use Python 3.11+, x64 Windows
or Linux, a graphical session and a volume that supports hard links.
Supply an accepted test EULA as build/neo-matrix/eula.txt or pass
--eula with a path. Use disposable worlds only.

```powershell
.\gradlew.bat -p modules/neoforge build installedTestJar loopbackJar --no-daemon --console=plain
python -B modules/neoforge/prepare.py --games 1.21.1
python -B modules/neoforge/smoke.py 1.20.5-1.21.8 --games 1.21.1 --jobs 2
python -B modules/neoforge/loopback.py 1.20.5-1.21.8
```

The separate installed test mod checks inventory injection, click handling
and button hit testing at the title screen. A temporary player on a fresh
dedicated server uses a real chest, a decoded request, a locked slot, a
keep count, a protected hotbar stack and an unmatched item. A repeat must
move zero. The engine also checks capacity and both halves of a double
chest. See build/neo-matrix/smoke-*/report.json and the two console logs.
Check the jar digest, runtime pins and both pass markers. Neither probe
belongs in an upload.

The separate loopback test launches a server with only the packaged mod
and a modded client with the test driver. It uses the actual inventory
screen mouse callbacks to open rules and send two requests. Rules are set
through the store API. The server checks a chest grows from 12 to 22.
The client checks synchronized counts. A second launch on the same address
must restore the 6 by 3 scan range and account-scoped rules. Look under
build/neo-matrix/connected-*/ for both pairs of logs. The test uses an
offline identity confined to 127.0.0.1. It does not exercise a remote
account, physical mouse input or other inventory mods.

## Original prototype evidence, 2026-12-21

At f703725 the nine Fabric profiles built on Gradle 9.8.0 with JDKs
17, 21 and 25. The packaged 0.4.1 Fabric 1.21 anchor on 1.21.1
(Loader 0.18.4 and Fabric API 0.116.12+1.21.1) passed the screen,
48-item, lock, keep, double chest and repeat gates. Its SHA-256 was
850c7b79fb32ca965e7de8bb34d2c5c97e4e347a514d485f87f3bda9d87bf1d7.

The original 1.21.1 prototypes exposed a missing optional superclass and
a real right-click crash. InventoryScreen already has the render method on
both sides of 1.21.2. The focus handler now holds the pressed button through
the synchronous removal of the old screen. NeoForge 21.1.268 on JDK 21
passed the installed tests and both connected runs with candidate SHA-256
ea18ceb8f65cee62bc986626422f16d028645c3dc6cd692eb9c259e3f0a3795d.
Local logs are in smoke-n6w1ql8u and connected-o8bfgmuv under build/neo-matrix.
The second launch restored the server range and client rules. Both clients
observed slot counts 2, 7, 5 and 9 and both server logs confirmed 22 dirt.

After separating the probes the 1.20.5-1.21.8 candidate passed the same
two connected sessions on 1.21.1. See connected-nmj1p5hg for SHA-256
d6684a70e1567471bac73e688ca58534ddf4de0d0764223b20551efb95d894e5.

## Runtime corrections, 2026-12-21

[Candidate run 50647322004](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50647322004)
showed why startup alone was insufficient. All eleven middle-range clients
loaded, but seven real server transfers failed. Entity.mayInteract changed
from Level to ServerLevel in 1.21.2. The 1.21.1 adapter now looks up the
virtual method once, using Mojang or intermediary method_36971. A missing
method fails closed. Keep the original container, lock and per-position
checks. The 1.21.6 covariant player level return is handled via Entity.
The focused tests in smoke-kztj78hy passed on 1.20.5, 1.21.2 and 1.21.8.
The full installed matrix then passed all 22 checks in smoke-etawntub with
SHA-256 5a5541d52ec05a37e390435c51464503f8b6313208430e6676bba2e6fac5316c.

[1.21.11 retry](https://github.com/ThatMasonGuy/minecraft-quick-stack-nearby/actions/runs/50647603344)
showed that an extra static entity rendering helper also matched the
old mixin selector. Select render for 1.x and extractRenderState for
26.x. The 1.21.11 installed client and server passed in smoke-cp1oor5i
with SHA-256 ee3b24be41eb70386e5ba86504077a77c8914078bcecabb527bf6a4f5a7d57dc.

## Check the actual release build on 1.21.1

After preparing 1.21.1 as above, choose the enabled range explicitly.
The disposable server still uses the production jar alone.

```powershell
.\gradlew.bat -p modules/neoforge build installedTestJar loopbackJar "-Pneo_profile=1.20.5-1.21.8" -Pneo_release=true --no-daemon --console=plain
python -B modules/neoforge/loopback.py 1.20.5-1.21.8 --release
```

On 2026-12-21 the first local release attempt ended during FML window
initialization with a null configuration value before joining. The cause
was not established. A new disposable directory (connected-70zcargz) gave
two clean joins, chest checks, saved settings and clean shutdowns with
the identical release SHA-256
bf3f4a42fd9723df9dcbe7afe6d100527effeb1b94d8bbd72676a180666dfcb4.
