**COMPETITIVE LANDSCAPE DIGEST**

**Competitor Pricing & Key Weakness**
- GitHub Copilot: $10–$39/user/mo; near-zero marginal cost when M365-bundled; agent-mode behind Cursor
- Windsurf (OpenAI acq.): Free/$10mo/enterprise; integration risk; roadmap uncertainty
- Amazon Q Developer: $19/user/mo; AWS-centric ceiling; UX behind Cursor
- Google Gemini Code Assist: $19–$45/user/mo; GCP-centric; slow enterprise sales motion
- Tabnine: $12–$39/user/mo; on-prem/VPC; SOC 2/GDPR/HIPAA; context trailing Cursor 12–18 months (widening); no agentic capability
- JetBrains AI: $8.33/mo; VS Code holds 70%+ IDE share (Stack Overflow 2024); no agentic roadmap
- Devin: $500/mo/agent; not production-grade
- Cursor: $20/mo Pro; $40/mo Business; enterprise custom

**Cursor Gaps (Explicit, 4)**
1. No on-prem/private VPC → structurally excludes regulated enterprise (Tabnine's moat)
2. Full OpenAI + Anthropic model dependency; OpenAI's Windsurf acquisition = strategic conflict
3. No headless API → excludes programmatic platform buyers; 12-month window before this market routes to OpenAI/Anthropic directly
4. No proprietary DORA/velocity benchmark data → blocks CTO procurement

**Threat Ratings**
- In-house build: LOW (10–200 devs); MEDIUM (500+ devs); full agent-mode replication 24–36 months large enterprise
- Autonomous agents: MEDIUM over 24–36 months; routine gen/boilerplate/test/docs commoditized by 2027
- Copilot bundling pricing pressure: 12 months

**Beachhead Segment (Decision)**
- Regulated mid-market: 250–2,000 devs; SaaS/fintech/digital-native; unlocked by private VPC + SOC 2 Type II

**Single Most Consequential Architectural Decision (18-month window)**
- Convert per-session indexing → persistent org-specific code knowledge graph; stateless = zero switching cost; stateful = lock-in surviving hyperscaler bundling

**Right to Win**
- PLG to est. $100M+ ARR confirms product advantage at Sr/Staff Developer persona; SMB at Copilot renewal = highest-probability near-term expansion