Senior/Staff Engineer - Core user driving product adoption; highest ROI from feature development; fit score 4

Eng Manager (Mid-market) - Budget holder in ideal segment; triggers on cost and consolidation; fit score 4

VP Eng/CTO (Enterprise) - Controls largest budget pools; strategic for scaling; fit score 3

Platform/DevOps Engineer - Technical gatekeeper; identifies security/integration requirements; fit score 3

Founder/Tech Lead (Startup) - Lowest friction user; validates product-market fit; fit score 5

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|------------------------------------------------------|----------------------|-------------------|-------------------|
| Senior/Staff Engineer | When solving complex problems or shipping features under time pressure, I want IDE-native AI reasoning that understands my full codebase context, so I can ship higher-quality code faster and eliminate repetitive tasks. | I want to be perceived as a high-velocity engineer shipping quality work, while reducing anxiety about code quality and rework cycles. | Switch between IDE and ChatGPT/Claude.ai web interface; manual context copying; relying on senior code review. | Measurable productivity gain; cost efficiency if $20/mo saves 2-3 hours/week; avoids Copilot vendor lock-in with Microsoft. |
| Eng Manager (Mid-market) | When evaluating tools to improve team velocity on a constrained budget, I want a cost-effective AI assistant that consolidates multiple tools and shows clear ROI, so I can justify the spend to leadership and standardize across my team. | I want to be seen as a forward-thinking technical leader who invests wisely, not as someone chasing hype or wasting budget on unclear ROI. | Fragmented adoption: some use Copilot, some use free ChatGPT, some use nothing; no standardized tool or ROI measurement. | Before/after productivity metrics; cost comparison vs Copilot Business ($30/mo/seat); zero procurement friction on team rollout. |
| VP Eng/CTO (Enterprise) | When making tooling decisions and managing enterprise risk, I want an AI IDE that meets security, compliance, and identity standards while improving team throughput, so I can justify investment to the board and ensure adoption across the organization. | I want to position engineering as modern and competitive, while avoiding Microsoft vendor lock-in and demonstrating fiscal responsibility. | Standardized on Copilot (via Microsoft bundle); evaluated alternatives but procurement and security cycles too complex; limited real choice. | Direct security assessment and SSO integration; peer company deployment references; published SLA and contractual guarantees. |
| Platform/DevOps Engineer | When evaluating new developer tools for security and compliance, I want an AI IDE with robust APIs, clear data residency, and audit-capable integrations, so I can ensure code safety and maintain corporate security policies. | I want to be the engineer who prevented security gaps and ensured compliance, not the one who approved a tool that caused a breach. | Gate new tools via security review; require code scanning and data handling verification; slow approval cycles; defer to CTO/CISO. | Published security documentation and SOC 2 Type II certification; API specs and data handling guarantees; customer references from similar enterprises. |
| Founder/Tech Lead (Startup) | When bootstrapping lean engineering, I want a powerful, affordable AI tool that integrates seamlessly without operational overhead, so I can focus on product and shipping without procurement friction, security reviews, or vendor lock-in complexity. | I want the technical community to see me as someone who ships fast and makes smart tool choices, not as someone bogged down in corporate overhead. | Use ChatGPT or Claude.ai web interface; supplement with VS Code extensions; functional but not optimized or standardized. | Friction-free onboarding and usage-based pricing; confidence in model quality and regular updates (Claude reasoning improvements); low switching cost. |

**Critical Assessment**

Cursor's initiative solves the RIGHT primary JTBD for four of five personas: reducing context-switching friction and accelerating code through IDE-native Claude integration. However, there is a critical mismatch between what the product currently delivers and what will fire switching triggers for the personas controlling the largest budgets.

For Senior/Staff Engineers and Founders, the JTBD is valid and the product delivers well: IDE-native reasoning beats web-based ChatGPT. But switching is not driven by $20/month pricing; it is driven by measurable productivity gain or demonstrable cost advantage. Cursor has not published comparative benchmarks against Copilot or detailed ROI studies. Without hard data on time savings, adoption will stall at "nice to have" rather than become mandatory.

For Eng Managers, the job is real but the product incompletely solves it. Managers need usage analytics, team performance dashboards, and license management infrastructure to justify spend to leadership. Cursor's current offering is individual-focused; the "team" tier lacks observability that drives adoption decisions. The Switching Trigger here cannot fire without building team-level observability and ROI measurement.

For VP Eng and Platform/DevOps personas, Cursor is not yet solving the primary JTBD. These gatekeepers need SOC 2 Type II certification, identity integration (SSO, SAML), audit logs, and API maturity. The prior ICP analysis flagged API immaturity and limited enterprise integrations as critical blockers. Until these foundations exist, Cursor remains a grassroots engineer tool, not an enterprise platform. The Switching Triggers will not fire.

The most dangerous assumption is that Cursor's market opportunity is defined by product-market fit with individual engineers. That is real and valuable, but it is a TAM ceiling: prosumer subscriptions peak at a few hundred million dollars. Enterprise adoption, where the ICP identifies the largest budget pools and strategic leverage, requires solving an entirely different job with different switching mechanics. Cursor is optimizing for the wrong job for the personas controlling the biggest deals.

**Sources**

- Jobs to Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done (Clayton Christensen framework)
- Ideal Customer Profile and Market Sizing: Prior SeanPropApp modules
- Enterprise software adoption patterns: Industry analysis from developer tool market research