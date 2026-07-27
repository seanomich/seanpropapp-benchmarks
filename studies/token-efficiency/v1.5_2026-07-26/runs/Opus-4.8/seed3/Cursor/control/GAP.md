**Gap Executive Summary**
The press release describes a June 2028 Cursor that is enterprise-standardized, margin-durable, and governed; today's Cursor is a beloved prosumer-led editor with est $500M+ ARR but an immature enterprise motion, pass-through model margins, and no air-gapped option. The gap is moderate, not existential: the editor, bottom-up pull, and multi-model routing already exist, so the vision is mostly a go-to-market and governance build, not a product reinvention. The critical path is converting prosumer love into governed enterprise contracts (admin depth, spend caps, data-residency) while moving defensibility off rented tokens onto proprietary context and owned models. The two genuinely hard, long-lead items are air-gapped deployment and a production-grade, cost-controlled agent/CLI API.

**Minimum Sellable Product (MSP)**
The minimum a mid-market engineering org would actually pay an enterprise contract for, not just trial:
In: VS Code-compatible AI-native editor with whole-codebase context and reliable multi-file edits (exists); SSO and centralized seat management; privacy mode with SOC 2 and at least one data-residency answer; an admin console with per-team usage visibility and hard spend caps; multi-model routing including at least one Cursor-owned model to anchor margin; usage-based billing with predictable enterprise controls.
Out of MSP: air-gapped/on-prem deployment; a fully mature, broadly documented agent/CLI orchestration platform; the 1,800-customer scale claim; validated published ROI benchmarks. The MSP wins cloud-permitted tech, fintech, and SaaS orgs of 50–2,000 engineers, the core SAM, and explicitly defers regulated/defense.

**Effort and Risk for Critical Gaps**

**Enterprise governance depth (admin console, spend caps, usage analytics) - M.** Risk: shipping controls that look governed but fail real procurement/CISO scrutiny, stalling conversion. If not closed: no credible v1; this is the conversion gate. Non-negotiable.

**Data-residency + privacy at audit grade - M.** Risk: residency options that do not clear EU or regulated-adjacent audits. If not closed: bottom-up wins die at the CISO. Non-negotiable for cloud-permitted v1.

**Owned models to defend margin - L.** Risk: training/capex spend without closing the cost gap versus rented frontier models; quality lag pushes power users back to lab CLIs. If not closed: v1 still launches, but the investor margin thesis stays unproven and the exit re-rating is at risk. Major, partially closable.

**Production agent/CLI API with spend controls - L.** Risk: labs (Claude Code, Codex) lock in the programmatic workflow first; Cursor's fastest-growing job migrates to commodity calls. If not closed: v1 is credible for IDE buyers but cedes the agentic-builder segment. Major.

**Air-gapped/on-prem - XL.** Risk: heavy build chasing demand that may prefer Copilot incumbency. If not closed: v1 is fully credible for cloud-permitted SAM; only the est $2–3B regulated pool is forgone. Cut.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-Negotiable for v1:** whole-codebase context and compiling multi-file edits; SSO and seat management; privacy mode plus SOC 2; admin usage visibility and spend caps; at least one owned model in the routing mix. Without these, leaders cannot govern, finance cannot predict spend, and the press release's central promise (speed without surrendering code or cost) is unbacked.

**Cut from v1:** air-gapped/on-prem; the 1,800-org scale proof; published per-segment ROI benchmarks; a fully mature agent-orchestration platform. These gate v2/v3 segments (regulated, programmatic) but are not required for initial enterprise traction.

**Gray zone (flag for discussion):** (1) How complete must the CLI/agent API be at v1 - thin governed wrapper now to plant a flag, or wait for depth and risk the labs locking in? Recommend ship thin-but-governed early. (2) Depth of data-residency at launch - single region versus multi-region; affects EU mid-market reachability. (3) Whether owned-model coverage must span all edit types at v1 or only the high-volume autocomplete/edit paths.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| 1,800 governed enterprise orgs standardized on Cursor | Prosumer/startup-led ARR; enterprise a minority, motion young | Major | Build (GTM) |
| Privacy mode, SOC 2, real data-residency clears audit | SOC 2 and privacy mode exist; residency depth and audit breadth unproven at scale | Critical | Build |
| Routes across own models and frontier labs; never captive | Routing exists; owned models (Composer, Supermaven) early; still largely rents | Major | Build/Buy |
| CLI/background agents wired into CI with hard spend caps | CLI/agents emerging; API maturity and cost controls unproven | Major | Build |
| Not yet air-gapped (stated limitation) | Accurate; no air-gapped offering today | Minor (for cloud SAM) | Build/Partner (defer) |

Sources:
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - feasibility framing for effort and gap classification
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - margin and owned-model defensibility basis
- [Cursor](https://cursor.com/) - current product, pricing, enterprise controls (company-sourced, treat with skepticism)