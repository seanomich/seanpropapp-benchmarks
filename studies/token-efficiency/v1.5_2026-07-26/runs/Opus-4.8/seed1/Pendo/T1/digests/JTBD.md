# DIGEST: Jobs To Be Done

**Personas selected (5)**
- **VP/CPO Product (Buying Office)** — Pendo core budget holder; largest Product-side pool; champion for unified build-ship-measure.
- **VP Eng/CTO (Buying Office)** — Controls LaunchDarkly budget; gatekeeper determining if consolidation is real vs. two-SKU bundle.
- **Product Manager (User)** — Pendo installed-base anchor; primary cross-sell entry; highest Pendo fit.
- **Platform/DevOps Engineer (User)** — Highest LD value; owns release control; least accessible to PM-led GTM; integration risk lives here.
- **Director Growth/Experimentation (any)** — Most intense pain; sharpest competitive battleground (Statsig bundles flags+experiments+analytics).

**JTBD by persona (Primary job / Switching trigger)**
- VP/CPO Product: tie usage insight to release decisions, prove product impact on revenue / renewal moment to consolidate spend under CFO scrutiny.
- VP Eng/CTO: safe progressive rollouts with kill switches, de-risk without slowing velocity / vendor respects eng control AND removes a tool, without ceding release authority to a "Product tool."
- PM: target cohorts + see adoption immediately, iterate without eng tickets / native flag+analytics in one workflow.
- Platform/DevOps: programmatic reliable flag control in pipeline / deeper CI/CD+IDP integration + proof acquirer won't degrade LD reliability.
- Director Growth: flags+assignment+stats in one place / unified flag-to-experiment-to-analytics loop beating Statsig's bundle on rigor + time-to-insight.

**DECISIONS / JUDGMENTS (binding)**
- 3 of 5 personas (VP/CPO Product, PM, Director Growth) — acquisition solves the right job; closes release↔measure loop; counters Statsig.
- Risk concentrated in 2 eng gatekeepers (VP Eng/CTO, Platform/DevOps): jobs are reliability + control, NOT consolidation; triggers conditional on NOT degrading LD eng credibility or reassigning release authority.
- Failure mode: positioning as "Pendo now owns your flags" → degrades to two-SKU cross-sell capped by separate budgets = attach-rate ceiling flagged in ICP + TAM digests.
- Open question: can it serve the engineering job without alienating controllers of the most defensible acquired asset (LD).