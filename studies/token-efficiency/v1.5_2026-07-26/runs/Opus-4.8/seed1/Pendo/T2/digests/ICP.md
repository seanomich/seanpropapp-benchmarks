**DIGEST: Ideal Customer Profile**

**ICP — Org**
- B2B software / software-led enterprises, 200–5,000 employees, $50M–$2B revenue
- Mature product+eng, continuous delivery; HQ North America or EMEA; post-PMF, scaling release velocity
- Sweet spot: orgs running Pendo (analytics/DAP) that also ship behind feature flags

**Triggers**
- Production incident from un-gated release; trunk-based/continuous deployment adoption; Statsig/Amplitude renewal forcing analytics+flags+experiments consolidation; new VP Eng/CPO mandating release governance; M&A tooling unification

**Budget holder (DECISION)**
- Historic buyer: CPO/VP Product (Pendo's buyer)
- Strategic test: whether Pendo can win VP Engineering/Platform Eng budget (LaunchDarkly's buyer) — today a separate cost center
- High-value path: joint sponsorship by both, or a CTO owning both

**Personas (Role, Influence, Pendo Fit 1–5)**
- CPO/VP Product — H — **5** (core buyer; "measure + experiment" loop = the thesis)
- VP Eng/Platform Eng — H — **2** (critical net-new buyer; weak/no eng trust)
- Product Manager — M — **4** (strong if flag exposure flows into Pendo)
- Senior/Platform Engineer — M — **3** (fit via LD; loyal to LD not Pendo)
- Growth/Experimentation Lead — M — **4** (benefits most from convergence; product overlap must be rationalized)
- Integration/DevTools Engineer — M — **3** (LD API strong; Pendo thinner)

**Agentic Tool Builder (12-mo)**
- AI agents create/toggle flags programmatically; LD API/SDK + audit/governance = genuine moat; reason combined entity > two point tools. Confidence: medium (enterprise adoption early, demos not deployed)

**Gaps / Risk (JUDGMENT)**
- "One budget, one buyer" assumption too narrow; cross-sell may stall at org chart
- Missing segments: SRE/DevOps & Release Eng (true flag owners), Security/Compliance (audit, SOC2), FinOps (LD cost control)
- Key risk: eng distrust of product-suite acquisition → retain LD until renewal, defect to Statsig/Unleash. Net-new logos outside Pendo base unproven