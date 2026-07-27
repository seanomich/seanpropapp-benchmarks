**ICP Definition**

Ideal organization: software-first companies with 50-500 developers, Series B through mid-market scale, headquartered in the US or Western Europe, building on public cloud with no air-gap requirement. Adjacent fit extends to digital-native enterprises (SaaS vendors, fintech platforms, e-commerce tech teams) willing to move on a 30-90 day procurement cycle.

Trigger events creating urgency: engineering headcount freeze paired with a board-level productivity mandate; new CTO benchmarking tools against peers; failed GitHub Copilot rollout; Series B/C raise with investor pressure on engineering cost per feature.

Budget holder: VP Engineering or Head of Engineering controls tooling spend at SMB and mid-market. At enterprise scale, IT security and procurement own the contract; the VP Engineering is the internal champion.

**Personas** (ordered by budget significance from TAM: enterprise $300K-$2M+, mid-market $80K-$200K, SMB $12K-$20K, prosumer $240/yr)

| Persona (Role, Buy Influence H/M/L) | Key Jobs and Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Engineering / Head of Eng, SMB-Mid-market (H) | Justify tooling ROI; hit sprint velocity targets without headcount growth; reduce context-switching | 5 - core ICP; PLG converts individual usage to team licenses; deal size aligns with accessible spend pool |
| Individual Developer / Prosumer (H, internal champion) | Ship faster; reduce boilerplate; stay in flow state; avoid doc-switching | 5 - product built for this persona; highest retention driver; PLG wedge into team and SMB contracts |
| Staff / Senior Engineer, Mid-market (M) | Architect complex features with AI assistance; evaluate tool quality before recommending to leadership | 4 - strong daily use case; key influence on VP Engineering recommendation; security concerns partially addressed |
| CTO, Enterprise (M) | Drive AI transformation narrative; reduce engineering cost per feature; satisfy board AI strategy mandate | 3 - strategic fit strong; enterprise readiness gaps (SOC 2, SSO, audit logs, private deployment) block regulated verticals |
| IT Security / Procurement Lead, Enterprise (M gatekeeper) | Enforce vendor approval; validate data handling; prevent IP leakage via LLM context window | 2 - active friction point; codebase-indexing model raises IP and data residency concerns not yet fully resolved |
| Platform / DevOps Engineer, Agentic User (L) | Automate code review pipelines; integrate AI into CI/CD; build internal tooling via Cursor API or CLI | 4 - emerging fit; programmatic interfaces early but growing; highest 12-month upside as "Agentic Tool Builder" usage matures |

Within 12 months, the Agentic Tool Builder persona (engineers building internal AI agents that call Cursor-style code-generation APIs programmatically) is likely to become a significant expansion vector. This is the persona most likely to drive enterprise platform contracts rather than seat-based licenses, and it should be tracked as a leading indicator of enterprise ACV growth.

**Who Are We Missing?**

The internal framing over-indexes on the English-speaking enthusiast developer and under-weights two segments: non-English development ecosystems (China, Japan, Germany), where local competitors dominate and Cursor's market share is limited; and regulated-industry engineering teams (financial services, healthcare IT, defense), which represent est 40% of the large-enterprise spend pool but require private-cloud or on-premise deployment Cursor does not yet offer. If enterprise is the long-term ACV engine (as the TAM sequencing implies), the IT security and procurement personas are not a footnote: they are the constraint that determines whether the PLG motion converts into durable, multi-year contracts.

**Sources**

- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - developer tool adoption, persona validation
- [Evans Data Global Developer Population 2023](https://evansdata.com/) - dev headcount figures carried from prior module
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - persona assumption validation framing