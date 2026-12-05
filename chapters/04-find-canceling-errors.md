# Find Mistakes That Leave Totals Unchanged

Testing a known error is stronger than rechecking a successful output. Ask what a mutant report can get right:

- If X2 is missing, operating remains $100,000 and the threshold result stays Hold. Reserve is $16,000 and consolidated is $116,000. The pair and reserve checks catch it.
- If both May transfer legs are missing, consolidated still ties. Both account closes and the included ID set fail.
- If two equal and opposite operating events are duplicated, even both account balances and the transfer pair can still tie.

In the extended fixture, two real-for-the-case operating events on May 26 add +$8,000 and −$8,000. The expected gross operating inflows and outflows become $54,000 and $58,000. A bad re-export duplicates both with fresh export IDs. Gross flows now look like $62,000 and $66,000. The opening balances, closes, net change, transfer pair and threshold outcome are unchanged. Every export ID is unique. A spreadsheet check of that column alone cannot detect the duplicate.

Use the independent event manifest: in this case, the identity is bank origin, account and bank event ID. Its semantics here are one expected row per event. The faulty rows repeat B804 and B805; do not deduplicate on amount or date alone. In a real export the same reference can legitimately identify multiple split lines, so document the source’s actual event and line semantics before resolving an exception. A fail should identify both suspect and original rows, not quietly delete one copy.

The checker tests these mutants; it does not write a repaired ledger. The key distinction is between detecting an exception and authorizing its resolution. Keep both a line-level trace and a gross-flow check. They detect different symptoms of this defect, and both can be wrong if they originate from the same bad pipeline.
