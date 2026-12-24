# Human body model

[Aspectarus repo structure](https://github.com/swormald/aspectarus#repo-types)

Part of the Aspectarus body demo. The manifest describes the public entrypoints.

## Hosted model passthrough

`assets/heart/` contains a manifest, part UUID index, and attribution. `site/heart/`
contains its homepage and the stable `latest.json` link.
The manifest points to the Human Reference Atlas versioned GLB URL. The browser
fetches that asset directly. The GLB is unchanged, and its SHA-256 is recorded
in the attribution file. The existing schematic body remains a separate object.

Open the [heart preview](https://swormald.github.io/aspectarus-3d-human-body/heart/).

The [full human body preview](https://swormald.github.io/aspectarus-3d-human-body/full-body/)
uses the same approach with the Human Reference Atlas United Male v1.10
assembly. The full GLB is fetched on demand from the source CDN. The part index
exposes 933 selectable structures.
