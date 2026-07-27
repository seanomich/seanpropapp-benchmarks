**DIGEST: Gap Analysis – Load-Bearing Content**

**Critical Path to v1 Credibility**
1. Regulatory classification: non-medical device pathway (18–24 mo preferred; Class II adds 18–30 mo)
2. Elderly acceptance proof: 500–1,000 household pilots (12–16 weeks, revealed preference validation, not attitudinal)
3. Focused feature set (v1), defer full system to v2

**MSP Definition**
- **Target:** affluent households, $100k–$150k
- **Included:** autonomous mobility (proven), basic fall detection (accelerometer + ML, not clinical-grade), medication reminders (voice/visual), cloud dashboard, 24/7 support, professional install, 99% uptime SLA, UL 1740 safety
- **Deferred to v2:** full EHR integration (basic REST APIs in v1), advanced clinical features, bathing/toileting, cognitive engagement, outdoor mobility, reimbursement pathway

**Critical Risks**
| Gap | Effort | Risk | v1 Viable? |
|-----|--------|------|-----------|
| Elderly acceptance (revealed preference) | M | Stated intent ≠ actual usage; 4–8 wk abandonment | No (foundational) |
| Regulatory pathway (non-medical) | M | FDA Class II adds 18–30 mo | Partial (consumer launch possible; institutions must wait) |
| Fall detection + medication mgmt | M | Feature creep into clinical grade | Partial (basic sufficient) |
| Cloud dashboard + alerts | S–M | HIPAA compliance | No (core for adult-child persona) |
| Service infrastructure (install/support/logistics) | XL | $10M–$30M capex, multi-city hiring | No |
| Scale to 12k units/year | XL | Supply chain ($50M+ capex), unproven demand | No (target 500–2k yr1) |

**Scope Clarity**
- **Non-Negotiable:** autonomous mobility, fall detection, medication reminders, dashboard, 24/7 support, professional install, emergency stop
- **Cut:** EHR, clinical decision-making, bathing, cognitive features, outdoor mobility, reimbursement, multi-unit coordination
- **Gray Zone (leadership call):** medication inventory tracking; emergency service automation (households: defer; institutions: v1.1); caregiver union engagement (month 3–6 of pilot)