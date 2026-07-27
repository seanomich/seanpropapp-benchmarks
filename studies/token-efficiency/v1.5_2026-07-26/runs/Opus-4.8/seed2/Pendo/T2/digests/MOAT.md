## DIGEST — Moat Deep Dive

**Framework:** Helmer 7 Powers (durability scoring 1-5).

**7 Powers scores (Pendo+LaunchDarkly combined):**
- Switching Costs: **3** → — strongest; LD SDKs/Terraform/pipeline glue embedded in CI/CD (Activity Moat) + Pendo adoption data non-portable (Data Moat). Implementation-rooted costs erode w/ AI; data-rooted hold.
- Process Power: **3** → — LD low-latency multi-language SDK fleet + edge delivery (Complexity/Accountability Moat); enterprise governance/audit. Scarce, durable.
- Cornered Resource: **2** → — valuable not exclusive; Amplitude has comparable data.
- Branding: **2** ↓ — no 2-3x pricing power; PM-culture acquisition risks LD dev trust.
- Scale Economics: **2** → — no infra cost edge vs AWS AppConfig.
- Counter-Positioning: **2** ↓ — Amplitude (flags), Harness (CI/CD+Split), Statsig (all three) already follow.
- Network Effects: **1** → — none; benchmarks hypothesis only.

**Key decision:** Two durable Powers (Switching Costs, Process Power) sit in acquired developer asset, NOT the experimentation wedge (structurally undefensible — Statsig-in-OpenAI, OpenFeature). Underwrite to durable Powers; treat consolidation + experimentation as upside, not base case.

**Replication times-to-build:** basic flags 2-4wk; flag-to-adoption join 1-3mo; product analytics+guidance 6-12mo; enterprise governance/audit 18-36mo; sound experimentation 12-24mo (Statsig already cheap).

**3 Riskiest Assumptions:**
1. Consolidated CPTO budget co-purchases both layers — credibility **low-to-moderate**; evidence attitudinal, budgets observed separate.
2. LD dev trust/SDK reliability survives integration — **moderate**, #1 value-destruction risk; talent retention; degradation pushes to Unleash/GrowthBook/hyperscaler config.
3. Defensible loop (native flag-to-adoption link + headless agent-callable control plane) ships in **18-24mo** before experimentation commoditizes — **moderate**, narrow window.

**Positioning:** Won't win on flag price (use OpenFeature for commodity); sell embedded governed loop + reliability.