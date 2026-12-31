# CousinStuff Recipe Standard v2

## Purpose
CousinStuff is a practical family cookbook with a Fallout-inspired visual identity. A dish must be understandable without knowing Fallout; the fictional setting enriches a reliable real-world recipe.

## Source of truth
- Structured front matter `recipeIngredient` and `recipeInstructions` is the canonical data for new or reconciled recipes, social discovery (Recipe JSON-LD), and website widgets.
- Older recipes with both `## Ingredients` and `## Instructions` in the Markdown body continue to render that richer body once. **Do not delete body sections before reconciling them line by line with the structured data.**
- Recipes with only body content still render; missing metadata should not break existing URLs.
- Never assign synthetic RADS votes, force a new Vault slot, invent nutrition, or claim a recipe was tested without a cook.
- Retain established slug, date, and registry slot. Update `lastmod` when changing editorial content.

## Mandatory metadata for new recipes
`title`, `slug`, `date`, `description`, `summary`, `servings`, `prepTime`, `cookTime`, `totalTime`, `category`, `tags`, `image`, `images`, `recipeIngredient`, `recipeInstructions`, `draft`.

### Food category versus fictional collection
- `category`: human-readable **food type**, such as Main Dishes, Soups & Noodles, Soups & Stews, Casseroles & Bakes, Sides & Snacks, Desserts & Treats, Sauces & Bases.
- `collection`: optional storytelling universe/recipe collection, such as Foundation Provisions, Noodle Bar Rations, or Wasteland BBQ.
- `subtitle`: one short flavorful line. Do not substitute a fictional subtitle for a useful food description.
- `tags`: relevant searchable ingredients and occasions. Avoid near-duplicate terms when adding new content.

## Kitchen acceptance checklist
1. Ingredients: exact amounts, units, package sizes where relevant, and preparation state. Check allergen-sensitive options.
2. Equipment: correct pot/pan capacity, oven type, and any practical workarounds.
3. Flow: parallelizable prep, time windows, clear additions and simmer stages, doneness checkpoints.
4. Servings: specify realistic family portions and leftovers, not guesswork. If untested, state estimates.
5. Variation: keep mild family base and separate optional heat or toppings.
6. Storage: cooling timeframe, refrigerator/freezer appropriateness, safe reheating; do not copy generic storage advice blindly.
7. Provenance: identify inspirations, distinguishing real game lore from original fictional storytelling.
8. Media: use only authentic food photography of the actual prepared recipe, or the standard CousinStuff branded fallback. No synthetic or illustrative dish images. No identifiable family/child images without explicit authorization.

## S.P.E.C.I.A.L. Enhancements (December 2026)

Every active recipe must include exactly one `## S.P.E.C.I.A.L. Enhancements` section after the core cooking instructions, with seven optional, dish-specific suggestions in this order:

- **Strength:** substance, hearty additions, texture or richness.
- **Perception:** flavor, aroma, seasoning or sensory detail.
- **Endurance:** complementary ingredients, produce, sides or serving flexibility.
- **Charisma:** presentation, garnish or table appeal.
- **Intelligence:** technique, planning, equipment or troubleshooting.
- **Agility:** shortcuts, convenient preparation or reduced cleanup.
- **Luck:** an optional finishing touch, topping, dip or variation.

These are optional ideas, not required ingredients, validated nutrition claims, family approvals or game-mechanic claims. Keep the base recipe intact and appropriate to the dish, including desserts, beverages, sauces and sides. Keep heat and other optional toppings separate as appropriate. Do not add artificial suggestions merely to repeat the base instructions, or imply a variation was cooked when it was not. Retired archival recipes are exempt until reactivated; new active recipes must pass `scripts/validate_special.py` before publication.

