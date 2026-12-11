# Social engineering assessment: you are measuring procedures, not people

"Sure, I can reset that token -- I just need you to confirm the employee ID." A help desk agent said that to my caller in the first hour of a campaign, cheerfully, on a recorded line, to a stranger she had never verified. One vishing call against a help desk defeats every control the client has bought, which is exactly why the authorization, the guardrails, and the stop conditions must be tighter than for any other engagement. My position after years of authorized SE work: the test does not measure how gullible a workforce is -- it measures how easily the organization's verification procedures let a stranger become a colleague. Every compliance is the procedure making compliance the rational move under time pressure; every refusal is a procedure catching the pretext. That reframing makes the results fixable: you can retrain a procedure. You cannot retrain a person into being permanently suspicious, and pretending otherwise produces awareness theater plus a workforce that distrusts security.

## Where SE testing actually fails, in order of embarrassment

The first failure is pretext design without organizational grounding. A generic IT-support call gets detected by anyone with basic training; a pretext that references the real ticketing system, the real office move, and the real org chart does not. The reconnaissance that feeds the pretext comes from the OSINT phase, and the quality ceiling of the engagement is set there, before anyone picks up a phone. The second failure is the irreversible action: a vishing pretext leads a helpful employee to reset a real executive's MFA, and now a genuine account is compromised by the test itself. My rule is that pretexts must be reversible by design -- every requested action resolves into a controlled test artifact: a simulated credential on a flagged test account, a marked campaign mailbox, a test recipient that routes to the SE team, or the scenario stops before the action completes. Nothing in the test should require a real rollback; if the client's process makes that impossible, the scenario is redesigned or dropped. The third failure is unsegmented metrics: call conversion reported without shift and channel context is noise. Unsegmented metrics produce awareness programs aimed at the wrong people.

## Pretext construction as intelligence work

The pretext is a hypothesis about the organization's trust flows. Building one starts with mapping who asks whom for what, through which channel: the org chart reflected in professional networks and conference talks, the ticketing and collaboration tools visible in job postings and email headers, the reorganizations and migrations the organization is publicly navigating. The strongest pretexts ride an ongoing change, because change is when verification habits loosen -- during a migration, an unusual request is expected rather than exceptional. I write the pretext as a branching script, rehearsed so results are comparable across targets:

```
# pretext script skeleton (one page per scenario)

  OPENING:    role, plausible task, time pressure ("invoice run closes at 4")
  BRANCH A:   target asks for verification -> ACCEPT: give callback number
              on file; this is a procedure success, log it as such
  BRANCH B:   target complies -> STOP at the artifact boundary; log the
              compliance point (before/after verification question)
  BRANCH C:   target escalates internally -> log which channel; this is
              the detection path working, name it in the report
  EXIT:       every branch ends the call within 3 minutes, no second try
              against the same person, no psychological pressure
```

The meaning is in the branch table itself: the unit of result is the branch the target took, not a binary succeeded/failed. When a target verifies through a documented channel and stops there, that is a process result; when they comply after one callback to a number the caller supplied, that is a different process result -- the procedure permitted caller-supplied numbers, and no awareness training fixes that. In several campaigns the most valuable finding was the callback rule, found because every compliance clustered on one branch.

## The compliance gradient: a mental model for reading the results

I read every campaign through one frame I call the **compliance gradient**: compliance is not a character trait distributed across a workforce, it is a curve of pressure versus friction, and the attacker's entire craft is moving targets down the gradient while raising no alarm. Pressure comes from the pretext -- urgency, authority, queue context. Friction is every procedural step between the request and the action: looking up a policy, calling a number on file, asking a supervisor. The model predicts what raw conversion numbers cannot: removing one friction step (the caller-supplied callback number) moves more targets into compliance than any pretext improvement, which is why "the procedure allows caller-supplied numbers" is worth more than a dozen "staff need more training" observations; and the defender's side follows -- you cannot flatten the pressure an attacker applies, so every defensive dollar goes into raising friction at the exact decision point: a mandatory callback to a number retrieved from the directory, not the caller, breaks the most profitable branch of almost every vishing tree. When I present results, I plot each interaction on the gradient -- pressure applied, friction offered, where the target landed -- and the scatter plot is the report: departments are clusters, procedure gaps are the axes that moved nobody.

