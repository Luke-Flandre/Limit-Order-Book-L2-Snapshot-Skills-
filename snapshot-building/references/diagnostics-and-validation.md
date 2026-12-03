# Diagnostics and Validation

Use this reference for reconciliation, anomaly attribution, repair verification, and publication. Internal conservation, artifact integrity, and agreement with a reference are separate acceptance gates.

## Verify evidence identity

Record the relevant source, rules, mappings, executable, dependencies, input partitions/fingerprints, configuration, reference data, seed state, output schema, and completion evidence. Names and modification times locate artifacts but do not prove content or deployment identity.

Reproduce the saved baseline with compatible inputs, initialization, rules, and output logic before claiming event-level attribution. If reproduction fails, investigate implementation, configuration, input, or replay differences first. Static observations about saved data remain valid within their scope, but they do not establish its event-level cause.

When comparing two data paths, compare coverage, event counts, and ordered field fingerprints, then inspect mismatches. A shared SDK name or identical event count alone does not prove equal inputs.

## Align and locate

1. Establish coverage: trading day, instrument, phase, exact labels, time zone, duplicate keys, missing rows, and applicable fields. Detect duplicates before filters can hide them. Non-unique alignment is a coverage problem, not an opportunity to choose the most favorable row.
2. Fix the comparison contract: units, field definitions, documented rounding, tolerances, and sentinel mappings. Compare price, size, amount, count, and quality separately. Distinguish missing, zero, unsupported, and not applicable.
3. Find the first divergence from the last consistent checkpoint. Retain a bounded event window and state summaries. Prefix bisection is valid only when its predicate supports it; intermittent agreement is not monotonic divergence.
4. Trace contributing orders, identities, types, prices, quantities, priority, executions, eligibility, display state, and pending entries.
5. Test the mechanism with controlled alternatives. Change one mechanism where possible; disclose when combined changes prevent individual attribution.

| Observation | Investigate first | Insufficient evidence |
| --- | --- | --- |
| Cumulative trade fields jump | Execution/report double counting, deduplication, cutoffs, corrections | One matching volume |
| Missing or excess residual | Execution-before-order, quantity semantics, replacement, identity reuse | Aggregate conservation despite missing legs |
| Crossed or locked book | Phase, eligibility, display semantics, ordering, actual execution | Numerical matchability alone |
| Differences cluster by period or product | Effective rules, exceptions, historical attributes | Coincidence with a rule-change date |
| Auction price or imbalance differs | Participants, candidate domain, tie-breaks, references, double execution | Maximum bare Q(p) or one matching anchor |
| Similar prices, equal quantities | Tick/precision, intermediate rounding, weighted-price definitions | Rounded equality proving equal order sets |
| Same price at another level | Ranking, missing levels, special display conventions, indicative summaries | Comparing order counts at different prices |
| Missing side or extreme value | Uncertainty propagation, sentinels, reference data, legal bounds | Fewer differences after deleting unusual orders |
| Broad timing offset | Event/receive labels, anchor endpoints, grouping, publication latency | A better fit after a global time shift |

A bounded diagnostic search may test earlier or later states against a reference. Do not cross unrelated phases, resets, breaks, or gaps without justification. Record event identity, sequence, group size, actual time offset, and search scope. A later matching state supports cutoff compatibility, not permission to backfill future information into causal output.

## Evidence levels

- `observed`: directly checkable raw messages, saved values, or quality states.
- `event_supported`: baseline reproduction and applicable ordering, conservation, and execution-coverage gates pass; identified events jointly reconcile relevant fields and connect to the applicable rules. This supports an explanation, not a uniquely proven provider implementation.
- `candidate`: a value, state, timing, or rounding pattern is compatible, but joint reconciliation, identity, baseline, or identifiability remains incomplete.
- `unexplained`: available material does not reconcile the difference. Preserve it, required evidence, and excluded explanations.

Joint reconciliation covers fields the hypothesis could affect, such as trade count/volume/value or same-side quantity, weighted amount/price, and levels. Downgrade the explanation if another dependent field conflicts or remains unidentifiable.

A counterfactual that removes a discrepancy by reordering events or changing display prices needs checks for new discrepancies, rule consistency, and alternative explanations. It is not automatically a production fix. Do not generalize one provider's example to all venues or periods.

Report strict differences, coverage gaps, supported explanations, candidates, and unexplained items with explicit denominators. Explain overlapping causes rather than adding them into a misleading explanation rate. Sample agreement does not establish complete coverage.

## Verification levels and useful cases

| Level | Supported claim |
| --- | --- |
| Static or structural checks | Interfaces, mappings, schemas, branches, and references were inspected |
| Synthetic or unit tests | Specified arithmetic and transitions hold under stated fixture assumptions |
| Real dependency build | Compatibility with the actual API/ABI and build configuration |
| Real-data replay | Observed execution, audits, and resource behavior for identified inputs |
| Independent reconciliation | Agreement within identified coverage, fields, and tolerances |
| Scoped acceptance | Explicitly enumerated instruments, dates, rules, and special states were covered |

Select tests for the mechanisms being changed:

- Hand-checkable add, allocate, partial fill, cancel, replace, and queue cases; execution/report double-counting counterexamples.
- Initial-size versus residual-size publication, missing links, retransmission, gaps, resets, and recovery handoff.
- Rule-effectiveness boundaries, equality at limits, adjacent ticks, collar rounding, missing references, and valid signed-price cases.
- Auction no-trade, one-sided, tie, and unoccupied-price candidates; repeated previews preserve state and actual execution happens once.
- Dormancy, eligibility changes, non-resting orders, halts/reopening, overnight carryover, and seed completeness.
- Deterministic replay and serialization round trips; output rounding leaves internal decisions unchanged.

Expected results should come from hand calculations, independent small oracles, official examples, or justified reference comparisons. Reusing production logic helps reproduce a saved baseline but is not an independent correctness oracle.

## Batch completion and publication

Preserve the receiving application's existing contract. When implementing safe batch publication:

1. Check each target early, before large-input loading, replay, expensive allocation, or staging creation. Compatibility checks may first read required identities or digests; make that cost explicit.
2. Only a definite not-found result means first generation. Permission, I/O, corruption, and incompatible versions are distinct failures. Skip only after all required outputs, completion evidence, schema, input/rule/configuration identity, and integrity checks pass.
3. Write data and audit evidence in staging. Verify coordinates, row counts, duplicate keys, conservation, execution coverage, numerical/missing-value rules, and a file manifest before publishing. Use the storage system's atomic or conditional publication mechanism; a competing target must not be overwritten.
4. Treat multiple outputs as one completion contract. Restore compatible carryover state when skipping a partition in a sequential run.
5. Preserve incompatible artifacts and useful failure evidence. Rebuild into a new versioned destination or follow the user's explicit replacement scope. Distinguish normal end of input, runtime failure, and completed comparison with differences.

Report only checks actually performed and their coverage. State concrete missing inputs or runtime capabilities, and give the next runnable verification step when work remains.
