**Framing note.** Prior modules establish this initiative's true economics as Physical-Operational, not the app's B2B/Digital tag. I therefore use operational unit economics (cost per unit deployed, utilization, care-hours offloaded) rather than seat-based SaaS metrics, and benchmark against agency labor and care-robot pricing. All figures are indicative based on public information and require validation on re-run; cost-to-serve for a pre-production robot is especially speculative.

**1. Value Creation Analysis**
The value driver is caregiver-labor-hours offloaded at incident parity, not the device itself. The benchmark wage is private-pay aides at est $20–30/hr (agency-loaded est $30–45/hr). If a supervised Optimus reliably offloads the 1.5–2 routine hours/resident-day flagged in the Discovery plan (fetching, mobility prompts, passive monitoring), that is est $30–60/resident-day of labor value, or est $11K–22K/resident/year against private-pay rates. For an operator, the realized value is narrower: agency-spend reduction plus filled-shift coverage where vacancies exceed 20%. Critical caveat from JTBD: low-acuity tasks may not displace a full shift, so realized labor value likely lands at the bottom of this range until acuity scope widens. Secondary value: reduced overtime, lower turnover from offloaded drudgery, and fall-alert latency reduction.

**2. Cost to Serve (indicative, flag-heavy)**
Operational cost elements per deployed unit, not infrastructure/support:
- **Hardware/BOM amortized:** est $20–40K unit cost (Tesla's stated target; Unitree-class hardware at est $16K suggests the floor is plausible at scale). Amortized over a 5-year service life: est $4–8K/year. *Assumption: yield and actuator reliability reach production; prior Gap module flags current actuator/hand yield issues.*
- **Autonomy/compute + OTA updates:** FSD-derived inference, cloud monitoring, model updates: est $1–2K/unit/year. *Assumption: borrowed from Tesla's existing stack at marginal cost.*
- **Teleoperation fallback:** the single largest swing factor. If v1 needs human teleop assist (NEO relies on it today), a remote operator covering 5–10 units adds est $5K–15K/unit/year and can erase margin. *Assumption: degree of supervision; this is the variable that decides viability.*
- **Field service/maintenance/insurance:** est $2–4K/unit/year (Tesla service network is a genuine edge here).
- **Integration/onboarding (one-time):** care-task API config into nurse-call/EHR; modest if one-way alerts only.

Indicative fully-loaded cost to serve: est $12–25K/unit/year, dominated by teleop intensity and BOM amortization. What changes the estimate: autonomy reliability (removes teleop), production yield (lowers BOM), and service-call frequency.

**3. Pricing Mechanic Design**
Reject the device sale. Price as **Robot-as-a-Service: a per-unit monthly subscription benchmarked to agency hours offloaded** (consistent with the Gap module MSP). Structure: a base RaaS fee per unit-month (hardware lease + software + monitoring + service bundled) plus a transparent cost-per-task-hour reference so operators compare directly to agency rates. This is understandable (operators already buy labor by the hour), aligns revenue with value (priced against the wage replaced, not seats), and scales with success (fleet expands as offloaded hours prove out). Defensibility: the recurring contract embeds Optimus into nurse-call/EHR workflows and ties pricing to the auditable safety record, which neither cheap hardware (Unitree) nor a DIY operator can replicate. Indicative price point: est $2,000–3,500/unit/month (est $24–42K/year), positioned below the agency-loaded cost of the hours it offloads while clearing the est $12–25K cost to serve.

**4. Pricing Comparison**
Against competitor benchmarks: Labrador Retriever (est $1,500 + ~$99/mo) and ElliQ (est $250 + ~$30–60/mo) are an order of magnitude cheaper but single-task/non-manipulative, so they set a low anchor for "assistive device" but do not offload labor hours. Agility Digit RaaS (warehouse) validates the lease model and a multi-thousand-dollar monthly price. The honest comparator is **agency labor**, not devices: at est $30–45/hr loaded, offloading 1.5 hours/resident-day across multiple residents per unit dwarfs a est $2,500/mo RaaS fee. **Positioning: parity-to-premium against agency labor, premium against assistive devices.** Optimus cannot win a spec/price war versus Unitree or Labrador and should not try; it sells guaranteed, integrated, certified care-hours, not hardware.

**5. Scenario Analysis (Year 1, by deployed fleet)**
Modeled per operator "customer" as a multi-unit fleet, since the buyer is a facility, not a seat. Assumes est 20-unit average pilot fleet per operator.

| Scenario | RaaS price/unit/mo | Avg units/operator | ARR per operator | 10 / 25 / 50 operators |
|---|---|---|---|---|
| Conservative | est $1,800 | 10 | est $216K | est $2.2M / $5.4M / $10.8M |
| Base case | est $2,500 | 20 | est $600K | est $6M / $15M / $30M |
| Optimistic | est $3,500 | 35 | est $1.47M | est $14.7M / $36.8M / $73.5M |

The base case at 25–50 operators aligns with the est $0–50M Year 1 SOM. Conservative reflects price-sensitive operators and small pilot fleets; optimistic assumes proven autonomy, premium safety positioning, and fleet expansion. *Caveat: all scenarios assume signed paid pilots convert; verbal interest is discounted 30–50% per the Discovery plan.*

**6. Migration Path**
Optimus has no installed eldercare base, so there is no seat-based cohort to migrate and no revenue cliff risk. The relevant transition is **launching directly on RaaS rather than the est $20–40K device sale implied in earlier modules.** Lead with RaaS to remove operator capex risk, accelerate pilots, and retain the recurring relationship (the moat). Offer device-purchase plus service only later, to large operators wanting to capitalize fleets, priced to protect recurring software/monitoring revenue. If Tesla ever fronts a hardware-sale motion, bundle a mandatory care-task subscription so the value-aligned recurring stream survives.

**7. Questions to Improve This Analysis**
1. What is the validated, production BOM and unit cost at target volume, and the realistic service life for amortization?
2. What degree of teleoperation does v1 require, and what is the fully-loaded cost per remote operator per unit? (The decisive viability variable.)
3. How many caregiver-hours/resident-day do supervised low-acuity tasks actually offload in a multi-site pilot, at incident parity?
4. What RaaS monthly price do operator VPs of Operations name as the threshold below agency-loaded labor cost where they would commit a paid fleet?
5. What is the legal opinion on task scope staying below FDA medical-device classification, and its cost/insurance implications?
6. What insurance and liability premium attaches to a humanoid operating near residents, per unit per year?
7. What is the pilot-to-paid-fleet conversion rate and fleet-expansion velocity per operator?

Sources:
- [Labrador Systems](https://labradorsystems.com) - assistive home robot pricing benchmark (est $1,500 + ~$99/mo).
- [Intuition Robotics (ElliQ)](https://elliq.com) - companion-device pricing and state-reimbursement model.
- [Agility Robotics (Digit)](https://www.agilityrobotics.com) - deployed RaaS lease-pricing comparator.
- [1X Technologies (NEO)](https://www.1x.tech) - home-humanoid pricing signal (~$499/mo) and teleoperation reliance.
- [Grand View Research - Long-Term Care Market](https://www.grandviewresearch.com/industry-analysis/long-term-care-market) - agency labor and home-care wage benchmarks.
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - value-as-job-offloaded framing.
- Hidden Revenue Leaks (Sean O'Neill): https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/ - testing pricing and WTP assumptions before capital commitment.