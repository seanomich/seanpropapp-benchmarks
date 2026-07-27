**DIGEST: Ideal Customer Profile**

**ICP Definition**
- 50+ engineers; distributed product development; feature velocity requiring safe rollouts
- Dual buying offices: CTO/VP Eng (LaunchDarkly buyer) + VP Product (Pendo buyer) — separate budget silos
- Geography: North America 60%, Western Europe 25%
- Triggers: scaling >3–4 simultaneous releases/week, post-acquisition integration, regulatory audit trail

**Core Personas (Fit Scores)**
- **VP/CTO (5)**: Infrastructure consolidation, deployment safety, audit gaps, manages 8–10 point solutions
- **Senior/Staff Engineer or Platform Lead (5)**: Daily user; safe rollouts, CI/CD integration, flag drift pain
- **VP/Director Product (5)**: Data-driven experimentation, A/B testing, adoption-engagement correlation
- **Product Analytics/Growth Engineer (4)**: Bridges analytics–feature domains; self-serve dashboards
- **DevOps/Platform Engineer (3)**: Terraform/K8s integration; influences if friction-heavy
- **Enterprise Architect/TPM (3)**: Compliance (audit trails, change logs); fintech/healthcare/gov

**Strategic Decisions & Risks**
1. **Consolidation Thesis Failure Risk**: VP Product and CTO sit in separate C-suite reports with independent budget authority. If customer overlap <15% (vs. projected 25–35%), unified platform thesis collapses → requires separate sales campaigns, distinct business cases, extended cycles.

2. **AI Agentic Threat**: Low within 12 months. Flags are developer tools, not user-facing. Monitor: multi-tenancy + multi-flag orchestration per request as emerging use case.

3. **Under-leveraged High-Value Personas**: Technical Program Managers (distributed release coordination) and Enterprise Architects (regulated verticals: fintech, healthcare, government) drive decisions but are under-represented in current sales pipelines. High-ROI prospecting for compliance-heavy verticals.