# Product requirements

## Purpose
Project management engineering harness: produce project-management engineering calculation reports and data from validated project inputs, with traceable results.

## Users
A designer who owns the project data, and the licensed professional who reviews and signs.

## In scope
- Planning, cost and risk.
- Health, safety and environment.
- Commissioning and field work.
- Contracts and project documents.
- Reports in Spanish or English, rebuilt from templates on every run, and numbered simulations with fictitious data.

## Out of scope
- Engineering design (each discipline harness).
- Procurement documents (`291-scm-module`).
- Approval of engineering.

## Requirements
1. A change in an earlier module propagates through the whole pipeline.
2. Templates hold no project data and are never written by code.
3. Offline runs are reproducible.
4. Nothing private is published to the repository.
5. No norm value is hard-coded: it is read from `knowledge/standards` and stays `pending review` until a person approves it.

## Epics
| ID | Epic | PRD |
|---|---|---|
| EP-001 | Foundation | `docs/specs/epics/EP-001-foundation.md` |
| EP-002 | Planning and cost | `docs/specs/epics/EP-002-planning-and-cost.md` |
| EP-003 | Risk and HSE | `docs/specs/epics/EP-003-risk-and-hse.md` |
| EP-004 | Commissioning and field | `docs/specs/epics/EP-004-commissioning-and-field.md` |
| EP-005 | Contracts and documents | `docs/specs/epics/EP-005-contracts-and-documents.md` |
| EP-006 | Deliverables | `docs/specs/epics/EP-006-deliverables.md` |
| EP-007 | Contracts and integration | `docs/specs/epics/EP-007-contracts-and-integration.md` |
