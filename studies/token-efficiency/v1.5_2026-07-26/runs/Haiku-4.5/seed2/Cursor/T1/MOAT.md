Hamilton Helmer's 7 Powers framework identifies the seven sources of durable competitive advantage that enable businesses to sustain above-normal returns over time.

Cursor has ONE meaningful Power (Counter-Positioning at 3), a structural advantage against Microsoft's bundled strategy but insufficient to defend against agentic commoditization. Switching costs and Process Power are upside opportunities that could reach 3-4 if governance and enterprise operations execute within the next 12 months; without that, defensibility collapses as code cost curves compress and agents displace routine development work. Counter-positioning matters, but it is not durable against cost curve dynamics.

**PART A - 7 Powers Assessment**

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Counter-Positioning | **3** | → | Microsoft bundling locks competitors out of pure-play team SaaS model; Cursor operates independently. Structural advantage persists 18-24 mo but erodes if agents displace IDE-native value. |
| Scale Economics | **2** | ↓ | Modest hosting/CDN advantages offset by rising foundation model costs. As volume grows, per-seat inference cost likely increases; no leverage over vendors. |
| Switching Costs | **2** | ↑ | IDE switching friction exists but not uniquely Cursor's. Governance features (RBAC, audit logs, compliance integration) would strengthen to 3-4 if shipped by Q2 2027. |
| Process Power | **2** | ↑ | Strong on product-led SMB adoption; weak on enterprise operations (SOC 2, SLAs, dedicated support). Upside to 3 if compliance infrastructure builds on schedule. |
| Branding | **2** | ↑ | Developer mindshare strong; enterprise trust absent without SOC 2 and case studies. Can reach 3 if mid-market CTO validation arrives by Q1 2027. |
| Cornered Resource | **1** | ↓ | Anthropic relationship valuable but not exclusive. Zero contractual exclusivity; no binding SLA. Multi-model roadmap signals awareness of dependency risk. |
| Network Effects | **1** | → | Absent. IDE-native reasoning + context retrieval are single-user or team-scoped; no cross-user network dynamics. Unlikely to emerge without marketplace/community (not roadmapped). |

**PART B - Replication Risks (DIY and Agentic)**

A 50-500 engineer team with VS Code, Claude, ChatGPT, and Continue.dev can replicate 70-80% of Cursor's value in 8-12 weeks for $150K-$300K labor.

| Capability | DIY Risk (Team+AI) | Time vs. Cursor | What They'd Miss |
|---|---|---|---|
| Multi-file context retrieval | Medium | 8-12 weeks; 70-80% parity | Cursor's codebase indexing; semantic search at scale |
| Governance & RBAC | High | 6-10 weeks; 60% parity | Enterprise audit trails; SSO; compliance integrations |
| IDE-native refactoring | Medium | 4-8 weeks; 80% parity | Cursor's polish, crash recovery, plugin stability |
| Consolidated pricing | N/A | 1-2 weeks; 100% parity | Budgeting simplification only |

**Skeptical CIO Pitch:**
Your team can build context retrieval and refactoring in 8-12 weeks for $400K-$600K labor. But "can build" is not "shipped and stable." You own maintenance: when Claude's API changes, when VS Code updates plugins, when your indexing breaks on 10M-line monorepos—your team debugs it. Cursor already absorbed those costs and ships monthly updates. For a 100-engineer team, Cursor costs $24K-$42K annually; DIY costs $400K upfront + $150K annually in maintenance. Break-even is 7-10 years. DIY only makes sense as a core strategic capability for model providers, not cost optimization.

The governance layer is what you will not build. If your VP Infosec requires audit trails, SSO, or compliance reporting, add 6-8 weeks and another $100K-$150K. Cursor will ship those by Q2 2027 anyway. You are paying to catch up to market.

**PART C - Riskiest Assumptions**

**Assumption 1: Mid-market CTOs will prioritize Cursor's independence and governance over Microsoft bundling pressure.**
What must be true: SOC 2 + SSO + audit logs ship on schedule (Q2 2027); 8-12 case studies document mid-market preference for independence; pricing discipline ($35-50/seat) holds against bundling discounts. Cursor's team is strong on product; weaker on enterprise operations (SOC 2 timelines, sales scale). Risk: governance delayed 6-12 months, killing the 2027 window before agentic commoditization. Microsoft's sales force is formidable; proof points must land by Q1 2027, not later. **Credibility: Medium.** Product-market fit with individual engineers is proven; mid-market adoption is unproven.

**Assumption 2: Agentic tools will not commoditize 60%+ of development work before Cursor locks in defensible switching costs.**
What must be true: Agents (Devin, Claude Operator) remain 12-24 months behind Cursor in IDE integration and reasoning; adoption rates stay <30% through 2027; Cursor's governance moat holds despite agents commoditizing code generation. Code Cost Curve historical trajectory suggests 50-70% of IDE completion replicable by agents within 18 months. If agents ship IDE plugins (likely by late 2026), Cursor's IDE-native reasoning advantage erodes. Cursor's bet on governance (team RBAC, audit, compliance) is strategically sound but execution risk is high. **Credibility: Medium-Low.** Agentic commoditization is real; execution timeline is tight.

**Assumption 3: Anthropic remains a reliable, stable partner without pricing shocks or deprioritization.**
What must be true: Anthropic does not (a) launch competing IDE, (b) deprioritize API SLAs, (c) raise pricing 2-3x in 18 months, or (d) shift to direct enterprise sales, cutting Cursor out. Anthropic is capital-rich and API-focused, but Cursor has zero contractual exclusivity and no binding SLA. Cursor's multi-model fallback strategy (OpenAI, Llama) signals awareness of this risk and should be published by Q3 2026 to retain customer confidence. **Credibility: Medium.** Partnership is valuable but precarious.

**Overall credibility:** Cursor's leadership has strong product instincts and momentum. Defensibility hinges on flawless execution of three things in 12-18 months: (1) SOC 2 + governance shipping on schedule, (2) 8+ mid-market CTO case studies, (3) multi-model de-risking. Miss any, and Cursor becomes a feature layer or acqui-hire by 2028. Execute all three, and defensibility rises to $500M-$1B business territory.

**Sources**
- Helmer's 7 Powers: https://7powers.com
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/