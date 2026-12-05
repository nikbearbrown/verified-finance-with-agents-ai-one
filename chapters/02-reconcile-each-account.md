# Reconcile Each Account Before Consolidating

Operate at the account level. Opening operating cash is $104,000; opening reserve is $16,000. A $46,000 operating receipt and $38,000 operating payment are in May. A $12,000 interaccount transfer has a May 31 bank value date but a June 1 posting date for both legs. The $7,000 receipt valued June 1 is outside scope.

| Account | Opening | May entries | Verified close |
| --- | ---: | ---: | ---: |
| Operating | $104,000 | +$46,000 − $38,000 − $12,000 | $100,000 |
| Reserve | $16,000 | +$12,000 | $28,000 |
| Consolidated | $120,000 | +$46,000 − $38,000 | $128,000 |

The two transfer legs share reference T91. Confirm they belong to this entity, affect different accounts, have opposite amounts and meet the same period policy. Gross operating-account outflows are $50,000 including the transfer. External cash outflows for the entity in the base case are only $38,000. Name the level of analysis before choosing which quantity goes into a report.

The separate [control file](../data/README.md) lists ending balances by account. Match those too. A posting-date filter for May drops both transfer legs. You still get consolidated $128,000, but operating becomes $112,000 and reserve $16,000. That would incorrectly put operating cash $7,000 above the threshold. Correctly applying the policy places it **$5,000 below**. The equal consolidated totals do not show equal ability to fund the proposed action.
