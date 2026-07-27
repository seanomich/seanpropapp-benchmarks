# GO-TO-MARKET DIGEST

## BUYER MOTION & COLLISION
- **Current baseline:** Pendo (VP Product, $150–500K ACV, 6–12m cycle) vs. LaunchDarkly (VP Engineering, $200–600K ACV, 3–6m cycle)
- **Overlap:** <10% (no cross-sell motion to date)
- **Decision:** Sales-led (enterprise $300–600K ACV); multi-threaded closing (both buyers, parallel approval)

## BEACHHEAD & CHANNEL ALLOCATION
- **Beachhead:** Pendo existing customers (>500 employees, multi-weekly release cadence) already using LaunchDarkly standalone
- **Target cycle:** 60–90 days (vs. 6–12 for net-new)
- **Year 1 revenue split:** 50% Pendo expansion | 30% competitive displacement | 20% net-new
- **Month 6 targets:** 25–35% attach rate across 50-customer pilot; ≥$300K ACV; >$2M net-new pipeline run-rate
- **Reallocation trigger:** If Pendo attachment <25% by month 4, shift capacity to displacement + net-new

**Primary channels:**
1. Pendo account-manager-led expansion (co-invite both buyers)
2. Competitive displacement outbound (LaunchDarkly + Amplitude/Statsig customers; $100–150K bundled discount)
3. Technology partnerships (AWS, GCP, GitHub bundle positioning)
4. Analyst/community evangelism (G2, Gartner, engineering blogs)

## BLOCKING DEPENDENCIES (Revenue-Impact Rank)
1. SDKs (8+ languages, feature-parity to standalone)
2. CI/CD integrations (GitHub Actions, GitLab CI, Jenkins; <150ms latency, kill >300ms)
3. Compliance: SOC 2 Type II + GDPR at launch; HIPAA + FedRAMP month 6
4. Audit trail, kill switches, instant rollback (zero latency regression)
5. Customer references: 3–5 enterprise SaaS in production 30+ days (1–3 day decision-cycle reduction, +10–15% quarterly feature velocity)
6. 24×7 engineering support (<1 hour critical response)
7. Transparent latency benchmarks pre-launch

## LEADING INDICATORS (W1–M6)
- **Move 1 (W1–4):** 2–3 Pendo pilots live; validate <100ms flag-eval latency at 1K flags/sec
- **Move 2 (W6–8):** 1–2 competitive displacement pilots closed (<4m cycle)
- **Move 3 (M2–3):** Pendo survey (20 customers): adoption visibility must be top-3 pain for 60%+; <40% signals narrative risk
- **Move 4 (M3–6):** 10+ Pendo customers signed; <2% churn threshold (>5% triggers exec review)

## CRITICAL PITFALLS
1. Channel scatter (split focus, dilutes narrative, raises CAC) — mitigate: 60-day allocation discipline
2. Engineering-feature debt (sales commits to unbuilt SDKs/CI/CD) — mitigate: proof-of-concept by week 3
3. Buyer-education gap (90-day sales ramp per seller on engineering/compliance narrative)
4. Narrative contradiction ("adoption first" vs. "velocity first") — unified positioning required pre-outreach
5. Competitive response (Statsig/Split.io integrations in 9–12m; exit multiple compresses 12–15x → 10–11x)
6. Latency cascades (promises <150ms; discovers 2×cost, 6m delay) — month 2 bench-test with public results

## NON-NEGOTIABLES
- **Ship date:** Q4 2028 (locked; delays compress investor window)
- **Churn tolerance:** <2% during transition (>5% = cannibalization signal)
- **Sales cycle variance:** Pendo expansion 60–90d (proven baseline); displacement 4–6m; net-new 6–12m