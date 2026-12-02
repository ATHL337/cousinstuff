# CousinStuff Icon & Identity Standard v1.0

The CousinStuff Seal combines an open C-shaped dinner plate and checkmark. The C identifies the brand, the cream plate rim evokes shared meals, and the check symbolizes our commitment to family feedback, not universal approval. Real meals. Lasting traditions.

Use the simplified seal from the approved concept, not the illustrated poster or extra fork, knife, stars, texture or type. Navy #0a1b30, golden yellow #edc13e, cream #f5e6c8. Use opaque, full-bleed navy rather than white or baked-in launcher masks. The operating system chooses its own shape. All critical maskable geometry stays within the centered 80% diameter circle. The regular icon expands the same mark; the 16px favicon omits the thin inner rim for legibility. Recipes and Registry shortcuts use a matching outer C and distinct book/grid glyphs. The seal is optically shifted slightly right to compensate for the open C.

Canonical source: scripts/generate-icons.cjs, which generates static/icons/cousinstuff-seal.svg, PNG variants, and favicon.ico. Run node scripts/generate-icons.cjs to regenerate and --check to verify committed outputs. No fonts, external artwork, network or new package dependencies.

## Rams' principles
Innovative: three meanings in one mark. Useful: recognizable browser and launcher identity. Aesthetic: balanced, limited palette. Understandable: plate and check. Unobtrusive: no decoration. Honest: brand commitment, not a rating of every recipe. Long-lasting: reproducible geometry. Thorough: separate 16/32/48, Apple 180, standard and maskable 192/512 and shortcuts; validate output and masks. Environmentally friendly: compact indexed PNGs and SVG; generate only when changing identity. Minimalist: no extra type or imagery.

## Release checks
Verify PNG dimensions, color and alpha, maskable safe zone, ICO, manifests, rendered head references and PWA cache refresh. Verify circular, squircle and square launcher appearance, 16px tab and actual Android/iOS/desktop installed icons manually after deployment. Existing installed apps and OS caches may refresh independently. Preserve PWA id, start URL, scope, shortcuts, theme and recipe assets. No trademark clearance is implied.
