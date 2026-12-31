# Gleamup brand exploration

Open `index.html` in a browser. It works offline.

| Folder | Contents |
|---|---|
| `00_Presentation` | Four-concept board, monochrome board, small-size test (view at 100%), 42-page vector PDF |
| `01_Precision` to `04_After_Hours` | `SVG`, `PNG` (512, 1024, 2048, 4096 px wide, transparent), `PDF` (vector), `Mockups`, `Guidelines` |
| `Source` | Build scripts, layered editable vectors, exploration sheets, fonts used and their licences |
| `Documentation` | Rationale, palettes, fonts, quality assurance |

## File names

`gleamup_<concept>_<version>_<colour>.svg`

- `color`: brand colour for light backgrounds
- `reversed`: brand colour for the dark brand background
- `black`, `white`: one-colour versions
- `small`, `symbol_small`: wider openings, for logos up to 180 px and symbols up to 48 px
- `descriptor`: the optional CLEANING SERVICES lockup
- `avatar`: square social-profile images (512 and 1024 px)

## Versions that were deliberately not made

- **Precision and Fresh Club** have no separate horizontal, stacked or wordmark-only file. The primary logo is already a horizontal wordmark. Stacking Precision would show its G twice, and breaking either name over two lines would read as "Gleam Up".
- **Authority** primary is its horizontal version.
- **After Hours** primary is its wordmark-only version; horizontal and stacked versions add the symbol.

## Rebuilding

Run `bash Source/Scripts/build.sh`.