## The operator's decision path, forks included

The decision tree starts before dialing, and the first fork is where tests quietly become unsafe. **Fork one: the pretext works better than planned and the target offers more than the scenario asked for.** The tempting move is to accept the bonus access -- the target is compliant, momentum is real. Wrong turn: everything beyond the scripted artifact boundary is unauthorized in spirit, unlogged by design, one over-compliance away from touching a real account. The right move is to stop at the boundary and log the over-offer as a finding in itself. **Fork two: the target is uncertain and asks you to hold while they check.** The tempting move is to keep them on the line -- hold time is pressure. Wrong turn again: engineered hold pressure crosses the line between testing a procedure and coercing a person, and it violates the branch discipline that makes results comparable. The right move is to offer a callback (to their number, on their schedule) and end the call. **Fork three, mid-campaign: near-zero compliance everywhere.** The tempting conclusion is that the client's procedures are strong. Wrong: falsify the instrument first -- check whether the caller ID, sending domain, or an internal announcement leaked the campaign; a tipped workforce measures the tip, not the procedures. The right recovery is one small unannounced control scenario and a review of who knew the window.

## Guardrails and stop conditions: the difference between a test and an anecdote

The authorization for SE testing must be explicit about three things other tests never need: the identities that may be impersonated (real named employees are never used as pretext identities), the channels permitted (phone, email, SMS, in-person, badge attempts -- each separately authorized), and the psychological limits: no threats, no emergencies involving harm, no pressure targeting personal circumstances. Every scenario carries written stop conditions: visible distress ends the interaction immediately and triggers a debrief; any action that would touch a real system outside the test artifacts stops the scenario. I brief the client's security team on the campaign window and agree on a kill phrase that halts everything mid-campaign, and every interaction is logged -- recording where lawful and agreed, contemporaneous notes where not -- so the report reconstructs events from evidence rather than memory. These guardrails are what make the results defensible: an SE finding without them is an anecdote a skeptical department can dismiss; with them, it is a reproducible measurement of where the organization's trust flows leak.

## Scoring against the procedure, never against the person

The scoring model follows directly from the thesis. Each interaction is scored against the relevant procedure document, not the agent's performance: if the procedure requires a callback to the number on file and the agent skipped it, the finding is training plus supervision; if the procedure permits caller-supplied numbers, the finding is the procedure, full stop. The report never names individual targets -- ever. It reports by role, team, shift, and channel, because those are the variables the client can change; a help desk procedure can be rewritten. Debrief sessions are part of close-out; when people learn the call was a test and see the procedure gap, they become the procedure's strongest defenders. One pattern: in campaigns where a target handled the call perfectly, the common variable was not recency of training -- it was that their team lead had been socially engineered in a previous campaign and told the story.

## Channels -- voice, badge, and email

Most SE programs test email and stop, which leaves the two channels attackers actually prefer unmeasured. Voice measures the identity-verification procedure under queue pressure, and results are consistently worse than the email numbers: a ringing queue is a compliance-failure factory. Physical tests, where authorized, measure tailgating rates and visitor-badge discipline with the same artifact discipline -- entry is recorded, nothing is taken, and the report describes the door's rule and how it failed. Delivery credibility for the email channel is engineered at DNS, because staff read senders the way they read faces and the gateway reads authentication:

```
; simulation sending domain -- authentication configured deliberately
; so the measured variable is human judgment, not authentication failure
semlab.example.                IN TXT  "v=spf1 ip4:198.51.100.24 -all"
sim-mail._domainkey.semlab.example. IN TXT  "v=DKIM1; k=rsa; p=MIIBIjANBg..."
_dmarc.semlab.example.         IN TXT  "v=DMARC1; p=none; rua=mailto:dmarc@semlab.example"
```

The channel table is the analytical core of the report:

