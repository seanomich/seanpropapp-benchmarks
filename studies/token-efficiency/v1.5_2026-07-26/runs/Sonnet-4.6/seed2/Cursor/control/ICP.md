**ICP Definition**

Ideal target organization: software-first companies (SaaS, fintech, developer-tools) with 50-2,000 engineers, Series B through public, headquartered in the US, UK, or Western Europe, where developer velocity is a board-level metric and engineering headcount growth is under pressure. Developer tooling is an existing budget category; Cursor displaces spend, it does not create it.

Trigger events that make the organization an urgent buyer: a competing team ships materially faster after adopting AI tools; a new CTO arrives with a velocity mandate; a GitHub Copilot pilot underdelivers on measurable output; a headcount freeze forces the same output from a smaller team.

Budget holder: VP Engineering or CTO at enterprise and mid-market; Technical Founder at SMB and startup. Procurement approval at enterprise typically involves IT security review for data handling and model routing.

**Personas Table**

Ordered by budget significance from the TAM analysis (enterprise at est $5B, individual/prosumer at est $2B, mid-market and SMB each at est $1.5B).

| Persona (Role, Buy Influence H/M/L) | Key Jobs and Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Engineering / CTO, Enterprise (H) | Approve multi-seat contracts; require SSO, audit logs, data residency proof; must show productivity ROI to board | 3 - strong feature story, enterprise compliance maturity is unconfirmed and a real risk |
| Senior Software Engineer, Enterprise (M) | Daily coding, complex refactors, multi-file changes; pain: context-switching between IDE and disconnected AI chat | 5 - codebase-aware chat and agent mode are the core product value; strong fit |
| Engineering Manager, Mid-Market (H) | Approve team tooling; need usage analytics and seat management; pain: no measurable ROI from existing Copilot license | 3 - Cursor lacks publicly confirmed admin dashboards; strong on engineering value, weak on managerial visibility |
| Individual / Prosumer Developer (H - self-buys) | Ship personal projects and contract work faster; price-sensitive; pain: free tools lack deep codebase context | 4 - Pro at $20/month is competitive; beachhead persona and internal champion pipeline for enterprise |
| Technical Founder, SMB (H) | Own entire engineering stack; obsess over speed-to-product; pain: small team cannot absorb slow tooling onboarding | 5 - PLG (product-led growth) motion and immediate setup match this persona's urgency and buying style |
| DevOps / Integration Engineer (M) | Infrastructure-as-code, CI/CD automation, multi-file configuration changes; pain: AI tools lose context across infra files | 4 - agent mode handles multi-file edits well; API extensibility for programmatic use is not publicly documented |

**Agentic Tool Builder Relevance (12-month horizon):** Within 12 months, a distinct persona is emerging - developers building internal AI agents that call Cursor or similar tools programmatically. If Cursor does not expose a documented API layer, this persona routes budget to competitors with cleaner programmatic interfaces. This is a real retention risk in the enterprise segment, where platform extensibility is a procurement requirement.

**Who Are We Missing?**

The internal champion assumption - that individual developers pull enterprise procurement - is structurally sound but unvalidated. If GitHub Copilot is bundled into Microsoft 365 agreements at the enterprise level, the CTO may never evaluate alternatives regardless of grassroots Cursor adoption. The overlooked personas here are the IT Procurement Lead (who controls vendor consolidation decisions) and the Security / Compliance Officer (whose data-handling review can block deployment regardless of engineering enthusiasm). Both can kill a deal that the VP Engineering already wants to close.

**Sources**

- [Stack Overflow Developer Survey 2023](https://survey.stackoverflow.co/2023/) - developer population and tooling adoption rates
- [GitHub Copilot blog](https://github.blog) - installed base and enterprise bundling context
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - framing for assumption validation risk in PLG-to-enterprise conversion