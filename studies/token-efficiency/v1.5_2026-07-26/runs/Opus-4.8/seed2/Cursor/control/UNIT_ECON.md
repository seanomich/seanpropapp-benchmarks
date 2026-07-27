**Value Creation Analysis**
The activity that creates the most value is not generating code (commoditizing per Value Stack) but compressing engineering cycle time on real codebases: codebase-aware multi-file edits plus, increasingly, governed agent runs that ship reviewed work. Indicative value: a fully loaded developer costs est $120K–250K/yr. A credible 20–30% throughput gain (the PR cycle-time claim from Customer Quotes, unvalidated) is worth est $25K–60K per developer annually. Cursor today captures est $240–500/dev (Pro) to est $1K–3K/dev (Business/Enterprise blended) against that, so price-to-value capture is roughly 1–10%: large room to raise price as governance value is proven. For the buyer, the second value pool is risk reduction: a CISO-signable audit trail for agent actions, currently unpriced and the lever that justifies premium over a bundled assistant.

**Cost to Serve** (indicative based on public information; private-company costs require validation)
Dominant variable cost is model inference. On third-party APIs (Anthropic/OpenAI), a heavy Pro user can consume more in tokens than the est $20/mo charge, which is why Cursor meters premium requests and is building Composer. Indicative cost stack per paying seat/month: inference est $6–18 (high variance, the swing driver); cloud/indexing/retrieval infrastructure est $2–5; support and onboarding est $1–4 (self-serve at the low end, enterprise CSM far higher); SOC 2/security/compliance overhead amortized est $1–2. Implied gross margin: est 45–65% today, well below the 75–85% SaaS norm, and entirely gated by Composer's inference share. **Assumptions flagged:** inference cost per request, Composer's actual traffic share and unit cost, and enterprise support load are all unverified; each materially moves margin. What changes the estimate: Composer scaling to 50%+ of inference at parity would lift gross margin toward est 70%+.

**Pricing Mechanic Design**
Recommended: a three-part tariff that prices the durable value, not seats alone.
1. **Platform seat** (predictable base): per-developer access to the editor and standard agent use, est $40–60/seat/mo at Business tier. Easy to understand and budget.
2. **Governed agent runtime metering** (value-aligned, the new layer): priced per governed agent action / successful merged agent task, with pooled credits. This aligns revenue with the activity that creates value and scales as agents proliferate (Jevons surplus from Value Stack).
3. **Enterprise governance platform fee**: an annual flat fee for audit, policy, SSO, residency controls, the CISO line item a bundle cannot match.
This is defensible against vendor competition (Copilot lacks the governed-runtime layer) and against DIY (per Moat Part B, building audit-grade governance is uneconomic). It avoids pure seat-based pricing, which agentic automation structurally erodes as agents replace human seats.

**Pricing Comparison**
Benchmarks (public): GitHub Copilot est $10–39/user/mo; Amazon Q Developer est $19; JetBrains AI bundled; model-provider subscriptions (Claude Max, ChatGPT) est $20–200/mo. Cursor Pro at est $20 sits at parity with Copilot's mid-tier; Business at est $40 is modest premium. Recommended posture: **parity on the seat, premium on governance.** Match Copilot on the base seat to protect bottom-up land, then capture premium through agent-runtime metering and the enterprise governance fee, where there is no direct comparable and willingness-to-pay is untested.

**Scenario Analysis** (enterprise/Business segment; Year 1 ARR per cohort; illustrative)

| Scenario | Avg annual contract value | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative (seat-only, price-sensitive) | est $30K | est $300K | est $750K | est $1.5M |
| Base (seat + light agent metering) | est $90K | est $900K | est $2.25M | est $4.5M |
| Optimistic (seat + runtime + governance fee) | est $200K | est $2M | est $5M | est $10M |

ACV assumes est 50–150 seats per logo at the relevant tier blend. The spread between Conservative and Optimistic (est 6–7x) is driven almost entirely by whether the governed agent-runtime layer monetizes, the same swing factor as the moat and the multiple.

**Migration Path** (avoiding a revenue cliff)
Cursor is already hybrid (seat plus usage), so transition is additive, not a re-platform. Sequence: (1) Grandfather existing Pro/Business seats at current price, removing churn risk. (2) Introduce agent-runtime metering as a new add-on with generous pooled credits, so early bills land low and usage habituates before price bites. (3) Layer the enterprise governance fee only at renewal, bundled with new audit/SSO capability so it reads as added value, not a hike. (4) Use consumption data to identify high-value accounts and migrate them first. Net-expansion design: existing customers should see flat-or-up bills with new capability, protecting NRR (target 115%+ per Discovery Plan) through the transition rather than forcing a disruptive repricing.

**Questions to Improve This Analysis**
1. What is Composer's current share of inference traffic and its cost-per-request versus third-party APIs? (Sets the gross-margin floor.)
2. What is verified blended ARPU and the enterprise-vs-prosumer revenue split? (Anchors every scenario.)
3. What is gross margin today, and how does it move per 10-point shift in Composer share?
4. What is heavy-user inference cost per Pro seat, and how many seats are unprofitable at est $20?
5. In Discovery interviews, what premium (if any) do buyers accept for governance/audit over Copilot, expressed as willingness-to-pay, not stated interest?
6. What is current NRR and seat-expansion velocity in land-and-expand accounts?
7. What enterprise support/CSM cost per logo is required, and at what ACV does it become accretive?

**Sources**
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value capture above the commoditizing code-generation layer informing the runtime-metering mechanic
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - willingness-to-pay and pricing-floor questions
- Competitor pricing (GitHub Copilot, Amazon Q, JetBrains AI, Claude Max, ChatGPT): vendor pricing pages, training knowledge through early 2026; not re-verified this session, treat as indicative
- Prior modules (Competitive Landscape, Value Stack, Moat Deep Dive, Market Sizing, Discovery Plan) - benchmark pricing, Composer margin dependency, governance-layer monetization, NRR target