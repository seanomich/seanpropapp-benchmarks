**DIGEST: JOBS TO BE DONE ACQUISITION ANALYSIS**

**PERSONAS & BUDGET CONTROL**
- VP Eng/CTO: Controls 60% acquisition budget; deployment risk and velocity drive decisions
- VP Product/CPO: Primary Pendo buyer; co-sponsors LaunchDarkly when linked to product metrics  
- Senior PM/Director: Daily Pendo user; feature release-adoption validator
- Senior Eng/Eng Manager: Primary LaunchDarkly user; deployment-safety buyer
- Platform/DevOps Lead: Infrastructure budget holder (ICP gap flagged); cross-sell gatekeeper

**SWITCHING TRIGGERS**
- VP Eng/CTO: 3rd production incident | acquisition standardization | CFO consolidation
- VP Product/CPO: Missed engagement OKR | board scrutiny on ROI | instrumentation overhead
- Senior PM/Director: Launch delayed by instrumentation | analytics decision gap | engineering blocked
- Senior Eng/Eng Manager: Production incident (incomplete rollout) | manual orchestration fatigue | VP velocity pressure
- Platform/DevOps: >3-week integration cost | stack incompatibility (K8s, Terraform, GitHub Actions) | API gaps

**CRITICAL INTEGRATION REQUIREMENT**
Programmatic access (REST APIs, webhooks, GitOps) non-negotiable. Without CI/CD integration, adoption stalls; defaults to Harness/CloudBees.

**STRATEGIC ASSESSMENT**
- Secondary efficiency job (consolidation, workflow speed)—not primary problem solve
- Loose integration perceived as vendor rebranding only → loses to Harness (deployment+analytics) and DataDog (flags+observability)  
- Success metric: Unified workflow (flags → adoption metrics → analytics in one UX)
- **Critical failure point:** Platform/DevOps without strong CI/CD APIs = no cross-sell = acquisition fails
- Positioning: Defensive (block Optimizely/Harness defection) + offensive (leverage LaunchDarkly credibility into infrastructure)