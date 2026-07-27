**Value Creation Analysis**

The primary value driver is avoided agency CNA (Certified Nursing Assistant) staffing cost. Bureau of Labor Statistics data puts fully loaded CNA cost at est $45,000-55,000 per year; agency rates run 1.5-2x that figure, or est $67,500-110,000 per FTE annually. One Optimus Care unit providing overnight and weekend coverage displaces est 1.0-1.5 FTE of agency staffing, generating est $67,500-165,000 in annual cost avoidance per unit. Secondary value: avoiding state staffing mandate non-compliance fines (est $10,000-30,000 per CMS citation at multi-facility operators). This establishes a pricing ceiling of est $5,625-9,167 per unit per month, directly competitive with the agency cost it replaces.

**Cost to Serve** (indicative, based on public information; all figures require operator validation)

| Cost Element | Est Monthly Per Unit | Key Assumption |
|---|---|---|
| Hardware amortization | est $500-667 | Unit cost est $30-40K at scale; 5-year useful life |
| AI and software infrastructure | est $300-500 | Inference, fleet logging, model updates |
| Field service and maintenance | est $300-500 | 1 technician per 20 units metro; rural adds 30-50% |
| Remote monitoring and ops center | est $150-250 | Shared fleet operations, 24/7 |
| Clinical customer success | est $150-250 | CMS reporting support, staffing ratio documentation |
| Liability insurance per unit | est $100-200 | Assumption: supervised-only mode; no quotes available today |
| **Total estimated CTS** | **est $1,500-2,367/month** | |

At a $6,500/month lease, estimated gross margin is 64-77% per unit. The swing factor is field service density: rural deployments compress margin 15-20 points versus metro clusters where technician coverage spans more units. This is the critical unit economics variable to validate before pricing rural operators.

**Pricing Mechanic Design**

Recommended structure: all-inclusive monthly lease per unit, tiered by fleet size.

- 1-4 units: est $7,500/month
- 5-9 units: est $6,500/month
- 10-plus units: est $5,500/month (multi-facility negotiated)

All-inclusive covers hardware, software, monitoring, maintenance, and 90-day integration support. A hardware purchase option with a separate software subscription (est $500-750/month per unit) is available but structurally inferior for Tesla: it front-loads cash, severs recurring revenue, and weakens the fleet data flywheel incentive.

Performance guarantee clause: embed a staffing ratio compliance SLA in every contract. If Optimus Care fails to cover mandated shifts in a reporting week, the operator receives a credit. This converts the purchase from a technology bet into a capital-for-compliance swap - the framing the VP Operations JTBD persona requires to take the deal to a CFO.

**Pricing Comparison**

| Competitor | Monthly Cost | Scope | Positioning vs. Optimus Care |
|---|---|---|---|
| Agency CNA, 1.5 FTE | est $8,400-13,750 | Human ADL staffing | Optimus Care is est 30-50% cheaper |
| Diligent Robotics (Moxi) | est $6,000-7,000 | Hospital logistics only; no ADL | Parity price, significantly inferior scope |
| ElliQ (Intuition Robotics) | est $250 | Companion only; no physical tasks | Different category; not comparable |
| PARO (one-time) | est $5,000-6,000 | Passive therapeutic device | Different category; not comparable |

Positioning: parity with, or below, the agency staffing cost it displaces. The zero-incremental-cost argument to the CFO is: est $6,500/month versus est $8,400-13,750/month for the same shift coverage. That is not a technology investment decision; it is a procurement decision.

**Scenario Analysis**

All scenarios assume commercial launch with FDA clearance and VA pilot safety data in hand. These are planning floors, not forecasts.

| Scenario | Customers | Avg Units | Total Units | Monthly Revenue | Year 1 ARR |
|---|---|---|---|---|---|
| Conservative | 10 | 4 | 40 | est $260,000 | est $3.1M |
| Base Case | 25 | 6 | 150 | est $975,000 | est $11.7M |
| Optimistic | 50 | 10 | 500 | est $3.25M | est $39M |

Conservative assumes price-sensitive buyers, extended sales cycles (18-24 months from first contact), and FDA clearance limited in scope. Base case assumes multi-facility operators averaging 6 units per chain, VA contract revenue included. Optimistic assumes VA pilots accelerate institutional adoption and preferred pricing drives rapid fleet deployment at larger chains.

**Migration Path**

No existing elder care customers or prior contracts exist. The transition that matters is from co-development research agreements (est $500K-1M in clinical data fees under VA or IRB protocols) to commercial lease contracts.

Structure co-development agreements with a pre-negotiated conversion clause: VA pilots and early facility partners receive preferred pricing (est $5,000/month for the first 24 months) in exchange for clinical data access and a right-of-first-expansion. This converts research-stage partners to commercial accounts without a revenue cliff and locks in the operators generating the clinical safety record Tesla needs to open the broader institutional market. Offering preferred pricing to design partners is standard for category-creation plays; the risk of discounting 20-25 units at launch is immaterial relative to the clinical evidence those units produce.

**Questions to Improve This Analysis**

1. What is actual all-in agency CNA spend per FTE at target operators, including overtime, agency fees, and turnover costs? BLS median data understates true agency cost for chronically understaffed rural and overnight shifts.
2. What is real field service cost per unit in rural versus metro deployments? Rural density economics could make a significant share of the SAM unprofitable at current lease pricing.
3. At what monthly lease price does VP Operations retain signature authority without board approval? The $6,500/month figure is unvalidated; procurement thresholds vary materially by chain size and ownership structure.
4. What liability insurance premium will underwriters quote for supervised-only robot operation near cognitively impaired residents? This is a high-variance cost assumption with no comparable product to benchmark against.
5. What EHR integration fees will PointClickCare and MatrixCare charge per deployment? Unquoted today; could shift CTS est $150-400/month per unit and compress margin materially.
6. Do operators prefer lease (no capital outlay, operating expense) or hardware purchase with software subscription (balance sheet asset, capital expense)? This determines revenue model mix, LTV, and the appropriate sales channel.
7. At what fleet size does cross-unit AI model improvement produce a measurable reduction in task error rates or care completion time? That threshold is when the data flywheel shifts from a moat narrative to a quantifiable pricing justification.

**Sources**

- [Bureau of Labor Statistics - Nursing Assistants](https://www.bls.gov/ooh/healthcare/nursing-assistants.htm) - CNA median wage and benefits used to establish value creation ceiling
- [Diligent Robotics](https://diligentrobots.com) - Moxi pricing (est $6,000-7,000/month); marketing source, treat as directional
- [CMS Staffing Mandate Rule (2024)](https://www.cms.gov/newsroom/fact-sheets/cms-issues-final-rule-minimum-staffing-standards-long-term-care-facilities) - staffing ratio compliance fine ranges informing secondary value quantification
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value stack and surplus capture framing applied to pricing mechanic design
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption-testing discipline applied to Questions section
- Prior module outputs consumed: Positioning (category design and labor arbitrage thesis), JTBD (VP Operations CFO-transfer framing, Director of Nursing veto logic), Competitive Landscape (Moxi pricing benchmark, EHR integration dependencies), Gap Analysis (MSP scope used to bound migration path)