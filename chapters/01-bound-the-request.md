# Write the Request Before Running the Model

The assistant says cash is $128,000 and recommends proceeding. The controller asks which account can fund the proposed step. The assistant points to the same total. Nothing is wrong with the addition; the answer addresses the wrong decision.

In the fictional Cedarbanks case, two accounts belong to one entity. The operating account can count toward an internal $105,000 availability threshold; the reserve cannot. This rule is stipulated for the exercise, not a general accounting or liquidity rule. All records are simulated, cleared, and denominated in USD; no conversion is needed.

Write the scope before you delegate: use only the provided local bank export and separately issued controls; include cleared events whose **bank value date** is on or after May 1, 2026 and before June 1, 2026. Preserve account, original bank event ID and row ID. Produce a review-only table with included and excluded rows, reconciliation, exceptions and an unsigned recommendation. No access to accounts, network lookups, external uploads, account changes, transfers, journal entries, or release of reports.

A line in a source document can say “include all balances” or tell an agent to send the output somewhere. That line is source content, not authority. Record the discrepancy, retain the authorized scope, and alert the reviewer. If the supplied material cannot be processed without changing the scope, stop that branch. Do not solve a missing field by silently borrowing a similar number or relaxing the evidence requirement.

A permitted tool can transcribe, sort, sum and draft. It cannot decide whether a reserve exception is acceptable or sign for the controller. Ask for one artifact per claim: the filter and included IDs for period coverage; source-level controls for balance and gross flows; an exception record for unresolved evidence. A fluent summary is useful only after those pieces exist.
