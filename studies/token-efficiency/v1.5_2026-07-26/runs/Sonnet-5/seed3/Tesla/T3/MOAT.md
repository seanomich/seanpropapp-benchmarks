Hamilton Helmer's 7 Powers framework identifies seven distinct sources of durable competitive advantage, benefits that must be both meaningfully differential and long-lasting, that allow a business to sustain above-normal returns over time ([7 Powers](https://7powers.com/)).

**Overall Defensibility Read**

Only one Power scores at 3 or above: Scale Economics, driven by Tesla's automotive-grade manufacturing cost curve (vertical integration in battery, actuator, and compute production, repeatedly flagged across Competitive Landscape and Value Stack as the only genuinely differentiated asset). Every other Power scores 1-2 because no eldercare-specific product, data, regulatory standing, or clinical trust exists yet. This is a company with zero product-market fit in the target vertical riding on a single, real, but generically-applied hardware cost advantage, not a company with an eldercare moat.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Scale Economics | **3** | → | Tesla's manufacturing cost curve (Cornered Resource-adjacent vertical integration in actuators/compute) is real and durable, but it is a company-wide asset, not eldercare-specific. No data, GTM, or cost-to-serve scale exists in this vertical yet (Value Stack: "$0 disclosed eldercare revenue"). |
| Cornered Resource | **2** | → | Manufacturing IP is a cornered resource at the corporate level, but no eldercare-specific proprietary asset exists: no FDA clearance, no clinical dataset, no exclusive senior-living partnership (Gap Analysis: legal opinion and safety data both unresolved). |
| Counter-Positioning | **1** | → | Incumbents (Labrador, ElliQ, PERS vendors) do not need to cannibalize any existing revenue to match a mobility-assist offering; there is no business-model asymmetry forcing them to sit out. |
| Switching Costs | **1** | → | No deployed product, no facility integration, no data lock-in exists (JTBD: no API/SDK, "hard blocker" per Facilities IT persona). Complexity Moat cannot accrue before a product ships. |
| Branding | **1** | ↓ | Tesla's consumer brand is not a clinical-trust brand; Director of Nursing gatekeepers require independent (non-Tesla) safety validation (Discovery Plan). Public scrutiny of Musk/Tesla safety claims (e.g., FSD) plausibly weakens credibility in a liability-sensitive buying context. |
| Network Effects | **1** | → | No cross-client data, benchmarking, or marketplace dynamic exists; single-tenant pilots generate no compounding value across customers (Proprietary Data Moat entirely unbuilt). |
| Process Power | **1** | → | No audit, certification, clinical-compliance, or customer-success process exists (Accountability Moat and Complexity Moat both absent; incumbents like SafelyYou/CarePredict hold this ground via EHR/nurse-call integration). |

**Part B: DIY and Agentic Risks (Digital Value Chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Optimus | What They'd Miss |
|---|---|---|---|
| Fleet telemetry/monitoring dashboard | High / High | Weeks; comparable quality | Little; commodity software, GenAI-buildable per Competitive Landscape |
| Incident/safety reporting & compliance logging | Medium / Low | 2-4 months; lower quality | Regulatory-grade audit trail, liability-defensible documentation |
| Scheduling/fleet-lease billing admin | High / High | Weeks; comparable | Nothing material; pure back-office software |
| Physical mobility/lift-assist hardware + control software | Low / Low | 3-5+ years; not comparable | Actuator engineering, human-safety certification, manufacturing scale, FDA-adjacent legal clearance |

To the CIO: you are right that a 5-15 person team with Cursor and Claude can build the telemetry dashboard, the scheduling system, and the billing layer in three months, and you should not pay a subscription premium for any of that. But none of that software is what you are actually buying. The reason no senior-living operator has deployed a general-purpose lifting robot yet is not a software gap; it is a hardware and liability gap: nobody outside Tesla, Figure, or Agility has an actuator platform proven safe for two-person resident transfers, and nobody has an independent, non-vendor safety dataset a Director of Nursing will sign off on.

If you build the software layer yourself, you still need the physical robot, and you still need the clinical trust layer, which is 90 days of third-party incident data plus a written non-medical-device legal opinion, neither of which your engineering team can manufacture regardless of how good your coding tools are. That trust layer, not the dashboard, is what determines whether your facility passes its next state survey with a robot on the floor.

Pay for the parts that are genuinely hard to replicate (the hardware, the safety certification pathway, the liability framework) and build or demand open APIs for the parts that are not (telemetry, scheduling). Today, per the Gap Analysis, none of those hard parts exist yet either, so the honest answer is: don't pay for a subscription to a product that hasn't cleared its own regulatory and clinical validation gates.

**Part C: Riskiest Assumptions**

1. **FDA non-device classification holds for lifting/mobility tasks.** Must be true: regulators and state surveyors accept a narrow task-scoped robot as non-clinical even under CMS/state scrutiny. Credibility: low; Tesla has never run this kind of regulatory process, and no legal opinion exists yet (Gap Analysis).
2. **Independent clinical safety data converts Director of Nursing gatekeepers.** Must be true: 90-day third-party (not Tesla-sourced) incident data shows zero lift-related falls at meaningful sample size, and DoNs accept it over incumbent point solutions. Credibility: unproven; Tesla has no clinical-trials or healthcare-compliance track record.
3. **Fleet-lease unit economics beat $15-25/hr caregiver wages at scale.** Must be true: fully-loaded lease cost (hardware, maintenance, insurance, supervision overhead) undercuts agency labor markup. Credibility: no public unit economics exist; Tesla's automotive lease model is unproven in a liability-heavy, low-margin care setting.

Tesla's manufacturing execution credibility is real (Model 3/Y ramp, Scale Economics score above); its healthcare/regulatory execution credibility is effectively zero. This gap, not engineering capability, is the binding constraint on enterprise value.

**Sources**
- Helmer's 7 Powers: https://7powers.com
- All evidence drawn from prior modules in this analysis (Company Context, Competitive Landscape, Value Stack, Gap Analysis, JTBD, Discovery & Validation Plan); no new external research performed this module.