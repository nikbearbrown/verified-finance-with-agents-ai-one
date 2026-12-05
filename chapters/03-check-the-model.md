# Make the Model Small Enough to Check

Freeze test expectations before seeing implementation. In the [base export](../data/bank-export.csv), the included row IDs in order are R1, P1, X1, X2. J1 is excluded. Independently write the two closing balances and gross operating flows on paper. Then run the [local checker](../lab/README.md), or reproduce it with a spreadsheet filter and separate account totals. The control file is supplied separately in the simulation; do not calculate it from the same transformed rows you are checking.

Use a half-open interval: value date on or after May 1 and before June 1. Trying to fix a posting-date filter by letting it include June 1 restores the transfer pair but wrongly pulls in J1. The result becomes $107,000 operating, $28,000 reserve and $135,000 consolidated. That is a different error, not a satisfactory compromise. Preserve the exact reason for inclusion alongside the original two dates.

Margins and ratios have denominators. Against $105,000 required, operating coverage is $100,000 divided by $105,000, or about 95.24%. If someone divides *consolidated* cash by the operating threshold, the answer is about 121.90%; this ratio is arithmetically correct and conceptually wrong for the stated policy. The dollar shortfall is the clearer decision metric here. Even the right ratio does not tell us which source events were included.

To reproduce the result later, record the source artifact and its revision or fingerprint, the policy version, row IDs, control comparison and the observed tests. A hash can tell whether two byte sequences match. It cannot certify that either was authorized, complete, or economically meaningful. Pair it with provenance and a genuinely independent comparison.
