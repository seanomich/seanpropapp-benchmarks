**DIGEST — Unit Economics**

**Value Creation**
- Highest-value activity: verified, mergeable multi-file output (not code suggestions).
- Only Fit=5 persona: Staff/Senior Engineer (per JTBD module).
- Illustrative claim: 12-file cross-repo change, 2-3 days → same-day = ~60-80% time compression on discrete task class (boilerplate/refactors/cross-file), not total output. Unverified/directional.
- CTO/Compliance = Fit=2; value risk reduction (auditability, IP provenance) over throughput.

**Cost to Serve** (indicative, public-info based, not Anysphere financials)
- Dominant variable cost: model-inference COGS (OpenAI/Anthropic/other API), scales with usage.
- Secondary: IDE fork + context-indexing compute (moderate/semi-fixed); support/onboarding (low self-serve, higher Business/Enterprise); compliance build (SOC 2 Type II, SSO, audit logging, data residency) = 12-18mo non-revenue cost center (per Gap Analysis).
- Unverified: model API cost as % revenue (industry pattern 40-60% for wrapper tools); enterprise compute pass-through vs fixed pricing; indexing cost at monorepo scale.

**Pricing Mechanic — DECISION**
- Recommend hybrid: low seat floor (IDE + unlimited standard completions) + metered "verified merged output" layer (charge per human-approved merge, not per token/API call).
- Ties to 10x Alternative Positioning (unshipped). Defensibility contingent on Cornered Resource/orchestration moat hardening (scored 1 in Moat Deep Dive) — else easily copied.

**Pricing Comparison** (list price/mo)
- Copilot Biz/Ent: est $19/$39; Cursor Pro/Biz: $20/est $40; Claude Code: usage-based; Windsurf: credit-based/discounted; Amazon Q: free/est $19.
- Cursor = parity-to-premium vs Copilot; Copilot's marginal cost ~$0 inside GitHub/M365 bundle — Cursor premium must justify via velocity, not features.

**Scenario Analysis** (mid-market/enterprise ACV, not seats)
- Conservative: est $30K ACV → 10/25/50 customers = est $300K/$750K/$1.5M.
- Base: est $75K ACV → est $750K/$1.9M/$3.75M.
- Optimistic: est $150K ACV → est $1.5M/$3.75M/$7.5M.
- Optimistic requires trust layer shipped before Copilot Enterprise renewal window closes.

**Migration Path — DECISION**
- No forced migration. Grandfather seat pricing 12-18 months; launch merge-metered tier as opt-in "Agent Pro" add-on, priced for net savings for efficient heavy-agent users.