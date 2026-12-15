# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: project management engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every project-management study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Planning and cost | Plan the work and estimate its cost. | `docs/specs/epics/EP-002-planning-and-cost.md` | 1 | in progress |
| EP-003 | Risk and HSE | Register risks and safety obligations. | `docs/specs/epics/EP-003-risk-and-hse.md` | 2 | open |
| EP-004 | Commissioning and field | Prepare and record commissioning and site work. | `docs/specs/epics/EP-004-commissioning-and-field.md` | 2 | open |
| EP-005 | Contracts and documents | Control contracts, changes and issued documents. | `docs/specs/epics/EP-005-contracts-and-documents.md` | 2 | open |
| EP-006 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-006-deliverables.md` | 3 | open |
| EP-007 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-007-contracts-and-integration.md` | 2 | open |

## Changes

| ID | Change | Impact | Paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | Knowledge of EPC-291 for project management copied to `knowledge/pmo` (unverified, English files only; Spanish rules, templates and scripts in the private `library/documents/epc-291`): PM² methodology, registers and reports, the project skeleton and the workflow commands. Next: turn the registers and the reports into the first modules of EP-002 and EP-006 | no module yet | `knowledge/pmo` | 2 | open |
| CHG-002 | `schedule` (PM-PL-01): CPM with finish-to-start links and lags, total float and critical path, S-curve of cost and man-hours spread evenly over the early dates, man-hours by discipline. Values declared with their source. Still open: the base standards the owner chose (PMBOK, ISO 21500, AACE International) are not in the library; calendar and holidays, other link types, resource levelling, the `cost-estimate` story. | First calculation of the discipline. | `src/projectmanagementharness/modules/schedule/` | 1 | in progress |
