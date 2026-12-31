# Quality assurance

## Visual review

All artwork was rendered to PNG and looked at during three refinement passes.

| Pass | Found | Changed |
|---|---|---|
| Structure | Several After Hours symbols read as trousers or a padlock | Dropped; the light now divides a dark square |
| Structure | A plain level Fresh Club word was strong but static | Letters now grow from g to p |
| Typography | Precision u had a flat spot in its bowl | Redrawn as one curve |
| Typography | Fresh Club g had a broken join | Redrawn with the tail under a constant slit |
| Typography | Authority wordmark G did not match the emblem | Rebuilt on the emblem's structure |
| Typography | After Hours G and l nearly touched | Respaced; foot of the l set to the symbol's angle |
| Production | After Hours avatar read as a clock in a circle | Inset symbol used |
| Production | Slits closed at 16 px | Small versions with wider openings |
| Production | Fresh Club descriptor was crowded | Made smaller, with more space |

## Automated checks (`Source/Scripts/qa.py`)

- 104 SVGs: valid XML, no images, fonts, filters, strokes, gradients or transparency; artwork bounds match the viewBox; black versions render the same under both fill rules, so no counters are lost.
- 400 PNGs: correct width; logo files have transparent backgrounds.
- 53 PDFs: no raster images inside.
- Result: 0 failures.

## Embroidery estimate

Typical supplier guidance is strokes of at least 1.3 mm and lowercase letters at least 6.4 mm high. For the small version sewn 90 mm wide, the thinnest strokes measure about:

| Precision | Fresh Club | Authority | After Hours |
|---|---|---|---|
| 1.9 mm | 3.2 mm | 1.7 mm | 0.5 mm |

**After Hours:** the serif tips are too fine for chest embroidery. Embroider the symbol instead, or use a woven label.

## Not done

- No physical print, embroidery, embossing, engraving or vehicle test. All application scenes are drawn simulations.
- No trademark clearance.
- Rendering was checked in Chromium, resvg and Cairo only, not in Illustrator, Safari or Firefox.
