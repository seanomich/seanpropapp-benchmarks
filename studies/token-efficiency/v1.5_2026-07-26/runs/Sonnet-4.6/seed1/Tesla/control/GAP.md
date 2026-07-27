**Gap Executive Summary**

The press release places 500 certified deployments across Japan and the US in June 2028, starting from zero commercial care deployments, zero care-domain regulatory engagement, and unit costs 3-7x the target. This is not product refinement; it is a parallel build across physical reliability, care AI training, regulatory certification, EHR integration, and field service infrastructure, none of which exist today. The critical path is serial: physical safety validation must precede MHLW pilot approval, which must precede clinical data, which is the required input for FDA engagement. The June 2028 date is aggressive by 2-3 years absent extraordinary regulatory acceleration in Japan.

**Minimum Sellable Product (MSP)**

The MSP is a supervised pilot unit in a single Japan care facility under an MHLW pilot designation, covering two use cases only: nighttime bed-to-bathroom transfer assistance and fall detection with staff alert. A Tesla engineer is on-site during every care hour. The unit does not operate autonomously; a staff member is present for each assisted transfer. This is the minimum configuration a Japan facility director will sign: supervised, insured, subsidy-eligible, and limited to scenarios where the alternative (no coverage at 3am) is materially worse than a supervised robot assist.

**MSP includes:** Two certified use cases (transfer assist and fall alert), human override on all actions, MHLW pilot designation, on-site Tesla support, read-only EHR fall-risk flag connection, liability indemnification for certified incidents, and a 6-month safety data commitment before any expansion.

**MSP excludes:** Autonomous operation, medication management, full EHR write-back, US market entry, sub-$20K unit cost, AI flywheel marketing claims, and multi-task ADL breadth.

**Non-Negotiable for v1 / Cut / Gray Zone**

**Non-Negotiable:** 99.5%+ safety pass rate in clinical simulation; MHLW pilot designation; liability framework with Tesla indemnification; human override on every action; Japan beachhead operator with 15%+ vacancy and confirmed subsidy access.

**Cut from v1:** Autonomous operation, PointClickCare/MatrixCare write-back, medication management, US market entry, AI flywheel narrative (cannot be demonstrated credibly from two use cases and a single pilot facility).

**Gray zone:** Read-only EHR fall-risk connection (low engineering lift, high operational value, adds compliance complexity the team must weigh); Japan subsidy paperwork support as a managed service (outside Tesla's core capability but may be the activation key for bureaucratically blocked buyers).

**Effort and Risk for Critical Gaps**

**Physical reliability in unstructured care environments (XL).** Optimus was trained on controlled factory floors; a memory-care ward at 3am is the opposite. Key risk: one documented fall or failed transfer ends the commercial program - there is no second chance in a regulated care setting. If not closed: the MSP cannot launch. This is the only gate that blocks everything downstream and the single most underestimated gap in the investment thesis.

**MHLW pilot designation and care device classification (L).** Tesla has no Japan care regulatory affairs capability today. Key risk: MHLW classifies a general-purpose humanoid outside its existing device program, requiring a new regulatory framework that adds 2-3 years. If not closed: the Japan beachhead fails and the entire sequencing strategy - including the FDA evidence pathway - fails with it.

**Care-specific AI training data (M).** Current Optimus models reflect factory task patterns. Key risk: ADL task variance is high enough that fine-tuning fails and full retraining from supervised care interactions is required, delaying capability by 12-18 months. Acceptable to defer for v1: the MSP's two use cases can run on refined factory motion models with supervised correction. This becomes a hard v2 requirement before any commercial scale.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| 500 certified deployments, Japan and US | Zero commercial care deployments | Critical | Secure MHLW pilot designation; phase US entry post-Japan clinical data |
| MHLW certified and FDA provisional approval | No care regulatory engagement exists | Critical | Hire Japan care regulatory advisor; file FDA Q-Sub after pilot data |
| Sub-$20K unit economics | Est $50K-150K per unit today | Critical | Manufacturing scale; realistic timeline is 3-5 years minimum |
| Full EHR integration (PointClickCare, MatrixCare) | No SDK, API, or connectors exist | Major | Read-only connector for v1; full SDK required before scaling past 20 facilities |
| 2M+ care training interactions | Zero care environment training data | Major | Supervised pilot data collection; partner with care network operator |

**Sources**

- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to MSP definition and gap classification across all three dimensions
- [Tesla Optimus Gen 2](https://www.tesla.com/we-robot) - current capability and factory deployment status informing current reality column
- [MHLW Robot Care Device Program](https://www.mhlw.go.jp/english/policy/care-welfare/care-welfare-elderly/dl/robot_caredevice.pdf) - regulatory classification risk and pilot designation pathway