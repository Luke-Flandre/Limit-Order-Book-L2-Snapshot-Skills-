# Rules and Input Contracts

Use this reference when adapting to a venue, processing a historical rule change, or resolving field semantics. Resolve clauses that affect the result; do not copy an entire rulebook into the implementation contract.

## Rule evidence and effective scope

Prefer official rules, amendments, product specifications, special notices, market-data protocols, and errata. Secondary material can locate a source but does not replace it. Preserve the source URL or document, version, clause or page, relevant wording, and retrieval date. Inspect the original page when extraction loses formulas, tables, or footnotes.

A rule record can use a table, structured document, or configuration:

```text
rule_id / venue / segment / product / instrument_scope
published_at / effective_from / effective_to / time_basis / timezone
phase / condition / action / rounding / priority / exceptions
official_source / clause / evidence_status
required_inputs / implementation / boundary_tests
```

- Publication, effectiveness, document repeal, and continuation of a mechanism in a successor document are separate facts. Normalize to an interval such as `[effective_from, effective_to)` only after resolving the source's dates, trading-day basis, intraday times, and transitions.
- Resolve precedence among general rules, product rules, exceptions, and temporary notices from their stated applicability. Preserve unresolved conflicts instead of inventing a universal precedence order.
- Apply historical rules and historical instrument attributes. Current classifications, contract settings, or rulebooks must not silently overwrite past conditions.
- Distinguish calendar dates, trading days, listing-day counts, overnight session ownership, time zones, and daylight-saving changes. A file name does not establish the trading day.
- If public material omits allocation details, same-instant ordering, or hidden behavior, state what remains identifiable. Known constraints do not imply a uniquely known internal matching sequence.

## Decisions the rules must support

| Category | Implementation questions |
| --- | --- |
| Trading phases | Opening, continuous, closing, periodic auctions, after-hours, halts, and reopening; order entry, cancellation, carryover, and fixed or randomized transitions |
| Price and quantity | Tick ladders and their effective dates, legal zero or negative prices, lot sizes, quantity bounds, contract multipliers, and currencies |
| Admission and eligibility | Daily bounds, dynamic collars, volatility interruptions, protection prices, reference-price fallback, missing references, rejection, and deferred participation |
| Continuous allocation | Price priority followed by time, size, pro rata, market-maker, or hybrid priority; minimum allocation, remainders, execution price, and self-trade prevention |
| Uniform-price auctions | Candidate domain, participating liquidity, clearing constraints, executable volume, tie-breaking, reference prices, allocation, and no-trade outcomes |
| Order lifecycle | Market-order variants, best-price orders, IOC/FOK/DAY/GTC/GTT, post-only, stop triggers, iceberg replenishment, and priority after modification |
| Special mechanisms | Odd lots, reserve or hidden liquidity, pegging, combinations, implied matching, cross-book execution, and product-specific protections when relevant |
| Exceptional dates | Listings, relistings, corporate actions, contract transitions, delistings, emergency measures, and explicit transitional rules |

Distinguish not applicable, not implemented, rule unknown, and input missing. Absence of a daily limit does not prove absence of a dynamic collar. Empty limit fields do not establish an unlimited regime. Admission does not imply immediate participation or visibility.

## Protocol semantics and recoverability

Determine whether the input is market-by-order (MBO), market-by-price (MBP), fixed-depth snapshots, or trade aggregates, and whether all required events are present. Even MBO may omit hidden liquidity. Snapshots and trades alone generally admit multiple compatible order paths.

Map each message type while preserving its raw fields:

| Information | Semantics to resolve |
| --- | --- |
| Identity | Venue, instrument, session, channel, order identifiers, side, trade or execution identifiers, correction links, identifier reuse, and reset boundaries |
| Operation | Add, increment, decrement, delete, replace, execute, trade report, clear, state transition, correction, trade bust, or recovery snapshot; delta versus absolute value |
| Price and quantity | Scaling, precision, units, multipliers, and whether quantity means initial, executed, remaining, or currently displayed size |
| Ordering | Scope of exchange and transport sequences, source order, event and receive times, retransmission, out-of-order delivery, and gaps |
| Publication | Submitted, executable, protection, and display prices; hidden portions, indicative summaries, empty levels, sentinels, and cumulative-field definitions |
| Recovery | Seed coverage sequence, increment handoff, gap detection, retransmission, resets, and verifiable resynchronization |

Choose identity keys from the protocol's uniqueness guarantees. Neither a bare order number nor a fixed tuple of channel, order number, and side is universally correct. Execution messages may use a different identifier namespace.

An execution update and a trade report can describe the same trade. Determine which changes the book and which changes statistics. Identical timestamps and price-size pairs are not sufficient duplicate evidence; the two execution legs are not duplicate messages either.

Timestamp sorting cannot generally replace authoritative sequence order. Preserve partial ordering when streams lack a documented merge rule. Thread scheduling is not exchange ordering. Determine whether a backward timestamp is a permitted late report or an input anomaly.

## Reference data and initial state

- Record the source, valid period, and availability time of reference prices, calendars, instrument attributes, limits, and market-state messages. Preserve raw trading prices when transformations are required and document the mapping.
- For causal use, exclude information that became available only after the snapshot. Revised metadata and final daily values can introduce look-ahead bias.
- Do not infer a listing date from the first available replay file. Listing-day counts require adequate calendar coverage beyond a requested processing window.
- A mid-session start requires a compatible order or level seed and a defined sequence handoff. Later increments do not prove the session began with an empty book.
- Carry GTC orders, session references, and unresolved state across boundaries only as specified. Trading-day changes, sequence resets, and contract changes are distinct transitions.
- Define missing, legal zero, sentinel values, unsupported fields, provider placeholders, and not-yet-observed states separately at field level.

Before implementation, summarize the supported scope, required missing evidence, non-identifiable state, modeling assumptions, and affected outputs in a reviewable contract.
