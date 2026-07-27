**PERSONAS (5 selected from ICP)**
- VP Engineering / Platform Lead — Buying Office; controls LaunchDarkly budget; anchors release-risk use case
- VP Product / CPO — Buying Office; controls Pendo budget; closed-loop value prop lives or dies on this JTBD
- Growth PM / Experimentation Lead — User; highest champion potential; structural pain from disconnected platforms
- Senior Software Engineer / SDK User — User; flag debt = retention/expansion risk for LaunchDarkly
- AI/ML Engineer (Agentic/User) — emerging expansion vector; API surface requirements material to post-acquisition roadmap

**PRIMARY JTBDs**
- VP Eng: progressive rollout tied to real-time behavioral data → catch failures before full rollout
- VP Product: behavioral impact data per flag cohort → keep/kill/iterate in days not weeks
- Growth PM: cohort definition + analytics in one workflow → no engineering ticket per experiment setup
- Sr Engineer: flag removal signal at sprint end → prevent flag debt accumulation
- AI/ML Eng: cohort-controlled routing + observable behavioral impact → validate quality/cost before full rollout

**PRODUCT GAP — EXPLICIT DECISION**
Pendo's session-based analytics does not capture per-inference signals. Sub-10ms SDK latency (LaunchDarkly relay proxy) is a hard requirement for AI/ML Eng. This gap requires explicit post-acquisition scoping; the combined platform does not deliver this on day one.

**STRATEGIC JUDGMENTS (verbatim)**
- VP Eng and VP Product JTBDs are secondary enhancements; both buyers already have point solutions meeting primary jobs individually
- Growth PM JTBD is the most genuinely underserved: manual cohort reconciliation is structural pain directly caused by two disconnected platforms
- Sr Engineer JTBD requires a net-new feature (analytics-to-flag lifecycle signaling) not yet in either product
- GTM must lead with Growth PM use case — the one JTBD the combined platform can plausibly solve today — not the broader closed-loop story the product cannot yet fully deliver