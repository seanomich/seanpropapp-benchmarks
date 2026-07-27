**Question 1: Does Cursor deliver 2-3x developer velocity in production, or is the claimed multiple inflated by cherry-picked use cases?**

**Why It Matters**
This assumption justifies pricing ($20-40/user/mo), SMB TAM expansion, and switching costs vs. Copilot. If actual velocity is 1.3-1.5x, pricing must drop to $10-15/mo parity, SMB ROI collapses, and margin shrinks 50-70%. Verified 2-3x unlocks $300M+ revenue trajectory.

**How to Answer It**
Run 8-12 week production pilots with 20-30 developers across refactoring, debugging, and architecture workflows. Measure sprint velocity, cycle time, and defect rates independently. Require manager validation, not vendor testimonial.

**Current Best Guess**
Likely 2-2.5x on refactoring (multi-turn advantage clear), 1.5-2x on architecture, 1-1.2x on implementation. Weighted average est 1.7-2x. Risk: semantic indexing (30-40% of claimed gain) deferred to v1.5.

---

**Question 2: Will the VS Code fork remain maintainable as Microsoft ships multi-turn Copilot natively and restricts third-party extensibility?**

**Why It Matters**
100% of GTM depends on fork stability. If Microsoft makes fork maintenance infeasible within 18-24 months, TAM contracts 30-40% (users forced to Copilot/GitHub), and Cursor exits via acqui-hire or forced pivot to expensive native IDE builds at loss of momentum.

**How to Answer It**
Publish fork resilience roadmap showing: (a) mission-critical APIs and deprecation risk; (b) native IDE migration timeline (JetBrains, standalone); (c) contingency if fork breaks. Engage Microsoft directly on partnership. Monitor Copilot shipping cadence monthly.

**Current Best Guess**
Microsoft prioritizes bundling over platform openness. Fork likely faces material friction by Q4 2027. Risk level: HIGH. Cursor must ship semantic indexing + agentic API by month 15 or viability collapses.

---

**Question 3: Can Cursor convert SMB teams from GitHub Enterprise despite high switching costs, or is SMB TAM constrained to 10-15% of estimate?**

**Why It Matters**
SMB represents $1.8-2.2B of $2.5-3.5B TAM. If GitHub lock-in is stronger than modeled (60%+ cite switching friction), TAM contracts 40-50%, valuation halves, and beachhead-only strategy becomes permanent.

**How to Answer It**
Run 8-10 SMB team pilots; measure switching friction (SSO, budget, IT approval, training overhead on Likert scale), ROI realization (target 10-15% velocity lift), willingness-to-pay at $40/user/mo.

**Current Best Guess**
Switching friction likely 6-7/10 (moderate-high). SMB TAM probably $800M-1.2B (vs. $1.8B base estimate). Realistic conversion 8-12% of available SMB.

---

**Question 4: What minimum moat must ship by month 18 to sustain $20-40/mo pricing before Microsoft parity erodes margins?**

**Why It Matters**
Unit economics show $15-20/mo cost-to-serve. Microsoft feature parity within 18 months forces pricing to $10-15/mo (commodity) unless Cursor ships defensible moat. Difference between $2-3B exit (sustainable independent) and $300-500M acqui-hire hinges entirely on moat clarity.

**How to Answer It**
Define three bets: (a) proprietary semantic indexing (12-15 months); (b) agentic API licensing (18-24 months); (c) enterprise trust layer (18-24 months). Model margin impact of each. Choose ONE and publish commitment.

**Current Best Guess**
Semantic indexing highest ROI per month invested. Likely choice: semantic indexing v1.5 by month 15, agentic API v2.0 by month 18.

---

**Question 5: Will Anthropic maintain API pricing and Claude quality leadership through 2027?**

**Why It Matters**
Cost-to-serve and differentiation depend on Claude pricing stability. If Anthropic raises pricing >25% by EOY 2026 or open-source models close the quality gap below 15%, margins and competitive positioning collapse.

**How to Answer It**
Secure multi-year Anthropic pricing commitment by Week 3. Benchmark Llama 3.1, Mistral vs. Claude on refactoring and architecture tasks. Define OSS escape clause trigger.

**Current Best Guess**
Pricing likely stable through 2026; expect upward revision 15-25% in 2027. OSS quality gap remains 15-20%. Cursor should abstract model layer by month 6.

---

**Action 1: Lock velocity hypothesis with randomized production pilots (Week 3-4 decision gate)**

**Owner**
VP Product + Head of Engineering

**Why Now**
Every downstream decision (pricing, GTM, roadmap) depends on this. Delay validation into Month 2-3 risks misaligned spending and overconfident GTM.

**Success Metric**
20-30 pilots across three workflows; 70%+ report 2-3x velocity; 50%+ cite multi-turn as #1 differentiator; decision gate decision made by Week 4.

**Dependency**
Blocks GTM spend, pricing finalization, unit economics sign-off. Runs parallel to Actions 2-5.

---

**Action 2: Publish VS Code fork resilience roadmap and Microsoft engagement status (Week 2)**

**Owner**
CTO / Architecture Lead

**Why Now**
Platform risk is existential. Investors and employees need clarity on fork stability and contingency within two weeks.

**Success Metric**
Published roadmap showing fork resilience through 2027, native IDE migration timeline, and contingency. Microsoft engagement status documented.

**Dependency**
No blocking dependencies. No impact on current shipping.

---

**Action 3: Run 8-10 SMB team pilots; measure switching friction and ROI (Week 6-8 checkpoint)**

**Owner**
VP Sales + Product Manager (SMB)

**Why Now**
SMB is the swing segment for $100M+ SOM. Switching friction hypothesis is untested and will determine GTM resource allocation.

**Success Metric**
8-10 committed pilots signed; ROI calculator completed (10-15% velocity target); switching friction scores recorded across teams.

**Dependency**
Depends on Action 1 velocity gate. Start Week 2 in parallel.

---

**Action 4: Define single defensible moat bet; publish product roadmap commitment (Week 2-3)**

**Owner**
Founder + VP Product

**Why Now**
Semantic indexing, agentic API, and enterprise trust layer are mutually exclusive on an 18-month horizon. Delaying choice causes roadmap thrash and confuses investors.

**Success Metric**
Public statement of moat strategy with timeline. Engineering roadmap aligned. Investor/employee questions closed.

**Dependency**
No blocking dependencies.

---

**Action 5: Secure multi-year Anthropic pricing; benchmark Llama 3.1 and Mistral (Week 1-3)**

**Owner**
CEO + Senior ML Engineer

**Why Now**
Model cost and quality directly impact unit economics and are currently unknown. Delay signals complacency on margin risk.

**Success Metric**
Multi-year Anthropic pricing letter signed. Llama 3.1 benchmark completed (refactoring, debugging, architecture). OSS escape clause defined and triggered.

**Dependency**
No blocking dependencies.

---

**Sources**

- Sean O'Neill, "When Code Gets Cheap, What Comes After SaaS?" - https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
- Sean O'Neill, "Build vs Buy" - https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/
- Sean O'Neill, "Hidden Revenue Leaks" - https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/
- Helmer's 7 Powers - https://7powers.com
- Jobs To Be Done - https://hbr.org/2016/09/know-your-customers-jobs-to-be-done