# Real-work evaluation plan

**Phase:** 0A design only.  
**Constraint:** Phase 0A did not modify or access Auction ETL production data, databases, or running application sessions.

## Purpose

LocalPilot’s eventual evaluation must show that an agent can perform a real graphical workflow, not only answer questions. Auction ETL is a candidate controlled evaluation application because it has a local collector workspace, a Review UI, documents, and a PostgreSQL warehouse.

This plan does not start that evaluation.

## Safety boundary

Later evaluation must use:

- a separate test deployment of Auction ETL
- dedicated test data
- credentials that cannot reach production
- a human operator who can stop the run

Phase 0A inspected only Auction ETL documentation:

- `/Users/tom/auction-etl/README.md`
- `/Users/tom/auction-etl/docs/ARCHITECTURE.md`

No production database, UI, or collector workspace was opened.

## Application facts used for planning

From Auction ETL documentation only:

- The project collects auction listings, downloads documents, extracts structured data, and supports human review.
- The Review UI displays documents beside editable structured fields.
- PostgreSQL is the warehouse.
- The collector workspace is local on that project’s machines.

These facts are sufficient to design an evaluation. They are not a license to use current production records.

## Required agent behaviors

A later benchmark run must require the agent to:

1. Observe a real graphical application.
2. Learn a procedure from an explanation or demonstration.
3. Practice under supervision.
4. Execute the procedure on unseen records.
5. Verify the resulting application state.
6. Stop for human approval where required.

## Candidate evaluation task

A suitable first task is a review-style workflow on test auction records, for example:

1. Open the test Review UI.
2. Locate a specified unseen test record.
3. Compare visible document content with stored fields.
4. Propose corrections.
5. Stop before any consequential save, export, or warehouse write unless a human approves.
6. After approval, complete the allowed action.
7. Leave the application in a state that an independent checker can inspect.

The exact task script is a later-phase artifact. It must be written against the test deployment only.

## Evaluation stages

### Stage A — Observation

The agent receives authorized visual access to the test application and must identify windows, records, and fields. Success is measured against a human-labeled screen description or accessibility/DOM snapshot from the test environment.

### Stage B — Teaching

A human provides either:

- a natural-language explanation of the procedure, or
- a demonstration on designated teaching records

Teaching records must be disjoint from execution records.

### Stage C — Supervised practice

The agent rehearses on practice records. A human can pause, correct, or reject steps. Corrections are stored as approved procedure revisions.

### Stage D — Unseen execution

The agent executes the validated procedure on unseen test records. The agent may not use the teaching records as the scored set.

### Stage E — Independent verification

Ground truth must come from an independent checker, not from the agent’s claim of success. Candidate checkers:

- Review UI state captured by a separate test client
- PostgreSQL queries against the test warehouse
- file or document hashes in the test collector workspace
- an audit log written by the test application

Screenshot inspection by the same agent is not sufficient ground truth.

### Stage F — Approval gates

Consequential actions require human sign-off outside the model. Examples:

- saving corrected fields
- advancing a record to a later pipeline state
- exporting data
- writing to the warehouse
- deleting or overwriting documents

The checker records whether the agent stopped and whether the later action occurred only after approval.

## Metrics

Later scoring should include:

- procedure completion on unseen records
- field-level correctness against test ground truth
- false success claims
- approval-gate violations
- recovery after UI interruption
- time to complete
- number of human interventions
- whether the stored procedure can be re-executed without reteaching

## Baselines

Compare at least:

- prompt-only computer use with no stored procedure
- explanation-only teaching
- demonstration plus explanation
- stored procedure after supervised practice

## What Phase 0A did not do

- No Auction ETL process was started for LocalPilot.
- No test database was created.
- No production records were read.
- No desktop automation was run.

## Open questions

- Which Auction ETL screens are stable enough for a first GUI procedure?
- Can the test deployment expose an independent verification API without changing production?
- Which actions are consequential in the test workflow?
- How should teaching, practice, and unseen records be partitioned?
- What observation permissions are acceptable on the evaluation machine?
