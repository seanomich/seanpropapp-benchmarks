# DIGEST: Gap Analysis

**Core Decisions**

**MSP Definition:** Salesforce-native contract AI, $40–60K, 500–1000 contracts/year, 60-day deployment.  
**v1 In-scope:** Salesforce connector | AI redlines + confidence scores | margin/cost flagging | GC approval workflow | SOC 2 II  
**v1 Out-of-scope:** Coupa/Ariba | portfolio dashboard | benchmarking | external counsel coordination

**Launch Feasibility**
- ✗ Salesforce connector: **Non-negotiable.** Point integrations insufficient; 3–4 mo native build required.
- ✗ 3-persona co-sponsor validation: **Non-negotiable.** CPO adoption lags legal 30–50% historically; legal-only mode risks 40%+ churn. Must pilot CPO+GC+negotiator trio.
- ✓ Procurement AI: **Can defer.** If positioned Salesforce-first (sales contracts 50%+ of TAM). Phase 2 post-validation. Otherwise TAM collapses to $1–1.5B.
- ✓ LLM fine-tuning: **Partial.** Ship third-party LLM, tag advice "for review only," begin customer training post-launch. Accept 6–9 month credibility debt.
- ✓ Counsel risk strategy: **Can defer** if early pilots target GC-independent adopters; narrows beachhead.

**Critical Gaps & Impact**

| Gap | Effort | Risk | TAM/Adoption Impact |
|---|---|---|---|
| Procurement domain AI (margin, benchmarking, cost drivers) | 6–12 mo | High | TAM → $1–1.5B; CPO adoption <20% |
| Proprietary LLM / customer data moat | 3–6 mo | High | Hallucinations erode credibility; switching cost <$100K |
| External counsel political constraints | 2–3 mo | High | GC rollout blocks Y2; TAM –50% |

**Timeline Trade-off**  
**12–15 mo baseline:** Credible v1 (Salesforce + legal validation) → 18–24 mo procurement-confident phase 2.  
**Compressed to 6–9 mo:** Sacrifice procurement adoption; reset TAM to $1–1.5B single-persona.

**Unvalidated Structural Assumptions**  
- 3-persona simultaneous adoption possible; co-sponsor sales motion unproven
- GCs permit AI <$5M; outside counsel constraints unresolved
- Sales-contracts-first positioning viable (50% lower friction vs. procurement workflows)