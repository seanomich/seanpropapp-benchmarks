**COMPETITIVE LANDSCAPE — DIGEST**

**Vendor Map (7 competitors)**
- **Statsig** (Direct): flags+analytics+A/B native; usage-based/free; no DAP, narrower SDK ecosystem
- **Amplitude+Experiment** (Direct): best analytics+A/B+warehouse-native; per-MTU/event; no flagging, no eng buyer
- **Optimizely** (Direct): flags+web exp+CMS; enterprise annual; complex, legacy perception
- **Harness** (Adjacent): CI/CD+flags (Split.io acq)+DORA; flags secondary; no analytics/DAP; weak CPO motion
- **Growthbook** (Emerging): OSS flags+exp+warehouse-native+self-hosted; no guidance/analytics; high eng maintenance burden
- **Pendo solo**: analytics+guidance+NPS; no flagging; weak eng buyer
- **Pendo+LaunchDarkly**: analytics+guidance+flags+DORA+release mgmt; two buying offices; integration unproven at launch

**Non-Vendor Threats**
- **GenAI DIY — Medium:** basic flags buildable in 2–4 months (3–5 person platform team); full SDK/edge replication 18–30 months; pricing pressure risk: 12 months; enterprise replacement: 24–36 months minimum
- Most vulnerable: targeting rules, rollout logic, admin UI. Hardest to replicate: 20+ language SDK, sub-10ms edge eval, 99.999% uptime, Pendo behavioral data layer
- **Agentic tools — Low (now), Medium (24–36 mo):** full replacement post-2027

**Decisions / Strategic Judgments**
- **Right to win:** only vendor combining analytics+guidance+flags+DORA in one purchase — genuine white space; Statsig closest but no DAP
- **Beachhead:** est. 10–20% existing customer overlap = lowest-friction path (replaces two procurement cycles)
- **Co-sell gap is structural**, not temporary — no vendor has solved CPO+VP Eng joint motion
- **Critical requirement (DECISION):** native shared identity graph linking flag cohort membership to behavioral outcomes as first-class data model — not a dashboard integration. Without it, platform is a co-billed bundle that erodes at renewal. Bundle economics compress; platform economics compound.