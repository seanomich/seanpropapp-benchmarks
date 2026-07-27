**Gap Executive Summary**

Cursor's press release vision (2.3M developers, $25M ARR, 120%+ NRR by 2028) assumes sustained multi-file reasoning superiority and enterprise sales infrastructure that do not exist today. Current reality: 500K developers, developer-led GTM, no enterprise sales force, nascent retention data, and a multi-file accuracy advantage vulnerable to Copilot parity within 12–18 months. The gap is significant but not fatal for v1 launch. Critical path: defend multi-file reasoning through proprietary telemetry + switching costs (not feature alone), ship platform APIs within 6 months post-launch (not Q4 2028), and build enterprise sales team concurrent with product (not sequentially).

**Minimum Sellable Product (MSP)**

Ship a multi-file refactoring IDE targeting engineering managers at 20–200 person startups and mid-market companies. Core requirements: (1) multi-service code analysis at 70%+ accuracy on common patterns, (2) real-time UI feedback and keyboard-driven workflows (switching cost), (3) $20/month individual + team seat pricing with simple provisioning, (4) GitHub/GitLab integration and CI/CD visibility, (5) telemetry for retention/NRR tracking. Explicitly defer: enterprise sales force, SoC 2, proprietary model training, agentic workflow automation, IDE integrations beyond VS Code. Platform APIs (model selection + basic prompt customization) launch v1.1 within 6 months, not at v1 launch. This MSP is credible enough to win early customers and test 120%+ NRR hypothesis; it is not the full 2028 vision.

**Effort and Risk: Critical Gaps**

**1. Multi-file reasoning parity threat (CRITICAL)**
Effort: L (continuous telemetry-driven tuning). Risk: If Copilot closes the 25–35% accuracy gap within 12 months, Cursor's primary differentiator collapses. If we don't close: v1 launches; customers experience 6–12 months of superiority before parity; switching costs (keyboard config, indexing, team muscle memory) provide 6–9 month moat post-parity. Verdict: Still launch v1, but moat depends on switching costs + telemetry data, not feature alone. Dependency: ship basic platform APIs by month 6 so teams can build proprietary agents with Cursor data.

**2. Enterprise sales infrastructure (MAJOR)**
Effort: XL ($2M+ annually for 20+ hunters + sales ops by month 6). Risk: Enterprise deals close in 6–9 months; pipeline ROI extends 18+ months. If we don't close: v1 dominates startups; enterprise TAM remains inaccessible; competitive vulnerability (mid-market teams hire contractors to build custom IDE at $500K–$1.5M vs. $50K+/year Cursor spend). Verdict: Launch v1 with developer GTM; pilot enterprise sales with 10 target customers by month 3; hire enterprise hunters by month 6 if pilot converts 40%+.

**3. Platform APIs for agentic workflows (MAJOR)**
Effort: M (basic model selection API, month 5–6); L on core v1 (defer full agentic platform to v1.1). Risk: Late delivery opens door to DIY solutions and custom agents built on raw LLM APIs, not Cursor. If we don't close: v1 succeeds with individuals; mid-market loses to internal tooling; AI/ML Engineer persona unserved; platform moat never materializes. Verdict: Commit to basic APIs (model selection, prompt templating) in v1.1 (month 6–8); full agentic workflows by month 12–15.

**4. LLM cost pressure (MAJOR)**
Effort: M (supplier diversification by month 3; proprietary model R&D by month 6). Risk: 30% OpenAI price increase compresses unit economics from 70% to 55% gross margin; forces upmarket or pricing increase, shrinking TAM. If we don't close: v1 margins remain razor-thin; enterprise segment non-viable. Verdict: Lock in multi-year LLM agreements immediately; prototype proprietary 7B model by month 6; hedge with multi-model support (Claude + GPT-4 + proprietary).

**5. Retention/NRR validation (CRITICAL)**
Effort: S (telemetry instrumentation + pilot cohort). Risk: If actual NRR is 80–90% (vs. claimed 120%+), growth thesis collapses. If we don't close: Sales narrative stays opaque; fundraising risk escalates. Verdict: Instrument NRR analytics before launch; pilot with 10 mid-market customers (20–50 devs) by month 3; publish retention by month 6 or revise pricing/product.

**What's Non-Negotiable for v1? What We Cut?**

**Non-Negotiable:** Multi-file refactoring accuracy (70%+), keyboard workflows, GitHub integration, team seat pricing, 99%+ uptime.

**Cut from v1:** Enterprise sales team (hire month 6–9), SoC 2 compliance (defer to enterprise GTM), proprietary model training (phase 2), full agentic automation (v1.1), multi-language support beyond Python/JS/TS, JetBrains integration, offline mode, data residency options.

**Gray zone:** Basic workflow automation (agentic refactoring chains) — highly differentiating but XL effort. Ship if team can deliver in 12 weeks; otherwise defer to v1.1. Code review bot — M effort, moderate value; defer unless bandwidth exists.

**Critical Path:** Launch v1 with developer GTM + platform API commitment (month 6). Enterprise GTM secondary. Defend multi-file reasoning via switching costs + data moat, not feature alone. If month 6 NRR >100% and platform pilots show adoption, accelerate enterprise sales. If NRR <90%, pivot to wedge strategy or reprice.

---

**Sources**

- Competitive Landscape module: GitHub Copilot market share, LLM cost structure, parity timeline
- JTBD and Market Sizing modules: Enterprise deal size ($50K–$150K), TAM compression risk (DIY threat), mid-market segment economics
- O'Neill, S. "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ — moat defensibility, feature parity risk
- O'Neill, S. "Build vs Buy": https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ — DIY threat modeling, build alternative cost