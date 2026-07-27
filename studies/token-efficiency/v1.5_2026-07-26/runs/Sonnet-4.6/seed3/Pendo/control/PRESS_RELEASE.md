JTBD we identified is wrong?**
The primary JTBD is connecting release state to behavioral outcomes without manual data joins. If customers satisfy this with a lightweight Segment or Zapier integration between standalone products, the combined platform loses its core rationale. Before deal close, interview current dual-use customers directly: have they already built a workaround, and what would it take to abandon it?

**Feasibility**

**What are the key technical risks or dependencies?**
The single biggest risk is the unified data model: connecting LaunchDarkly flag events with Pendo behavioral events in a shared schema. Both platforms use different event structures and identity resolution approaches. Without this, the combined platform is two products on one invoice. SDK fragmentation across LaunchDarkly's 12-plus languages is a secondary risk. Unified data model MVP: est 12-24 months; full API convergence: est 24-36 months.

**What capabilities do we need to build or acquire?**
Required builds post-close: unified event schema (est 6-18 months), shared identity resolution layer (est 12-18 months), self-serve flag targeting UI for non-engineers (est 6-12 months), automated flag lifecycle management with staleness detection (est 12-18 months). None require external acquisition. All require dedicated engineering headcount - est 15-25 engineers focused exclusively on platform convergence in years one and two.

**What is the realistic timeline to MVP vs. the press release vision?**
MVP - a shared dashboard showing flag state alongside basic adoption metrics - is achievable in 9-12 months with 8-12 engineers. The full press release vision (unified data model, self-serve PM targeting, automated lifecycle, warehouse connectors) requires 24-30 months. The 2-year timeline is achievable if integration engineering begins at close, not after a post-acquisition transition period.

**Viability**

**What are the unit economics?**
Blended CAC (customer acquisition cost): est $40K-$80K at mid-market, est $150K-$250K at enterprise. LTV (lifetime value) at 85% gross retention and $80K average ACV: est $400K-$800K mid-market, est $1.5M-$3M enterprise. Target LTV:CAC ratio: 5:1 to 10:1. Payback period: est 18-30 months. These are order-of-magnitude estimates based on SaaS comps; actual figures require disclosed financials from both companies.

**What revenue must this generate in Year 1 / Year 2 / Year 3?**
Day 1 combined ARR: est $260-340M. Year 1 target: est $310-380M. Year 2 (press release state): est $380-480M. Year 3 (exit readiness): est $450-600M. Assumes 15-25% annual growth consistent with late-stage SaaS comps. If growth at either company has decelerated below 15%, cost synergies (est $30-50M from go-to-market and infrastructure overlap) must substitute for revenue growth.

**What is the biggest risk to the business model?**
Statsig continues converting the same ICP on a native platform at competitive prices without integration lag. If Statsig captures 20-30% of the combined entity's target market before the unified data model ships, the combination loses its primary differentiation argument. Secondary risk: GrowthBook and PostHog continue compressing the LaunchDarkly pricing floor. Both risks require active monitoring with defined competitive response triggers and thresholds.

**How does this impact the PE exit story and valuation multiple?**
The thesis is a multiple expansion play: Pendo at 8-10x ARR as a product analytics tool; the combined entity at 14-18x ARR as the definitive product intelligence and release management platform with dual-buyer lock-in. Financial acquirers will stress-test integration progress before pricing the multiple. Strategic acquirers (Salesforce, SAP, ServiceNow) value category leadership and customer base density more than point-in-time ARR.

---

**Sources**

Press release structure:
- [Amazon Working Backwards](https://www.aboutamazon.com/news/workplace/working-backwards) - press release format applied throughout

Internal FAQ framework:
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - three-dimension internal FAQ structure

Prior module outputs applied:
- Prompt 4 (ICP): dual-buyer framing, persona hierarchy, and trigger events reflected in press release problem paragraph and FAQ
- Prompt 5 (JTBD): pain points and switching triggers reflected in problem paragraph and desirability FAQ
- Prompt 6 (Competitive Landscape): Statsig and open-source displacement risk referenced in viability FAQ
- Prompt 7 (Positioning): "single system of record" language, category naming, and differentiation claims
- Prompt 8 (Customer Quotes): top 3 recommended quotes (Marcus Reyes, Diana Farlow, Priya Mehta) integrated into press release body

Methodology:
- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - multiple expansion thesis and consolidation vs. capability risk applied to closing paragraph and viability FAQ
- [Hidden Revenue Leaks: Test Your Assumptions - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing discipline applied to desirability FAQ