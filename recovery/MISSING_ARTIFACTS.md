# Missing Artifacts

Highest-value missing artifacts:

1. Complete TIE Production v1.0 prompt/specification
2. Exact TIE_PACKAGE schema
3. Exact EvidenceRecord schema
4. Complete canonical relationship vocabulary
5. Complete original TIE source repository
6. Original tests and execution results
7. Authoritative design-freeze record

**Partly recovered 2026-12-03** (see `prompts/README.md`):

- Item 1: a candidate TIE Production v1.0 text is in `prompts/recovered/`. Whether it was the adopted version is not
  recorded, so item 7 stays open.
- Item 2: only the package's information contract survives (six canonical areas, five derived outputs, the
  `package_metadata` / `canonical` / `derived` layout, section 3 and the package structure section of the v1.0 text).
  No field-level schema was found.
- Item 3: the EvidenceRecord field names and the permitted evidence-type list survive (v1.0 text section 7). Field
  types and required/optional rules were not found.
- Items 4 to 6 remain not recovered.

**SPECIFIED ARTIFACTS (not implemented):**

- **Exact TIE ↔ Transcript Extraction Gem boundary**: Specified in `docs/ARCHITECTURE.md` (Transcript Extraction Gem boundary section). TE Gem operates upstream on transcript extraction; TIE operates downstream on preservation and evidence traceability.
