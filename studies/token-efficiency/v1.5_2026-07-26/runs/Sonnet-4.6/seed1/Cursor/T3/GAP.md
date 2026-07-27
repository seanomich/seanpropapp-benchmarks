**Gap Executive Summary**

The press release describes a Cursor that ships SOC 2 compliance, a proprietary organizational intelligence layer, and a mature field sales motion by June 2028. None of these three exist today. The gap is significant but executable on a 24-month horizon: Cursor's PLG foundation and est $100M ARR provide real runway, and the build sequence is clear. The critical path is compliance stack first (months 1-12), field sales second (months 12-18), intelligence layer third (months 18-24). Miss the compliance window and the $1.5B enterprise spend pool stays locked; miss the intelligence layer and Copilot parity compresses the exit multiple from 13-22x to 5-8x before an acquirer materializes.

**Minimum Sellable Product**

The MSP is the current Business tier ($40/seat) plus a compliance wrapper that converts informal pilot clusters into signed enterprise contracts.

In scope: SOC 2 Type II certification, US/EU data residency option, SSO + SCIM provisioning, model output audit logging, team-level usage dashboard with proxy velocity metrics, volume discounts at 50+ seats, one dedicated enterprise CS resource.

Out of scope: proprietary trained model, cross-org intelligence layer, multi-region data sovereignty, automated sprint ROI reporting, agent mode at production scale, MCP marketplace integrations.

The MSP does not require Cursor to build anything novel. It requires Cursor to make the product it already has safe enough for a procurement team to approve.

**Effort and Risk for Critical Gaps**

Applying the IDEO Desirability/Feasibility/Viability lens: the intelligence layer is the most Desirable long-term moat but the lowest near-term Feasibility; compliance is low Desirability for developers but the highest near-term Viability impact on ARR ceiling.

Enterprise compliance stack (SOC 2 Type II, data residency, audit logs): Effort L. Key risk: SOC 2 removes procurement friction but does not unlock regulated verticals such as fintech and healthcare, which require additional controls beyond certification. If skipped: ARR stalls at est $200-300M and conversion of existing pilot clusters is blocked.

Field sales motion: Effort M-L, months 6-18. Key risk: wrong hire profile (enterprise SaaS account executive vs. developer-tools specialist) blows CAC before pipeline is proven. If skipped: contracts above $100K do not close at scale; investors cannot model enterprise growth trajectory; exit multiple narrows.

Org intelligence layer (cross-client trained model): Effort XL, months 18-24. Key risk: Microsoft bundles comparable capability at $0 to 90M existing GitHub Enterprise customers before Cursor ships. If skipped: Cursor is repriced as an API wrapper; acquisition premium collapses; exit multiple falls to 5-8x.

**Non-Negotiable for v1 / Cut from v1**

Non-Negotiable for v1 (customers will not sign without these):
- SOC 2 Type II
- US/EU data residency option
- SSO + SCIM + audit logging
- Team-level usage dashboard with proxy velocity metrics
- Minimum one enterprise CS resource for accounts above $50K ARR

Cut from v1 (can wait for v2):
- Proprietary or cross-client trained model
- Automated sprint-level ROI reporting
- Multi-region deployment
- Agent mode at production scale
- MCP marketplace integrations

Gray zone (team judgment required):
- Model endpoint routing (allow orgs to self-host or choose provider): high DevEx demand signal but adds operational complexity; validate in weeks 1-8 before committing
- Usage-based overage billing: desirable for revenue optimization; may slow mid-market land; defer until Business tier ARR is stable

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| SOC 2 Type II, data residency, audit logging | No SOC 2; no data residency; no audit trail | Critical | Build, 12 months |
| Field sales and CS for >$100K contracts | Zero field sales; no CS capacity | Critical | Hire, months 6-18 |
| Org intelligence layer; cross-client trained model | API routing only; no proprietary model | Critical | Build, 18-24 months |
| Verifiable sprint-level velocity metrics | Qualitative DX only; no independently verifiable data | Major | Build, 6-9 months |
| MCP programmatic surface for DevEx orgs | Thin API; early-stage only | Major | Build, 9-12 months |

**Sources**

- [IDEO Design Thinking - Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to gap prioritization across compliance, sales, and intelligence layer
- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - intelligence layer framing and API-wrapper repricing risk
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - MSP definition and assumption scoping applied to v1 prioritization