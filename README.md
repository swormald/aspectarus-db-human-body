# Human body models

Three GLB models with selectable parts.

| Model | Parts | GLB |
| --- | --- | --- |
| Simple human body | 6 | `db/body.glb`, a schematic body made for Aspectarus |
| Human heart | 9 | loaded from the Human Reference Atlas, 1.7 MB |
| Full human body | 933 | loaded from the Human Reference Atlas, 242 MB |

- `db/records.json`: one record per model, with its parts, file size, SHA-256 and source.
- `db/schemas/glb-model.v1.schema.json`: the `aspectarus.glb-model.v1` format.

## Updating the full body parts

Download the GLB named in the full body record, then run:

    python3 scripts/index-full-body.py 3d-vh-m-united.glb

It adds a part for every named mesh that has none yet. Existing parts keep their ids.

## Sources

Both atlas models are by the Human Reference Atlas / HuBMAP, are used unchanged and are licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):

- [3D Reference Organ for Heart, Female, v1.3](https://lod.humanatlas.io/ref-organ/heart-female/v1.3/)
- [3D Reference Organ for United Male, v1.10](https://lod.humanatlas.io/ref-organ/united-male/v1.10/)

Part of [Aspectarus](https://github.com/swormald/aspectarus).

## License

[CC BY-SA 4.0](LICENSE). A repo that copies this data must use the same license. Third-party material keeps its own license, as listed above.
