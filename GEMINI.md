# GEOMETOR • `catalog` (`geometor/catalog`)

Canonical fallback entity hub for the **GEOMETOR** ecosystem — providing a single curated source of truth for shared **People** (`people/`), **External Works** (`works/`), and **Shared Terms** (`glossary/`) that do not own a dedicated GEOMETOR repository.

## Architecture & Usage

- **`docsrc/people/`, `docsrc/works/`, `docsrc/glossary/`**: Canonical `.. card::` records with auto-generated Chicago/MLA/APA/BibTeX citations.
- **Federation Outputs**: Every `publish build` emits `docs/objects.inv` and `docs/cards.json`, enabling any GEOMETOR codex or portal to embed records via `.. card:: catalog:<id>`, `:card_ref:`, federated `.. collection::`, and `:person:` / `:cite:` / `:term:`.
- **Ownership Rule**: Major authors with dedicated GEOMETOR repos (`euclid`, `aristotle`, `aquinas`, `pacioli`, `hoenen`, etc.) own their canonical Cards in their own repo; place only cross-corpus / external entities here.

## Verification

```bash
publish build
```
