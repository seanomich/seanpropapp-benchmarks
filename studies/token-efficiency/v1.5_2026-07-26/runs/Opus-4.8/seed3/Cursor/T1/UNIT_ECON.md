**Value Creation Analysis**
The dominant value is engineering throughput: shipping more software per engineer without proportional hiring. Prior modules cite illustrative 30–40% cycle-time reduction on core services. Quantified for the ICP (digital-native mid-market, 50–500 engineers): at a fully-loaded cost of est $180K/engineer/year, a credible 20–30% productivity uplift on a 200-engineer org is worth est $7M–$11M/year in avoided hiring or accelerated revenue. Secondary value: faster onboarding (new hires shipping meaningful PRs in week one) and reduced context-switching. Critical caveat: this uplift is an unvalidated hypothesis (Assumption 1 in the Discovery Plan, the most devastating if wrong). Value is real at the individual-flow level but unproven at the org-attributable level that defends enterprise budget.

**Cost to Serve** (indicative based on public information; private-company COGS unverified)
- Inference COGS: the dominant variable cost. Frontier-model resale (Claude, GPT) is passed through partly via overage, but premium agentic workflows are token-heavy. Proprietary apply/autocomplete models lower cost on high-frequency calls. Estimated blended gross margin: 50–65%, materially below the 75–85% of mature SaaS, and structurally exposed to model-provider pricing.
- Indexing/embedding compute: per-repo codebase indexing and re-indexing; scales with codebase size, not just seats.
- Support and onboarding: low for self-serve prosumer; rising for enterprise (SSO, admin, security questionnaires).
- Trust/compliance infra: SOC 2, data-residency, audit — largely fixed build cost, amortized.
Assumptions to validate on re-run: (1) inference as a percentage of revenue, (2) proprietary-model coverage of total calls, (3) negotiated model-provider rates. A 10-point swing in inference COGS moves the entire investment thesis; gross margin after inference is the single most important undisclosed number (flagged across Market Sizing, Competitive Landscape, and Moat).

**Pricing Mechanic Design**
Recommended: a hybrid platform tier anchored on value, not seats.
- Base platform fee per organization (covers trust infra, admin, neutrality/routing) — predictable, recurring.
- Included usage pool of agentic compute per seat, with transparent overage and hard spend caps/alerts (addresses the founder/buyer fear of bill shock, the top churn trigger in JTBD).
- Optional value-aligned upsell: a throughput tier priced to cycle-time or PR-velocity outcomes once instrumentation is trusted.
This aligns revenue with agentic usage (where Cursor's value and cost both live), scales with customer success, and is defensible against DIY because the value is the runtime, index quality, and trust layer, not seats anyone can replicate. Pure outcome-based pricing is premature: attribution is unproven and would be gamed. Lead with usage + platform fee now; introduce outcome tiers only after Assumption 1 validates.

**Pricing Comparison** (from competitive benchmarking)
GitHub Copilot $10–$39/user/mo (often MS-bundled); Windsurf est $15; Gemini/Amazon Q est $19 + cloud commit; Claude Code usage-based. Cursor today est $20/mo Pro + Business/Enterprise + overage. Positioning recommendation: parity-to-premium on headline seat price, premium on enterprise platform value. Cursor cannot win a penetration price war against bundled incumbents (Microsoft/Google/AWS subsidize via cloud) and should not try; its wedge is product velocity and model-neutrality, which justify a modest premium with engineering leaders. The risk: ARPU compression — price competition could halve the $300–$500/dev/year ARPU within 12 months (the 12-month pricing clock). Premium positioning is only defensible if the trust layer and runtime ship.

**Scenario Analysis** (Year 1 ARR, enterprise/mid-market customers; prosumer self-serve excluded)
Customer-count modeling at three ACV bands:

| Scenario | ACV assumption | 10 cust | 25 cust | 50 cust |
|---|---|---|---|---|
| Conservative | $50K (price-sensitive, seat-led) | $0.5M | $1.25M | $2.5M |
| Base | $120K (platform + usage) | $1.2M | $3.0M | $6.0M |
| Optimistic | $300K (premium, expansion) | $3.0M | $7.5M | $15.0M |

Notes: ACV bands sit inside the $50K–$1M+ enterprise range cited in prior modules; 50-customer optimistic assumes early land-and-expand with NRR >115%. These are enterprise-segment figures only and exclude the larger prosumer/startup self-serve base that currently drives the est $200M–$500M run-rate. The spread (6x between conservative and optimistic at 50 customers) is driven almost entirely by ACV/NRR, which is why enterprise conversion and NRR are the central diligence questions.

**Migration Path**
Cursor today is seat + overage. To shift to platform + usage without a revenue cliff:
1. Grandfather existing seat pricing; introduce the platform tier as additive (trust, admin, neutrality) so existing spend is a floor, not a ceiling.
2. Bundle current overage into a predictable included pool at renewal — converts unpredictable, churn-inducing bills into committed recurring revenue (raises NRR optically and reduces churn).
3. Migrate at renewal, not mid-contract; lead with spend caps and dashboards to neutralize bill-shock objections.
4. Reserve outcome-based tiers for new logos and willing expanders, avoiding repricing the price-elastic base. Cannibalization risk is low because the platform fee captures value seats never priced.

**Questions to Improve This Analysis**
1. What is gross margin after inference COGS, and what share of calls run on proprietary vs. resold models? (Determines whether premium pricing is sustainable.)
2. What are negotiated per-token rates with Anthropic/OpenAI, and how do they reprice as those providers ship competing products?
3. What is the current enterprise-vs-prosumer revenue split, and net revenue retention by cohort?
4. What is seat/logo concentration (top-10 customers as percentage of revenue)?
5. What share of customers cite price/overage as the churn or non-renewal trigger? (Tests ARPU elasticity.)
6. In paid side-by-side trials, what cycle-time uplift is attributable and reproducible, and will buyers commit expansion pricing against it?
7. What is fully-loaded cost to serve an enterprise account (support, security review, indexing) versus self-serve, and what ACV floor clears it?

**Sources**
- [Cursor pricing](https://cursor.com/pricing) - headline seat/overage tiers (marketing; treat with skepticism).
- [GitHub Copilot pricing](https://github.com/features/copilot/plans) - competitor benchmark.
- Jobs To Be Done (https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - bill-shock switching triggers.
- S. O'Neill, "Hidden Revenue Leaks" (https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - NRR/pricing-assumption rigor.
- S. O'Neill, "When Code Gets Cheap…" (https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - inference-margin and runtime-value framing.