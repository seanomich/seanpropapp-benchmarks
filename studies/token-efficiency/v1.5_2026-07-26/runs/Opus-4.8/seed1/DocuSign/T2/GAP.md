**Gap Executive Summary**

The June 2028 press release promises 50,000 companies moving agreements from "weeks to days" through a negotiation-to-signature spine and an agent-addressable system-of-record. Today DocuSign owns the signature event and a recently acquired AI-CLM/negotiation capability (Lexion, Iris) but has not proven upstream credibility, has no public agentic negotiation API, and no validated base cross-sell attach rate. The gap is moderate-to-large but mostly executional and commercial rather than technological: the redline-to-signature MVP is buildable on existing assets in 12-18 months; the agent-transacting endgame is a genuine 2-3 year, uncertain stretch. Critical path runs through one proof point: a measurable cycle-time reduction in the existing base, sold into the budget DocuSign already occupies.

**Minimum Sellable Product (MSP)**

The minimum a mid-market revenue/legal team would actually pay for: a standard-contract negotiation flow that lives inside the DocuSign relationship and lands directly on the existing signature event. In scope: Lexion/Iris-powered first-pass redline and clause deviation flagging against a customer playbook; track-changes negotiation with the counterparty; status visibility for RevOps; and one-click transition from agreed redline to an executed, auditable DocuSign envelope, with cycle-time instrumentation (days-to-signature, deals-stuck-in-legal) baked in so the buyer can see the metric the pitch promises. Out of scope for MSP: best-in-class drafting/generation (we do not compete with Spellbook/Copilot), deep ERP/procurement integration (Icertis territory), autonomous agent negotiation, and broad third-party API/MCP endpoints. The MSP wins on continuity and trusted execution, not redline cleverness.

**Effort and Risk for Critical Gaps**

**1. Upstream credibility as a negotiation vendor (not just signing).** Effort: L (GTM, proof, references more than engineering). Key risk: buyers default to incumbent CLM perception and treat DocuSign as "the signing button," capping attach. If unclosed: v1 still launchable into the friendliest base accounts, but SOM compresses toward the low end.

**2. Validated cross-sell attach / cycle-time proof.** Effort: M. Key risk: attach conversion is unmodeled; without 2-3 instrumented pilots showing 30%+ cycle-time cuts, the entire re-rating thesis is unproven. If unclosed: cannot launch a credible v1. This is the non-negotiable gate.

**3. Negotiation-to-signature workflow continuity engineering.** Effort: M (assets exist post-Lexion; integration and reliability are the work). Key risk: handoff seams between Iris redline and envelope execution leak the exact value being sold. If unclosed: no MSP.

**4. Agent-addressable negotiation APIs / MCP endpoints.** Effort: XL. Key risk: shipping late lets Microsoft or Ironclad set the standard; shipping immature invites security/liability scrutiny. If unclosed: v1 is still fully credible. This is the moat for v2-v3, not a launch requirement.

**5. Sales-versus-legal persona tension (one Workspace, two jobs).** Effort: M (configuration and change management). Key risk: a GC veto on AI-suggested redlines stalls adoption even where RevOps demand exists. If unclosed: launchable, but land RevOps-first and treat legal controls as configurable guardrails.

**Non-Negotiable for v1**

Redline-to-signature continuity on the existing envelope spine; playbook-based deviation flagging; cycle-time instrumentation tied to the promised metric; legally admissible audit trail (already owned); and at least two reference pilots with hard cycle-time data. Without these, no buyer pays and no thesis holds.

**Cut from v1 (defer to v2/v3)**

Agent-addressable APIs/MCP endpoints; autonomous/machine-to-machine negotiation; best-in-class generative drafting; deep ERP/procurement integration; cross-customer clause benchmarking. All are nice-to-have for the "50,000 companies / agent system-of-record" vision but not required for first revenue.

**Gray Zone (flag for discussion)**

(a) How much negotiation API surface to expose at launch: enough to signal direction to RevOps developers without a full programmable platform. (b) Pricing model: per-agreement plus AI usage versus simple seat add-on; the Copilot $30/seat reference price constrains willingness-to-pay. (c) Geographic scope: US base first, or parallel UK/EMEA: do not assume US pilot results transfer.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| Negotiation-to-signature continuity, "weeks to days" | Signature owned; Lexion/Iris in-house but seams between redline and execution unproven | Critical | Build |
| 50,000 companies / proven base attach | Attach rate unmodeled; no validated cycle-time proof | Critical | Build (validate) |
| Agent-addressable system-of-record (external agents transact) | No public negotiation APIs/MCP endpoints | Major | Build (v2) |
| Credible upstream vs Ironclad/Icertis | Perceived as signing layer; no win-rate evidence | Major | Build/Partner |

**Sources**
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - gap and risk framing across desirability, feasibility, viability
- [Amazon Working Backwards](https://www.aboutamazon.com/news/workplace/working-backwards) - press-release-to-reality gap method
- [DocuSign Lexion acquisition / IAM newsroom](https://www.docusign.com/newsroom) - current-state capability baseline