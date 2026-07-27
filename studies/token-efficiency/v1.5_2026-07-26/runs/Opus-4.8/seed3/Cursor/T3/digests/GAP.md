**DIGEST — Gap Analysis**

**Frame & Timeline**
- Vision = June 2028 Cursor: governed, self-hostable platform, partly owned/fine-tuned models, SLA-backed agent/CLI surface.
- Today: cloud-only editor renting frontier models; thin governance; no proprietary model layer.
- Critical path = enterprise/sovereign deployment + versioned agent surface. Owned models = longest/least-certain pole, must NOT gate v1.

**MSP Decision** = governed enterprise tier of existing agentic editor. Sells "governed velocity, not proprietary intelligence." Unlocks est. **$6–9B enterprise pool**.

**Non-Negotiable for v1**
- Existing agentic codebase-aware UX (Composer/Agent/Tab).
- SSO/SCIM, SOC 2, zero data retention.
- Admin analytics + board-defensible velocity/acceptance dashboard.
- Documented CLI/agent endpoint (v1, non-SLA OK).

**Cut from v1 (v2/v3 bets)**
- Owned/fine-tuned models (keep renting frontier APIs).
- Fully air-gapped sovereign deployment.
- "Accountable autonomy" (policy-checked, attributed, reversible) as hard guarantee.
- Cross-IDE coverage beyond core editor.

**Effort/Risk**
- Owned models: **XL**; capital/talent intensive; v1 launches without it.
- Enterprise/sovereign deploy: **L** (governance) → **XL** (air-gap). SSO/SCIM/SOC2/zero-retention non-negotiable; air-gap waits.
- Agent/CLI surface: **M** (v1 endpoint) → **L** (SLA/versioning). Late ship = lose last switching cost.

**Gray Zone (decide per pipeline)**
- VPC/in-network deploy short of air-gap.
- SLA timing on agent surface.
- Partial audit logging vs full reversibility.

**Anchors**: Velocity proof claim = PR 4 days → under 1. Frameworks: Amazon Working Backwards; IDEO D/F/V (desirability proven; MSP de-risks viability; owned models = lowest feasibility, deferred).