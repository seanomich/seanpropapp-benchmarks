**1. GTM diagnosis**

*The decision: stop selling seats to developers and start selling governed velocity to the buying office, before model suppliers reprice the seat underneath you.* Cursor has already won desirability; the unsolved GTM problem is converting bottoms-up love into a sales-led enterprise motion that survives CISO and procurement review and underwrites expanding NRR.

**2. Current GTM baseline**

*Today Cursor is a self-serve PLG machine with a nascent enterprise leg.* Dominant motion is product-led (Wes Bush, *Product-Led Growth*): individual engineers and team leads discover, trial, and personally expense at est $20–40/seat/mo, the strongest revealed-preference signal in the category (per JTBD, Moat). Primary channels are organic word-of-mouth, developer community, and viral in-team spread; paid acquisition appears secondary. Economic buyer at self-serve is the individual or team lead; at scale it is VP Eng/CTO with Security/Procurement as veto. Deal size is bimodal: est $200–400/yr self-serve versus $100K–5M enterprise (TAM_SIZING). There is limited public signal on the maturity of Cursor's outbound enterprise sales org; treat enterprise cycle length (likely 1–3 months for mid-market) as inferred, not confirmed.

**3. Initiative fit and GTM reconsideration**

*The AI-native environment fits the user, but the enterprise expansion forces a second, unbuilt motion.* The PLG wedge is proven and needs no reinvention. The mismatch is plain: the jobs that unlock $100K–5M ACVs (governance, security sign-off, standardized rollout) are owned by buyers PLG does not reach, and Cursor's enterprise admin/security surface is the weakest leg (GAP, ICP). Selling org-wide requires a sales-assisted motion (Whole Product readiness, Geoffrey Moore, *Crossing the Chasm*) layered on top of self-serve, not a swap. The financeable question for an investor: is the company building that second motion fast enough, or is it still coasting on viral self-serve while suppliers (Claude Code, Codex) attack the agentic surface?

**4. Beachhead and deferrals**

*Win venture-backed scale-ups and digital-native mid-market (200–500 engineers) first, because demand already exists there and the JTBD is fully servable now.* This segment combines proven bottoms-up adoption with budget authority and modern, cloud-friendly stacks that need no air-gapping (ICP, TAM_SIZING). Concentration beats spread (Moore): fully serve this one customer type's ship-velocity job before expanding. Deliberate deferrals, each "later, because," not "no": **regulated/public sector** (later, because data-residency and air-gapped support are XL and out of current SAM); **large enterprise (1,000+ eng)** (later, because procurement depth and references are not yet built); **non-engineer "vibe-coders"** (later, because it dilutes the core JTBD and the security story). Deferring these protects sales focus while governance matures.

**5. Recommended motion and channels**

*Run a two-tier motion: PLG self-serve below est $25K ACV, sales-assisted land-and-expand above it (motion-by-ACV).* Self-serve continues to seed accounts; an inside/field sales team converts high-usage accounts at renewal into governed org contracts. Three channels to test first, ranked (Bullseye, Weinberg & Mares, *Traction*):

| Channel | Primary AIDA stage | Rationale |
|---|---|---|
| Developer community / WOM / content (existing) | Awareness, Interest | Cheapest, already working; feeds the funnel |
| Product-qualified-lead motion: usage data triggers sales outreach to accounts with N+ active expensers | Desire, Action | Converts revealed love into org deals; highest-leverage |
| Targeted outbound to VP Eng/CTO at scale-ups with velocity mandates | Interest, Desire | Reaches economic buyer PLG cannot |

Messaging hook per segment (POSITIONING, PITCHES): to **engineers**, "nothing else keeps up with how you ship"; to **VP Eng/CTO**, "governed, measurable engineering throughput per dollar, proven in a 30-day pilot vs Copilot baseline"; to **Security**, "SSO, zero-retention, signed DPA, passes your review." Provisional pending UNIT_ECON validation of CAC-to-payback on paid outbound (UNIT_ECON present but enterprise CAC is directional).

