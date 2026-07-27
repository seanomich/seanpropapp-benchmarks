# UNIT ECONOMICS DIGEST

## VALUE CREATION (Annual per Customer)
- Incident diagnosis: 3d→12h ($10-15K/incident, 2-3x/yr)
- Feature velocity: 2w→2d ($80-120K)
- CI/CD integration: 3w custom→native GitHub Actions ($20-30K)
- Unified dashboard friction ($15-20K)
- **Total: $125-185K annually**
- **DECISION:** Premium $250-350K ACV defensible ONLY if CI/CD ships + consolidation validates (currently unproven)

## COST TO SERVE (Mid-Market)
Infrastructure $3-5K + Support/onboarding $5-8K + API/SDK $2-4K + Payment/3P $1-2K = **$11-19K total**
- **Critical assumption:** Zero incremental infrastructure for dashboard + GitHub Actions
- **Risk:** Integration complexity overruns → +$5-10K/customer (300-500 bps margin compression)

## PRICING TIERS (Usage-Based, Not Seats)
- **Starter $100K:** flags <100K, <5 teams, GitHub Actions
- **Professional $250K:** flags 100K-1M, <15 teams, multi-CI/CD, Slack
- **Enterprise $400K+:** flags >1M, unlimited teams, ArgoCD/K8s, compliance, dedicated SRE
- **Migration:** 12-month grandfathering for Pendo seat-based; 15-20% discount to Professional within 6mo

## POSITIONING
Sits between Harness ($150-200K) and Optimizely ($200-300K). **Risk:** If perceived as convenience repackaging, benchmarks against separate tools ($300K combined), pressure to 15-25% discount. **Premium justified only if** CI/CD table-stakes + adoption analytics cuts feature waste 20%+ (unvalidated).

## Y1 SCENARIOS (10/25/50 Customers)
- **Conservative:** 10@$150K = $1.5M ARR (heavy discounting, weak consolidation)
- **Base Case:** 25@$220K = $5.5M ARR (8 Starter, 12 Pro, 5 Enterprise); assumes 60-70% ICP validation, on-time GitHub Actions, 20-25% early discount
- **Optimistic:** 50@$280K = $14M ARR

## BASE CASE UNIT ECONOMICS
CAC $50-75K | LTV $550-800K | LTV:CAC 7-11x | Gross margin 65-70% | Payback 9-14 months
- **Assumes** 30-40% cross-sell from Pendo base; if <20%, ARR $3-4M, payback >18mo
- **Risk:** Pendo seat-based customers resist price increase → acquisition defaults to unproven LD net-new cross-sell

## CRITICAL UNKNOWNS
1. LD current ARR/growth (assumes $100-150M; if <$80M, targets unrealistic)
2. Cost @ 1M+ flags; % LD base >500K flags (margin risk if >40%)
3. Pendo-LD revenue overlap (consolidation cannibalization risk)
4. Harness/DataDog bundled deployment-adoption ETA 2026
5. GitHub Actions + Terraform on-time ship + <3-day CI/CD reduction validated?
6. Compliance (FedRAMP/HIPAA) WTP: premium or bundled baseline?
7. Adoption analytics adoption curve: table-stakes at what size?