# Workflow learning survey

**Phase:** 0A research only. No training, demonstration capture, or procedure execution was performed.

## Problem statement

LocalPilot must eventually learn procedures from natural-language explanations and demonstrations, practice them under supervision, retain approved corrections, and execute validated procedures on real tasks.

This is a product learning problem. It is not equivalent to pretraining or fine-tuning a foundation model.

## What existing systems already show

### Instruction files and skills

OpenClaw loads `SKILL.md` files as agent instructions. The Skill Workshop plugin can save skills from work. This is a persistence mechanism for written procedures. It is not, by itself, a verified pipeline from a GUI demonstration to a validated executable procedure.

### Computer-use agents

OpenClaw exposes browser and computer tools. Research systems such as UI-TARS and OSWorld agents operate GUIs from screenshots and instructions. These systems generally replan from the current screen rather than storing a user-specific, approved procedure with independent verification.

### Document understanding

Auction ETL’s own architecture uses OCR, local LLM extraction, and human review for structured auction data. That is a useful example of separating machine extraction from human confirmation. It is not a GUI procedure-learning system.

## Candidate learning approaches

These are investigation candidates, not selected architecture.

### 1. Explanation to structured procedure

A person describes a workflow in natural language. The system extracts steps, expected screens, inputs, outputs, and approval points into a structured procedure object.

Possible storage:

- versioned local procedure records
- skill-like instruction documents
- state machines with preconditions and postconditions

This can work without fine-tuning. The hard parts are extraction accuracy, ambiguity, and verification.

### 2. Demonstration recording

A person performs the task while the system records screenshots, accessibility or DOM context when available, mouse/keyboard events, and spoken or typed narration.

The output should be an annotated trace, not a silent pixel replay. Replay of raw coordinates is brittle across layout changes.

Demonstration capture was not implemented or tested in Phase 0A.

### 3. Trace-to-procedure extraction

The system converts a demonstration into steps such as “open Review Queue,” “select record,” “enter field,” “save,” and “verify status.” Each step needs an observation check, not only an action.

This is the core LocalPilot research problem.

### 4. Supervised practice

Before autonomous execution, the agent rehearses the procedure on test records while a human can pause, correct, or reject a step. Corrections become approved procedure revisions.

OpenClaw approvals and pairing are related control primitives. They do not by themselves implement supervised practice.

### 5. Retrieval of local knowledge

Approved procedures, screen descriptions, field meanings, and corrections can be stored locally and retrieved at run time. Embeddings and keyword search are supporting tools. Retrieval is not learning by itself.

### 6. Validation and ground truth

A procedure is not learned until execution on unseen records can be checked independently of the agent’s own claims. For Auction ETL, that later means application or database checks on a test deployment, not screenshots alone.

## Approaches that must not be assumed necessary

### Supervised fine-tuning

SFT can later specialize a model on demonstration traces or correction data. It introduces data handling, license, and evaluation burdens. It is not required to begin investigating procedure extraction and supervised practice.

### LoRA and other parameter-efficient fine-tuning

LoRA and related adapters can later reduce the cost of specialization. They still require a training pipeline, evaluation set, and license review. Phase 0A does not start adapter training.

### Distillation

A larger teacher model could later label traces or critique procedures for a smaller local model. Distillation is a possible later efficiency step, not an initial product requirement.

### Reinforcement learning from environment reward

RL may matter later for robustness. It is not required for the first investigation of explanation, demonstration, practice, and validation.

## Minimum investigation set for later phases

1. Capture a supervised demonstration without executing production actions.
2. Convert explanation plus demonstration into a structured procedure.
3. Replay the procedure in supervised practice on test data.
4. Record human corrections as versioned approvals.
5. Execute on unseen test records and verify independently.
6. Compare this pipeline against prompt-only computer use with no stored procedure.

## Risks

- Treating chat transcripts as procedures without verification
- Replaying brittle coordinates
- Fine-tuning on user data before a local knowledge design exists
- Letting the agent declare success without independent checks
- Mixing production data into learning experiments

## Open questions

- What observation channels are required beyond screenshots: accessibility tree, DOM, window metadata, application logs?
- How should a procedure represent branching, retries, and approval gates?
- When is a correction a prompt change, a procedure revision, or a model adaptation?
- How should LocalPilot measure “learned” versus “the current model can improvise this task once”?
- Which parts of OpenClaw skills and memory can store procedures without becoming the safety policy?
