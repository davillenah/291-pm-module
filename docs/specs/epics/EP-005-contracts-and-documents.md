# EP-005 Contracts and documents
Harness: `291-pm-module` · Priority: 2 · Status: open

## Goal
Control contracts, changes and issued documents.

## Scope
- Contract register.
- Change and document control.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `contract-register` module.
- [ ] `document-control` module.

## Source in EPC-291
quality/changes, quality/documents. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
