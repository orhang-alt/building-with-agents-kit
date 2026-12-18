# team-ai-standard.md - approved generation envelope

Owner: <role/person>              Version: <N>     Review by: <date>
Organization policy: <link>      Repository rules: AGENTS.md
Default rule: lower-level rules may narrow these permissions, never widen them.

## Approved generation profiles (one block per profile)
Profile ID/version: <e.g. bounded-change/v1>
Approved purpose:   <tasks and risk classes this profile may perform>
Provider/deployment:<service tier, tenant or local deployment>
Model/version rule: <evaluated IDs; pinned, range, or controlled update channel>
Data allowed:       <classification(s)>     Prohibited: <classes/material>
Rights baseline:    <jurisdiction/policy/review date; terms revision; match control; clearance owner>
Tools and network:  <allowed tools, destinations, credential scope, ceilings>
Write scope:        <paths/systems>          Protected: <paths/systems>
Maximum autonomy:   <propose | write | open PR | bounded merge>
Required evidence:  <verify command, extra gates, reviewer/owner>
Capability evidence:<eval suite/version, result, date, representative failures>
Revisit when:       <model/harness/tool/rule change; incident; review/rework signal>

## Exceptions
Approver: <policy-authorized role>
Required record: <scope, rationale, owner, compensating control, expiry>
Expired exceptions fail closed; they do not become precedent.

## Records and retention
Attach the compact generation record to each affected PR or run.
Default transcript retention: <none | duration and protected location>
Retain more only for a named evaluation, incident, legal, or contractual need.