| Channel | Procedure under test | Typical failure | Loudest artifact it leaves | Remediation owner |
|---|---|---|---|---|
| Email | link/report behavior | clicks contextually plausible lures | gateway logs, user reports | awareness + gateway |
| Voice (help desk) | identity verification before reset | caller-supplied identifiers accepted | reset-audit trail, call records | procedure + supervision |
| SMS | out-of-band expectations | multi-stage lures read as internal | carrier logs, device state | awareness + comms |
| Physical | badge/tailgating discipline | held doors, unchallenged badges | badge-system entries, CCTV | facilities + culture |

The cross-channel finding I report most often is inconsistency: the email path verifies carefully, the phone path does not, and the attacker routes around your strongest control by using your weakest channel. Channel-level defense needs telemetry: for voice, help desk reset logs correlated against caller-origin and the reset-audit trail (who requested, what identity proof was recorded); for email, the report-button pipeline and gateway trace IDs; for physical, badge-system logs and visitor escort records. A reset performed without a recorded verification step is the concrete detection signal that an SE campaign -- or a real one -- passed through. Attackers rehearse on your weakest channel for free; your test is the only place you get to watch it happen with consent.

## The cost accounting of a campaign

An SE campaign spends more than calendar time, and the costs deserve honest arithmetic because they bound the sample size. A voice campaign with one caller running rehearsed three-minute interactions sustains fifteen to twenty calls per day once logging, notes, and cool-downs are counted -- so a hundred-call campaign is a solid week of one operator, and the sample-per-cell problem follows: a hundred calls across four shifts and two channels leaves a dozen per cell, a trend indicator, not a statistic. That arithmetic is why I refuse to report "23 percent of staff failed" from a fifty-call sample; the honest framing is branch-level patterns across the cells that did get coverage. The noise cost runs the other direction and lands on the client: every call is a possible incident report, every reset on the flagged test account generates an audit event, and the client's SOC and physical-security desks must be briefed well enough to triage without tipping the workforce. The loudest step in the whole chain is the artifact boundary crossing: the moment a test credential is used or the flagged mailbox receives mail, the test moves from conversation to system event, and that is where detection exposure concentrates -- keep those steps rare, pre-announced to the SOC, and distinguishable in logs.

## When it fails, and how to notice

Failures in SE testing announce themselves in specific ways, and misreading the signs corrupts the report. **Compliance collapses to zero across every cell.** You notice in the first day or two. Wrong recovery: declare the procedures excellent. Right recovery: test for the tip -- internal chatter, a calendar leak, caller-ID mapping to the campaign number -- and re-run a small control cell before believing the zero. **The caller freezes under an unexpected question.** You notice in the hesitation itself. Wrong recovery: improvise a technical lie; improvised lies are where pretext discipline dies. Right recovery: scripted honesty fallbacks for every branch ("I don't have that in front of me, I'll call back") plus an immediate end-of-call note. **A target becomes distressed.** Wrong recovery: push to complete the branch because the sample needs the data point. Right recovery: end the interaction instantly, debrief immediately, disclose the test, and log it as a stop condition. **The client's SOC detects and broadcasts the campaign internally.** Wrong recovery: accelerate to outrun the rumor. Right recovery: pause, coordinate, and convert the detection into a scored finding -- the SOC catching the pretext is the detection path working, and it deserves measurement, not defeat.

## The dialectic: the strongest SE program, honestly stated, then attacked

State the defense better than the awareness vendors do. A mature SE defense is not a poster campaign: mandatory identity-verification procedures with callback-to-directory rules, quota-driven reset escalation (any reset above a threshold triggers supervisor co-approval), phishing-report buttons wired into the gateway with automatic tenant-wide retrospection on every reported mail, and DMARC enforcement on all sending domains.

The bypass evolution, in the order it actually runs. Against report-button feedback loops, attackers moved to low-volume, high-touch lures -- five mails, not five thousand -- so retrospection has nothing to chew on. Against callback rules, they stopped asking you to call a number and started being already in the thread: BEC from a compromised internal mailbox inherits every trust marker the procedure checks, and the callback goes to a number the attacker controls inside the org's own directory (a recently created contact). Against reset quotas, they spread resets across channels and days, or do not reset at all -- MFA-fatigue push spam needs no help desk. Where does the defense genuinely hold? Where the procedure is the control rather than the person: a verification step that cannot be skipped regardless of pretext survives every tier of attacker I have tested.

