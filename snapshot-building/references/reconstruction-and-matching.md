# Reconstruction and Matching

Use this reference for implementation or review after selecting historical reconstruction, simulation, or a defined hybrid. The following responsibilities do not require separate files or a particular software architecture.

## State and processing model

```text
Raw messages + versioned rules and reference data
  -> protocol decoding and identity/order checks
  -> normalized events retaining source provenance
  -> session state and admission/eligibility policies
  -> order ledger, display projection, execution or confirmation
  -> read-only snapshot projection
  -> validation and staged publication
```

Each transition should identify the triggering event, rule, prior state, and resulting state. Do not combine price inference, eligibility changes, quantity reduction, and historical revisions without an audit trail.

### Orders and quantities

Maintain the state the input can support: identity and replacement chain, order type, remaining/displayed/hidden quantities, eligibility, price provenance, priority, and uncertainty reasons. Unobservable hidden quantity is unknown, not zero.

Distinguish admitted and eligible, admitted but dormant, non-resting, model-excluded, eligibility-unknown, and terminated conditions. Visibility and execution eligibility are separate projections. Preserve a source order and subsequent authoritative updates even if the model predicts rejection; without a rejection acknowledgment, do not claim that the exchange rejected it.

For an order with complete quantity semantics, reconcile a balance such as:

```text
Cumulative accepted quantity, including valid increases
  + explicitly accounted restorations
  = remaining + executed + canceled/expired + other terminal quantity
```

Adapt the accounting to corrections, trade busts, replacements, and absolute-size messages. Record reversible or replacement entries rather than adding an absolute value as a fresh order. If the source first publishes a residual, account separately for known earlier executions or the verified seed; do not fabricate an observed initial order. Validate only identifiable sub-ledgers when hidden quantity is unknown. Display, eligibility, and hidden classifications can overlap and must not be summed as disjoint buckets.

Check both execution legs independently. Counting one trade and reducing two orders are different operations. Retain enough terminated identity/version state to recognize late messages and identifier reuse.

### Ordering, duplicates, and missing links

- Apply each order's transitions in the protocol's authoritative order. Deduplicate retransmissions using supported event identities. Define book-update and trade-statistic deduplication separately.
- An execution or cancellation before its order may be valid encoding, cross-stream lateness, residual-only publication, or a gap. A bounded pending ledger is appropriate only with verifiable identity, quantity, sequence, and price constraints.
- If the protocol publishes initial quantity 100 after an earlier execution of 40, the residual is 60. If it already publishes residual 60, do not deduct 40 again. Keep fixtures for both contracts.
- Duplicate adds, over-cancellation, missing execution legs, gaps, and invalid corrections require explicit handling. Do not silently clamp quantities to zero or ignore the message. Resynchronize under the recovery protocol or mark the affected state uncertain.
- Propagate uncertainty through actual dependencies. Preserve independently known quantities, but do not use an unknown price as a trusted collar reference or spread a corrupted state into later calculations.

## Continuous matching

Only simulation or an explicitly defined hybrid generates executions from incoming orders. Historical reconstruction consumes the protocol's authoritative state updates. A trade report that does not update the book must not reduce quantities again.

1. Select the applicable session, product, and order-type policies; determine admission, rejection, dormancy, triggering, or suspension.
2. Construct the eligible executable set, apply price/protection constraints, and allocate under the documented priority rules.
3. Determine execution prices, quantities, residual disposition, and queue changes; update the ledger and statistics once.
4. For repricing, activation, and replenishment, specify whether references use pre-event or post-event state, whether transitions are batched or cascading, and which priority survives. Undisclosed engine ordering remains an assumption or an identifiability limit.

Use FIFO only when specified. Pro rata also needs allocation units, rounding, remainder order, and priority buckets. Iceberg replenishment needs a priority-reset rule. FOK feasibility, post-only handling, and self-trade prevention may change the executable set.