**6. Whole-product readiness**

*The core product is ready; the enterprise envelope around it is not, and that envelope gates every large ACV.* What must exist beyond the editor for the 200–500-engineer buyer to feel safe (Moore, Whole Product), ranked most critical first:

1. **SSO/SAML + SCIM provisioning** - table stakes; without it no org-wide rollout.
2. **Security/compliance pack: SOC2, zero-retention guarantee, signed DPA, audit logs** - clears the veto-holder (ICP, JTBD).
3. **Admin console: per-team seat management, usage/spend controls** - prevents bill-shock, enables IT ownership.
4. **Reference customers and instrumented pilot framework** (30-day, PRs-merged-per-engineer vs Copilot) - de-risks the velocity claim for the buyer.
5. **Per-team analytics / velocity reporting** - lets the buyer prove ROI internally and defend renewal.
6. **Documented API/MCP agent surface** - defensive against supplier-native tooling; partner-build, defer depth to v2 (GAP).
7. **Data-residency regions / air-gapped** - required only for deferred regulated segment; out of v1 scope.

**7. Leading indicators and first moves**

*First moves, sequenced:* (1) ship the SSO/SCIM/audit/DPA governance pack as the gating dependency; (2) stand up a PQL-triggered sales motion against accounts with high active-expenser density; (3) run 4–6 instrumented 30-day pilots across legacy and modern codebases to validate the velocity delta (Discovery Plan); (4) hire/scale enterprise AE + sales-engineering coverage for the beachhead. Leading indicators with thresholds:

- **PQL→opportunity conversion:** ≥20% of accounts with 5+ active expensers open an enterprise conversation within one renewal cycle.
- **Pilot win rate:** ≥4 of 6 pilots show a statistically meaningful PR/engineer gain on both legacy and modern codebases.
- **Security pass rate:** ≥70% of mid-market security reviews cleared without a hard blocker.
- **Net revenue retention (enterprise cohort):** trending ≥120% as seats expand org-wide; this is the single number an investor should track for defensibility.

**8. Pitfalls**

- *Scaling outbound before the beachhead is proven:* pouring sales spend in before pilot win-rate and NRR thresholds are hit burns CAC against an unvalidated motion.
- *Motion/ACV mismatch:* trying to sell $100K+ contracts on a self-serve motion, or staffing field sales for $300 prosumer seats; match motion to deal size.
- *Spreading across segments at once:* chasing regulated, enterprise, and vibe-coders simultaneously dilutes the governance roadmap that gates everything.
- *Launching enterprise before governance is locked:* selling org-wide without SSO/DPA fails CISO review and burns reference accounts.
- *Ignoring CAC-vs-payback as paid acquisition scales:* PLG masks CAC today; an unmonitored outbound motion can invert unit economics (UNIT_ECON, provisional).
- *Copying GitHub Copilot's bundled-distribution motion:* that motion works because Microsoft owns the license bundle; Cursor cannot out-distribute it and should compete on revealed preference and velocity, not on being the default.

*Investor read:* the GTM is credible and partially proven on the desirability side (financeable PLG engine, real ARR ramp), but the enterprise sales-led motion that justifies the est $29B valuation is still being built. Underwrite on evidence of NRR ≥120% in early enterprise cohorts and security pass-rates, not on self-serve growth alone.

(Category Design section omitted: Cursor competes in the established AI-coding-assistant category with known price comparables and an existing IDE mental model; none of the conditional triggers apply.)

**Sources**
- Product-Led Growth (Wes Bush): https://productled.com/book - PLG-vs-sales-led motion and self-serve baseline
- Crossing the Chasm / Whole Product (Geoffrey Moore): https://www.geoffreyamoore.com - beachhead concentration and whole-product readiness frame
- Traction / Bullseye (Weinberg & Mares): https://www.tractionbook.com - channel prioritization
- Jobs To Be Done (Clayton Christensen): https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - JTBD framing for segment focus
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - commoditizing-seat urgency behind the GTM diagnosis