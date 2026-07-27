**DIGEST — Gap Analysis**

**Core framing**
- PR claim: single queryable release-to-outcome graph (flag → blast radius → adoption → revenue as one object). Reality: 2 products, 2 data models, 2 buyers, zero fused schema. Deal at close = co-selling, not platform.
- Gap = integration/data-modeling, NOT science. Bounded.
- Critical path = ONE defensible flag-to-revenue number on real customer data. Gates: synergy re-rate vs base-hit consolidation.

**MSP (in)**: LaunchDarkly flags/progressive delivery (unchanged, eng-grade); Pendo analytics (unchanged); fused identity/event join (flag rollout → adoption per same user/account); one dashboard ("feature X under governance → Y adoption lift in segment Z"); single contract + consolidated billing; retained governance (audit, RBAC, approvals).
**MSP (out)**: full warehouse-native graph; governed agent API; revenue/expansion attribution; cross-product roadmapping; Pendo rebrand of LD dev surface.

**Effort/Risk (critical gaps)**
- Unified data join: **L**. Wrong join → false ROI, destroys trust. No join = no v1.
- Defensible flag-to-revenue #: **M** (given join). Revenue attribution CFO-contested; fallback = sell adoption-lift only.
- Eng acceptance of Pendo-branded platform: **M** (GTM/packaging). Fallback: keep LD dev surface unbranded/co-equal.
- Governed agent API: **XL**. v2/v3 moat, not table stakes.

**Non-negotiable v1**: fused join; packaged release-to-adoption dashboard; LD eng-grade delivery+rollback; governance; one contract.
**Cut v1**: warehouse-native graph; agent API; revenue attribution; cross-product roadmapping; dev-experience rebrand; APAC localization.

**Gray zone (decide)**: hard revenue # vs adoption-lift-only at launch; degree of LD brand preservation (determines eng acceptance). Resolve both against Discovery Plan cross-buyer win-rate test before pricing premium.

**IDEO lens**: desirability + feasibility reasonable; viability = open question (needs single budget owner funding both — unvalidated).

**Gap table (severity / action)**
- One queryable object — Critical / Build
- Single budget owner (CPO vs CTO split) — Critical / Validate, then internal partner
- Feature-level ROI as one governed # — Major / Build
- Eng trusts unified platform — Major / Build+GTM
- Governed agent API — Minor(v2) / Build later