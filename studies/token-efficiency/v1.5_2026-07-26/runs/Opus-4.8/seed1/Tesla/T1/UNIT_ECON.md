**Value Creation Analysis**

The load-bearing value, per prior modules, is institutional labor substitution at the senior-living/post-acute beachhead, not consumer convenience. The activity that creates the most value is offloading repetitive non-contact labor (fetch/carry, supply runs, monitoring rounds, light mobility support) currently performed by agency or full-time aides at est $25–35/hr.

Quantified (indicative, based on public information): a single aide-equivalent shift of fetch-and-carry runs roughly 6–8 hours/day. At est $30/hr blended agency cost, that is est $55,000–85,000/year of labor per displaced shift-equivalent. Even capturing 30–50% of one shift's tasks per unit yields est $20,000–40,000/year in avoided labor. Secondary value: reduced fall-liability exposure and meeting minimum-staffing mandates without premium agency spend. The defensible surplus, however, sits in the regulator-grade safety/incident dossier plus insurer-accepted indemnity, not the labor math itself.

**Cost to Serve** (operational, indicative based on public information)

Per-unit cost elements for a supervised facility deployment:
- Hardware amortization: est $20–30k/unit over 3–5 years = est $5,000–8,000/year. *Assumption: $20–30k at-scale target is unproven; current cost is far higher.*
- Remote teleoperation/supervision labor: the largest hidden cost today. Demos are partly teleoperated; if autonomy is incomplete, a remote operator covering several units costs est $15–30/hr. This single line can erase the value case and is the critical variable.
- Maintenance, parts, battery/charging, energy: est $1,500–3,000/unit/year.
- Insurance/indemnity reserve: unpriced today; est 5–15% of contract value until underwriting data matures.
- Onboarding, integration (care-management/EHR), field service: est $2,000–5,000/year/site amortized.

Flagged assumptions: teleoperation share (highest sensitivity), at-scale hardware cost, insurance loading, and field-service density. What changes the estimate most: every 10-point reduction in teleoperation share materially improves contribution margin; without autonomy the model reverts to remote-labor economics and the moat collapses.

**Pricing Mechanic Design**

Recommended: a robot-as-a-service (RaaS) subscription priced per deployed unit per month, benchmarked to a fraction of the agency labor it displaces, with payback under 24 months as the headline guarantee.
- Predictable: flat est $1,500–3,000/unit/month all-in (hardware lease + autonomy software + supervision + indemnity wrapper), no per-task metering.
- Value-aligned: priced as a percentage (est 40–60%) of displaced agency labor cost, so Tesla earns more in high-wage metros where value is highest, not per seat.
- Scales with success: optional outcome tier (lower base + shared savings on validated labor-hours offset, audited via task logs) once autonomy is proven.
- Defensible: bundling indemnity and the cross-facility safety dossier into the subscription is what neither Unitree (hardware-only) nor companion vendors can replicate; the DIY/build-it-themselves threat is low because operators cannot self-generate regulator-grade incident data or insurer-accepted indemnity.

**Pricing Comparison**

Benchmark (competitor pricing verbatim from prior modules):
| Alternative | Price | Positioning vs Optimus |
|---|---|---|
| Human agency labor (substitute) | est $25–35/hr | Optimus undercuts on annualized cost if autonomy holds |
| Companion/PERS (ElliQ, Labrador) | est $30–250/mo | Different job; Optimus premium, embodied labor |
| Unitree hardware | est $16k+ purchase | Hardware-only; no care stack, no indemnity |
| Optimus RaaS (proposed) | est $1,500–3,000/unit/mo | Parity-to-premium vs labor; premium vs robots |

Positioning: parity-to-slight-discount versus agency labor (penetration on the labor budget), premium versus all robotic alternatives, justified by the indemnity-plus-dossier bundle. Do not price against companion devices: different market.

**Scenario Analysis** (Year 1 ARR, indicative; customers = facility operators, units per customer assumed)

Assumes avg deployed units per operator scales with confidence. RaaS revenue = units x monthly fee x 12.

| Scenario | Price/unit/mo | Units/customer | ARR @10 / @25 / @50 |
|---|---|---|---|
| Conservative | $1,500 | 3 | $0.5M / $1.4M / $2.7M |
| Base case | $2,200 | 5 | $1.3M / $3.3M / $6.6M |
| Optimistic | $3,000 | 10 | $3.6M / $9.0M / $18.0M |

All scenarios sit inside the est $0–50M SOM. Conservative reflects price-sensitive operators, low unit density, heavy teleoperation drag on margin. Base reflects payback-under-24-months acceptance by est 40% of COOs (per Discovery plan threshold). Optimistic assumes proven autonomy, multi-floor deployment, and at least one signed-logo reference. ARR is gross; contribution margin in conservative/base is thin-to-negative until teleoperation share falls.

**Migration Path**

Optimus has no external seat-based pricing today (no shipped product, no installed base). There is therefore no revenue cliff to manage and no existing customers to transition; this is a clean-slate pricing design. The only "migration" is sequencing: launch pilots on a milestone-gated lease (90-day paid pilot, payback assessment at day 90) that converts to the RaaS subscription on success, avoiding upfront capex resistance from operator CFOs. If hardware sale is ever offered (mirroring Unitree), keep indemnity and the dossier as a mandatory recurring layer so the moat is never sold outright.

**Questions to Improve This Analysis**

1. What is the current and 12-month-projected teleoperation share per task? (Single largest cost-to-serve and margin driver.)
2. What is the realistic at-scale unit cost given current bill-of-materials, not the $20–30k target?
3. What loss ratio and premium will an underwriter actually attach to supervised-hours data, and how many hours are needed to price it?
4. From paid-LOI discovery: at what monthly price does COO payback-under-24-months acceptance cross 40%?
5. What is realistic deployed-units-per-site density (single-floor vs multi-zone) operators will accept in Year 1?
6. What field-service and maintenance cost per unit emerges from the first pilots (parts failure rate, uptime)?
7. Does DoN/union sign-off impose a supervision-ratio floor that raises effective cost-to-serve above agency labor?

Sources
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - value-creation framing for institutional labor substitution.
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - value-stack/moat logic (indemnity + dossier as the recurring surplus layer).
- Prior module digests (Market Sizing, Competitive Landscape, Value Stack, Moat Deep Dive) - all pricing figures, SOM, and competitor benchmarks.