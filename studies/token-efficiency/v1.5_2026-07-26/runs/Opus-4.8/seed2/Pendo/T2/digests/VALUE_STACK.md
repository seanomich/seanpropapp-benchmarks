# DIGEST: Value Stack

**Scope:** Pendo + LaunchDarkly combined entity; ICP = product-led software orgs running continuous delivery.

**Core placement decision:** Combined entity is a **System of Context play wrapped around a Horizontal Platform asset** — NOT a System of Record, NOT Vertical SaaS. Defensibility lives in TWO layers: (1) proprietary loop data, (2) SDK reliability. NOT in the experimentation/focused-app layer the deal is priced on.

**Value Stack layers + 24-mo outlook:**
- End Customer: est $40–200K/yr per account, 10x+ value received — Holds
- Internal IT/DIY (OpenFeature + GrowthBook + warehouse SQL): Winner (cheaper to assemble)
- System of Record/Context (Pendo adoption + LD release-state data): core moat — Winner (data compounds)
- Focused App / experimentation (contested wedge): est $1–1.5B category — Loser (Statsig/OpenAI commoditize)
- Commodity SaaS (basic flags/events): Loser (race to zero)
- Horizontal Platform (SDKs/edge, LD reliability): est $1.5–2.5B — Holds (reliability scarce)
- Foundation Models/Cloud: consumed not owned — Winner (surplus accrues upstream)

**Cost Cost Curve:** cost to produce equivalent code halves ~every 12 months. Experimentation overlay = single most replicable capability.

**Timeline decisions (load-bearing):**
- Experimentation wedge materially weaker within **12 months**.
- Governed-platform proposition holds **24–36 months** ONLY if by **month 18–24** two capabilities exist: (1) native supported flag-to-adoption link (the MSP); (2) headless agent-callable control plane preserving LD SDK trust. Miss → degrades to two standalone tools competing on price.

**Jevons verdict:** Entity sits **in the middle, drifting toward commodity pressure** on experimentation; surplus-capture potential on data+reliability. Three conditions to capture surplus: (1) loop data = cross-account benchmark; (2) governance/audit = certified standard in regulated verticals; (3) become default agent-callable control plane.

**Strategic mandate:** shift defensibility from "we join flags and analytics" to "we own the trusted, governed, agent-callable record of what shipped and what it did"; resist UI-first PM culture starving developer roadmap.