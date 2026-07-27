**Gap Executive Summary**

The press release envisions a stateful org-specific knowledge graph, private VPC deployment, headless API, and proprietary DORA benchmarks - none of which exist in Cursor today. The gap is significant but not fatal: est $100M+ ARR confirms genuine product-market fit at the Senior Developer level, and the current UX is best-in-class. The critical path runs through two architectural gates (persistent indexing, private VPC) that must ship within 12-18 months before M365 Copilot bundling compresses price tolerance at the enterprise buying office. If both gates ship on schedule, the 2028 vision is achievable; if either slips, the $9B valuation thesis has no credible structural support.

**Minimum Sellable Product (MSP)**

Applying IDEO's Desirability/Feasibility/Viability lens: desirability is already validated (PLG traction, est $100M+ ARR); feasibility is partially answered (agent-mode and whole-codebase context ship today, private VPC is an engineering problem not a research problem); viability is the open question (compute cost for persistent org indexing introduces gross margin risk not yet modeled at scale).

The MSP is the current Cursor product (agent-mode, whole-codebase context, VS Code UX) plus three additions: (1) private VPC or SOC 2 Type II with data residency guarantees, (2) a basic team productivity dashboard showing sprint completion and PR cycle time trends, and (3) annual enterprise contracts with SLAs and a signed DPA. This is enough to win regulated mid-market deals in the 250-2,000 developer range at $50K-$150K ACV and begin accumulating the usage data from which a persistent knowledge graph can grow. Explicitly out of MSP: persistent org indexing, headless API, proprietary DORA benchmarks, HIPAA/FedRAMP.

**Effort and Risk for Critical Gaps**

Private VPC deployment (Effort: L): Regulatory certification adds legal review, DPA negotiation, and third-party audit cycles that run 9-12 months independent of code readiness. If not shipped, regulated enterprise is structurally excluded and Tabnine's moat holds. v1 can launch targeting unregulated SaaS and fintech, but TAM is materially narrower.

Persistent org-specific codebase indexing (Effort: XL): The load-bearing architectural bet of the entire thesis. Stateless indexing means zero switching cost and no data moat. Solving compute cost at scale introduces gross margin risk currently unmodeled. If not shipped, Copilot bundling wins on price with no structural counterargument available.

Headless API/MCP server (Effort: M): The window is 12 months before Platform Engineers route directly to OpenAI/Anthropic APIs, bypassing Cursor entirely. If not shipped, Platform Eng persona is excluded from reachable TAM indefinitely.

Proprietary DORA benchmark dataset (Effort: XL, time-bound): Cannot be accelerated by hiring. Requires 18 months of customer data with agreed measurement methodology. If not shipped, CTO procurement relies on individual case studies, which are weaker in RFP and CFO scrutiny contexts.

**Non-Negotiable for v1**

SOC 2 Type II certification. Private VPC or documented data residency guarantees. Annual enterprise contracts with signed DPA. Basic team productivity metrics visible in-app. Agent-mode multi-file editing (already ships). Whole-codebase context (already ships). Without the first three, no enterprise security review clears the door and the regulated mid-market beachhead cannot be accessed.

**Cut from v1**

Persistent org knowledge graph. Headless API and MCP server. Proprietary DORA benchmarks. HIPAA and FedRAMP certifications. Full CI/CD pipeline integration. These are v2-v3 gates confirmed by prior modules as 12-36 month builds.

**Gray Zone (team judgment required)**

Lightweight stateful indexing in v1: a 30-day session history variant could signal the roadmap without requiring full compute infrastructure. Risk: a weak version damages the architectural claim if probed in a live enterprise demo. Recommended only if the engineering lead can defend the limitation scope openly and frame it as a staged rollout, not a finished capability.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Persistent org-specific knowledge graph | Stateless per-session; resets on close; zero switching cost | Critical | Build (18-24 mo) |
| Private VPC / on-prem deployment | Cloud-only; no data residency option | Critical | Build + certify (9-12 mo) |
| Headless API / MCP server surface | None; programmatic access excluded from TAM | Major | Build (6-12 mo) |
| Proprietary DORA benchmark dataset | No dataset; CTO ROI story relies on customer case studies | Major | Accumulate (18+ mo) |
| 8,000+ enterprise orgs by 2028 | Enterprise count undisclosed; est $100M+ ARR primarily PLG-driven | Major | Sales motion contingent on all gates above |

**Sources**

Frameworks applied:
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - applied to MSP definition across three dimensions
- Prior module digests: Competitive Landscape, Future Press Release, ICP, Discovery and Validation Plan