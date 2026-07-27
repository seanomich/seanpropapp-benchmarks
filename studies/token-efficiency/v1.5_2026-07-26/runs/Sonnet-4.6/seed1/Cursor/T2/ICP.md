**ICP Definition**

Ideal target: software product companies and tech-enabled enterprises with 10-500 developers, running modern cloud-native stacks, using VS Code as the primary editor, based in the US or Western Europe. Engineering culture values developer velocity over tooling cost minimization. Teams are building proprietary software, not maintaining legacy systems.

Trigger events: new CTO or VP Engineering benchmarking the tooling stack, board pressure to demonstrate AI adoption, a competitor engineering team visibly shipping faster, or developer retention issues surfacing in surveys.

Budget holder: CTO at SMB (under 100 developers); VP Engineering or Head of Platform Engineering at mid-market. Individual Pro subscriptions are often expensed directly by developers; enterprise consolidation above est $10K annual spend requires IT or procurement sign-off.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs and Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Engineering / CTO, Mid-Market (Buying Office, H) | Owns developer productivity KPIs; needs SSO and SOC 2 before approving enterprise rollout; worried about vendor lock-in to a startup | 3 - strong product, but compliance gaps actively gate deals |
| Engineering Manager, SMB (Buying Office + User, H) | Controls team tooling budget, often expenses Cursor directly; wants team velocity lift with minimal procurement overhead | 4 - PLG motion is well matched; Business tier pricing is competitive |
| Senior Developer / Tech Lead (Key User, H) | Daily multi-file coding and review; frustrated by context-switching between editor and AI tools; wants deep codebase awareness | 5 - core value prop directly solves this; strongest satisfaction signal |
| Individual Developer / PLG (Key User, M) | Learning new codebases, writing boilerplate, debugging; on personal card or employer expense; price-sensitive | 4 - strong fit; retention risk if Copilot bundles deeper at near-zero marginal cost |
| Platform / DevOps Engineer (Agentic/Integration, M) | Evaluates API extensibility and security posture for team-wide deployment; builds CI/CD automation | 3 - agent mode maturing; MCP integration surface limited vs. enterprise expectations |
| CISO / Head of IT Security, Large Enterprise (Buying Office, H) | Data residency, code confidentiality, audit logs, VPC deployment; key veto holder in regulated sectors | 2 - compliance stack insufficient for most regulated enterprise requirements today |

**Agentic Tool Builder (12-month horizon):** A nascent but growing persona is the developer building autonomous coding agents or integrating Cursor into CI/CD pipelines programmatically. Cursor's emerging MCP support creates a surface for this. Currently low relevance given limited API surface, but an enterprise agent SDK would elevate this to a top-3 budget persona.

**Who Are We Missing?**

Internal assumptions over-index on individual developer enthusiasm. Three overlooked segments: (1) the CISO/IT security veto, bypassed entirely by PLG until procurement gets involved at scale; (2) DevEx platform teams at large enterprises who standardize tooling across hundreds of developers and represent multi-hundred-K deal sizes if won; (3) regulated-industry developers in fintech, healthcare, and defense requiring on-premises or VPC deployment - Tabnine owns this segment today, and Cursor has not credibly addressed it.

**Sources**

- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - VS Code ecosystem share and developer workflow data
- Cursor pricing tiers: [cursor.com](https://cursor.com) - Hobby, Pro, Business tier structure
- SOC 2 and enterprise compliance requirements: common standard across B2B SaaS enterprise procurement; no Cursor-specific public disclosure found