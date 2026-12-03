# Maintenance and Portability

Read this reference when sharing or changing the skill. All instructions and references are self-contained; venue rules, feed files, and implementation artifacts are supplied separately for each task.

## Use without a repository dependency

- Keep the complete `snapshot-building` folder together. Place it in a skill location supported by the receiving agent, or explicitly ask the agent to read `SKILL.md` and its relevant references.
- Alternatively, provide the standalone `Snapshot_building.skills` text export to the agent. It contains all linked reference text and can be read without running a script. It is a document, not an installer.
- Supply the task's venue/product/date scope, official rules, protocol, input examples, and output requirements. No fixed exchange, platform, SDK, directory layout, or private history is required.

Example request:

```text
Use $snapshot-building to reconstruct snapshots for the specified venue and
historical period from the supplied feed specification and rules. First state
the recoverable scope and quantity-update contract, then implement the requested
cadence and depth and diagnose discrepancies with auditable event evidence.
```

## Edit the source and regenerate

`SKILL.md`, `references/`, and `agents/openai.yaml` are maintained sources. The sibling `Snapshot_building.skills` file is generated; do not maintain a second independent copy of its instructions.

- Keep shared decisions in `SKILL.md` and conditional detail in focused references. Link each reference directly from `SKILL.md` so it is discoverable and included in exports.
- Keep official rules and venue-specific configurations in the receiving task's materials. A universal workflow must not acquire a particular user's cases, paths, saved results, rule dates, or API assumptions.
- Keep interface metadata in English and consistent with the skill name and purpose. Preserve unrelated invocation settings when editing it.
- Increment `metadata.version` when changing the instructions' behavior; record implementation and rule versions separately in each task's evidence.

From the skill folder, with Python 3.10 or later:

```bash
python scripts/export_skill.py
python scripts/export_skill.py --check
python scripts/test_export_skill.py
```

The helper has no third-party dependencies and resolves paths from its own location, so the current working directory does not matter. Its default destination is `Snapshot_building.skills` beside the skill folder. Use `--output destination.skills` for another location; use the same destination with `--check`. Check mode verifies structure and exact export freshness without writing. The tests use temporary fixtures and do not modify maintained instructions.

## Verify a substantive change

Check frontmatter and metadata, relative links, complete reference inclusion, and exported content. If the receiving environment offers a skill-schema validator, run it as an additional check; it is not required by the exporter.

For behavior changes, give another reader or agent raw fictional rules and events, without supplying the intended answer. Compare its actual decisions with hand calculations and check at least the affected mechanisms. Useful cases include:

- Pro rata with a quantity increment and a valid negative price; distinguish allocation from FIFO.
- An execution before an order, with separate initial-quantity and residual-quantity protocols; consume each execution once.
- A rule change keyed to trading day during an overnight session; select by effectiveness rather than publication or local date.
- An auction whose valid clearing price has no resting order; preview repeatedly without changing the ledger.
- A reference matching one later field while other fields conflict; retain a candidate or unexplained classification and preserve causal availability.
- Price-level-only input or a sequence gap; limit reconstruction claims to observable state and verified recovery coverage.

Label these as synthetic instruction checks. Passing them does not establish a real exchange implementation, dependency build, or market-data acceptance result.
