Snapshot Building

A portable AI skill for building, reviewing, and diagnosing order-book snapshots from exchange rules and market-data protocols. It supports adaptation across venues, products, trading mechanisms, and historical rule versions.

The skill provides a working method. Exchange rules, input data, and any implementation environment are supplied for each task.

## Capabilities

- Read official rules and select the version applicable to each instrument, session, and historical period.
- Choose historical reconstruction, matching simulation, or an explicitly defined prediction-and-confirmation method.
- Handle auctions, special order lifecycles, eligibility, display conventions, halts, overnight sessions, and incomplete data.
- Define snapshot timing and information availability, preventing future information from entering causal output.
- Trace discrepancies to events and orders, distinguishing supported explanations, candidates, and unresolved differences.

## Quick start

### Use the skill directory

Keep the complete `snapshot-building` directory together. Place it in a skill location supported by your AI agent, or ask the agent to read [SKILL.md](SKILL.md) directly and follow its linked references.

If your agent supports named skill invocation, use `$snapshot-building`. Otherwise, identify `SKILL.md` explicitly in the request.

Example request:

```text
Use $snapshot-building with the supplied exchange rules, feed specification,
and sample events. First establish the applicable rule versions, observable
state, and quantity-update contract. Then build the requested snapshots and
diagnose differences using reproducible event evidence.
```

### Use the standalone document

Supply `Snapshot_building.skills` directly to an AI and ask it to follow the document. This text export contains the main instructions and all linked references. It does not install or register a skill.

Reading the skill requires no Python installation or particular SDK.

## Inputs to provide

- Venue, market segment, product, instruments, and historical date range.
- Official rules, amendments, exceptions, and their effective dates.
- Feed specification, message examples, identity and sequence semantics, and available reference data.
- Desired cadence or event triggers, depth, fields, time semantics, output format, and runtime constraints.
- Existing implementation or saved outputs when requesting a review or reconciliation.

The agent should identify missing evidence and its effect on the result. Price-level data alone cannot establish exact order queues or hidden liquidity; incomplete sequences require explicit uncertainty or verified recovery.

## Directory layout

```text
snapshot-building/
  README.md
  SKILL.md
  agents/openai.yaml
  references/
    rules-and-inputs.md
    reconstruction-and-matching.md
    diagnostics-and-validation.md
    maintenance.md
  scripts/
    export_skill.py
    test_export_skill.py
```

`SKILL.md` is the instruction entry point. References provide focused detail, and `agents/openai.yaml` supplies interface metadata where supported.

## Maintenance

Maintain the directory sources and regenerate the standalone export rather than editing two copies independently. See [Maintenance and Portability](references/maintenance.md) for editing conventions and behavioral checks.

Run these commands from the skill directory with Python 3.10 or later. The tools use only the standard library.

```bash
python scripts/export_skill.py
python scripts/export_skill.py --check
python scripts/test_export_skill.py
```

The default export is `Snapshot_building.skills` beside the skill directory. `--check` verifies consistency without writing. To choose another destination, use `--output destination.skills` for both generation and checking.

Keep changes generic, link new references from `SKILL.md`, and increment its `metadata.version` when instruction behavior changes. Keep task-specific exchange configurations, private paths, and saved results outside the skill.

## Validation scope

The included tests check the export tool's portability, freshness handling, and invalid-reference behavior. They do not validate an exchange implementation. Real dependency builds, market-data replay, and reference reconciliation must be performed and reported separately for the actual task.
