**Executive Summary**

The gap between the press release vision (autonomous elder care assistant with full EHR integration, 12,000+ household deployments, clinical-grade fall detection, 99.5% SLA) and current Optimus reality (industrial prototype, no elderly validation, no consumer service infrastructure, regulatory pathway undefined) is substantial but not insurmountable. The critical path to v1 credibility is: (1) regulatory classification as non-medical monitoring device (18-24mo), (2) proof of elderly acceptance via 500-1,000 household pilots (12-16 weeks), and (3) focused feature set (fall detection, medication reminders, family dashboard, 24/7 support). Everything else is v2+. The core risk is regulatory scope creep (FDA classifies as Class II medical device, adding 18-30mo) or elderly distrust (stated interest does not translate to actual usage). Both are manageable with early FDA pre-submission and consumer research designed to measure revealed preference, not attitudinal intent.

**Minimum Sellable Product (v1)**

The MSP is NOT a full elder care system. It is a focused product affluent households will pay $100k-$150k for while validating core assumptions. Included: (1) Autonomous home mobility (stairs, navigation, proven in industrial Optimus); (2) Basic fall detection (accelerometer + ML model, not clinical-grade) with real-time alert to family/emergency services; (3) Medication reminders (voice, visual cues, simple compliance tracking); (4) Cloud dashboard with robot status, activity logs, family alerts; (5) 24/7 responsive customer support; (6) Professional installation + elderly/family training; (7) 99% uptime SLA; (8) Physical safety (soft grippers, emergency stop, UL 1740 certification). Deferred to v2: full EHR integration (basic REST APIs for third-party connectors ship in v1), advanced clinical features, bathing/toileting assistance, cognitive engagement, reimbursement pathway. This product solves the core JTBD (24/7 monitoring, basic assistance, family peace-of-mind, elderly independence) without requiring solved reimbursement, full medical device approval, or health system integration.

**Effort and Risk for Critical Gaps**

| Gap | Effort | Key Risk | Credible v1 Without It? |
|-----|--------|----------|------------------------|
| Elderly acceptance (revealed preference validation) | M | Stated intent ≠ actual usage; distrust or abandonment after 4-8 weeks; gates capital allocation | No - foundational assumption |
| Regulatory classification (non-medical pathway) | M | FDA classifies as Class II medical device; adds 18-30mo; institutional sales blocked | Partial - consumer launch possible with liability disclaimer; institutions must wait |
| Fall detection + medication management | M | Feature creep into clinical grade; 3-6mo engineering; liability if system fails | Partial - basic accelerometer sufficient for v1; clinical validation deferred to v2 |
| Cloud dashboard + family alerts | S-M | HIPAA compliance, elderly privacy; 2-3mo build | No - core value for adult child persona |
| Service infrastructure (installation, support, logistics) | XL | Capital-intensive ($10M-$30M); multi-city hiring; supply chain complexity | No - affluent segment expects white-glove onboarding |
| Production scale 12k units annually | XL | Supply chain capex ($50M+); demand unproven; manufacturing execution risk | No - target 500-2k units yr1; scale post-validation |

**Non-Negotiable for v1 / Cut from v1 / Gray Zone Judgment Calls**

**Non-Negotiable:** Autonomous mobility, fall detection (basic), medication reminders, cloud dashboard, 24/7 support, professional installation, emergency stop and physical safety. Without these, elderly will not trust or use the product.

**Cut from v1:** Full EHR integration, advanced clinical decision-making, bathing/toileting, cognitive features (companionship), outdoor mobility, reimbursement mechanism, multi-unit coordination.

**Gray Zone (Leadership Decision Required):** Medication inventory tracking (adds compliance burden but differentiates; defer if engineering bandwidth constrained). Emergency service automation (critical for institutions, less for household beachhead; households rely on family manual 911, institutions add in v1.1). Caregiver union engagement (not needed for household; essential before senior living; initiate month 3-6 of pilot).

**Sources**

- FDA - Guidance on Software as a Medical Device: https://www.fda.gov/medical-devices/guidance-regulatory-information
- Sean O'Neill - When Code Gets Cheap, What Comes After SaaS: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (value stack and regulatory complexity in hardware-software systems)
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com (framework for MSP definition: what is desirable to customers, feasible to build, viable as business)
- Sean O'Neill - Leaders Must Walk the Value Chain: https://www.linkedin.com/pulse/leaders-must-walk-value-chain-sean-o-neill/ (revealed preference validation vs. stated intent; critical for elderly acceptance proof)