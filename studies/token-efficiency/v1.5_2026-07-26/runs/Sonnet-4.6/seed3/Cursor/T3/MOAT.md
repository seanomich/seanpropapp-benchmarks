Hamilton Helmer's 7 Powers identifies seven sources of durable competitive advantage enabling businesses to sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Overall Defensibility Read**

Cursor has one Power at 3 or above: Counter-Positioning. Its AI-native architecture forces Microsoft to rebuild VS Code from scratch rather than extend Copilot, a genuine but time-bounded structural advantage. Six of seven Powers score 2 or below. At a $9.25B valuation, one moderate and weakening Power is an uncomfortable ratio that the enterprise execution roadmap must correct within 18-24 months.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Counter-Positioning | **3** | ↓ | Microsoft must rebuild VS Code from scratch to match Cursor's architecture, not extend Copilot. Prior modules confirm Copilot failed multi-file tasks Composer handles. But Microsoft's $13B+ OpenAI investment and VS Code installed base make this a time-limited window, not a durable moat. |
| Branding | **2** | ↑ | $200M+ ARR in under three years signals genuine developer affinity. Engineering Managers endorse Cursor as the credible Copilot alternative. Not yet an enterprise trust brand; CISO gate remains uncleared per ICP and Gap Analysis modules. |
| Network Effects | **2** | ↑ | No direct network effects today. MCP ecosystem creates early developer pull. Background Agents and a stable MCP SDK with SLA could generate weak cross-client data effects in 12-24 months. Not a current advantage. |
| Scale Economics | **2** | → | PLG flywheel reduces CAC per seat. No structural cost advantage from scale: Cursor does not own models; inference cost per session scales linearly. Microsoft and AWS have 100x the infrastructure scale at lower unit economics. |
| Switching Costs | **2** | → | Individual: near-zero (switch editor in hours). Team: moderate with embedded billing and workflow. Enterprise: higher post-procurement, but enterprise adoption is nascent. Gap Analysis confirmed enterprise sales motion as the most underestimated gap, limiting switching cost accumulation. |
| Cornered Resource | **1** | → | No proprietary models, exclusive data asset, or regulatory license. Model providers (Anthropic, OpenAI) are building directly competing products (Claude Code). No exclusivity disclosed per Initial Framing. |
| Process Power | **1** | → | SOC 2 Type II unconfirmed as of mid-2025. Enterprise customer success underdeveloped. FedRAMP not in progress. Compliance process maturity is the gateway to enterprise ARR; without it, Process Power is structurally absent. |

**PART B - DIY and Agentic Replication Risks**

| Capability | DIY Risk (Team+AI / Agents Only) | Time vs. Cursor | What They'd Miss |
|---|---|---|---|
| Multi-file orchestration (Composer) | Medium / Low | 6-12 months, moderate quality | Full-repo RAG, accumulated UX, three years of failure-mode handling |
| AI chat in editor | High / High | 2-4 weeks, near-equivalent | Nothing critical; commodity today |
| Context-aware autocomplete | High / High | 2-4 weeks, equivalent | Nothing; pure commodity |
| MCP programmatic access | Medium / Medium | 3-6 months, partial quality | Stable SDK, enterprise SLA, partner integrations |
| Enterprise security/compliance | Low / Low | 12-24 months | SOC 2 audit trail, legal accountability, CISO-approved vendor SLA |

**CIO Pitch: "My team could build this in 3 months with Cursor and Claude. Why pay an annual subscription?"**

Your team can assemble a working chat-in-editor prototype in three months. What you will not have is reliable multi-file orchestration across a 500K-line codebase: Composer represents three years of failure-mode handling, prompt engineering, and UX refinement that your team will spend months discovering the hard way. Every sprint rebuilding commodity developer tooling is a sprint off your actual product roadmap. The real build cost is not development; it is the ongoing maintenance, model version upgrades, and the 2-3 engineers who never fully return to product work (see [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/)).

Vendor accountability cannot be built in three months. Cursor provides a SOC 2 audit trail, a vendor SLA your CISO can sign, and a support escalation path at 2am. When an internal tool halts a release at a critical moment, "we built it ourselves" does not pass a security audit or satisfy your board. That accountability infrastructure takes years to institutionalize, not quarters.

The final risk is timing. Cursor compounds on three years of iteration while you start at zero. By the time your internal build reaches Composer-equivalent quality, Background Agents will have reset the competitive standard and the target will have moved again.

**PART C - Riskiest Assumptions**

**Assumption 1: Composer's multi-file edge persists 12-18 months**
What must be true: Microsoft does not ship credible multi-file Copilot Workspace capability within 12 months. Given Microsoft's $13B+ OpenAI investment and Copilot Workspace beta already in market, this window is fragile. Prior modules flagged this as the number-one moat risk, to be tracked quarterly. Confidence: Low.

**Assumption 2: Enterprise compliance and GTM close within 18 months**
What must be true: SOC 2 Type II ships within six months; VPC deployment is confirmed for regulated sectors; enterprise GTM motion (AEs, SEs, legal templates) reaches productivity within 12-18 months. Gap Analysis rated enterprise GTM at XL effort, the most underestimated gap in the entire roadmap. One audit delay or a key hire miss collapses the ARR expansion thesis that justifies the $9.25B valuation. Confidence: Medium, with high execution risk.

**Assumption 3: Gross margin exceeds 70% at scale**
What must be true: Inference cost per session declines as model providers compete; Background Agents do not blow out per-seat economics at the Business tier; Cursor negotiates preferred pricing before contract renegotiations with Anthropic and OpenAI. This was the central investor unknown in every prior module. If gross margin lands at 55-65%, the infrastructure-tier exit multiple collapses. Confidence: Unknown; must resolve before Series D or PE exit process.

**Credibility Assessment**
Cursor's PLG execution is exceptional: $200M+ ARR in under three years from a standing start is a credible signal of product-market fit at the individual and team tier. Product engineering credibility is high. The gap is enterprise go-to-market, compliance infrastructure, and operational scale-up, disciplines the founding team has not yet publicly demonstrated. The 18-24 month execution window requires Cursor to become a different company operationally, not just a better product company. That transition is the primary risk investors should track.

**Sources**

- [Hamilton Helmer - 7 Powers](https://7powers.com/) - Framework and calibration for all seven Power scores
- [Sean O'Neill - Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - Build-vs-buy analysis applied to CIO objection handling
- [Sean O'Neill - When Code Gets Cheap](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and moat disruption framing informing Counter-Positioning trend direction and Value Stack layer analysis
- Prior modules (Company Context, Competitive Landscape, Value Stack, Gap Analysis, ICP, JTBD) - Evidence basis for all Power scores, replication risk assessments, and riskiest assumptions