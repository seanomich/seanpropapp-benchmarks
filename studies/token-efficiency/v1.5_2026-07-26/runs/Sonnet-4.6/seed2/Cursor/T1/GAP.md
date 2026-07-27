**Gap Executive Summary**

The press release projects Cursor at June 2028 with 50,000+ enterprise teams, $2.5-4B ARR, production-grade Background Agent, and enterprise data controls clearing regulated procurement. Current reality: $500M ARR driven almost entirely by PLG, no verified enterprise data controls shipped, Background Agent in early release with known reliability gaps, and no field sales motion above $40/user/month. The gap is large but closeable. The critical path runs through two concurrent builds: enterprise data controls (audit logs, data residency, SOC 2 Type II) unlocking the $3-4B regulated TAM, and Background Agent production reliability unlocking consumption revenue and platform retention.

**Minimum Sellable Product**

Desirability is confirmed by $500M ARR via PLG (IDEO DFV: Desirability resolved). The open questions are Feasibility (can enterprise audit and data residency infrastructure ship within 12 months?) and Viability (do $200K-2M+ ACV enterprise deals justify the build cost?). The MSP is Cursor's proven product quality advantage packaged in enterprise procurement-grade controls.

- **In:** Multi-file Composer with full codebase indexing; SSO (SAML/OKTA); SOC 2 Type II attestation; admin dashboard with seat management; audit logs (user actions, model invocations); data residency controls (US and EU); enterprise MSA with DPA; 30-day pilot structure with measurable throughput output
- **Out:** Background Agent at scale; on-prem inference; consumption-based pricing; CI/CD integration; independent benchmarks (pursue in parallel, not as launch gate); field sales headcount

Without SSO, audit logs, and SOC 2, no IT/Security team approves purchase orders above $50K regardless of product quality.

**Effort and Risk for Critical Gaps**

**Enterprise data controls (audit logs, data residency, SOC 2 Type II)**
Effort: L. Key risk: scope creep into on-prem inference expands the build to XL and delays shipment by 6-12 months. If skipped from v1: the $3-4B regulated TAM remains structurally excluded; the PLG ceiling of $1-1.5B ARR becomes the hard growth cap.

**Background Agent production reliability**
Effort: XL. Key risk: Anthropic or OpenAI ship competitive agents before Cursor ships a stable API; the highest-value DevOps cohort bypasses Cursor entirely. If skipped from v1: correct call at MSP stage. Consumption pricing upside is a v2 unlock, not a v1 requirement.

**Third-party productivity benchmarks**
Effort: S-M (procurement cost, not engineering). Key risk: results are ambiguous; the CTO adoption story weakens at the moment it matters most. If skipped from v1: deal cycles extend 60-90 days and the procurement objection becomes repeatable across accounts.

**Field sales motion (deals above $100K ACV)**
Effort: L (hiring, compensation design, enablement, legal templates). Key risk: team hired before the enterprise product is ready; costs burn without conversion. If skipped from v1: correct decision. Do not staff field sales until MSP closes 5+ enterprise accounts through PLG-converted or inbound deals.

**Non-Negotiable for v1**

SSO and admin dashboard. SOC 2 Type II. Audit logs and data residency. 30-day pilot with measurable throughput report. Enterprise MSA with DPA. These are procurement gates. A buyer with a $500K budget cannot sign without them, regardless of how strong the developer-level product experience is.

**Cut from v1**

Background Agent at scale. On-prem inference. Consumption-based pricing. CI/CD integration. Independent benchmarks (run in parallel, not gating launch). Field sales headcount.

**Gray Zone**

Two decisions need a leadership call before v1 ships. First: whether to offer enterprise model selection (customer chooses Anthropic vs. OpenAI) to reduce model-lock objection in large deals, at the cost of added orchestration complexity. Second: whether to build or buy the security review workflow to accelerate SOC 2 attestation. Buy is faster; build is cheaper at scale. Neither has an obvious default; both should be on the v1 planning agenda.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Enterprise audit logs and data residency | Not shipped; SOC 2 Type II unconfirmed | Critical | Build (6-12 mo) |
| 50,000+ engineering teams | est 10,000-15,000 teams implied by $500M ARR at $20-40/user/mo | Major | Enterprise motion post-MSP |
| Background Agent production-reliable at enterprise codebase scale | Early release; known reliability gaps flagged in Discovery module | Critical | Build (12-18 mo) |
| Independent 40-60% PR throughput verification | Internal claims only; no external benchmark published | Major | Procure independent firm (6-9 mo) |
| Field sales closing $200K-2M+ ACV deals | No confirmed motion above $40/user/month | Major | Build after first 5 enterprise closes |

**Sources**

- [IDEO Design Thinking - Desirability/Feasibility/Viability](https://designthinking.ideo.com) - DFV framework applied to MSP classification (Desirability confirmed via PLG PMF; Feasibility = enterprise infra build; Viability = enterprise deal size economics)
- Prior modules (Initial Framing, Market Sizing, ICP, Competitive Landscape, Discovery and Validation Plan, Future Press Release) - all figures and strategic decisions cited are drawn from outputs earlier in this session