## Presentation
- Cookbook directory: searchable cards with real image or verified placeholder, clear category, prep/total time, servings and story summary.
- Recipe page: title, concise description, image, Cook (primary), Share, Print and Back actions, one ingredient list, one instruction sequence for the selected cooking method, optional story/notes.
- When a recipe has distinct appliance methods, place the choice before ingredients. Use an explicit recommended baseline and honest cook-test status, method-specific quantities, settings, numbered steps and separated troubleshooting. Never require the reader to discover a different method after starting. The optional `recipeMethodChoice` front matter supports two methods, one indexed ingredient override, and the alternate settings/steps/notes; retain the primary structured instructions and both water quantities in the canonical ingredients. The unselected method is hidden with JavaScript; both named methods and quantities remain readable without it. Print and copied shopping lists follow the active choice. Switching quantities clears only the affected ingredient check.
- When ingredient or preparation variations replace a group rather than one quantity, use `recipeVariationChoice`: a choice before ingredients, zero-based `ingredientstart`/`ingredientcount` and `stepstart`/`stepcount`, a named primary, and named `alternatives` with replacement ingredient and step arrays. Keep the canonical baseline in the standard arrays. Show only the selected quantities and complete instructions with JavaScript, including print and shopping lists; without JavaScript, label all alternatives and keep them readable. Preserve shared ingredient checks on switching and clear variation-specific checks. Do not combine the two selector schemas on one recipe.
- In-browser ingredient checkboxes and copy-to-shopping-list are convenience features; they do not write data to a server and reset when the page reloads.
- Share uses the native device share sheet when available, otherwise copies the canonical recipe URL; if clipboard access fails, a selectable link is shown. No third-party sharing services or trackers. Cancellation does not copy automatically. Share controls are hidden in print and when JavaScript is unavailable.
- Print output prioritizes quantities and directions over decorative imagery.
- Light/dark and Vault-Tec/Pip-Boy modes should preserve contrast, keyboard focus and mobile usability.

## UX design

Apply the [CousinStuff design principles](design-principles.md) to every material UX change. Social links follow the [Social Preview Standard](social-preview-standard.md).

## Asset rules
- Recipe-specific imagery must be authentic photography of the actual prepared dish. Do not publish AI-generated, synthetic, illustrated, stock substitute, or generatively altered meal images as recipe artwork. Ordinary crop, resize and restrained non-generative adjustments are permitted.
- `image` points to the verified original food photo under `static/img/recipes/`. Without a verified photo, use `/img/recipes/default.png`.
- `images` reuses the verified hero or references an approved social image derived from that same authentic photo. Without a verified photo, use `/img/og/recipes/default.png`. These shared branded fallbacks are not depictions of a meal.
- Keep the original photo as the recipe hero and directory image; restrained branded overlays are for social previews only, following the Social Preview Standard. Marry Me Chicken is the reference implementation.
- Do not opt a placeholder into `socialPhoto: true`. Remove retired dish artwork from both image directories after checking references. Preserve recipes, RADS and registry assignments.
- Apply this policy to all new and updated recipe imagery. Existing legacy artwork is reviewed incrementally; do not assume provenance for unreviewed files or remove unrelated images without review.
- Separate family memories from public food photography.
- An explicitly verified authentic hero may opt in to generated social cards with `socialPhoto: true`; the publishing build replaces social image tags only, never the hero or recipe schema.

## Rollout and verification
1. Before publishing: verify metadata, file paths, unique slugs, and that non-Vault content never displays `VT-??`.
2. Run Hugo for structural validation. Preview desktop/mobile, print, and both color skins when possible.
3. Publish with one review branch and one PR; avoid a branch per recipe.
4. Do not silently rewrite the actual taste/ingredient amounts of existing family favorites. Preserve details until an editorial/cooking review is complete.
5. Document outstanding family cook-tests in recipe notes, not as fabricated pass statuses.

## November 2026 migration notes
- Shared directory now supports category/time filtering, better imagery and search.
- The first full modern example is Vault Noodle Bar Shin Black Ramen.
- Everything Soup is the second reference, using 12 cups of broth with a 2-4 cup optional reserve and PrincessCackles' 16-quart steamer pot, insert removed.
- Older recipes retain their full legacy cooking narratives until properly reconciled.

## RADS v2 (November 2026)

RADS stands for Recipe Advancement & Deployment Score. RADS v2 is specifically family approval: approved / evaluated × 100, with equal representation. Store explicit counts and household size in `data/rads_approval.yaml`. The full-house notification "[ Everyone liked that ]" requires unanimous approval and evaluation of the entire household. Partial panels display their actual participation. No evaluation is Unscored; zero approvals with a positive evaluated count is a real zero. Record clean-plate enthusiasm in notes only, never infer counts from preference or pressure diners to finish.

The original `data/rads_votes.yaml`, `data/rads_config.yaml` and historical scoring algorithm remain available as legacy records. Do not convert or mix them with approval percentages. A new explicit evaluation supersedes the legacy display without erasing its data. Registry slots remain independent.

The recipe page, directory JSON/cards and leaderboard share one scoring partial. No personal voter names or individual votes appear in the new public index. Use authentic recipe images; refresh the directory index online while retaining offline fallback. No achievement system beyond the approval notification in this release.

## Verified display photography
Set `photoVerified: true` only after confirming the hero depicts the actual prepared dish. The shared display-photo partial also recognizes explicitly verified `socialPhoto: true` for backwards compatibility. Unverified legacy images are retained but hidden in recipe heroes and search cards; social metadata is unchanged. Review provenance before opting in. Cards use natural height in row-major reading order.
