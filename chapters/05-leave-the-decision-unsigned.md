# Prepare the Human Review Packet

Make the handoff answer three separate questions:

1. **What does the policy say on the evidence?** Base-case available operating cash is $100,000 against $105,000 required, a $5,000 shortfall. Recommend Hold.
2. **Is the evidence adequate for the decision?** On the base exercise the dated rows, transfer pair, identity set, account closes and gross flows reconcile. On the flawed export some checks pass, but duplicate source events and gross-flow mismatches remain. Record an evidence exception even though the numeric recommendation still reads Hold.
3. **Who may approve the next action?** A named human using the appropriate process. No test suite, parser or assistant supplies an approval signature.

A compact packet contains scope, source and control versions, included and excluded items, a calculation a second person can reproduce, exceptions and owner. Give each exception an observed value, expected value, implication and proposed next check. Stop routing for release when a required control fails or the provenance is unresolved. In this case the reviewer would need to resolve the source event issue and obtain evidence that operating availability reaches the required threshold under the same policy before reconsidering. Those are two distinct gates.

Leave reviewer name, decision, date, and authorized scope blank until a human provides them. A reviewer may accept that analysis explains the shortfall without permitting any subsequent financial action. A workflow can display “checks passed” for the synthetic cases; that says nothing about real source adequacy or approval.

Use the [verification packet assignment](../teaching/worksheet.md) to build your own trace. If you ask an agent to help, preserve your unaided result and the point where you withheld trust, then reproduce the disputed calculation without the agent.
