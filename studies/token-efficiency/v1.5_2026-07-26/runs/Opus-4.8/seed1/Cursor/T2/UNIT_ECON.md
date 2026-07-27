**Value Creation Analysis**
The activity that creates the most value is governed shipped-work per engineer: accurate multi-file authoring and agent-driven task completion that raises PR throughput and cuts cycle time, at an auditable cost the CTO can defend. Indicative quantification (based on public information, not validated): a fully-loaded engineer in Cursor's ICP costs est $150K–250K/yr. A conservative single-digit productivity lift (5–10%) is worth est $7.5K–25K per engineer annually. Against a seat list price of est $240–480/yr, the value-to-price ratio is roughly 20–50x at the individual level. The captureable wedge is the gap between that created value and the model-inference cost Cursor pays its suppliers. The constraint: this ROI is a credible hypothesis, not proven; only net revenue retention by segment would validate it (flagged across prior modules).

**Cost to Serve** (indicative; private company, requires validation)
- Model inference (variable, dominant): pass-through token cost to Anthropic/OpenAI/Google. This is the structural margin risk. Estimated 30–55% of revenue depending on power-user mix and agent-task intensity. Assumption: heavy agent users can be gross-margin-negative on flat plans, which is why usage caps matter.
- Cloud/infra (indexing, embeddings, retrieval, background agents): est 5–10% of revenue.
- Support, success, solutions engineering (rises sharply with enterprise): est 5–15%.
- Onboarding/self-serve (low, viral acquisition): low single digits.
What changes the estimate: the negotiated model-cost rate (volume discounts materially improve margin), the ratio of light-seat to heavy-agent users, and how much inference Cursor can shift to cheaper or self-hosted models. Net: blended gross margin is plausibly est 45–60%, well below classic SaaS 75–85%, because the costliest input is bought from competitors.

**Pricing Mechanic Design**
Recommended: hybrid two-part tariff. (1) Per-seat subscription (predictable base, covers authoring/autocomplete) plus (2) metered agent-task compute pooled at the org level with admin-set caps and alerts. Map one credit to one agent-task run so finance can forecast spend. This is understandable (seat + a usage meter buyers already accept from cloud), aligns revenue with value (heavy agent usage is where created value and our cost both concentrate), and scales with success (more shipped agent-work = more revenue). Defensibility: the enterprise contract bundles the governance layer (SSO/SCIM, contractual no-train, audit logs, enforced multi-model routing) that neither first-party CLIs nor a DIY fork replicate. Pricing the governed control plane, not the editor, is what survives the code-cost curve (Sean O'Neill, When Code Gets Cheap).

**Pricing Comparison** (competitive benchmark, public)
| Vendor | Structure | Indicative price | Position |
|---|---|---|---|
| GitHub Copilot | Per-seat, bundled | est $10–39/seat/mo | Penetration default |
| Cursor (today) | Per-seat + usage | est $20–40/seat/mo | Slight premium |
| First-party CLIs | Pure token usage | Metered | Undercut on stack margin |
| Sourcegraph | Seat + usage, enterprise | Custom | Enterprise premium |
Position Cursor at parity-to-premium on seat, premium on governance. Do not chase Copilot's bundled floor; compete on quality plus neutrality-as-sovereignty, not price. The usage component must price near inference cost to avoid handing the agentic persona a reason to route to a cheaper first-party CLI.

**Scenario Analysis** (Year 1 incremental enterprise ARR; indicative)
Assumes new mid-market/enterprise logos layered on the existing run-rate, blended ACV by scenario.

| Scenario | Avg ACV | 10 logos | 25 logos | 50 logos |
|---|---|---|---|---|
| Conservative (price-sensitive, seat-only) | est $60K | est $0.6M | est $1.5M | est $3M |
| Base (hybrid, moderate agent uptake) | est $150K | est $1.5M | est $3.75M | est $7.5M |
| Optimistic (premium, high agent-task spend) | est $400K | est $4M | est $10M | est $20M |
Driver of the spread: agent-task attach rate and seat count per logo, not logo count. The optimistic case depends on agent-task spend materializing through Cursor's runtime rather than first-party CLIs (the gravest unsecured risk, per Moat Deep Dive).

**Migration Path** (seat to hybrid, no revenue cliff)
1. Grandfather existing seat plans; add the agent-task meter as additive, not replacing, with a generous included allowance so current bills do not rise at switchover.
2. Introduce org-level pooled credits with admin caps and dashboards, so spend feels controlled, not metered-punitive.
3. Use renewal events to reprice, bundling governance (SSO, no-train, audit) into the enterprise tier as the upsell justification. Expansion comes from agent-task growth, not seat-price hikes.
4. Cap downside: alerting and hard caps prevent bill shock that drives churn to Copilot's flat bundle. Net effect: revenue grows with usage while the predictable seat base protects the floor.

**Questions to Improve This Analysis**
1. What is the negotiated per-token/model-cost rate and volume-discount structure with Anthropic/OpenAI/Google, and how does it trend with scale? (Largest swing on gross margin.)
2. What is the actual blended gross margin today, and how does it differ between light-seat and heavy-agent cohorts?
3. What is the enterprise vs prosumer revenue split and net revenue retention by segment? (The single datapoint gating the est $29B thesis.)
4. What share of users are agent-task heavy, and what is the per-task inference cost distribution? (Sets the usage-pricing floor.)
5. What is enterprise CAC and sales-cycle length versus self-serve, and does LTV/CAC hold above 3x at enterprise?
6. In win/loss and conjoint data, will buyers pay a measurable premium for multi-model neutrality and no-train governance over Copilot's bundle?
7. What is observed churn/downgrade elasticity when usage-based bills rise, and at what cap level does it spike?

Estimates above are indicative based on public information and prior modules; cost-to-serve figures require validation against Cursor's internal model-cost contracts and segment economics.

Sources
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill) - value-stack capture and pricing the governed layer: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
- Hidden Revenue Leaks (Sean O'Neill) - testing pricing and WTP assumptions: https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/
- Jobs To Be Done (value-to-price framing): https://hbr.org/2016/09/know-your-customers-jobs-to-be-done