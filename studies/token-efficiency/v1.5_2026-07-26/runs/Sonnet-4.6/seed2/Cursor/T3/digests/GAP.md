**GAP ANALYSIS DIGEST**

**Figures & Entities**
- Est $100M+ ARR (PLG-driven, Senior Developer level)
- $9B valuation thesis
- Target: 8,000+ enterprise orgs by 2028
- ACV range: $50K–$150K (250–2,000 developer orgs)
- Private VPC cert timeline: 9–12 months (legal/audit cycles, independent of code)
- Persistent indexing timeline: 18–24 months
- Headless API window: 12 months before Platform Engineers bypass Cursor to OpenAI/Anthropic directly
- DORA dataset: 18+ months minimum; cannot be accelerated by hiring
- Competitive threat: M365 Copilot bundling compresses enterprise price tolerance; Tabnine holds regulated-enterprise moat without private VPC

**Effort Ratings**
- Private VPC: L (engineering) / Major (certification)
- Persistent org indexing: XL
- Headless API/MCP: M
- DORA dataset: XL, time-bound

**Decisions**
- MSP = current Cursor (agent-mode, whole-codebase context, VS Code UX) + SOC 2 Type II + data residency guarantees + basic team productivity dashboard (sprint completion, PR cycle time) + annual enterprise contracts with SLA and signed DPA
- Non-negotiable for v1: SOC 2 Type II, private VPC or documented data residency, annual contracts + signed DPA, basic in-app productivity metrics
- Cut from v1: persistent org knowledge graph, headless API/MCP, DORA benchmarks, HIPAA/FedRAMP, full CI/CD integration
- Gray zone judgment: lightweight 30-day session history signals roadmap only if engineering lead can openly defend limitation scope as staged rollout; do not ship as finished capability

**Critical Path Judgment**
Both architectural gates (persistent indexing, private VPC) must ship within 12–18 months. If either slips, $9B valuation thesis has no credible structural support. Stateless indexing = zero switching cost, no data moat, no structural counterargument to Copilot bundling on price.