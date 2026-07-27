Hamilton Helmer's 7 Powers identifies seven sources of durable competitive advantage that enable businesses to sustain above-normal returns over time ([7 Powers](https://7powers.com/)).

**PART A - Helmer's 7 Powers Assessment**

**Overall Defensibility**

One Power scores at 3: Switching Costs, built on LaunchDarkly's 30+ language SDKs embedded in production codebases and Pendo's in-app guide injection layer. Process Power approaches 3 with deliberate FinTech compliance investment but is not there today. Zero other Powers reach 3. One durable moat can sustain above-normal returns if the shared data model ships before Statsig captures mid-market PLG renewals.

| Power | Score | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | ↑ | SDK embeddedness across 30+ language environments creates high removal cost. Pendo guide injection adds an independent second layer. Shared data model (12–18 months) adds a third structural switching cost as a proprietary JOIN key. |
| Process Power | **2** | ↑ | SOC 2, audit trail, and sub-100ms reliability represent accumulated operational capability no AI coding tool can shortcut. FinTech beachhead investment is the specific lever to convert this to 3. |
| Scale Economics | **2** | → | Cross-client behavioral benchmarks are the only structural cost advantage. Engineering scale erodes under AI code compression. Data scale, not headcount, is the durable form of this power. |
| Cornered Resource | **2** | ↑ | A decade of SDK edge-case investment constitutes quasi-cornered developer trust. Pendo's benchmark dataset is nascent. Neither reaches 3 without the shared event schema making the combined dataset unreplicable. |
| Counter-Positioning | **1** | ↓ | Statsig already offers native flag-analytics on one data model, removing the incumbency constraint. Amplitude's difficulty adopting flags is partial and does not hold against Statsig in direct comparison. |
| Network Effects | **1** | → | No direct network effects in either product. Pendo benchmarks are indirect and early-stage. Value does not compound meaningfully with customer count absent the shared data model. |
| Branding | **1** | → | LaunchDarkly has earned enterprise developer trust; Pendo has CPO-level recognition. Neither sustains a pricing premium against Statsig in mid-market PLG renewals without a differentiated capability story. |

**PART B - DIY and Agentic Replication Risks**

| Capability | DIY Risk (Team+AI / Agents Only) | Time and Quality vs. Pendo | What They'd Miss |
|---|---|---|---|
| Binary/percentage rollout flags | High / Medium | 4–8 weeks / est 3 months | SDK reliability, SLAs, audit trail |
| Multi-variate targeting and audience rules | Medium / Low | 3–6 months / not credible | Edge-case semantics, enterprise refinement depth |
| 30+ language SDKs with consistent evaluation | Low / Very Low | 18–36 months / not credible | Decade of SDK investment; no AI shortcut |
| Sub-100ms streaming at enterprise scale | Low / Very Low | 24–36 months / not credible | Uptime infrastructure and SOC 2 |
| Product analytics and event capture | High / Medium | 2–4 months / 6–12 months | Cross-client benchmarks, retroactive capture |
| Flag-to-analytics correlation (combined) | Low / Very Low | 18–24 months / not credible | Shared event schema, the unreplicable JOIN key |

To the CIO who says "my team builds this in 3 months with Cursor and Claude":

You can build a flag toggle in a sprint. What you cannot build is the reliability layer behind it: 30+ SDK implementations with consistent evaluation semantics at sub-100ms latency, SOC 2 compliance your legal team will accept, and edge-case handling calibrated across 4,000+ enterprise deployments. Those edge cases appear at 2am in a production incident, not in a sprint demo.

Three months of a 5-person engineering team at market rates, plus infrastructure operations and security certifications, exceeds your annual subscription cost in year one. In year two, your engineers are running a flag platform instead of building your product.

The compounding asset you cannot build internally is cross-client behavioral data: adoption rates, NPS correlations, and rollout outcome patterns from thousands of SaaS companies. Your internal build will never accumulate that dataset. The choice is not between paying and building for free. It is between accelerating product velocity now and deferring it 18 months for infrastructure your fastest-moving competitors have already passed.

**PART C - Riskiest Assumptions**

**A1: CTO and CPO co-sponsor a unified platform contract.** Both buyers must value the combined offering above separate renewals; neither can block the deal unilaterally. No behavioral evidence yet. Discovery Plan weeks 1–4 is the first validation gate.

**A2: Shared event schema ships within 12–18 months of close.** Gap Analysis rated this XL with infrastructure re-architecture required on both SDKs. Without it, the combined positioning claim becomes marketing fiction at the first renewal cycle. Independent technical scoping is required before LOI.

**A3: Statsig does not capture critical mid-market PLG renewals during the integration window.** Statsig's native integration is live and compounding. Every renewal lost during the integration period is structurally unrecoverable. This is the highest-probability failure scenario in this analysis.

Pendo has enterprise SaaS scale and the installed base to make cross-sell credible. The execution risk is post-close prioritization: revenue extraction pressure in year 1 is the most plausible mechanism by which all three assumptions fail in sequence. A board-level commitment to prioritize integration investment over revenue harvesting for 18 months is the single most consequential governance decision this acquisition requires.

**Sources**

7 Powers framework
- [Helmer's 7 Powers](https://7powers.com/) - framework applied to power scoring and calibration throughout Part A

DIY and agentic risk framing
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve applied to DIY capability assessment and switching cost erosion analysis

Prior module context
- Gap Analysis module: XL rating for shared event schema; infrastructure re-architecture finding supporting A2 risk
- Competitive Landscape module: Statsig native integration positioning and mid-market PLG renewal risk supporting A3
- Value Stack module: commoditizing vs. defensible capability classification informing Part B DIY ratings