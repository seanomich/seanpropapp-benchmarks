**DIGEST — Unit Economics**

**Value Driver:** Cycle-time compression via agentic multi-file editing (Composer), not autocomplete. Basis: hypothetical/unvalidated customer quotes (Owen Marsh: ~half review time; Maya Torres: 2 features/time-of-1; Priya Nandan: ~1hr/day saved).

**Value Estimate:** Loaded eng cost $150K-250K/yr × 15-25% cycle-time gain → **est $25K-60K/yr value/active seat**. Excludes unquantified time-to-market revenue impact. Directional only — needs real usage telemetry (PRs merged, review cycles, deploy freq) before anchoring pricing.

**Cost to Serve (indicative, not actual COGS):** Model inference (largest variable cost, Anthropic/OpenAI pass-through+markup); indexing/retrieval infra; support/onboarding (low self-serve, high enterprise); governance infra (unbuilt, capex-like). **Gross margin est 40-60%** vs. horizontal SaaS 70-80%, due to inference pass-through.

**Pricing Mechanic (DECISION):** 3-part hybrid, additive to existing seat model: (1) base seat fee; (2) usage-based overage on premium model calls (existing practice); (3) enterprise governance platform fee (per-org/seat-tier), gated on Gap Analysis MSP shipping. Defensible vs. OSS (Cline/Aider lack governance) and Copilot (tenant-bound); NOT defensible vs. Anthropic/OpenAI first-party CLIs if they ship governance first (Moat Deep Dive: 0/7 Powers >2).

**Pricing Comparison/DECISION:** Cursor $20-40 self-serve/$40+ enterprise ≈ parity w/ Copilot ($19-39), JetBrains AI ($10-30); below Windsurf (est $15-60); OSS agents undercut all. **Hold core seat at parity; add governance fee as premium once shipped** — penetration-to-premium glide path, not day-one premium.

**Scenarios (blended ACV):** Conservative $15K → $150K/$375K/$750K (10/25/50 customers); Base $50K → $500K/$1.25M/$2.5M; Optimistic $150K → $1.5M/$3.75M/$7.5M. Conservative=SMB-only, no governance attach; Base=moderate mid-market, parity pricing; Optimistic=enterprise-weighted + governance attach. Does NOT reconcile with Market Sizing SOM ($500M-1.2B, thousands of self-serve accounts vs. this table's 10-50 named logos).

**Migration DECISION:** Keep current seat price stable (no cliff); governance fee = opt-in enterprise tier tied to renewals; grandfather existing customers 1-2 renewal cycles w/ early governance access as incentive. Mirrors Copilot's Business/Enterprise layering.