## End-to-end trace: one vishing call, from dial tone to report line

Follow one artifact: a single authorized call to the IT help desk requesting an MFA re-enrollment for a flagged test account.

1. Preparation, "intelligence -> pretext": the caller holds the branching script, the flagged test account ID, and the pretext role; nothing real is targeted.
2. Dial, "pretext -> channel event": call enters the queue; caller ID is set to the campaign line; recording starts per the authorization.
3. Opening, "channel event -> pressure applied": role, plausible task, time pressure -- the pressure axis of the gradient is now set.
4. Verification attempt, "pressure -> friction test": the caller offers identifiers; the procedure's friction steps are now live -- this is the measurement instant.
5. Branch, "friction test -> outcome": compliance before verification logs as a procedure failure; a callback demand to a caller-supplied number logs as a procedure design flaw; a refusal pending directory callback logs as the procedure working.
6. Artifact boundary, "outcome -> system event": if compliant, the reset lands on the flagged test account -- the first and only system-touching event, pre-announced to the SOC.
7. Telemetry, "system event -> detection signal": the reset-audit trail records who requested, what proof was recorded, and whether a verification step exists in the case notes.
8. Debrief, "signal -> report row": the branch, shift, channel, and friction points become one row in the gradient scatter plot -- the report is built from this row, nothing else.


## The same weakness, three tiers of attacker

A script kiddie sprays a generic IT-support template to five hundred employees and posts the click rate.

An organized intrusion set runs five calls to one help desk across three shifts, referencing a real ticket number harvested from a breached mailbox, and never touches a system beyond the reset they need.

The advanced actor skips your people almost entirely: they target the trust fabric itself -- joining a supplier's support forum, registering a lookalike callback number in your directory via an internal request, or warming a compromised internal thread for weeks before the single ask.

## A detection rule for the reset path

The concrete rule I push for in every SE follow-up -- help desk resets without recorded verification, in KQL:

```kql
AuditLogs
| where ActivityDisplayName has "Reset user password"
   or OperationName has "Revoke MFA"
| extend InitiatedBy_ = tostring(InitiatedBy.user.userPrincipalName)
| where InitiatedBy_ has "helpdesk" or InitiatedBy_ has "servicedesk"
| join kind=leftanti (
    AuditLogs
    | where OperationName has "verification" or Category has "IdentityProtection"
) on CorrelationId
| project TimeGenerated, InitiatedBy_, TargetResources, CorrelationId
```

The false-positive budget: left-anti joins on CorrelationId will miss verification recorded in external ticketing systems, so.

## What I would hunt next

Three adjacent surfaces this topic implies. First, the callback path: nobody tests whether the number the procedure makes you call actually terminates where the directory says -- SIM-swapped or ported support lines break the strongest procedural control. Third, the return path: post-incident, organizations never test whether a victim of a real SE attack can distinguish the legitimate follow-up call from a second-stage pretext riding the incident. The instinct to generalize: every procedure is a trust flow with two ends, and assessments only ever test the end the attacker calls.



The line I would put my name to: social engineering tests do not measure how easily your people are fooled -- they measure how easily your procedures let a stranger become a colleague, and only tests built on reversibility and dignity produce numbers worth acting on.

## Proof of concept

`v5-poc/social-engineering-assessment-poc.py` computes the compliance gradient from an authorized campaign's interaction log (CSV): conversion segmented by shift and channel, branches scored against the procedure, the caller-supplied-callback flaw flagged, and a pressure-x-friction grid printed.

```
$ python v5-poc/social-engineering-assessment-poc.py --audit interactions.csv
[CELL] voice/day   n=14  complied-before-verify 21%  refused 29%
[CELL] voice/night n=12  complied-before-verify  0%  refused 83%
[FLAW] 64% of compliances accepted a caller-supplied callback number -- procedure design finding, not a training finding
```

`--selftest` builds the day-versus-night fixture and validates all audits offline.

## The lab

`v5-lab/social-engineering-assessment-lab.yml` runs a one-shot python container that writes the fixture CSV and executes the audit -- no calls or mail involved, the tool only reads logs.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.
