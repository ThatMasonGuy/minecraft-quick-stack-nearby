# Gallery Source

Source-controlled Modrinth gallery assets for Quick Stack Nearby.

- Root images under `gallery/QuickStackNearby/` are upload candidates.
- `banner/` contains the selector image for the featured Modrinth banner.
- `description_images/` contains selector copies referenced by
  `gradle/modrinth-project-pages.md`.
- `gallery/metadata.json` supplies titles, descriptions, and ordering.

The project icon is separate from the gallery. The Modrinth sync uses
`src/main/resources/assets/quick-stack-nearby/icon.jpg`, the same resource
packaged in the mod. The root `quick-stack-nearby.jpg` is historical.
