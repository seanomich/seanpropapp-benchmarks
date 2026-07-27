**GTM diagnosis**

The single decision this GTM turns on: whether Cursor's enterprise motion can close the security/SSO and cost-predictability gap before the next Copilot renewal cycle locks incumbency back in, or whether Cursor stays a PLG-only business capped by self-serve ceiling.

**Current GTM baseline**

Cursor runs a bottom-up, self-serve product-led growth (PLG) motion (Wes Bush, Product-Led Growth) as its primary engine: individual developers discover and expense the product personally, then champion it inside their org. A scaling but immature sales-led enterprise motion sits alongside this, per the ICP and Unit Economics modules (est $10K-2M+ deal sizes, VP Engineering/CTO as economic buyer, Security/Compliance as gatekeeper not funder). Public signal on formal enterprise sales infrastructure (dedicated AE/SE headcount, named-account strategy) is limited; treat the enterprise motion as directionally real but unverified in scale.

**Initiative fit and GTM reconsideration**

The "AI-native coding environment" framing does not require a new buyer or channel; it requires the existing PLG motion to survive contact with enterprise procurement. The mismatch is not who buys but what unblocks the sale: Cursor's motion assumes bottom-up advocacy converts to top-down budget, but the JTBD and Gap Analysis modules show the VP Eng/CTO's job is risk transfer (security, vendor lock-in, budget predictability), a job the current whole product does not yet answer. This is a whole-product gap, not a motion gap (Geoffrey Moore, Crossing the Chasm) as elaborated in Section 6.

**Beachhead and deferrals**

Beachhead: mid-market and growth-stage engineering orgs (50-500 devs) already running unofficial Cursor usage via expensed individual subscriptions, surfaced at a Copilot renewal or CTO velocity mandate. This segment has the shortest path to a formal deal because the product is already embedded before procurement engages, concentration beats spread (Geoffrey Moore, Crossing the Chasm). Defer, not abandon: (1) regulated verticals (finance, healthcare, gov) until an on-prem/VPC offering exists, they are excluded from SAM today per Market Sizing; (2) large enterprise (1,000+ devs) until SSO/SAML and cost-forecasting ship, premature pursuit here burns sales cycles against Copilot's default-bundle advantage without a whole product to close; (3) Integration/Platform Engineer-led deals until headless/CLI parity exists, pursuing this persona now cedes the sales conversation to Claude Code/Codex CLI on their turf.

**Recommended motion and channels**

Primary motion by deal size (motion-by-ACV): self-serve PLG for individual/SMB (sub-$50K), inside-sales-assisted PLG for mid-market ($50K-200K) where a champion needs help building the internal business case, and full sales-led motion only above est $200K ACV where security review and multi-stakeholder buy-in are unavoidable. Three channels to test first, ranked (Bullseye framework, Weinberg & Mares, Traction):
1. Developer community and word-of-mouth (existing Senior/Staff Engineer advocates, GitHub/dev-forum presence) - Awareness and Interest stage; lowest CAC, already producing pipeline per the ICP trigger-event pattern.
2. Renewal-cycle account targeting: identify accounts near GitHub Copilot Enterprise renewal and run a structured bake-off - Desire and Action stage; highest-intent, matches the ICP's strongest trigger event.
3. Security/compliance content and reference customers (case studies from Daniel Reyes-type accounts, per the Customer Quotes module) to pre-answer the gatekeeper objection - Interest and Desire stage; necessary to unblock mid-market and enterprise conversion, not a standalone acquisition channel.
Messaging hook by segment (from Positioning): SMB/individual gets "model choice without lock-in"; mid-market gets "predictable spend, no Copilot-only ceiling"; enterprise gets "risk transfer: neutral orchestration layer, not a single-lab bet."

**Whole-product readiness**

Rank-ordered, across all buyer segments (Geoffrey Moore, Whole Product):
1. SSO/SAML, role-based admin controls, and audit logging: this is the binary gate on every enterprise deal; without it, the VP Eng/CTO cannot get security sign-off regardless of product enthusiasm.
2. Usage-cost forecasting and spend caps: directly answers the Platform/DevEx Lead's budget-predictability objection and prevents a repeat of the 2025 usage-pricing backlash.
3. Documented data-handling and code-flow policy (what leaves the org, to which model vendor, under what terms): required collateral for security review, currently thin per the Gap Analysis module.
4. Reference customers and case studies with quantified outcomes: needed to compress the sales cycle for accounts without an existing internal champion.
5. Headless/CLI or CI/CD-triggered agent API: not gating near-term revenue, but its absence is actively losing the Integration/Platform Engineer persona to Claude Code/Codex CLI; treat as a 12-18 month whole-product item, not a v1 blocker.
6. On-prem/air-gapped deployment: lowest priority; regulated-vertical segment is already excluded from near-term SAM, so this is a later-stage expansion item, not a GTM blocker today.

**Leading indicators and first moves**

First moves: (1) formalize a renewal-triggered enterprise sales playbook targeting accounts with active shadow-IT Cursor usage; (2) ship and market SSO/admin controls as a named "Trust Tier," not a silent feature; (3) instrument and publish spend-variance data (target: <5% monthly variance, per the Unit Economics module's unverified claim) to convert it from hypothesis to proof point; (4) run the Discovery & Validation Plan's Assumption #1 interviews before this GTM is used in valuation materials.
Leading indicators: shadow-IT-to-formal-deal conversion rate exceeding 25% at accounts with 10+ individual subscribers (signal the PLG-to-enterprise bridge works); security review cycle time trending under 6 weeks (signal the whole product is closing the gap); Integration/Platform Engineer churn to competitor CLI tools staying under 20% quarter-over-quarter (signal the deferred persona isn't calcifying against Cursor permanently).

**Pitfalls**

Chasing large enterprise before SSO/cost-forecasting ship, burning sales cycles against Copilot's incumbency with an incomplete whole product. Spreading across all three channels at once rather than proving renewal-cycle targeting first. Treating the PLG funnel-size claim (millions of individual users, per the Elevator Pitches module) as enterprise pipeline without evidence of actual conversion. Copying Copilot's bundled-distribution motion, which fits Microsoft's scale and default-install advantage, not Cursor's. Under-investing in the Integration/Platform Engineer persona until it is a full write-off, given CI/CD tooling choices are sticky once codified. Using hypothetical customer quotes and unverified spend-variance figures in investor-facing GTM claims without flagging them as directional, which risks a credibility gap given this module's own conclusions rest on unvalidated assumptions (per the Discovery & Validation Plan).

**Sources**

- Crossing the Chasm and Whole Product, Geoffrey Moore - beachhead sequencing and enterprise readiness framing
- Traction, Gabriel Weinberg and Justin Mares - Bullseye channel prioritization framework
- Product-Led Growth, Wes Bush - PLG motion and motion-by-ACV framing
- Prior modules (ICP, JTBD, Competitive Landscape, Positioning, Gap Analysis, Unit Economics, Discovery & Validation Plan, Elevator Pitches, Customer Quotes) - segment, persona, pricing, and readiness data referenced throughout