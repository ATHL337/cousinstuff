# CousinStuff Social Preview Standard v1.0

## Purpose

Make links recognizable and useful at a glance while preserving the original food photograph on the recipe page and directory. Apply the [ten design principles](design-principles.md).

## Visual hierarchy

- 1200 × 630 JPEG (approximately 1.91:1), food-dominant composition, navy background, yellow brand and RADS label, readable white title.
- Small CousinStuff wordmark; title; optional subtitle if it fits; green bracketed companion approval only for full-house unanimous approval; RADS and actual approved/evaluated count.
- No separate achievement ribbon, laurels, stars, redundant Family Favorite badge or acronym expansion on the image.
- Use real, approved food photography without generative alterations. Crop/resize and a restrained edge gradient are permitted. Preserve the original hero file and recipe structured image metadata.
- For partial panels, show the actual approval denominator and household participation. A 100 score from a partial panel never earns Everyone liked that. Legacy or unscored cards show title and photograph only; never imply a new approval score.
- If no authentic photo has been explicitly identified for a new or image-updated recipe, use `/img/og/recipes/default.png` and `/img/recipes/default.png` for its hero. Never use a dish-specific synthetic illustration as the fallback. Existing unreviewed legacy artwork is subject to incremental provenance review.

## Data and build

- RADS = Recipe Advancement & Deployment Score (historical name). RADS v2 measures observed family approval, not a comprehensive nutrition or deployment-readiness rating.
- Explicitly set `socialPhoto: true` in recipe front matter only after confirming the existing `image` is authentic food photography suitable for public sharing. It is opt-in to protect older recipe media provenance. Marry Me Chicken is the reference implementation.
- The Hugo directory index supplies title, subtitle, image, eligibility and the output of the shared RADS scoring partial. Never copy approval numbers into front matter or artwork manually.
- After Hugo builds, run `python scripts/social_previews.py --public public` with the pinned Pillow dependency. The script generates JPEGs beneath `public/img/og/generated/` and updates only Open Graph/Twitter image tags of eligible recipe HTML. Hero, directory image, recipe schema and canonical URL remain unchanged.
- Output names contain a digest of the rendered JPEG, so a changed card gets a new URL and identical output keeps the same URL. Identical files are not rewritten within a retained build directory. Fresh CI runners still render eligible cards each build; persistent cross-build caching is deferred until volume warrants it.
- Existing social metadata remains the fallback for recipes without opt-in; new or image-updated recipes without authentic photos must use the shared branded fallback. An opted-in missing, unsafe or placeholder source fails validation instead of inventing a preview.
- JPEG target: under 300 KiB; never exceed 500 KiB. No network service, generative AI, external image fetch or new runtime JavaScript.
- CI validates the same production post-build path; review the visual artifact before release. Social platforms may cache old previews independently even after an image URL changes.

## Acceptance

Check full-family, partial-panel, zero approval, legacy, unscored, and missing/placeholder cases. Verify size, file weight, absolute image URLs, alt text, original hero and structured data preservation, stable rerun output, and small-thumbnail readability. Review the flagship card on actual social platforms after deployment.
