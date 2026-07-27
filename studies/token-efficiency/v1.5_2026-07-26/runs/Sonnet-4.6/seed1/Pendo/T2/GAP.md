**Gap Executive Summary**

The press release describes three capabilities neither company has shipped: a unified data layer, a behavioral trigger engine, and a unified query surface. The cross-sell revenue thesis (Year 1 est $10–15M ARR) survives without them; the platform multiple re-rating (4–6x to 8–12x ARR) does not. The critical path is a lightweight connector within 6 months to start cross-sell, then a unified query surface within 12 months before Statsig standardizes the category. The platform is a 24-month build; the first dollar of incremental revenue is not.

**Minimum Sellable Product (MSP)**

The MSP requires enough integration to make a cross-sell credible to a VP Engineering inside an existing Pendo account - not a re-architected data platform.

In scope: (1) Cross-sell motion with Pendo account executive overlay introducing LaunchDarkly to engineering counterparts. (2) Flag-cohort connector - LaunchDarkly variant state exposed as a filter in Pendo analytics via API join, not a full data-model rebuild. (3) Single contract option with consolidated billing. (4) Joint onboarding documentation for the dual-buyer pairing (VP Product plus VP Engineering).

Out of scope for MSP: trigger engine, unified data layer, automated rollback, AI governance layer, and unified pricing tier.

Applying IDEO's Desirability/Feasibility/Viability test: the MSP is Desirable (VP Engineering gets a warm introduction and a familiar analytics surface), Feasible (API join, not data-model rebuild), and Viable (est $150–200K combined contract in warm accounts without a platform proof point). The trigger engine and unified data layer are Desirable and Feasible on a longer horizon but not required for initial Viability.

**Effort and Risk for Critical Gaps**

| Gap | Effort | Key Risk | v1 Launch Without It? |
|---|---|---|---|
| Unified data layer | XL | Schema conflict between MAU-based Pendo model and evaluation-count LaunchDarkly model; Statsig closes narrative first | Yes - cross-sell revenue does not require it |
| Trigger engine | XL | Defining thresholds requires ML consensus across two teams; false positives destroy VP Engineering trust | Yes - platform multiple depends on it; v1 revenue does not |
| Unified query surface | L | Slippage past 12 months cedes the positioning narrative to Statsig | No - minimum differentiation claim against Statsig |
| Single contract / SKU | M | Two billing systems; pricing a bundle without retention data is speculative before 50 conversions | No - dual contract is the primary cross-sell friction point |

**Non-Negotiable for v1**

- Cross-sell overlay: Pendo account executives with a credible engineering introduction path inside existing accounts
- Single contract option (consolidated billing, even if two products sit underneath)
- Flag-cohort connector: LaunchDarkly variant state as a Pendo analytics filter, delivered via API join
- Shared onboarding documentation for the VP Product plus VP Engineering dual-buyer

**Cut from v1**

- Trigger engine and automated rollback
- Full unified data layer (single query surface across both products)
- AI model governance layer (validate after 12 months of AI Platform Engineer traction)
- Unified pricing tier (validate willingness to consolidate after first 50 cross-sell conversions)

**Gray Zone**

The unified query surface is the one judgment call the team must make at close. The Discovery module sets 12 months as the deadline before Statsig captures the narrative. If engineering complexity pushes delivery to 18 months, the team must choose: ship a partial connector labeled "unified" (risk: technically literate VP Engineering buyers identify it as a marketing claim) or hold for a genuine single-query surface (risk: Statsig wins the positioning window while Pendo builds). This requires a technical scoping session with engineering leads from both companies within 60 days of close, not post-integration planning.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action |
|---|---|---|---|
| "Behavioral telemetry governs flag targeting" | No integration exists; data reconciled manually in Looker or spreadsheets | Critical | Build - 18–24 months; not required for v1 revenue |
| "Rollback candidate surfaces automatically on threshold breach" | No trigger engine exists at either company | Critical | Build - not required for v1; required for platform multiple |
| "Single query surface: behavioral data and flag state" | Two separate dashboards with no native link | Critical | Build within 12 months; slippage opens Statsig window |
| "Single platform contract for product and engineering" | Two procurement cycles; two separate contracts; two buyer personas | Major | Package within 3–6 months; highest v1 friction point |
| "AI model deployment governance built in" | LaunchDarkly server-side SDK supports flagging; no Pendo behavioral telemetry on inference events | Major | Partner or build within 18 months; not blocking for v1 |

**Sources**

- [IDEO Design Thinking - Desirability, Feasibility, Viability](https://designthinking.ideo.com) - framework applied to MSP assessment
- Future Press Release module (this session) - claims and timeline decisions referenced verbatim
- Discovery and Validation Plan module (this session) - 12-month Statsig window and assumption fault lines
- Competitive Landscape module (this session) - unified data layer timeline and Statsig narrative risk