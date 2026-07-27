**Executive Summary**

The gap between the press release vision and current product reality is substantial but manageable for SMB launch, critical for enterprise ambitions. Cursor ships an individual IDE with freemium PMF; the vision assumes full-codebase persistent context, agent APIs, and enterprise compliance by mid-2027. The missing pieces cost 18-24 months of engineering effort (compliance) or create TAM exclusions ($1.5-2B enterprise gap) until shipped. The critical path: validate organizational ROI (hiring avoidance + PR cycle reduction) with 10-15 VP Eng prospects by Q4 2026, ship team licensing and full-codebase indexing at scale by Q1 2027, and sequence enterprise compliance (SOC 2, audit logging, VPC) to open $1.5-2B TAM by late 2027. If ROI validation fails, defensibility collapses to commodity "faster coding" and unit economics compress.

**Minimum Sellable Product (MSP) for SMB Launch**

The MSP is Cursor as a team coding environment for 5-50 engineer organizations with persistent full-codebase context, measurable velocity improvements, and clear ROI on hiring efficiency. **In scope:** (1) Full codebase indexing maintained across sessions, not per-file reset; (2) 2-5 second latency on codebase queries; 80%+ accuracy on code suggestions. (3) Team licensing: $50-100/seat/year for up to 50 engineers. (4) Proven 15%+ PR cycle time reduction or 20%+ code generation accuracy in 3-5 paid pilot customers. (5) Go-to-market targeting VP Engineering in SMB/mid-market (20-50 engineers, $10-50K discretionary budget). (6) Freemium-to-paid conversion tracking; unit economics proof (CAC $1-2K, LTV $8-12K, 2-3 month payback).

**Out of scope for v1:** Enterprise compliance stack (SOC 2 Type II, audit logging, RBAC, SSO, VPC deployment, data residency), agent orchestration APIs, multi-region deployment, certified security integrations. These unlock $1.5-2B TAM but require 18-24 months and are not load-bearing for SMB traction.

**Effort and Risk for Critical Gaps**

**Full-codebase indexing at 10M+ LOC (effort: Large; risk: High)** - Current system handles file-level context; scaling to 10M-line codebases without latency degradation or accuracy loss requires 4-6 months of ML Ops and indexing architecture work. **Key risk:** Query latency breaks below 80% accuracy at scale; solution is expensive (more compute or model tuning). **If not closed:** Limit enterprise TAM to sub-1000-engineer orgs; SMB stays viable but positioning weakens vs. Copilot's "good enough" file-level.

**Agent orchestration APIs (effort: Medium; risk: Medium)** - Cursor lacks public APIs for embedding AI into CI/CD, code review bots, or internal workflows. Competitors (JetBrains, Codeium) shipping basic orchestration by 2026. **Key risk:** Agentic development becomes table stakes by 2027; Cursor positioned as IDE, not platform. **If not closed:** Still ship v1 successfully, but moat erodes 2027-2028 as agents commoditize; exit becomes acquisition-dependent vs. standalone platform.

**Enterprise compliance (effort: Extra-Large; 18-24 months; risk: Very High)** - SOC 2 Type II certification ($2-5M, 9-12 months), audit logging, RBAC, VPC deployment, legal/DPA infrastructure. Benchmarks: JetBrains took 18 months post-Series B; Copilot still lacks full compliance parity on some fronts. **Key risk:** Timeline slips 6-12 months; cost balloons if external audit required; margin pressure if compliance spend cuts into R&D. **If not closed:** $1.5-2B enterprise TAM remains unreachable until 2028-2029; company scales within SMB/mid-market only (still viable at $150-250M ARR, but limits acquisition price).

**Organizational ROI visibility (effort: Medium; risk: Medium)** - Press release claims $500K-$2M annual savings (hiring avoidance + PR velocity). No mechanism to measure or validate this for customers; VP Eng cannot justify budget without numbers. **Key risk:** Freemium conversion and team licensing adoption hit conversion rate ceiling (1-2%) if ROI unproven. **If not closed:** SMB still adopts on "faster coding" narrative alone, but sales cycle lengthens; enterprise sales impossible.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-negotiable for MSP:**
- Persistent full-codebase context (vs. file-level reset per query)
- 2-5 second latency, 80%+ code generation accuracy
- Team licensing model with clear per-seat pricing ($50-100/year)
- Proof of 15%+ PR cycle reduction in 3+ pilots
- Freemium funnel to paid conversion mechanism

**Cut from v1; defer to v2/v3:**
- SOC 2 Type II, audit logging, RBAC, SSO, VPC deployment
- Agent orchestration APIs and agentic workflows
- Multi-region deployment, data residency options
- Comprehensive governance/audit infrastructure
- Certified integrations (Okta, Slack, GitHub Apps beyond basic)

**Gray zone (team judgment call):**
- Partial SOC 2 scope (data residency only) vs full certification
- Basic audit logging (internal only) vs externally auditable trail
- Publish API documentation without production APIs

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| $500K-$2M/year savings per customer (hiring avoidance + PR velocity) | No measurement system; anecdotal user feedback only | Critical | Build ROI telemetry + validate JTBD with 10-15 VP Eng prospects by Q4 2026 |
| Full-codebase indexing at 10M+ LOC with <2s latency, 80%+ accuracy | File-level context; scaling unknown; latency unproven at enterprise LOC | Major | Pilot with 3-5 customers; benchmark architecture vs. scaling requirements; 4-6 month build window |
| Enterprise compliance (SOC 2, audit logging, RBAC, VPC) | Zero compliance investment; roadmap unprioritized | Critical | Plan 18-24 month enterprise hardening track; sequence Q2 2027 start for 2028 delivery |
| Agent orchestration APIs for CI/CD, code review, internal tools | No public API; internal-use only | Major | Publish API surface by Q1 2027; prioritize code-review bot use case first |

**Sources**

- Cursor: https://cursor.com (current product, pricing)
- GitHub Copilot: https://github.com/features/copilot (competitive benchmark)
- JetBrains AI: https://www.jetbrains.com/help/idea/ai-assistant.html (enterprise compliance timeline reference)
- SOC 2 Trust Service Criteria: https://www.aicpa.org/soc2 (compliance framework)
- Sean O'Neill, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (moat defensibility under commoditization)