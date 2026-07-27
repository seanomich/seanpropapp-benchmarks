**TAM/SAM/SOM Analysis**

**TAM (Total Addressable Market)** is the total global revenue if Cursor captured 100% of all relevant segments. The relevant boundary is AI-assisted software development tooling: paid AI coding assistants and agentic dev environments sold to professional developers. With est 30M+ professional developers worldwide (industry estimates, GitHub/SlashData ranges to early 2026) and a maturing willingness to pay est $20–40/seat/month, a fully-penetrated paid market is roughly est $15–25B annually, expanding fast as agentic usage-based spend (inference per task) layers on top of seat pricing. Broader "developer tools" TAM (IDEs, DevOps, code hosting) is larger at est $40B+, but Cursor only addresses the AI-authoring slice. Confidence: medium; figures from my knowledge to early 2026, not re-verified this session.

**SAM (Serviceable Addressable Market)** is the slice Cursor can realistically reach given product maturity, English-first GTM, and self-serve plus emerging enterprise motion. Exclude regulated air-gapped environments (defense, some finance) that mandate on-prem or forbid third-party model calls, and most non-English markets near-term. That leaves cloud-tolerant commercial software teams in North America, Europe, and developer-dense Asia: est $6–10B annually.

**SOM (Serviceable Obtainable Market)** is realistic 12–24 month capture given competition (Copilot's default distribution, model-provider first-party CLIs) and Cursor's still-thin enterprise sales muscle. Cursor's reported est $500M–$1B run-rate already represents meaningful SOM penetration. Incremental obtainable over the window is est $1.5–2.5B run-rate, weighted toward prosumer and mid-market self-serve, with enterprise as the upside swing.

**Addressable Market Segments**

| Segment | Est. Annual Spend Pool | # Target Orgs | Avg Deal Size | Accessibility |
|---------|----------------------|---------------|---------------|---------------|
| Individual / prosumer devs | est $4–6B | est 10–15M paid seats | $200–400/yr | High |
| Startups & scale-ups (10–500 eng) | est $3–5B | est 300K orgs | $10K–150K/yr | High |
| Mid-market & enterprise (500+ eng) | est $5–8B | est 20K orgs | $150K–2M+/yr | Medium |
| Regulated / air-gapped | est $2–3B | est 5K orgs | $250K+/yr | Low |

**Go-to-Market Sequencing**

The highest-budget segment (enterprise) and the most accessible segment (prosumer/startup self-serve) differ, so sequencing matters. Cursor's beachhead is already won: bottoms-up prosumer and startup adoption via viral self-serve, which is exactly where it scaled to est $500M–$1B. The long-term revenue engine is mid-market and enterprise, where seat volume, admin/SSO, and code-context integration create stickiness that prosumer subscriptions lack. The expansion path is logical and partly underway: land individual developers, expand to team/org plans, then convert to enterprise contracts. The risk is that GitHub Copilot owns the enterprise default channel and model providers compress the prosumer tier, so Cursor must climb to enterprise before that compression hits margins.

**Key Assumptions & Risks**

1. **Paid developer count and willingness-to-pay hold as agentic usage-based pricing layers on.** If inference costs compress seat economics, spend-pool estimates shift materially.
2. **Enterprise conversion is achievable.** Cursor's enterprise revenue split is unknown (flagged in Prompt 1); if it is overwhelmingly prosumer, SOM is more fragile.
3. **Model-provider first-party tools do not commoditize the IDE layer.** The single datapoint that would most change these estimates is Cursor's enterprise-vs-prosumer revenue split and net revenue retention by segment.

**Sources**
- SlashData / GitHub Octoverse developer population estimates (used for professional developer counts; from knowledge, not re-verified this session).
- Jobs To Be Done framing for segment WTP: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill) - usage-based vs seat pricing and margin compression: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/