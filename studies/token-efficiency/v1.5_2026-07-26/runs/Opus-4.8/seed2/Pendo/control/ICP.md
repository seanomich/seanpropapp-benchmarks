**ICP Definition**

**Target organization:** Software-producing enterprises and scaled mid-market companies (est 500–10,000 employees) with dedicated product and engineering orgs, already buying multiple SaaS development tools. Maturity: past product-market fit, running continuous delivery, with both a PM function and a platform/DevEx engineering team. Geography: North America and Europe (where both vendors have direct sales coverage), per the SAM boundary from the prior module.

**Trigger events:** A re-platforming or PLG (product-led growth) push; consolidation mandate to cut tool sprawl and renewal costs; a CTO/CPO joint initiative to tie shipping decisions to product outcomes; failed or risky feature rollout that exposes the gap between "we shipped it" and "did it work."

**Budget holder:** Today these are two budgets. Pendo's is the CPO/VP Product (analytics, adoption). LaunchDarkly's is the CTO/VP Engineering or Platform lead (delivery, risk). The deal's core unverified bet is that a single buying office (CPO + CTO jointly, or a unified "product development platform" line) approves both. Treat as hypothesis, not fact.

**Personas Table**

| Persona (Role, Influence H/M/L) | Key Jobs & Pain Points | Pendo Fit (1–5) |
|---|---|---|
| VP/Director Product Management (H) | Prioritize roadmap, prove feature impact, drive adoption; pain: ships blind to outcomes, no link between release and metric | 5 - core Pendo buyer, owns the measure/learn layer |
| CTO / VP Engineering or Platform Eng (H) | De-risk releases, control rollout, reduce incidents; pain: no safe progressive delivery, rollback fear | 4 - core LaunchDarkly buyer; new persona for Pendo, the key cross-sell bridge |
| Head of Growth / Experimentation (M) | Run A/B tests, tie experiments to revenue; pain: experimentation split across flags and analytics tools | 4 - the connective use case both products chase; strong if unified |
| Procurement / IT Vendor Management (M) | Consolidate spend, rationalize renewals; pain: overlapping tools, seat sprawl | 3 - influences the consolidation thesis but does not use the product |
| Developer / Integration Engineer (Agentic) (M) | Wire flags, SDKs, APIs into CI/CD and AI-assisted pipelines; pain: brittle integrations, manual targeting | 4 - LaunchDarkly's daily user; programmatic surface critical to retention |
| CFO / Finance Sponsor (M) | Fund the consolidated platform, justify ROI; pain: justifying two overlapping line items | 2 - approves spend, does not engage with product value directly |

**Agentic Tool Builder (12-month relevance):** Moderate-to-high and rising. LaunchDarkly's API/SDK surface is already where flags meet CI/CD; within 12 months, AI coding agents will programmatically create, target, and retire flags as part of automated release loops. The combined entity's defensibility partly depends on becoming the control plane agents call, not the UI humans click. Pendo's analytics, by contrast, are still PM-UI-centric, a relative weakness to address.

**Who Are We Missing?**

The thesis assumes the PM and the engineer share an account and a budget; if cross-persona access is low (the prior module's buyer-bridge risk), the ICP is two disconnected ICPs, not one. Overlooked segments: (1) the Platform Engineering / DevEx team as an independent budget center increasingly buying its own tooling stack, distinct from the CTO; (2) Data/ML teams running experimentation who may already standardize on Statsig or Amplitude, contesting the convergence story; (3) the CISO, since feature management touches release risk and compliance. Internal resistance risk: engineers may reject a tool perceived as "PM software," blocking adoption even where product demand exists.

Sources
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done — basis for PM vs. developer job separation and the dual-buyer risk.
- Persona budget prioritization derived from TAM segments in the prior Market Sizing module (enterprise product orgs and engineering/feature-management segments); ARR and account-overlap figures remain unverified estimates.