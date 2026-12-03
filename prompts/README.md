# Prompts

The five summaries establish that TIE production prompts existed, but do not provide a complete historical prompt corpus. No unavailable prompt text is fabricated here.

## Recovered from chat history (2026-12-03)

Two historical prompt texts were later found in the owner's ChatGPT history and are stored verbatim in `recovered/`
(em dashes replaced with hyphens; each file header gives the source lines and the SHA-256 of the unmodified text):

- `recovered/TIE_PRODUCTION_v1.0_OPERATING_INSTRUCTION.md`: the assistant-drafted text proposed on 2026-08-10 as
  "TIE Production v1.0". The best surviving candidate for the v1.0 instruction; no explicit adoption or design-freeze
  record was found.
- `recovered/TIE_FINAL_PRODUCTION_OPERATING_PROMPT_owner_draft.md`: the owner's longer draft it was condensed from.

The runtime code in `src/tie/` was not built from these texts and has not been checked against them.
