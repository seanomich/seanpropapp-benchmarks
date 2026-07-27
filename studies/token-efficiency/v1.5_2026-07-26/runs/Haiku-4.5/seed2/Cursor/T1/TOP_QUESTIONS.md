**Question 1: Will mid-market CTOs actually abandon Copilot for Cursor independence, or is bundling lock-in insurmountable?**

Why It Matters: If mid-market CTOs choose Microsoft bundling over Cursor independence, SAM shrinks from $600M-$1B to $200M-$300M; valuation declines 50-60%. This is the single load-bearing assumption driving enterprise TAM expansion past individual prosumers.

How to Answer It: Interview 12-15 CTOs at 100-1K engineer organizations; assess switching intent given Copilot Business parity pricing ($30/seat), bundling convenience, and GitHub integration.

Current Best Guess: Mixed signals. Early adopters cite independence and governance value; mid-market risk aversion and IT procurement preference for bundled solutions may favor incumbents.

**Question 2: Can Cursor ship SOC 2 Type II + SAML SSO + audit logging by Q2 2027, or will enterprise readiness slip into 2028?**

Why It Matters: If governance slips beyond Q2 2027, Cursor enters the agentic commoditization window (agent tooling 50%+ mature by late 2027) without enterprise lock-in mechanisms. Window to capture switching costs closes permanently.

How to Answer It: Review Cursor's detailed engineering roadmap (resource allocation, parallel workstreams, SOC 2 audit firm commitment). Benchmark against comparable SaaS launches (typical 12-16 weeks SOC 2 + SSO from committed start).

Current Best Guess: Timeline aggressive. Product team optimized for feature velocity, not security infrastructure. Q3 2027 slip is material risk.

**Question 3: How quickly will AI agents commoditize junior developer and maintenance work, compressing pricing power and addressable market?**

Why It Matters: If agents reach 50-70% replication by end of 2027 (not 2028), junior engineer ROI collapses, Cursor repositions to senior-only (20-30% of workforce), and addressable market shrinks 30-40%. Pricing pressure arrives faster.

How to Answer It: Monitor Devin, Claude Operator, OpenAI product releases and adoption telemetry. Interview 8-10 senior engineers and founders on when agents handle routine refactoring, test rewrites, migration work.

Current Best Guess: Agents commoditize faster than typical software adoption. IDE-native agent plugins likely by late 2026; 50% capability parity by end of 2027.

**Question 4: What is true willingness to pay for Cursor's Team tier ($35-50/seat) vs. Copilot Business ($30/seat), and will 40-50% of individual users convert or will pricing stall below $30/seat?**

Why It Matters: Revenue model depends on 50% of $20/mo prosumers converting to Team governance tier at 50-100% premium within 12-18 months. If conversion <20% or acceptable price <$30/seat, NRR stalls at 110%, SOM drops 40-50%, and path to $500M+ ARR closes.

How to Answer It: Conduct 12-15 willingness-to-pay interviews with Eng Managers; A/B test pricing messaging ($35 vs $50) with trial cohorts; model conversion and expansion under CAC and payback targets.

Current Best Guess: Governance is table-stakes with security teams but perceived as incremental nice-to-have by Eng Managers. Premium pricing requires clear Copilot Business alternative, not governance value alone.

**Question 5: How stable is Cursor's Anthropic dependency (pricing, availability, model parity), and can multi-model fallback (OpenAI, Llama, Mistral) deliver true parity without massive reengineering?**

Why It Matters: Anthropic pricing increase of 30-50%, service disruption, or competitive IDE launch kills 20-30% of unit economics margin. No credible fallback undermines enterprise buyer confidence; credible fallback requires 4-6 month, $500K+ reengineering.

How to Answer It: Review Cursor-Anthropic contract for exclusivity, volume pricing, SLA terms, termination clauses. Assess multi-model abstraction layer feasibility (API compatibility, reasoning quality, cost parity).

Current Best Guess: Likely non-exclusive; published multi-model commitment by Q3 2026 reduces enterprise risk. OpenAI feature parity on code reasoning is 6-12 months behind Claude currently.

---

**Action 1: CTO validation interviews on switching intent and bundling resistance**

Owner: VP Business Development / Head of Sales

Why Now: Understand market headroom before committing $5M+ to sales infrastructure; assess whether competitive positioning is market-viable.

Success Metric: 12-15 interviews with CTOs at 100-2K scale; switching intent scores (1-5), primary concerns, deal-breaker gaps, bundling lock-in perception; summarized findings and persona confidence update.

Dependency: Blocks go/no-go on mid-market sales investment (Action 2).

**Action 2: Governance product roadmap deep-dive with engineering**

Owner: Product Head + Engineering Lead

Why Now: Q2 2027 deadline is 8 months away; any slip cascades into enterprise miss and agentic commoditization window.

Success Metric: Detailed timeline (weeks/resources) for SOC 2, SAML, audit logging, compliance dashboard; resource commitment from engineering; audit firm pre-engagement; risk register; board communication.

Dependency: Informs governance-dependent revenue model (Action 3).

**Action 3: Unit economics stress-testing across conversion and pricing scenarios**

Owner: CFO / Finance

Why Now: Investor confidence depends on realistic revenue model under adverse scenarios.

Success Metric: Three scenarios (base/bear/bull) with conversion rates (20%/40%/60%), price realization (<$30/$35/$50/seat), CAC, LTV, payback, Year 3 ARR range; board presentation with sensitivity table.

Dependency: Depends on CTO validation (Action 1) and roadmap confirmation (Action 2).

**Action 4: Agentic AI landscape monitoring + internal positioning assessment**

Owner: Chief Product Officer + ML Engineer

Why Now: Commoditization timeline uncertain (18-30 months). Early intelligence lets Cursor reposition (reasoning for seniors, compliance focus) before pricing collapses.

Success Metric: Agentic threat scorecard (capabilities, adoption, timeline confidence); 5-8 practitioner interviews on agent adoption intent; Cursor roadmap for agent-era positioning (reasoning, safety, observability); board threat/opportunity summary.

Dependency: Independent.

**Action 5: Anthropic contract review + multi-model technical feasibility assessment**

Owner: CEO + Chief Architect + Legal

Why Now: Dependency risk is high; investor diligence and enterprise buyer confidence both require contractual clarity and credible multi-model fallback before 2027.

Success Metric: Summary of Anthropic contract terms (exclusivity, pricing, termination, SLA); proof-of-concept for Claude/OpenAI abstraction layer (cost parity, quality); published multi-model commitment roadmap; enterprise buyer messaging.

Dependency: Blocks enterprise sales motion.

---

**Sources**

- Sean O'Neill, When Code Gets Cheap, What Comes After SaaS? - https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Code cost curve, agentic commoditization)
- Sean O'Neill, Leaders Must Walk the Value Chain - https://www.linkedin.com/pulse/leaders-must-walk-value-chain-sean-o-neill/ (Unit economics validation)
- Jobs to Be Done - https://hbr.org/2016/09/know-your-customers-jobs-to-be-done (JTBD positioning, willingness-to-pay)