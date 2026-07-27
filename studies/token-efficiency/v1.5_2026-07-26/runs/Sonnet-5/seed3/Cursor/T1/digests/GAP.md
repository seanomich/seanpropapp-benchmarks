**MODULE: Gap Analysis — DIGEST**

**Core finding:** FPR's central claims (SOC2 same-day export, 84% first-pass PR acceptance, weekly shipping @ 8-person scale) all depend on ONE unbuilt capability: exportable, per-diff audit log for agent-mode changes. Audit-trail/governance layer AND headless/CI-native capability = 18-24 months out per FPR. Only cross-model routing exists today, unpackaged as trust feature.
**Critical path decision:** Ship provably-reviewable agent-change log BEFORE claiming governance differentiation vs Copilot.

**MSP — IN:** Business/Enterprise tier agent-mode change log (who approved, what changed, which model, per-diff), exportable CSV/PDF; multi-model routing as user-facing selectable setting; documented (even limited) headless CLI/API to retain AI Platform Engineers.
**MSP — OUT v1:** on-prem/air-gapped, automated continuous SOC2 export, full PR-acceptance dashboard, deep headless/IDE parity. Sells "provably reviewable AI agent changes" to mid-market compliance-adjacent buyer, NOT "regulated-enterprise-ready."

**Gap table (5 items, Effort/Risk/Action):**
1. Exportable audit log — Effort M; blocks launch; risk = scope creep to full compliance product. Action: Build.
2. On-prem/air-gapped — Effort XL; risk = multi-year distraction, lowest-fit segment (2/5 ICP). Action: Partner/Defer.
3. Headless/CI-native + API — Effort L; near non-negotiable (validates "supplier becomes competitor" thesis if lost). Action: Build (minimal).
4. Cross-model routing as trust feature — Effort S-M; risk = convergence erodes differentiator. Action: Validate before Build (gray zone; desirable+feasible, viability unproven — test Discovery Plan assumption #2 first).
5. PR-acceptance metrics (61%→84%, -50% reverted diffs) — Effort S; illustrative, unmeasured; reputational risk if quoted externally. Action: Build instrumentation.

**Non-negotiable:** audit log; minimal API; real telemetry before quoting metrics. **Cut:** on-prem, standalone compliance dashboard, full CLI parity.