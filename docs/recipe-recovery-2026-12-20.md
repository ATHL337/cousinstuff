# Recipe recovery audit | 2026-12-20

Baseline: main `742a4e483c0ed4a97ea001c27b5212d3f89be4e3` (PR #34). Inventory: 75 active Markdown recipes plus one archived macaroni recipe. The original Marsala PDF attachment could not be materialized and no saved copy was found in a filename search. Historical conversation excerpts and user-selected ingredients provide the evidence for this batch. Historical drafts do not imply a completed cook.

## Disposition

| Recipe | Action | Evidence / qualification |
| --- | --- | --- |
| Mutant Mantis Marsala | Modernize existing `marsala-chicken-pasta` | Oct 25, 2025 v2.5: 544.8 g chicken, 16 oz Protein+ spaghetti, three mushrooms, leek, shallots, sweet Marsala and balsamic; preserve slug/date/unassigned slot, cream option and original sides. |
| Maple sausage, ham & Gouda hash | Add | Aug 30, 2025 batch method and no-parboil instructions; recovered final quantities. |
| Steak-umm hash | Add | Nov 2 and Nov 30, 2025 frozen and fresh-potato variants; user reported first meal was great. Distinct from tortilla wraps. |
| Steak-umm Italian beef sandwich | Add | Nov 2, 2025 package-inspired per-sandwich counts and family lunch adaptation. |
| Vault Bay creamy lemon orzo | Add | Oct 4, 2025 sour cream, one green vegetable, mild family base selected. |
| Mirelurk Queen crab dip | Add | Oct 21, 2025 separate dip with vegetables, cream cheese, seasonings; no salmon. |
| Mutfruit pantry cobbler | Add | Sept 2025 apple filling, yellow mix, optional fruit and reported dry-topping issue. |
| Mirelurk bowtie Chardonnay pasta | Add | Sept 20, 2025 exact eight-serving loadout; different from generic Alfredo. |
| Overseer brats and junior dweller dogs | Add | Sept 13, 2025 Commissary loadout and grill protocol. |
| Citrus Hydro Salmon | Add | Nov 15, 2025 skillet orange-lemon glaze; distinct from air-fryer salmon and stuffed salmon. |
| Mirelurk Queen Steak | Reconcile existing page | The original user-supplied recipe and subsequent spinach-bed and seasoning choices supersede an explicitly untested reconstruction. |
| Nuka Peach Dump Cake | Reconcile existing page | User had two 21 oz cans of peach pie filling; retain previous sliced-peach candidate as optional variant. |
| Nuka-Cherry Dump Cake | Add variant to existing page | User discussed two cans cherry and fresh blueberries; proposed berry amount disclosed. Clarify refrigeration timing. |

## Existing metadata repair

The full content audit found six errors in two otherwise complete newer recipes: Greenhouse Tortellini and Hearth & Onion Soup lacked `image` and `images`. Add the standard shared fallbacks only; no dish photo or formula change. No other baseline metadata errors were found.

## Deferred candidates

- Original apple-sage Thanksgiving stuffing, noncasserole green beans, Brazilian marinated steak tips/roasted potatoes, naan pizzas and other historical recipes: concepts/selected supplies identified, but the precise original working recipe was not recovered in this pass.
- Previously reconstructed butter masala, BBQ meatball subs, lentil stew and Thanksgiving entries remain outside this bounded batch; do not conflate proposed reconstruction with verified historical execution. Future source reconciliation is worthwhile.
- Open PRs #8 (buffalo chicken pockets), #9 (Sunrise Ration Wraps) and #10 (Thanksgiving closeout) are already separate work and were not duplicated. Their age/status is not an approval to merge.
- Authentic photographs: no new images supplied or verified. All new and reconciled recipe heroes use the existing branded fallback; no RADS or slot assignment changed. The only new historical feedback recorded is the user's qualitative report on the Steak-umm breakfast; no counts inferred.
- Safety additions follow the [USDA meat and poultry temperature guidance](https://ask.fsis.usda.gov/article/What-is-a-safe-internal-temperature-for-cooking-meat-and-poultry), [egg guidance](https://ask.fsis.usda.gov/article/How-do-you-handle-and-store-eggs-safely) and [leftover handling guidance](https://ask.fsis.usda.gov/article/How-do-I-handle-leftovers-safely). Recipe time windows and unverified quantities remain planning estimates.

Expected active Markdown count after this batch: 84. No template, assets, registry, data or build changes.
