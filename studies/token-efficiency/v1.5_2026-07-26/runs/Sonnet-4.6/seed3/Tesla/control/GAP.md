**Gap Executive Summary**

The press release describes 47 commercial deployments with FHIR-compliant EHR integration, Tesla-held product liability, and insurer underwriting - a state that is est 3–4 years from current reality, not 2. Four structural gaps separate that vision from a deployable v1: unconfirmed manufacturing cost, no EHR SDK, no insurer liability framework, and no clinical validation for care-specific tasks. The critical path runs through manufacturing cost confirmation and a single insurer agreement before any facility will commit to a pilot. The press release vision is coherent if those two gates clear; nothing in it requires technology that does not exist in principle.

**Minimum Sellable Product (MSP)**

A supervised, non-clinical pilot of 5–10 Optimus units at 2–3 assisted living facilities performing object retrieval, environmental monitoring, and basic mobility prompting under direct staff oversight, at est $3,500–$4,500 per unit per month, with Tesla contractually holding product liability and one named insurer providing a written non-standard underwriting addendum. No EHR integration is required for MSP; manual care event logging is acceptable for the pilot phase. No FDA clearance is required for this non-clinical task scope. Manufacturing cost below $25,000 per unit must be confirmed before the first MSP contract is signed.

**Effort and Risk for Critical Gaps**

**Manufacturing Cost Confirmation (L effort):** Risk is that the $20K figure assumes long-run volume and may not hold at 50–200 units. If not closed, the thesis fails immediately. Non-negotiable for v1.

**Insurer Liability Framework (XL effort):** Professional indemnity insurers have no pricing history for humanoid robot care deployment; first-mover negotiations will be slow and bespoke. If a non-binding underwriting indication is not secured before v1, no facility will sign a pilot contract. Non-negotiable for v1.

**FHIR-Compliant EHR SDK (L effort):** EHR vendors control API access and certification timelines; Tesla has no prior healthcare integration track record. MSP survives with manual logging; SDK is a v2 requirement to convert pilots to scale contracts. Cut from v1.

**CMS Staffing Recognition (XL effort - external):** Policy change is outside Tesla's control; SEIU opposition may extend the window indefinitely. SNF segment is inaccessible without it, reducing addressable revenue by est 50%. Cannot close for v1. Plan around it.

**Non-Negotiable for v1**

Manufacturing cost confirmed below $25,000 at 200-unit scale: without this, RaaS pricing does not clear agency staffing breakeven. One insurer providing a written non-binding underwriting indication: without this, no ALF COO will approve a contract regardless of commercial interest. Task reliability demonstrated for object retrieval and environmental monitoring in a supervised setting: without this, clinical leads veto before any pilot protocol is approved.

**Cut from v1**

FHIR EHR SDK (manual logging is adequate for a 90-day pilot). Physical transfer assist (object retrieval and monitoring are sufficient to establish initial trust). SNF deployments (require CMS staffing recognition with no confirmed timeline). Home care deployments (unstructured environments remain a documented failure mode). Fleet management platform (v2 requirement once pilots exceed 10 units).

**Gray Zone**

Mobility prompting vs. physical transfer assist: the FDA clearance line between them has no current guidance document; the team must decide the task boundary before pilot protocols are written. Japan pilot track: METI subsidies could fund a parallel track, but splitting resources before the US MSP is proven risks both markets.

**Gap Analysis Table**

| Press Release Claim | Current Reality (mid-2026) | Severity | Action |
|---|---|---|---|
| 47 facilities under commercial RaaS contracts | 0 external deployments; internal Tesla manufacturing use only | Critical | Build pilot program; operator and insurer outreach in parallel |
| Tesla holds product liability for deployed units | No external product liability framework exists for Optimus outside Tesla factories | Critical | Partner with specialist healthcare underwriter before first contract |
| FHIR API writing care events to PointClickCare and Epic | No Optimus SDK or healthcare data API exists as of mid-2026 | Major | Build SDK; not required for v1 pilot, required for v2 scale |
| Partner insurers underwrite at standard professional indemnity rates | No global precedent for humanoid robot care underwriting; bespoke addendum required | Critical | Partner - non-binding indication required before first MSP contract |

**Sources**

- [IDEO Design Thinking - Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to gap severity and MSP scoping
- Prior module outputs: Future Press Release (vision claims benchmarked), Competitive Landscape (manufacturing cost context), JTBD (clinical gatekeeper veto risk and EHR integration dependency)