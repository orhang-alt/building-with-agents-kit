# Risk register - anchored 1-5 likelihood and impact levels

Use the project’s policy matrix and its severity vetoes. Record unresolved
risks immediately. Keep the treatment owner and acceptance authority explicit.

## R-001 - <short risk title>
- Event and horizon: <what could go wrong, under what conditions, and when>
- Evidence: <observations, source, date, and uncertainty>
- Current assessment: likelihood <1-5>; impact <1-5>; rationale <why>
- Treatment: <control or response>
- Validation: <evidence that the treatment operates>
- Residual assessment: likelihood <1-5>; impact <1-5>; rationale <why>
- Risk owner: <person responsible for treatment and review>
- Policy eligibility: <eligible / not eligible; policy reference>
- Exception: <status, authority, rationale, controls, owner, expiry, record>
- Acceptance decision: <accepted / not accepted / pending, with rationale>
- Acceptance authority: <named authorized role or person>
- Decision date: <YYYY-MM-DD>
- Review trigger: <date, change, threshold, or incident>

## Example for practice

An unattended payments change could misdirect money before morning review.
Current likelihood 4 and impact 5 require treatment and escalation under
the illustrative matrix. Scope restrictions, payment tests and human merge
review limit exposure. A transaction ceiling, staged release and tested
rollback contain the consequences. Assuming these controls have been
validated, the residual coordinate is L2/I3, eligible for review.

- Risk owner: payments service lead
- Acceptance authority: designated payments risk approver
- Decision: pending, no decision date yet
- Exception: none, no expiry applies
- Review trigger: any change to the controls or the approved task boundary

A live record must link the actual tests, evidence dates and governing policy.
