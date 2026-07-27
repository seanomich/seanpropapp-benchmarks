**DIGEST — Unit Economics**

**Value event:** Flag-outcome reconciliation collapses multi-quarter manual matching → same-sprint decision. Priya Nair persona: manual flag-to-analytics matching "half a day each sprint" → minutes. FPR payback bar: ≥1 feature retired/scaled within 6 weeks of pilot. Positioning: releases are $2M+ capital-allocation decisions (10x Bolder framing). Flag delivery itself = NOT differentiated (Statsig/PostHog/Unleash/AppConfig deliver cheaper, per Competitive Landscape).

**Cost to serve (indicative, no private data):** (1) data pipeline eng for unified model (Gap Analysis: Effort L); (2) incremental storage/compute (modest vs Pendo infra); (3) compliance overhead (SOC2, residency); (4) support/CS for new reporting surface, no LD support-org consolidation ("no forced migration"). Assumption: proxy 70-80% SaaS gross margin, unconfirmed — depends on new data warehouse vs reuse of Pendo infra.

**Pricing mechanic — DECISION:** price per governed flag-to-outcome pairing (not seat/MAU). Ties revenue to release-decision volume; legible; defensible since reconciliation logic (not flag plumbing) is priced (Moat Deep Dive: flag infra Low-Medium DIY risk; unified model Medium, 6-12mo, fragile). Must ship as **add-on atop existing LD+Pendo contracts, not repriced bundle** (matches FPR; avoids consolidation objection from 3/5 JTBD personas).

**Pricing comparison:** Statsig/PostHog = bundled, usage/self-serve, lower ACV/governance depth. Optimizely = enterprise seat+usage, legacy base. Pendo+LD combined ACV > competitor entry tiers → position add-on as premium on governance/audit depth. Risk flagged: Statsig/PostHog already ship unified flag-outcome data; premium unproven until shipped.

**Scenario table (add-on ARR, incremental):**
| Scenario | $/cust/yr | 10 | 25 | 50 |
|---|---|---|---|---|
| Conservative | $15-25K | $150-250K | $375-625K | $750K-1.25M |
| Base | $30-50K | $300-500K | $750K-1.25M | $1.5-2.5M |
| Optimistic | $60-100K | $600K-1M | $1.5-2.5M | $3-5M |
Distinct from $150-250M cross-sell figure (Market Sizing/FPR — broad base penetration, 1000s accounts, 24mo).

**Migration path — DECISION:** Pendo/LD keep separate current pricing (seat/MAU + usage), per FPR. Add-on opt-in at renewal, not forced repricing. No guaranteed attach — depends on Discovery Plan Assumption 4 pricing-concept test.

**Open questions (7):** LD NRR split (Pendo-attached vs standalone); Pendo actual gross margin; Statsig/PostHog current list pricing; % shared budget owner CPO/VP Eng; CPO WTP vs 30-50% SAY/DO discount; FTE-months for unified model; discount/packaging to convert VP Eng skeptics to active pilots.