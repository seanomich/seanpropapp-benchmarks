**DIGEST — Gap Analysis**

**Core thesis**
- "Pendo One": single governed platform spanning release control + adoption measurement, headless, agent-callable, sold to consolidated CPTO budget.
- Reality: Pendo + LaunchDarkly = separate companies, buyers, data models; no shared identity/event/governance layer. Gap = org + architectural integration + unproven single-buyer motion, NOT feature depth.
- Critical path (sequential): (1) protect LaunchDarkly developer trust during integration; (2) ship native flag-to-adoption link before Statsig/DIY make it irrelevant.

**MSP (the thing customers pay a consolidation premium for)**
- Native, supported flag-to-adoption link in ONE view, sold into accounts already running both.
- Includes: maintained connector mapping flag state→Pendo analytics; single feature-level dashboard (rollout state + adoption + revenue signal where instrumented); unchanged LaunchDarkly SDKs/APIs; unified login/billing.
- Job-to-be-done: VP Product makes kill-or-scale call without warehouse export.

**Effort/Risk per gap**
- Native flag-to-adoption link (MSP core): Effort M. No v1 without it. Shallow connector = integration theater.
- Preserve LD developer trust + SDK reliability: Effort M (organizational). Churn risk → Unleash/GrowthBook/hyperscaler config.
- Headless agent-callable platform: Effort XL, 18–24 months, gated on retaining LD eng talent. v2/v3 differentiator + AI-rollout beachhead.
- Unified experimentation engine: Effort L. Contested layer Statsig (inside OpenAI) commoditizing. Not v1-blocking.

**v1 DECISIONS**
- Non-negotiable: flag-to-adoption link in one view; preserved LD SDKs/APIs/reliability; single login + contract.
- Cut/defer to v2/v3: headless agent-callable control plane; AI-rollout guardrail product; unified experimentation engine; cross-product governance/approval workflows for regulated verticals.
- Gray zone (deal team decides): v1 revenue-attribution depth (adoption-only may suffice); v1 API exposure level; bundle vs. separately price connector.

**Gap severity**: Critical — "Pendo One" platform, usage+revenue without export, consolidated CPTO budget. Major — AI agent-callable controls, SDK/developer-trust preservation.