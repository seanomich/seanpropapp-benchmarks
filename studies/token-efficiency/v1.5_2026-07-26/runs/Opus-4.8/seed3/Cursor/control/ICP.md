**ICP Definition**

**Ideal target organization:** Software-led companies with 50–2,000 engineers: venture-backed startups, scale-ups, and digital-native mid-market firms in technology, fintech, and SaaS, concentrated in North America and developed Europe/APAC. Cloud-permitted, modern stack (TypeScript, Python, Go), VS Code-compatible workflows, fast-moving engineering culture that already tolerates AI in the loop. Highest budget significance sits in the mid-market/enterprise segment (est $4–6B pool, est $100K–1M+ deals) but accessibility is highest in startups/scale-ups (est $2–3B, low CAC).

**Trigger events:** Engineering-productivity mandate from a new CTO/VP; a Copilot contract renewal where measured usage disappoints; a hiring freeze forcing output-per-engineer gains; a high-profile internal team showing 20%+ velocity from bottom-up Cursor adoption; security/compliance review forcing standardization off shadow-IT individual seats.

**Budget holder:** VP Engineering or CTO controls the seat budget; Platform/DevEx leads influence; Procurement and CISO gate enterprise conversion (SSO, privacy mode, SOC 2). Note: this is the same budget line Copilot occupies, so Cursor competes for an existing budget rather than creating a new one (buying-office adjacency, not greenfield).

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Eng / CTO (H) | Raise output-per-engineer, justify tool ROI, standardize tooling, control inference spend. Pain: unproven ROI, budget overlap with Copilot. | 4 - core economic buyer, but must displace incumbent default |
| Staff / Senior Engineer, daily user (H) | Ship features faster, navigate large codebases, refactor safely. Pain: context loss, hallucinated edits, model latency/cost caps. | 5 - product is built for this user; drives bottom-up pull |
| Platform / DevEx Lead (M) | Govern AI tooling, manage seats, enforce privacy/security policy. Pain: shadow IT, no usage visibility, audit gaps. | 4 - admin controls fit, still maturing vs enterprise needs |
| CISO / Procurement (M) | Data residency, code privacy, vendor risk, contract terms. Pain: cloud processing of proprietary code, third-party model exposure. | 3 - privacy mode helps; on-prem/air-gapped gaps lose deals |
| Agentic Tool Builder / Integration Engineer (M, rising) | Wire Cursor Agent/CLI into CI, internal agents, and automated workflows via programmatic interfaces. Pain: API maturity, orchestration limits. | 4 - Cursor CLI/background agents make this credible near-term |

**Agentic Tool Builder relevance (12 months):** Elevating. As Cursor exposes CLI and background agents, engineers will embed it in CI pipelines and internal agent stacks, shifting value from IDE seats toward programmatic consumption. This is both an expansion vector and a margin risk, since automated calls amplify pass-through inference cost. Within 12 months this persona moves from M to H influence in technically sophisticated accounts.

**Who Are We Missing?**

Our hypothesis over-indexes on the individual developer. Three blind spots: (1) Engineering finance/FP&A, an emerging budget gatekeeper as AI tool spend becomes a visible line item and usage-based bills spike. (2) Regulated and on-prem buyers (defense, finance, healthcare) we have written off, an est $2–3B pool a credible self-hosted offering could unlock. (3) Non-developer "builders" (PMs, analysts, designers) using agentic app builders, an adjacent segment where Lovable/Replit, not Copilot, are the threat. Internal resistance is unlikely to block adoption here, but procurement standardization on Copilot can.

Sources:
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - persona jobs-and-pains framing
- [SlashData Developer Population](https://www.slashdata.co/) - developer segment sizing (from Prompt 2)
- [Cursor docs](https://cursor.com/) - CLI, background agents, enterprise controls (company-sourced, treat with skepticism)