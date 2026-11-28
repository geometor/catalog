GEOMETOR • catalog
==================

**Canonical Fallback Registry • People · External Works · Shared Terms**

``geometor/catalog`` is the shared entity hub for the GEOMETOR ecosystem.
Whereas major authors and treatises own their canonical Cards directly inside
their own repositories (e.g., ``euclid``, ``aristotle``, ``aquinas``, ``pacioli``,
``hoenen``), ``geometor/catalog`` provides a single, curated source of truth for:

- **People** (``people/``) who do not have a standalone GEOMETOR repository
- **External Works** (``works/``) cited across multiple treatises (critical editions,
  commentaries, modern monographs) with auto-generated Chicago/MLA/APA/BibTeX citations
- **Shared Terms** (``glossary/``) spanning multiple classical and modern traditions

Every build emits ``docs/objects.inv`` and ``docs/cards.json`` so any GEOMETOR
codex or portal can embed canonical records via ``.. card:: catalog:<id>``,
``:card_ref:``, federated ``.. collection::``, and ``:person:`` / ``:cite:`` / ``:term:``.
