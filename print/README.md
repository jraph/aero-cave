# A5 print layouts

Optional standalone renderer. No Explorer build or runtime changes. The sample is a duplex print check with synthetic values.

Install DejaVu Sans regular and bold (Debian/Ubuntu package `fonts-dejavu-core`). Outside the default Linux font path, set `CAVE_FONT_DIR` to the folder containing DejaVuSans.ttf and DejaVuSans-Bold.ttf. The PDF embeds glyph subsets.

From this directory, with Python 3 and ReportLab installed in a local virtual environment:

    python -m pip install reportlab
    python -m unittest test_cards
    python cards.py example.json /tmp/proof.pdf

Copy the example outside the repository for local editing. Keep aircraft profiles, school procedures, imported HTML bundles and output PDFs private. Preserve the original card IDs. Place front and reverse next to each other in the array. Print A5 portrait at 100%, duplex long edge.

- Procedure sections contain a heading and up to nine numbered steps. Each step has a phase, explicit text lines and an optional spoken call. Reserve yellow for calls.
- Reference sections contain key/value rows. The scale takes integer minimum, maximum and step. Marks use a value, label and source class (base or local). Asterisk and purple identify local data in the rendered output. Use one measurement basis per scale.
- The footer source should identify the underlying note ID and revision or document page. Check against current source material before every release. References are manual, with no automatic sync or aviation validation.
- Keep one cue per row. Use ↑ ↓ → ± ≤ ≥ Δ ≠ ✓ and retain units, conditions and exceptions. Fixed sizes only. Split or compress text when it exceeds a column. Unsupported characters, duplicate IDs, crowded scale marks and overflow fail the build. Split dense material across cards. Inspect both faces at actual size before printing.

These are fresh layouts derived from the visual conventions of the original cards. No aircraft content, fonts or bundled scripts are imported. This is an optional PDF workflow. Existing HTML exports remain separate.

### Dense reference cards

Optional card fields (synthetic scale from 0 to 100):

    "leaders": true,
    "bands": [[0, 60, "#12764C"], [60, 95, "#DEA121"]],
    "notes": ["pa30-speeds", "pa30-asi-markings"]

Leaders separate nearby labels while retaining each value's position on the linear scale. At most three parallel bands, each [lower, upper, hex colour]. Supply text equivalents in the panels for grayscale. With leaders omitted, nearby marks still fail validation.

On either layout, up to three short note IDs are resolved against Markdown metadata in kb/ and cheatsheets/ at build time. Missing or ambiguous IDs stop generation. Footer links target main at the resolved line. Rebuild from current main after edits because lines can move. IDs check traceability only. Values still require manual review.
Use red or blue as additional mark classes for radial markings. Include their meanings in the panel legend.
