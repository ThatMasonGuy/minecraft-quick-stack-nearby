# Quick stack design

## Runtime contract

The survival inventory button and the configurable B key use the same
request. The client checks support before sending. The request carries
per-slot rules. Only the server scans containers, checks access, matches
items and performs moves. Singleplayer starts the same server logic in
the integrated server. A client missing server support cannot change a
remote container locally.

Fabric registers the common `quick-stack-nearby` mod and client callbacks
under `src/fabric`. NeoForge uses `quickstacknearby` and side-specific
registration under `modules/neoforge`. Both call `QuickStackService`
and `QuickStackMoveEngine`. Keep the `quick-stack-nearby:quick_stack`
payload ID, slot numbering and serialization compatible.

## What the server verifies

1. Read the configured radius. Defaults are eight horizontal and four
   vertical blocks. Operators can inspect, change or reload it with `/qsn`.
2. Scan loaded positions. Resolve both halves of a double chest once.
   Check opening, validity and player interaction for each applicable
   container and position. A larger scan radius does not bypass access
   checks or force-load a chunk.
3. Record the item types and components present in each target **before**
   moving items. Sort by distance and consider only main inventory slots.
4. Skip locked slots. Honor keep counts, compatible stack sizes and slot
   insertion rules. Fill matching stacks before empty slots. Leave
   unmatched items, hotbar, armor, offhand and carried shulker contents alone.
5. Broadcast changes after a move and send the player feedback. A second
   identical request after all eligible transfers should move zero.

Right-click opens the local rules screen. A screen change can synchronously
remove the inventory widget, so retain the pressed button through focus
cleanup. Keep rule storage scoped to the world or server and account.
Preserve the existing data paths in [the README](../README.md).

## Verification

See [launcher checks](../gradle/smoke-tests.md) for injected client
callbacks, the 48-item self-test, installed chest transfer and named-item
isolation. The [connected test](../gradle/neoforge-porting.md) exercises
actual screen callbacks, two requests, synchronized counts and persistence.
Test companion-mod placement separately with the [slot guide](button-slot-api.md).
