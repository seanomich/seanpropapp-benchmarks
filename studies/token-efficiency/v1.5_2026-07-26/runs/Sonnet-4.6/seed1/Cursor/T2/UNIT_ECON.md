**Value Creation Analysis**

The primary value driver is multi-file compositional editing and agent-mode task completion on production codebases. Evidence from prior modules: multi-file tasks reduced 6x (2 hours to under 20 minutes), new service onboarding from 2 weeks to 1 day, and cycle times down 40% in 90 days (unvalidated). A 100-developer team at est $150K fully loaded represents $15M in annual labor; a conservative 20% productivity lift generates est $3M in recaptured output vs. $48K annual Cursor spend, a est 60x ROI on tool cost. Highest-confidence driver: context-switching reduction for senior developers. Highest-risk claim: the 40% cycle time figure flagged as unvalidated in prior modules.

**Cost to Serve**

Indicative based on public information. Cursor routes inference through third-party APIs; gross margin is structurally lower than pure-SaaS comparables.

| Cost Element | Est per User/Month | Key Assumption |
|---|---|---|
| Inference (Anthropic, OpenAI, Google APIs) | $5–15 | Dominant variable; est 10–30 requests/day per active user; falls as frontier pricing drops |
| Infrastructure (codebase indexing, hosting) | $2–5 | Scales with codebase size; requires internal validation |
| Support and onboarding (PLG) | $0.50–2 | Self-serve inflates significantly at enterprise onboarding |
| Support and onboarding (Enterprise) | $5–15 | Dedicated CSM, SSO configuration, and security review |

Blended gross margin: est 60–70%, consistent with prior modules. Key risk: heavy agent-mode users on the $20/month Pro tier may invert margin. Cohort data by feature is required to validate.

**Pricing Mechanic Design**

Recommended: hybrid seat-plus-consumption.

Seat floor of $20/user/month (Pro) and $40/user/month (Business) maintains simplicity for procurement. Consumption overlay: agent tasks billed above an included monthly quota (est 100 tasks included; $0.10–0.25 per additional task). This aligns revenue with the highest-value use case, scales with customer success, and is more defensible against DIY replication than seat pricing alone since agent orchestration is the hardest feature layer to replicate. Usage instrumentation must be built before launch or enterprise procurement will object to unpredictable billing.

**Pricing Comparison**

| Competitor | Individual | Business | Cursor Relative Position |
|---|---|---|---|
| GitHub Copilot | $10–19/mo | $19–39/mo | Premium individual; parity Business |
| Windsurf / Codeium | Free / est $10/mo | est $15–25/mo | Premium across tiers |
| Tabnine | est $12–15/mo | est $25–39/mo | Parity to slight premium |

Cursor is premium-parity overall: defensible while the product quality gap holds, untenable if Microsoft bundles Copilot near-zero into GitHub Enterprise. Do not raise the premium without independently verified velocity benchmarks.

**Scenario Analysis**

Enterprise accounts (100–300 devs each) layered on est $100M existing PLG ARR. Gross margin held at est 65%.

| Scenario | Enterprise Accounts | Avg Team Size | Avg Price | Enterprise ARR | Total ARR (est) |
|---|---|---|---|---|---|
| Conservative | 10 | 150 devs | $35/user/mo | est $6.3M | est $110M |
| Base Case | 25 | 200 devs | $38/user/mo | est $22.8M | est $130M |
| Optimistic | 50 | 250 devs | $40/user/mo | est $60M | est $175M |

Year 1 enterprise ARR does not move total ARR materially. Year 1 is a reference account and compliance validation exercise; the real inflection is Year 2–3 when pilots expand org-wide.

**Migration Path**

Cursor's current Business tier is seat-only at $40/user/month. Transition to hybrid without a revenue cliff:

1. Grandfather existing Business customers on current seat pricing through contract term end.
2. Launch consumption overlay as an opt-in add-on: agent tasks above the included quota billed at consumption rate. Non-agent users see no change; heavy users expand revenue naturally.
3. New enterprise accounts sign hybrid contracts from day one; pilot contracts are seat-only, converting at renewal.
4. New Pro signups shift to hybrid packaging at month 12; existing Pro users grandfathered for 12 additional months.

Billing complexity is the primary execution risk, not revenue loss.

**Questions to Improve This Analysis**

1. What is inference cost per active user per month, broken out by feature (completion vs. Composer vs. agent mode)? This single figure most changes gross margin confidence.
2. What is the monthly active rate as a percentage of paid seats? Low MAU inflates effective CAC and compresses true LTV.
3. What share of Business tier ARR comes from accounts with more than 20 seats? Determines how much revenue reflects genuine enterprise pricing.
4. Has any enterprise pilot produced an independently verified velocity benchmark? The 40% cycle time claim is the most valuable commercial asset if substantiated.
5. What is cohort churn at 6 and 12 months on Pro and Business tiers? LTV estimates from prior modules rest on assumed 3-year retention with no cohort evidence.
6. At what agent task volume does the $20/month Pro tier invert margin? This sets the pricing floor for the consumption overlay quota.
7. What specific compliance questionnaires has Cursor received and failed? Itemized requirements are more actionable than the general SOC 2 framing.

**Sources**

Prior module context
- Future Press Release, Gap Analysis, Value Stack modules - PLG CAC/LTV (est $50–200 CAC, est $720 LTV; est $5–20K CAC, est $288K enterprise LTV), gross margin range (est 60–70%), and ARR baseline (est $100M)
- Customer Quotes module - task reduction (2 hrs to under 20 min), cycle time claim (40%, unvalidated), onboarding acceleration (2 weeks to 1 day) informing value creation quantification

Competitor pricing
- [cursor.com](https://cursor.com) - Cursor tier pricing
- [github.com/features/copilot](https://github.com/features/copilot) - Copilot pricing (marketing source)
- [codeium.com/windsurf](https://codeium.com/windsurf) - Windsurf pricing (marketing source; est figures)
- [tabnine.com](https://tabnine.com) - Tabnine pricing (marketing source; est figures)

Methodology
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value stack and pricing mechanic defensibility framing applied to consumption overlay rationale