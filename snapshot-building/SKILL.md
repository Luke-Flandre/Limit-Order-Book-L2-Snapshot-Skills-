---
name: snapshot-building
description: "Build, review, and diagnose order-book snapshots from exchange rules and market-data protocols. Use for historical reconstruction, matching-engine simulation, auction handling, special order lifecycles, and evidence-based reconciliation across venues, products, and rule versions."
metadata:
  version: "1.0.0"
---

# Snapshot Building

Turn the applicable exchange rules, observable market data, and requested output into a verifiable contract before implementing state transitions. Adapt to the venue and product. Do not assume a sampling interval, depth, trading schedule, price scale, positive prices, FIFO priority, storage format, or SDK.

## Establish the task contract

Read the supplied rules, feed specification, relevant implementation, and available validation evidence. Identify the exact source, executable, configuration, and saved output being discussed; historical reports do not establish current behavior.

Determine the following from available material. Ask only for missing information that changes the result:

- Venue, segment, product, instruments, historical period, rule versions, and trading mechanism.
- Objective: reconstruct published depth, infer executable state, simulate matching, or reproduce a provider's publication convention.
- Input granularity: order events, price-level updates, snapshots, executions, trade reports, market-state messages, and reference data; record completeness and visibility limits.
- Output contract: cadence or event triggers, depth, fields, timestamp meaning, missing values, quality states, format, interfaces, and publication behavior.

Continue independent work when information is missing. Do not replace an unknown rule with a familiar venue's convention. Identify the affected orders, fields, periods, and conclusions.

## Apply the workflow

### 1. Resolve rules and feed semantics

Read [Rules and input contracts](references/rules-and-inputs.md). Build a rule applicability matrix and a field mapping. Record the scope, publication and effective times, expiry, source clauses, behavior, required inputs, implementation, and boundary tests.

Keep four kinds of claims separate: official exchange rules, feed or SDK semantics, modeling assumptions, and provider display conventions. Only the first category establishes an exchange rule. Select rules by their actual effective interval, including exceptions and transition arrangements.

### 2. Choose how quantities change

| Objective and evidence | Method | Quantity-update contract |
| --- | --- | --- |
| Historical reconstruction with sufficient order events | Apply authoritative state updates in protocol order | Do not execute an additional match merely because displayed prices cross; distinguish execution updates from trade reports |
| Matching-engine simulation | Apply rule-based admission, pricing, allocation, and lifecycle transitions | The simulator produces executions; define separately whether historical trades are validation evidence or external inputs |
| Necessary prediction followed by confirmation | Track inferred executions and authoritative confirmations separately | Reconcile each order and execution leg; consume each quantity once and report unresolved conflicts |
| Price-level updates or snapshot/trade aggregates | Reconstruct observable levels or sampled state | Do not invent order queues, hidden liquidity, or a unique execution path |

Use the simplest method supported by the evidence. For quote-driven, RFQ, AMM, or other mechanisms, select the appropriate state model rather than forcing a central limit order book onto the task.

For implementation, read [Reconstruction and matching](references/reconstruction-and-matching.md). Define order and session state transitions before choosing indexes, queues, ledgers, and output projections. Select FIFO, pro rata, hybrid priority, or auction logic from the applicable rules.

### 3. Separate ledger state, eligibility, and display

An order can have a known remaining quantity, uncertain eligibility, and a distinct displayed price or quantity. Preserve these dimensions separately. Rejection, dormancy, hidden liquidity, non-resting orders, and unknown state are different lifecycle conditions.

Track the provenance of submitted, executable, protection, display, and execution prices. A model's exclusion decision is not an observed exchange rejection.

Auction previews are read-only: they must not change remaining quantities, queue priority, or execution statistics. An indicative price and quantity are not completed trades. Historical reconstruction must not consume authoritative auction executions and then execute the same preview again.

### 4. Define information cutoffs

Specify the trading day, exchange event time, authoritative sequence, receive time, and snapshot availability time. Define whether anchors represent pre-event or post-event state, how equal timestamps are grouped, how idle periods advance, and how breaks, overnight sessions, halts, and finalization work.

Causal output uses only information available at that point. Backfilled late events, end-of-stream finalization, or later trade confirmation require explicit availability and revision semantics. Diagnostic searches may inspect later events without changing the original causal output.

### 5. Diagnose the first divergence

Read [Diagnostics and validation](references/diagnostics-and-validation.md). Verify input, implementation, configuration, output identity, and baseline reproduction before attributing event-level differences. Align comparable records, locate the first divergent event, and follow order identities through state transitions.

Use evidence levels such as observed, event-supported, candidate, and unexplained. A single matching field is insufficient when related quantities or amounts conflict. Preserve strict differences and coverage gaps; do not erase them by deleting unusual orders, shifting every timestamp, or loosening tolerances to fit.

## Delivery requirements

- Follow the receiving project's existing interfaces and dependencies. Introduce no private paths, repository conventions, or fixed runtime requirements.
- Preserve raw-event provenance and auditable transitions. Use exact price and quantity representations; distinguish legal zero or negative values from missing-value encodings. Publish finite numbers or contract-defined missing values.
- Validate applicable conservation identities, execution-leg coverage, eligibility changes, preview invariance, ordering, time boundaries, and duplicate processing.
- For batch output, verify existing artifacts before expensive processing; write to staging and publish only after required checks pass.
- Deliver the requested scope: rule and input contracts, implementation or findings, relevant tests, quality and difference reports, usage instructions, and concrete unresolved items. A review request does not imply permission to rewrite an engine.
- Report static checks, synthetic tests, real dependency builds, real-data replay, reference reconciliation, and acceptance coverage separately. Do not present synthetic fixtures or old artifacts as current real-data evidence.

## Use and maintain this skill

Copy the complete `snapshot-building` directory to a supported skill location, or ask an AI to read this `SKILL.md` directly. A standalone `Snapshot_building.skills` text export can also be supplied directly; it does not register or install itself.

Keep this directory as the maintained source. Read [Maintenance and portability](references/maintenance.md) when adapting the skill, regenerating the export, or sharing it with another user. The export helper uses only Python's standard library; using the skill itself requires no scripts or particular runtime.
