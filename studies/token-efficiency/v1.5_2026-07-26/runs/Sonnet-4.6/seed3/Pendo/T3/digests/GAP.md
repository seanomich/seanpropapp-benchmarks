**DIGEST: Gap Analysis**

**Core Judgment**
Gap is architectural, not incremental. Unified user identity layer does not exist and is the critical path. Statsig ships this natively today; window is narrow.

**MSP Definition**
Cross-sell bundle targeting 600–1,000 existing dual-pay accounts. Includes:
- Single SSO login
- Documented Pendo user ID → LaunchDarkly targeting cohort mapping (manual sync acceptable at v1)
- Unified invoice with 20–25% bundle discount
- Joint CSM onboarding

**Non-Negotiable v1**
- Single contract + invoice with bundle pricing
- Shared user identity key (manual sync acceptable)
- Cross-sell motion across 600–1,000 overlap accounts
- Joint CSM coverage

**Cut from v1**
- Real-time behavioral event → flag targeting automation
- Unified platform UI
- Automated stale-flag governance via Pendo engagement data
- LLM/agentic integrations (LangChain, LlamaIndex)

**Effort/Risk by Gap**
- Unified identity layer: XL, 9–12 months post-close. Schema incompatibility (Pendo MAU-based vs. LD context-key model) requires new abstraction. >18 months = bundle, not platform; Statsig captures category.
- Dual-buyer GTM motion: M, 3–6 months. Cross-sell conversion stalls below 40%+ threshold required for Year 3 ARR without proved ROI case.
- Consolidated pricing/packaging: S, 1–2 months. Non-blocking; required for MSP credibility.

**Key Figures**
- Current blended ACV: $40–60K → target $80–150K (achievable at v1 via bundle)
- Current NRR est: 110–115% → target 120%+ (gate for Year 2)
- Signal compression current state: 2–4 hrs/sprint manual; target 48 hrs (deferred from v1)

**Strategic Gate**
Identity layer must ship within 12 months post-close. Miss it: acquisition buys ARR and customer base, not category leadership.