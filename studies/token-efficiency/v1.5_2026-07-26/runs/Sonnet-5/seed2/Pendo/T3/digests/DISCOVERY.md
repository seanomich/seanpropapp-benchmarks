**DIGEST — Discovery & Validation Plan**

**Principle:** NIHITO — validate with real prospects/clients, not internal consensus. Positioning Statement + Future Press Release describe a unified platform that doesn't exist yet; buyer co-adoption and unified-data-model feasibility must be externally tested.

**Core question:** Will Pendo + LaunchDarkly buyers co-adopt one bundled system, and can the unified data model ship without breaking Platform/Release Engineer's job.

**Sequencing:**
- Early Adopter track (wks 1-4): existing Pendo accounts manually stitching Pendo+LD → fastest case study, targets $150-200M beachhead.
- Core TAM track (wks 3-8): CTO/CIO-led net-new enterprise consolidation → tests $600-800M opportunity (platform thesis).
- **Decision rule:** weak Early Adopter signal → halt Core TAM pitch before further spend. Weak Core TAM signal → exit-multiple thesis unsupported regardless of near-term bookings.

**Assumptions table (risk / method / success criteria & deadline):**
1. PM+Platform Eng co-adopt bundle (Desirability+Viability, both tracks). Risk: deal = two logos, exposed to Statsig. Method: interview 8-10 paired PM/Eng contacts + 3-5 accounts who chose Statsig/Split/Harness. Success: ≥60% paired accounts endorse, no Eng objection; wk4.
2. Unified data model, zero added latency (Feasibility, both tracks). Risk: LD churn to Split/Harness/Statsig/Unleash, hits $80-120M and $600-800M. Method: prototype test, 6-8 Staff Platform Engineers. Success: confirmed 0ms latency AND ≥5/8 "no friction"; wks2-6.
3. Category convergence is real buyer behavior (Desirability, Core TAM). Risk: $600-800M segment overstated. Method: 10-12 CTO/CIO interviews + Statsig-switcher interviews. Success: majority unprompted describe as one procurement decision; wk8.
4. Pendo+LD stitchers pay bundle premium (Desirability+Viability, Early Adopter). Risk: $150-200M beachhead fails. Method: 12-15 interviews at renewal windows + historical discount/attach data. Success: ≥50% willing, ≥3 signed pilots; wk4.
5. LD engineering-led/no-PM accounts retain value under bundling (Desirability, Core TAM/LD-to-Pendo). Risk: $150-200M segment overstated, OSS churn (Unleash/Flagsmith). Method: 10 LD-only interviews + OSS-switcher interviews. Success: <15% churn-likely, ≥30% see standalone analytics value; wk6.

**Artifact:** 7-question VP Eng/Staff Platform Eng interview script targeting co-adoption assumption (workflow today, reconciliation cost, combined-system worry, past migration triggers, latency sensitivity, budget ownership, standalone-vs-bundled preference).