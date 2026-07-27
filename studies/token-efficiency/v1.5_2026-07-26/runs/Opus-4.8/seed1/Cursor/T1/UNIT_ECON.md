**Value Creation Analysis**
The dominant value driver is throughput per engineer, not keystroke autocomplete. The illustrative claim (Marco Brandt, unvalidated) is merged PRs per engineer up 40% and time-to-first-commit on unfamiliar code collapsing from weeks to same-day. Quantified: a loaded engineer costs est $150K–250K fully burdened in NA. A credible 15–25% effective-output lift (discounting the 40% claim for the SAY/DO gap) is worth est $25K–50K per engineer per year. Against a $600–1,200 annual seat, that is a 20–40x value-to-price ratio at the user level. The second, durability-critical value pool is governance: unblocking a CISO-stalled rollout (Priya Nandakumar archetype) converts a zero-revenue account into a full enterprise contract. That value accrues to the buyer as risk removed, not productivity, and is what justifies premium enterprise pricing.

**Cost to Serve** (indicative based on public information; Cursor is private, no COGS disclosed)
The defining cost element is upstream inference pass-through to Anthropic/OpenAI/Google. This is variable, usage-correlated, and margin-exposed: heavy agent-mode users can consume multiples of a light user's tokens at flat seat pricing. Assumed cost stack, flagged for validation:
- Inference/model API: largest variable line; plausibly 30–60% of revenue for power users on frontier models. Biggest swing factor on gross margin.
- Cloud infra (retrieval, indexing, embeddings, hosting): moderate, scales with codebase size.
- Self-hosting/VPC delivery (Row B): margin-dilutive, rated XL effort in Gap Analysis; single-tenant deployments forgo pooled-infra economies.
- Support, onboarding, SOC 2/audit machinery: low per-prosumer, rising sharply for enterprise.
What would change the estimate: actual blended token cost per active seat, negotiated model-provider rates (volume discounts materially help), and the agent-mode usage distribution (a fat tail of heavy users is the central margin risk under flat pricing). Post-inference gross margin is the single most important unverified diligence number.

**Pricing Mechanic Design**
Recommended: a hybrid seat-plus-metered-compute model with governed budgets. A base platform/seat fee secures predictable revenue and covers fixed value (editor, retrieval, admin console); a metered "agent compute" or credit unit prices the variable, high-cost, high-value autonomous work. This (a) aligns revenue with value created (more agent runs = more output = more spend), (b) passes through inference cost so power users do not erode margin, (c) gives FinOps/Platform Leads predictable, cappable budgets via per-team spend limits (already a named JTBD), and (d) is defensible against DIY because the admin/governance/cost-telemetry layer is what an internal build cannot cheaply replicate. Enterprise tier adds governance, SSO/RBAC, self-host, audit, no-training guarantee as the premium gate. Risk: pure usage pricing is harder to predict than seats; the spend-cap console is what makes it palatable, so it is a precondition, not an add-on.

**Pricing Comparison**
Benchmark seat pricing: GitHub Copilot $10–39/mo (bundled into GitHub Enterprise, distribution-advantaged); Cursor today est $20–40 seat-plus-usage; model-provider CLIs (Claude Code, Codex) priced on raw token/usage. Cursor should position at parity-to-slight-premium on the base seat versus Copilot, and explicitly premium at the enterprise/governance tier where there is no bundled substitute. Competing on price against a Microsoft bundle is unwinnable; competing on governance, model-agnosticism, and headless surface justifies a premium. Against provider CLIs, the metered-compute line keeps Cursor cost-competitive on raw usage while charging for the control plane they lack. Net: penetration at the individual/seat layer to feed bottom-up land; premium at the enterprise governance layer where NRR is decided.

**Scenario Analysis** (Year 1 ARR potential, enterprise contracts; indicative)
Assumes blended contract values by org size in the 20–2,000 engineer ICP.

| Scenario | Assumed ACV | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $60K | $0.6M | $1.5M | $3.0M |
| Base case | est $180K | $1.8M | $4.5M | $9.0M |
| Optimistic | est $400K | $4.0M | $10.0M | $20.0M |

Conservative assumes price-sensitive buyers, seat-only, no governance premium, downgrade pressure from free/bundled tools. Base assumes governance tier converts and metered compute holds margin. Optimistic assumes premium governance positioning lands and larger (1,000+ engineer) accounts close. These are enterprise-account economics layered on top of the existing prosumer/self-serve base, not total company ARR.

**Migration Path**
Avoid a revenue cliff by making the new model additive, not substitutive, at transition. Grandfather existing seat contracts at renewal, not mid-term. Introduce metered agent compute as an included allowance bundled into the current seat price first (so no customer sees an increase on day one), then expose overage pricing once usage telemetry is live. Position the enterprise governance tier as an upsell, not a repackage, so existing seats migrate upward rather than churning. Run the change cohort-by-cohort at renewal with the spend-cap console as the carrot (predictability), validating the assumption-5 threshold from the Discovery plan: under 30% downgrade/churn at a 20%+ effective increase. If churn exceeds that, slow the rollout.

**Questions to Improve This Analysis**
1. What is blended inference cost per active seat, and how fat is the agent-mode usage tail (top-decile vs median token consumption)?
2. What negotiated rates/volume commits exist with Anthropic/OpenAI/Google, and how do they move post-inference gross margin?
3. What is current enterprise vs prosumer revenue split, ACV distribution, and net revenue retention?
4. In POCs, what premium (if any) do buyers actually pay for governance and model-agnosticism versus free Claude Code/Codex or bundled Copilot?
5. What is the price floor implied by self-host/VPC cost-to-serve, and at what contract size does single-tenant delivery stay margin-positive?
6. What is observed downgrade/churn elasticity at a 20%+ price increase (behavioral, not stated)?
7. How predictable must metered pricing be before FinOps/Platform buyers approve it (what cap/alerting features are gating)?

Sources
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - value-creation framing by buyer job.
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value-stack and margin-compression framing for usage-vs-seat pricing.
- Prior modules (Competitive Landscape, Value Stack, Discovery & Validation Plan, Market Sizing) for competitor pricing benchmarks and unit-economics unknowns.