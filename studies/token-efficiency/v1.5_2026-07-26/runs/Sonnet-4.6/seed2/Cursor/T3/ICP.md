**ICP Definition**

Ideal target: tech-forward companies (SaaS, fintech, digital natives) with 50-5,000 software engineers, headquartered in US, UK, or Canada, Series B+ or publicly listed. VS Code is the primary IDE, engineering velocity is a C-suite priority, and at least one prior AI tool trial (Copilot, Tabnine) has already occurred - meaning the buyer is educated, not skeptical of the category.

Trigger events: engineering headcount freeze with delivery targets unchanged; GitHub Copilot enterprise contract renewal creating a compare-and-switch moment; CTO mandate to ship faster without adding headcount; competitor releasing AI-assisted features faster than internal teams can respond.

Budget holder: CTO or VP Engineering controls enterprise procurement above est $50K/yr. Engineering Manager controls team budget at SMB scale (est $5K-25K/yr). Individual developers self-serve at prosumer tier - no procurement required.

**Personas**

| Persona (Role, Buy Influence) | Key Jobs and Pain Points | Cursor Fit (1-5) |
|---|---|---|
| CTO / VP Engineering, Enterprise 200+ devs (H - Buying Office) | Ship more without headcount growth; justify AI tooling ROI to CFO; enforce IP and security policy on AI-generated code | 3 - product fit is strong but compliance gaps and hyperscaler bundling undermine deal closure |
| Engineering Manager, SMB 10-200 devs (H - Buying Office) | Unblock team throughput; reduce senior-dev review bottlenecks; trial tools at low risk before committing full team | 4 - Business tier pricing and PLG trial path lower procurement friction materially |
| Senior / Staff Developer, Individual Contributor (H - Key User and PLG Gateway) | Deep context across large codebases; multi-file refactors without context loss; reduce switching between editor and AI chat | 5 - whole-codebase indexing and agent-mode are primary differentiators versus Copilot line-completion |
| Security / Compliance Lead, Enterprise (H - Buying Office Veto) | Prevent IP leakage via third-party model API calls; audit AI-generated code; meet SOC 2 and data residency requirements | 2 - external model API dependency (OpenAI, Anthropic) is a structural blocker; no on-prem option at scale unlike Tabnine |
| Platform / Integration Engineer (M - Agentic/Integration User) | Embed AI coding tasks into CI/CD pipelines; automate boilerplate generation; invoke agent-mode actions programmatically | 3 - agent-mode exists but a documented headless API or MCP server integration is not yet a primary product surface |

**Agentic Tool Builder - 12-Month Relevance**

High. Enterprise teams are already building internal coding agents on OpenAI and Anthropic APIs. If Cursor ships a headless agent API or MCP (model context protocol) server support, the internal agent builder becomes a material procurement persona - particularly at accounts where custom tooling is preferred over third-party SaaS. This is a 12-month window before hyperscalers commoditize the surface.

**Who Are We Missing?**

Three under-served segments the current ICP framing misses: (1) regulated-industry developers in banking and healthcare who require on-prem or private VPC deployment - currently a structural mismatch that Tabnine owns; (2) non-English-first developer communities representing est 40-50% of global developers (SlashData 2024) who face friction with English-centric UX and documentation; (3) junior and bootcamp developers - low willingness-to-pay today but disproportionate influence on enterprise tool adoption as they move into senior roles. If Copilot captures this cohort through GitHub Student Pack, it compounds long-term switching costs against Cursor.

**Sources**

- [SlashData Developer Nation 2024](https://www.slashdata.co/developer-nation) - non-English developer population share estimate
- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024) - VS Code IDE share and developer segment sizing
- Prior module outputs (TAM segments, competitive set, ARR anchor) - persona prioritization by budget pool size