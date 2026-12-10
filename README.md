# Social engineering assessment: you are measuring procedures, not people

"Sure, I can reset that token -- I just need you to confirm the employee ID." A help desk agent said that to my caller in the first hour of a campaign, cheerfully, on a recorded line, to a stranger she had never verified. One vishing call against a help desk defeats every control the client has bought, which is exactly why the authorization, the guardrails, and the stop conditions must be tighter than for any other engagement. My position after years of authorized SE work: the test does not measure how gullible a workforce is -- it measures how easily the organization's verification procedures let a stranger become a colleague. Every target who complies does so because the procedure made compliance the rational move under time pressure, and every target who refuses does so because a procedure caught the pretext. That reframing is not just ethics; it is what makes the results fixable, because you can retrain a procedure. You cannot retrain a person into being permanently suspicious, and pretending otherwise produces awareness theater plus a workforce that distrusts security.

## Where SE testing actually fails, in order of embarrassment

The first failure is pretext design without organizational grounding. A generic IT-support call gets detected by anyone with basic training; a pretext that references the real ticketing system, the real office move, and the real org chart does not. The reconnaissance that feeds the pretext comes from the OSINT phase, and the quality ceiling of the whole engagement is set there, before anyone picks up a phone. The second failure is the irreversible action. The classic disaster: a vishing pretext leads a helpful employee to reset a real executive's MFA, and now a genuine account is compromised by the test itself. My rule is that pretexts must be reversible by design -- every requested action resolves into a controlled test artifact: a simulated credential on a flagged test account, a marked campaign mailbox, a test recipient that routes to the SE team, or the scenario stops before the action completes. Nothing in the test should ever require a real rollback. If the client's process makes that impossible, the scenario is redesigned or dropped. The third failure is unsegmented metrics: call conversion rates reported without time-of-day, shift, and channel context are noise. I once watched the same help desk give roughly twenty percent call conversion on day shifts and near-zero on nights -- not because night staff are better, but because the night queue routes differently and the day queue shares a desk with a task backlog. Who was the metrics actually measuring there? Metrics without segmentation produce awareness programs aimed at the wrong people.

## Pretext construction as intelligence work

A pretext is a hypothesis about the organization's trust flows. Building one starts with mapping who asks whom for what, through which channel: the org chart as reflected in professional networks and conference talks, the ticketing and collaboration tools visible in job postings and email headers, the reorganizations, office moves, and migrations the organization is publicly navigating. The strongest pretexts ride an ongoing change, because change is when verification habits loosen -- during a migration, an unusual request is expected rather than exceptional. I write the pretext as a branching script, and I make the callers rehearse it so results are comparable across targets:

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

The meaning is in the branch table itself: the unit of result is the branch the target took, not a binary succeeded/failed. When a target verifies through a documented channel and stops there, that is a process result; when they comply after one callback to a number the caller supplied, that is a different process result -- the procedure permitted caller-supplied numbers, and no amount of awareness training fixes that. In several campaigns the single most valuable finding was the callback rule, found because every compliance clustered on one branch.

## Guardrails and stop conditions: the difference between a test and an anecdote

The authorization for SE testing must be explicit about three things other tests never need: the identities that may be impersonated (real named employees are never used as pretext identities), the channels permitted (phone, email, SMS, in-person, badge attempts -- each separately authorized), and the psychological limits: no threats, no emergencies involving harm, no pressure targeting personal circumstances. Every scenario carries written stop conditions: visible distress ends the interaction immediately and triggers a debrief; any action that would touch a real system outside the test artifacts stops the scenario. I brief the client's security team on the campaign window and agree on a kill phrase that halts everything mid-campaign. Every interaction is logged -- recording where lawful and agreed, contemporaneous notes where not -- so the report reconstructs events from evidence rather than memory. And these guardrails are precisely what make the results defensible: an SE finding reported without them is an anecdote a skeptical department can dismiss; with them, it is a reproducible measurement of where the organization's trust flows leak, and the department's own leadership signed the measurement design.

## Scoring against the procedure, never against the person

The scoring model follows directly from the thesis. Each interaction is scored against the relevant procedure document, not the agent's performance: if the procedure requires a callback to the number on file and the agent skipped it, the finding is training plus supervision; if the procedure permits caller-supplied numbers, the finding is the procedure, full stop. The report never names individual targets -- ever. It reports by role, team, shift, and channel, because those are the variables the client can change; a person cannot be un-phished, but a help desk procedure can be rewritten. Each finding pairs the observed behavior with the specific procedural gap that made compliance rational: the help desk that resets MFA on caller-known employee ID alone has an identity-verification gap, and the call is merely its proof. Debrief sessions with the teams involved are part of close-out; when people learn the call was a test and see the procedure gap, they become the procedure's strongest defenders. One pattern I keep honest here: in the campaigns where a target handled the call perfectly, the common variable was not recency of training -- it was that their team lead had been socially engineered in a previous campaign and told the story. One told story outperformed the e-learning library.

## Channels -- voice, badge, and email

Most SE programs test email and stop, which leaves the two channels attackers actually prefer unmeasured. Voice measures the identity-verification procedure under queue pressure, and results are consistently worse than the email numbers: a ringing queue is a compliance-failure factory, because urgency and queue length together push the agent toward the path of least verification. Physical tests, where authorized, measure tailgating rates and visitor-badge discipline with the same artifact discipline -- entry is recorded, nothing is taken, and the report describes the door's rule and how it failed. Delivery credibility for the email channel is engineered at DNS, because staff read senders the way they read faces and the gateway reads authentication:

```
; simulation sending domain -- authentication configured deliberately
; so the measured variable is human judgment, not authentication failure
semlab.example.                IN TXT  "v=spf1 ip4:198.51.100.24 -all"
sim-mail._domainkey.semlab.example. IN TXT  "v=DKIM1; k=rsa; p=MIIBIjANBg..."
_dmarc.semlab.example.         IN TXT  "v=DMARC1; p=none; rua=mailto:dmarc@semlab.example"
```

The channel table is the analytical core of the report:

| Channel | Procedure under test | Typical failure | Remediation owner |
|---|---|---|---|
| Email | link/report behavior | clicks contextually plausible lures | awareness + gateway |
| Voice (help desk) | identity verification before reset | caller-supplied identifiers accepted | procedure + supervision |
| SMS | out-of-band expectations | multi-stage lures read as internal | awareness + comms |
| Physical | badge/tailgating discipline | held doors, unchallenged badges | facilities + culture |

The cross-channel finding I report most often is inconsistency: the email path verifies carefully, the phone path does not, and the attacker routes around your strongest control by using your weakest channel. Channel-level defense therefore needs telemetry: for voice, help desk reset logs correlated against caller-origin and the reset-audit trail (who requested, what identity proof was recorded); for email, the report-button pipeline and gateway trace IDs; for physical, badge-system logs and visitor escort records. A reset performed without a recorded verification step is the concrete detection signal that an SE campaign -- or a real one -- passed through. The asymmetry worth stating to executives: attackers rehearse on your weakest channel for free, and your test is the only place you get to watch it happen with consent.

The line I would put my name to: social engineering tests do not measure how easily your people are fooled -- they measure how easily your procedures let a stranger become a colleague, and only tests built on reversibility and dignity produce numbers worth acting on.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.