Handle market, protected market, own-best, opposite-best, pegged, and conditional orders by their actual lifecycle. Prices may freeze on admission or continuously reprice; residuals may cancel, rest, or convert. Submitted, executable, display, protection, and trade prices need not coincide. Hidden, combination, implied, or cross-book matching needs sufficient inputs and its own mechanism.

A crossed or locked displayed book is a diagnostic trigger. Check phase, eligibility, display semantics, ordering, and executions before deciding that it is inconsistent. Do not remove the crossing by inventing a trade or deleting a side.

## Uniform-price auctions

For an ordinary two-sided, single-price auction, let B(p) and S(p) be eligible buy and sell quantities executable at candidate p. The basic matched quantity is `Q(p) = min(B(p), S(p))`. Use a different feasible-set formulation when the product has additional constraints.

Implement these decisions separately:

- Candidate domain: valid ticks, admission and execution bounds, and whether prices without resting orders are possible. Existing order prices alone may omit a valid clearing price.
- Clearing constraints: which better-priced orders must fill, which at-price side must clear, and any additional conditions. Maximizing the bare Q(p) is not always sufficient.
- Tie-breaking: exact definitions and order of executable volume, imbalance, unmatched quantity, reference distance, intervals or midpoints, and rounding.
- Allocation: price and subsequent priority, market-order treatment, hidden liquidity, self-trade prevention, and incomplete allocation.
- Exceptional outcomes: no trade, one-sided state, missing references, uncertain participants, halts, and delayed execution messages.

A pure `preview(state)` returns price, matched quantity, allocation, and imbalance without changing orders, queue priority, or statistics. Repeated previews of the same state agree. A simulated `execute(decision)` commits at most once against the matching state version.

In historical reconstruction, authoritative execution updates drive actual auction reductions. Indicative output is a display or validation projection. If only final aggregate execution is available and allocation must be inferred, label the inference and its limits; do not later consume the same quantities again from real execution updates.

An indicative summary can reuse depth-shaped fields without representing ordinary price levels. Define that schema explicitly; equal displayed bid and ask values do not prove that underlying orders have already traded.

## Special-state decisions

| Condition | Required distinction |
| --- | --- |
| Daily bounds and dynamic collars | Compute separately; document intersection, reference fallback, equality, tick rounding, and missing references |
| Deferred eligibility | Separate rejection, admitted dormancy, and temporarily ineligible orders; phase changes do not automatically revive exclusions or unknown state |
| Halts and reopening | Prefer authoritative state messages; determine order retention, cancellation, new auctions, and restoration under applicable rules |
| Random endings and overnight sessions | Use the documented trigger and trading-day basis rather than fixed local clock constants |
| Exceptional instruments or dates | Use valid reference data and calendar coverage; absent limits do not establish an unlimited regime |
| Invalid values and sentinels | Verify exact encoding, field, message type, and scope; legal negative prices are not missing values |
| Gaps and recovery | Track the affected interval and sequence handoff; preserve uncertainty until a compatible recovery state is verified |
| Corrections and trade busts | Link the original event and apply explicit inverse/replacement entries; do not invent restored priority or hidden state |

## Sampling, arithmetic, and performance

- Use exact integer, fixed-point, or decimal representations supporting signed prices, tick ladders, fractional quantities, and multipliers. Check overflow, division, and rounding order. Publication rounding must not change internal state or future decisions.
- Define anchor endpoints, timestamp grouping, idle advancement, closed-session sampling, and watermarks. End of input does not prove that a missing closing execution occurred.
- For late data, define discard, revision, or recomputation behavior with availability time and versioning. Retrospectively finalized output must disclose that it was unavailable online at its historical label.
- Prefer order indexes, ordered price levels, and only the required queues. Invalidate eligibility and auction caches by relevant state changes. Avoid rescanning all events for each anchor.
- Partition parallel work only where state is independent, preserving authoritative order within each domain. Use bounded buffering or spooling for large markets; reducing selected output instruments may not reduce decoder workload.
