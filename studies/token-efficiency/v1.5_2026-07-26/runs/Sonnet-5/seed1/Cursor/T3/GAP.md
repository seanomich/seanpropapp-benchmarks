The Future Press Release stakes its board-defensible claim (PR cycle time down a third, same-day ticket resolution) on capabilities that are real for individual developers and startups today but unproven at the enterprise layer the release is written for. The critical path is not feature work: Agent mode, Tab, and Cmd+K already exist and are rated 5/5 by ICs. The critical path is trust infrastructure, SOC 2 Type II/FedRAMP-equivalent certification, SSO/SCIM parity, and ROI instrumentation, none of which exist yet, and all of which gate the $600M-1.2B ARR SOM. Using IDEO's Desirability/Feasibility/Viability lens: desirability is proven at the IC layer, feasibility of the governance build is a known, biddable engineering problem (12-18 months per prior estimates), but viability is the open question, since no CISO has confirmed they will approve deployment on compensating controls rather than waiting for certs. Until that's tested, this is a Major-to-Critical gap, not cosmetic.

**Minimum Sellable Product (MSP)**
The MSP is not the enterprise vision in the press release; it is the product a mid-market, non-regulated engineering org would pay for now.

In: Tab, Cmd+K, and Agent mode at current multi-file reliability; the codebase-aware context engine; basic SSO (not full SCIM/identity governance); existing tiered-plus-usage pricing; a self-serve-to-team-upsell motion for startups and mid-market fintech off Copilot.

Out: outcome-based/consumption pricing, SOC 2 Type II or FedRAMP-equivalent certification, a built ROI/productivity dashboard, a full enterprise admin console, air-gapped or on-prem deployment.

MSP buyer: an Eng Manager or CTO at a Series B-D company or mid-market fintech willing to accept a security questionnaire and compensating controls in place of a completed cert, matching the Early Adopter track in the Discovery plan, not the Core TAM (regulated enterprise) track.

**Effort and risk for critical gaps**
SOC 2 Type II / FedRAMP-equivalent certification: Effort XL. Risk: multi-quarter audit process with no guarantee CISOs treat it as sufficient versus GitHub's incumbency trust. Without it, Cursor can still launch a credible v1 for the MSP buyer above, but the Core TAM enterprise/regulated segment stays closed.

SSO/SCIM/admin console parity with GitHub: Effort L. Risk: platform/DevOps persona (JTBD fit 3/5) blocks rollout at the team level even when CTO is sold. Without closing this, mid-market deals can still close but stall at scale-out past roughly 200 seats.

ROI/productivity instrumentation: Effort M-L. Risk: without measured proof, CTOs cannot defend budget reallocation at renewal, and the "board-defensible" claim in the press release remains unverifiable. A credible v1 can launch without it, but the enterprise-ARPU thesis cannot be defended at the next board review.

Outcome-based pricing infrastructure: Effort M. Risk: mispriced early deals if usage/outcome metering is wrong; low risk to defer since MSP buyers accept current per-seat-plus-usage pricing.

**Non-negotiable for v1:** Agent mode multi-file reliability, context engine accuracy, basic SSO, self-serve onboarding.
**Cut from v1:** outcome-based billing, full admin console, air-gapped deployment, FedRAMP.
**Gray zone:** SOC 2 Type II (MSP-viable without it, but may be required to open Core TAM within 12 months; needs a go/no-go decision tied to the CISO interview results in the Discovery plan) and ROI dashboard (nice-to-have for MSP, likely non-negotiable for the first enterprise renewal cycle).

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Board-defensible productivity gains at scale | Proven only in single pilots (Priya Anand); no audited multi-customer data | Critical | Build (instrumentation) |
| SSO+admin rollout in 4-8 weeks | No SCIM/admin console at GitHub parity | Major | Build |
| SOC 2/FedRAMP-equivalent trust | No confirmed certification | Critical | Build or Partner (compliance vendor) |
| Outcome-based pricing model | Tiered + usage billing only, no metering infra | Minor | Build (defer) |

Sources: prior module outputs (Future Press Release, JTBD, Discovery & Validation Plan, Competitive Landscape) within this analysis package; IDEO Desirability/Feasibility/Viability framework, https://designthinking.ideo.com.