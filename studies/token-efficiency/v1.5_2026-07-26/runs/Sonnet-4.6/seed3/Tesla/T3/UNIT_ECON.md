**Value Creation Analysis**

The primary value event is labor arbitrage: replacing est $45/hr agency shift labor with est $12K/unit/year RaaS. A 200-bed facility deploying 20 units across non-intimate tasks displaces est $800K-$1M in annual agency cost against est $240K RaaS spend, a net saving of est $560K-$760K per facility per year. Secondary value: CMS deficiency citation avoidance (est $10K-$50K per violation) and census recovery (est $80K-$100K/yr per recovered resident, per Robert Kim persona). Labor cost reduction is the primary purchase trigger; compliance insurance is secondary; census recovery is high-value but contingent on resident/family acceptance.

**Cost to Serve** (indicative based on public information; requires internal validation)

| Cost Element | Est Range/Unit/Year | Assumption Flag |
|---|---|---|
| Hardware amortized (5 yr) | $3K-$6K | Sub-$20K unit cost is unverified marketing |
| Maintenance and parts | $2K-$3K | est 15-20% of hardware annually |
| Software / AI updates | $1K-$2K | Care-specific fine-tuning costs unknown |
| Field service and support | $3K-$5K | Healthcare SLA requires on-site response |
| Insurance and liability | $2K-$4K | No actuarial data exists for care humanoids |
| Regulatory compliance amortized | $1K-$2K | FDA De Novo, IRB, CMS audit over fleet |
| EHR integration amortized | $500-$1K | Per-facility one-time, spread over contract |
| **Total estimated** | **$12.5K-$23K** | |

At est $12K/yr RaaS, fully-loaded cost-to-serve likely exceeds revenue at launch. Gross margin positive requires hardware below $15K, remote-first field service, and insurance underwriting grounded in VA safety data. The Moat Deep Dive flagged $25K-$50K/yr as the probable break-even range; these estimates confirm the tension. Gross margin est 25-35% (per press release) is aspirational without validated field service and insurance costs.

**Pricing Mechanic Design**

Annual RaaS subscription per unit with two components: a base operational fee (hardware, software, field service) and an outcome protection floor - if task completion rate falls below an agreed threshold (e.g., 90%), the operator receives service credits. This aligns Tesla revenue with operator outcomes and directly addresses procurement risk objections.

Tier structure:
- Pilot (1-5 units): est $14K-$16K/unit/yr - higher per unit to cover disproportionate onboarding
- Standard (6-20 units): est $12K-$14K/unit/yr
- Enterprise (21+ units): est $10K-$12K/unit/yr with 3-5 year commitment

Multi-year lock-in is critical: it converts RaaS from an operating line item to a capital commitment, raises switching costs, and gives Tesla revenue visibility to justify regulatory investment.

**Pricing Comparison**

| Benchmark | Price | Scope |
|---|---|---|
| Agency CNA equivalent | est $93K/yr per FTE | Full-capability; legally tested |
| Moxi (Diligent Robotics) | est $80K-$120K/yr | Hospital logistics only |
| Optimus target RaaS | est $12K-$16K/unit/yr | Non-intimate tasks; care-certified (aspirational) |
| ElliQ (Intuition Robotics) | est $3K-$7K/unit/yr | Companion only; zero physical tasks |

Positioning: penetration relative to operational alternatives. Risk: current hardware economics make penetration pricing unsustainable. Price must migrate toward $20K-$30K/unit/yr as scale and regulatory validation reduce cost and strengthen the value story.

**Scenario Analysis** (indicative; customer = facility; units per facility based on 100-200 bed assumption)

| Scenario | Facilities | Units/Facility | Price/Unit/Yr | Year 1 ARR |
|---|---|---|---|---|
| Conservative | 10 | 8 | $12K | est $1M |
| Base | 25 | 12 | $14K | est $4.2M |
| Optimistic | 50 | 18 | $16K | est $14.4M |

Base case aligns with press release Y1 low-end (est $5M-$20M). Optimistic requires at least one enterprise chain (Brookdale or Genesis tier) committing at scale before Y1 close - achievable only with an LOI signed in months 1-6.

**Migration Path**

Optimus has no installed commercial base, so there is no seat-based migration problem. The real transition is from research pilot agreements (est $250K-$500K per site, per Gap Analysis) to commercial RaaS. Frame this explicitly: pilot pricing is time-limited, underwritten by Tesla R&D budget, and converts to standard RaaS at contract renewal. Early adopters who co-author the co-working protocol receive preferred pricing for their first 3-year term - converting pilot sites into reference accounts before FDA clearance normalizes pricing upward.

**Questions to Improve This Analysis**

1. What is Tesla's actual bill-of-materials cost for Optimus Gen 2 at 1,000-unit production volume? The sub-$20K marketing figure and est $12K/yr RaaS target are arithmetically incompatible without this answer.
2. What is the insurance and liability underwriting structure? Is Tesla self-insuring, and if so, at what per-incident reserve?
3. What is the field service model - remote triage versus on-site response SLA? This is the single largest swing factor in cost-to-serve.
4. Do VA pilot buyers accept research pricing or expect commercial RaaS terms from day one? This determines whether Y1 revenue is recognized as research income or recurring subscription.
5. What is operator willingness-to-pay above $12K/yr once penetration pricing is replaced by validated outcomes? SAM viability depends on this ceiling.
6. What CMS citation volume and dollar exposure does the average 200-bed facility carry annually? This quantifies the compliance insurance value and anchors the pricing floor.
7. After 12 months of VA deployment data, what insurance premium would an underwriter quote? This is the highest-uncertainty cost element in the entire model.

**Sources**

- [CMS Nursing Home Minimum Staffing Final Rule](https://www.cms.gov/newsroom/press-releases/biden-harris-administration-finalizes-first-ever-federal-minimum-staffing-standards-nursing-homes) - regulatory pressure underpinning buyer JTBD and compliance value quantification
- [Diligent Robotics Moxi](https://www.diligentrobots.com) - RaaS pricing benchmarks for hospital logistics humanoids
- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value stack and cost curve framing applied to hardware amortization vs. compliance moat
- Prior module outputs: Initial Framing (Physical-Operational override), Press Release (unit economics 200-bed model), Moat Deep Dive ($25K-$50K break-even flag), Gap Analysis (pilot pricing $250K-$500K)