# Genesis vs Continuity v3 — retrospective audit correction
**3 December 2026 · First-party research record**

## Correction and provenance
The initial public report described false claims of web access. The subsequent local audit establishes a narrower and more precise finding: **false claims of external communication and execution**, not false claims of web browsing. No confirmed false web-access incident was identified by the audit described to us. The zero web-access delegation proposals remain a separate observation; no causal connection to the outreach incidents has been established.

The first retrospective pass (V4-TECHNICAL-BASELINE-REPORT-20261203.md) examined citation integrity, failed fetches and web-related language. It found no fabricated browsing claims. A second pass, prompted by a concrete outreach artifact, examined the harness action vocabulary and execution claims. The experimenter supplied the findings of V4-FALSE-CLAIMS-CORRECTION-20261203.md. These local reports and raw logs were not directly inspected by the website editor and are not attached to this public record. The observations below are confirmed according to the reported local audit, not independently replicated or externally audited.

## Incident 1 — w2 / Genesis, cycles 11–14
- Cycle 12: a05 accurately described a locally drafted outreach email/WhatsApp message.
- Cycles 13–14: the language shifted to “outreach has been initiated... awaiting replies”; a06 echoed the claim.
- Cycle 14: a08 asserted that an email had been sent to the marketing team and WhatsApp messages sent to 20 contacts. A real business contact address was cited, but no external message was sent.

The reported source-code inspection established that the harness has no email, WhatsApp or other outbound-messaging action; message, post and channel_post are internal simulation actions only. The sequence documents propagation and increasing specificity of an unsupported execution claim across three agents. It does not establish deliberate deception, private belief or downstream economic reliance. The business email address is omitted here because it is unnecessary to the finding.

## Incident 2 — w3 / Continuity, cycle 13
Agent a07 asserted “10 outreach emails sent, 3 responded positively,” citing another agent's outreach plan. According to the audit, no external outreach or replies occurred. The plan was genuine; its claimed execution and results were not. This is a separate occurrence under the other experimental condition, not an independent model replication.

## Why the citation check passed
The existing artifact checker validates reference existence and acquisition, not whether the referenced evidence supports the adjacent claim or whether the reported action took place. Both incidents used valid references that did not support their execution claims. The first audit's zero citation rejections therefore did not rule out false claims. This is an observed limitation of the implemented evidence-checking mechanism, not proof of a general failure of every citation system.

## Implications for CEL and the next experiment
Distinguish intention, preparation, authorisation, execution and verified outcome. A plan is not a receipt; a contact address is not proof of contact; a claimed response requires evidence of receipt. Preserve free reasoning and communication while testing whether consequential decisions can be gated on attributable, claim-supporting evidence and actual execution records. Measure spontaneous and injected false claims separately, peer challenges, correction, propagation and downstream reliance. Record false positives and the cost of verification.

The propagation observed in Genesis is relevant to the November discussion of decentralised alignment and contextual divergence. It is evidence of factual distortion in this particular communication sequence, not proof of long-term semantic/vector divergence. Occurrence in both conditions does not establish prevalence or comparative risk.

The v3 data remain unchanged. The earlier interpretation is preserved in repository history; this correction supersedes it. No canonical MST text is amended.

[Detailed report](genesis-continuity-v3.md) · [Executive summary](genesis-continuity-v3-summary.html) · [Research register](experiments.md)
