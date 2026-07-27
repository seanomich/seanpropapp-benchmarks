**Value Creation Analysis**
For Cursor's ICP (professional engineering orgs), the activity creating the most value is not autocomplete; it is measurable throughput gain: more features merged per engineer per sprint plus faster time-to-productive-code in an unfamiliar repo. Quantified: at a fully-loaded est $150K–250K/engineer/yr in high-cost markets, even a 15–20% velocity lift is worth est $25K–50K per engineer annually. Against a current price of est $240–480/dev/yr, that is a 50–100x value-to-price ratio. The catch (established in prior modules): the est 28% lift is an unvalidated hypothesis from a single illustrative result and must be instrumented in the customer's own data to be CFO-defensible.

**Cost to Serve** (indicative based on public information; private company, no filings)
Dominant cost is inference COGS, the share routed to third-party frontier models (Anthropic, OpenAI). This is variable and usage-linked, unlike classic SaaS fixed hosting. Assumption: heavy agentic users can consume inference value exceeding a flat seat price, creating negative-margin power users (a known issue across the category; competitors have repriced to manage it). Other elements: cloud hosting/serving of proprietary apply/edit models (semi-fixed, improving with scale), enterprise support and onboarding (rising with Business/Enterprise mix), SOC2/security/compliance overhead, and self-serve payment/infra. Flagged assumptions: (1) gross margin after inference is unknown publicly; category estimates range widely, plausibly 50–70% blended but compressed on power users; (2) proprietary-model inference is cheaper than rented frontier inference, so margin improves as Composer-class/fast-apply carry more load. What changes the estimate: actual proprietary-vs-third-party inference mix and negotiated token pricing.

**Pricing Mechanic Design**
Recommended: a hybrid seat-plus-metered-value model, not pure seats.
- Base platform fee per seat (predictable, covers GUI, editing, governance) at Business/Enterprise tiers.
- Included monthly agent/inference allowance per seat, with transparent overage in usage credits for heavy agentic workloads. This protects margin against negative-margin power users and aligns revenue with the agentic activity that creates the most value.
- An optional enterprise value-tier tied to the velocity dashboard (the new MSP requirement from Gap Analysis): orgs that instrument and realize throughput gains expand naturally as seats and agent runs grow.
This is understandable (seat + allowance + overage is familiar from Datadog/Twilio-style billing), aligns revenue with value (agent runs, not just headcount), scales with customer success (more shipped output drives more agent consumption), and is defensible: DIY is not credible for a frontier-adjacent IDE, and metered agent usage captures value that a flat seat price leaks to power users.

**Pricing Comparison**
| Vendor | Model | Indicative price | Positioning vs Cursor |
|---|---|---|---|
| Cursor Pro / Business | Seat (+ usage emerging) | est $20 / est $40 per user/mo | Reference |
| GitHub Copilot | Seat, bundled GitHub/Azure | est $19–39/user/mo | Parity-to-discount via bundling |
| Windsurf | Seat | est $15/mo + enterprise | Penetration (undercuts) |
| Claude Code / Codex | Usage (token) + sub tiers | Variable | Usage-native substitute |
All competitor figures are marketing-sourced; treat with skepticism. Recommended stance: premium-to-parity on seat price, justified by product quality and the GUI-plus-headless seam, while moving the margin-protecting value capture into the usage layer where Copilot's flat bundling cannot easily follow. Avoid a price war against bundled Copilot or free model tiers; that race commoditizes to zero (prior modules).

**Scenario Analysis** (Year 1 enterprise ARR, illustrative; enterprise contracts est $250K–5M)
Modeled on average enterprise contract value (ACV) at 10/25/50 logos. Assumes blended ACV varies with adoption depth and pricing power.

| Scenario | Assumed ACV | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $150K | est $1.5M | est $3.75M | est $7.5M |
| Base case | est $400K | est $4M | est $10M | est $20M |
| Optimistic | est $750K | est $7.5M | est $18.75M | est $37.5M |
Conservative assumes price-sensitive buyers cap seats and resist usage overage; base assumes competitive seat price plus modest agent overage; optimistic assumes premium value-tier adoption with proven velocity ROI driving seat-plus-usage expansion. These are incremental enterprise cohorts, not total company ARR (already est $500M+).

**Migration Path**
Cursor is seat-based today, so transition must avoid a revenue cliff while introducing usage. Recommended sequence: (1) Keep existing seat price as the floor; layer a generous included agent allowance so current customers see no immediate increase (no cliff, no churn shock). (2) Introduce overage only above allowances most users never hit, so the change is invisible to typical seats and only re-prices the negative-margin power users that the flat model currently subsidizes (this is margin-accretive, not a price hike for the median). (3) At renewal, offer the value-tier with the velocity dashboard as an upsell, not a forced migration. (4) Grandfather legacy seat pricing for 12 months to preserve trust. Net effect: revenue expands from the heavy-usage tail while the base is held, converting a margin liability into aligned, expanding revenue.

**Questions to Improve This Analysis**
1. What is the realized gross margin after inference COGS, and what share of premium inference runs on proprietary (Composer-class, fast-apply) versus rented Anthropic/OpenAI models?
2. What is the inference cost distribution per seat: what fraction of users are negative-margin under the current flat price, and at what usage threshold?
3. What is the enterprise-versus-prosumer revenue split and net revenue retention by segment (the linchpin unknown across all prior modules)?
4. What is verified willingness-to-pay for usage/overage among enterprise buyers (Van Westendorp/conjoint), discounted 30–50% for the say/do gap?
5. What negotiated token-pricing floors apply from Anthropic/OpenAI, and how do they move if those suppliers reprice or bundle competing agents?
6. Does instrumented pilot data support a defensible velocity lift (the est 28% claim) sufficient to anchor a value-tier premium over bundled Copilot?
7. What is fully-loaded enterprise support and onboarding cost per logo, to set a contract pricing floor for the smallest viable enterprise deal?

Sources:
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY-threat logic underpinning pricing defensibility.
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - usage/value capture as code commoditizes; margin-compression framing.
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - negative-margin power users and untested pricing assumptions.
- Competitor pricing: vendor pages and 2025 press (GitHub, Anthropic, OpenAI, Cognition); marketing-sourced, low confidence. Cursor financials press-sourced; no filings (private).