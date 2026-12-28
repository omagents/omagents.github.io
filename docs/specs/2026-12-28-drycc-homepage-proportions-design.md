# Drycc-proportioned homepage and product navigation design

- **Status:** Approved by the user's direction to implement directly
- **Date:** 2026-12-28
- **Visual reference:** `https://drycc.dev/`

## Intent

Make the homepage feel balanced rather than sparse on the left and vertically overloaded on the right. Simplify the global navigation to two product menus without losing any existing documentation destinations.

## Measured problem

At 1440×900, Drycc's left copy is about 531px high and its terminal about 544px. The current OmAgents copy is about 431px and the shared carousel terminal height is 666px. Carousel dots also sit above a 96px hero bottom padding, making them appear detached from both the card and the next section.

## Chosen approach

Use content proportion, terminal density, spacing, and navigation changes together. Purely centering the short copy was rejected because it hides rather than fixes the imbalance; copying Drycc's content or visual identity was rejected because OmAgents and Steward need their own factual product content.

### Hero

- Expand each product subtitle into a fuller positioning statement and each description to roughly Drycc's information density in all five languages. Use only established product facts.
- Preserve the exact four OmAgents install commands, approved Steward YAML, version 0.30.0, and runtime-not-implemented status.
- Compact only `.home-product-terminal` vertical spacing and code line height; do not shrink terminal typography or remove content. Target a shared desktop card height around 560–580px where localization permits.
- Keep the shared-row carousel geometry stable. Preserve 7-second rotation, dots, keyboard behavior, independent hover/focus pausing, reduced motion, and no-JS fallback.
- Reduce desktop carousel dot top margin to 12px and hero bottom padding to 40px. Keep 44px hit targets and a compact but readable gap before the release section.

### Navigation

- Replace top-level Docs, Guides, Research, Operations, and Projects with exactly two dropdowns: OmAgents and Steward.
- OmAgents uses a wide, grouped menu containing the documentation index, all existing get-started/capabilities/intelligence/operations topics, Releases, and Source.
- Steward uses a compact menu containing its documentation home, design spec, implementation plan, runbooks, and Source.
- Preserve search, language switching, GitHub, mobile navigation, no-JS behavior, keyboard access, and 44px targets.

## Verification

Assert the new navigation structure and all old topic destinations in every language. Use Chromium to compare desktop proportions, inspect both slides and menus, verify mobile/zoom/no-JS/reduced-motion behavior, and check for overflow or console/resource errors. Run Zola, link checks, all Python tests, Pagefind, and an agent-internal review before merge and deployment.
