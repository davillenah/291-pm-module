# EP-002 Planning and cost
Harness: `291-pm-module` · Priority: 1 · Status: in progress

## Goal
Plan the work and estimate its cost.

## Scope
- Work breakdown and schedule.
- Cost estimate from quantities.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] Research of the discipline.
- [x] `schedule` module: critical path, S-curve and man-hours by discipline (CHG-002 keeps what is open).
- [ ] `cost-estimate` module.

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
