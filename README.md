# Tradeify Visual Library

Private, versioned references and reusable artwork for Tradeify. Not a product codebase or a catch-all folder. Open [the filterable gallery](index.html) directly. Choose one product line and role; then build a 3–5 reference pack using the [workflow](guide/generation.md) and [prompt](prompts/visual-brief.md).

- **Canonical**: exact brand or utility artwork from a named original. Reuse only in its listed role.
- **Reference**: useful for a stated visual quality, not an approved offer, live UI claim, or ready-to-ship asset.
- **Draft / retired**: not returned by default. Keep alternatives so decisions remain traceable.

`catalog/assets.json` is the master inventory, with source, role, use/avoid and file hashes. Run `python3 tools/build.py` to regenerate the gallery. `python3 tools/build.py --check` validates without rewriting. Keep masters linked from Figma; store heavy video/3D/working source in approved storage, not Git history. All rights stay with their owners.

Browse the [external technique references](references/external.md) and [first-party examples](references/internal.md).
