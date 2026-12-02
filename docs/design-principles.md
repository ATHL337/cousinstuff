# CousinStuff design principles

Adopted November 30, 2026. Dieter Rams' ten principles for good design are our UX decision framework. The following are CousinStuff-specific applications of those principles, not quotations from Rams.

| Principle | CousinStuff standard |
| --- | --- |
| Innovative | Use technology and Fallout-inspired interaction to solve real cooking or discovery problems, not merely to add novelty. |
| Useful | Prioritize finding, preparing, scaling, shopping for and printing real recipes. |
| Aesthetic | Let authentic food photography lead; apply the Vault-Tec and Pip-Boy visual language consistently. |
| Understandable | Use clear food names, quantities, navigation, approval counts and plain-language states. A visitor need not know Fallout. |
| Unobtrusive | Avoid unnecessary panels, animations, badges and interruptions; keep cooking controls and recipe content primary. |
| Honest | Show observed family approval, genuine photography and explicitly untested or unknown states. Never invent ratings, nutrition or cook results. |
| Long-lasting | Favor open formats, reusable components, stable URLs, portable data and simple build tooling over transient trends. |
| Thorough | Check edge cases, accessibility, keyboard focus, mobile, light/dark/Pip-Boy, print, offline behavior and metadata as applicable. |
| Environmentally friendly | Minimize bytes, redundant computation, external dependencies and unnecessary rebuilds. Preserve working assets instead of replacing them for cosmetic reasons. |
| Minimalist | Include only what serves the visitor. Remove duplicated labels, decoration and interactions that do not add value. |

## Release decisions

Every meaningful UX change should identify the user need, affected surfaces, evidence, trade-offs and acceptance checks. Use the ten principles qualitatively; a subjective numeric design score is not a release gate. Record exceptions and unresolved checks in the PR. Prefer one source of truth over duplicated manually maintained facts.

Food is the product. RADS communicates trust. Fallout provides personality. None should compete unnecessarily with the others.

See [Recipe Standard](recipe-standard.md), [Social Preview Standard](social-preview-standard.md), and [Icon & Identity Standard](icon-identity-standard.md).

## Portfolio identity (December 2, 2026)

CousinStuff remains the recipe brand and canonical site at https://cousinstuff.com/. CousinBiff (BIFF for short) is the public creator identity; credit family contributions collectively unless individually approved. Reclamation Day (https://reclamationday.net/) is the companion portfolio hub, and APEX is its separate market intelligence identity. Preserve recipe attribution, URLs, PWA identity, authentic photography standards and existing social handles. Do not infer a verified Fallout 76 or Discord account rename from creator attribution.
