Engineering Teams Ship 40% More Software Per Engineer, On Their Own Terms

Cursor gives cloud-native engineering teams of 20 to 2,000 developers the power to ship faster while keeping full control over their security, their code, and which AI models they run.

San Francisco, June 2028

Two years ago, engineering leaders faced an impossible trade-off: adopt AI coding tools and lose control over security and cost, or stay in control and fall behind faster-moving peers. Today, Cursor has erased that trade-off. Teams using Cursor's governed, model-agnostic development platform now ship measurably more software per engineer, onboard new hires in hours instead of weeks, and pass security review without slowing down. Demand has grown because the outcomes are real, not because the technology is novel.

The problem was painful and widespread. Engineering leaders were told to raise output without adding headcount, while watching competitors pull ahead. New engineers needed up to two weeks to make a first meaningful change in an unfamiliar codebase. Security teams blocked AI rollouts for a year or more because they could not audit what the tools did with company code or guarantee it was not used for training. Meanwhile, individual developers quietly bought their own AI tools, creating duplicate spend and ungoverned risk that finance and security could not see.

> *Our output stayed flat under a hiring freeze while our competitors shipped circles around us, and I had no lever to pull. After standardizing on Cursor, merged pull requests per engineer rose 40% in six months, with no new hires,* said Marco Brandt, VP of Engineering at a B2B fintech scale-up.

Cursor solves this by giving teams one governed place to build software with AI. Engineers get an assistant that understands the entire codebase, not just the open file, so it can complete real multi-step work. Leaders get an admin and security console: audit trails, single sign-on, per-team spending limits, and a guarantee that code is never used to train models. And because Cursor is model-agnostic, teams choose the best AI model for each job and switch as the market shifts, instead of being locked to one vendor. The same capability works whether a human or an automated agent is doing the work.

> *We blocked AI coding for over a year because I could not audit it or isolate our data, and the board kept asking why we were behind. With Cursor's self-hosted, auditable controls, I approved company-wide rollout in a quarter,* said Priya Nandakumar, Chief Information Security Officer at a regulated healthtech company.

The day-to-day reality has changed. New engineers contribute on day one. Routine work runs through automated agents inside the same governed environment, freeing senior engineers for harder problems. Leaders finally see and control where AI spend goes.

> *Before, my AI coding was trapped inside the editor, so anything automated meant gluing together brittle scripts. Now I call the same capability directly from our pipelines, and unattended jobs just run,* said Daniel Roth, Integration Engineer at a developer-tools startup.

Cursor is a force multiplier, not a replacement for engineering teams. It makes existing engineers more productive and existing controls stronger. That combination of velocity and governance is why enterprise adoption and net revenue retention have compounded, strengthening both the durability of the business and its standing for a future exit. Engineering leaders can start a team trial or request an enterprise security review at cursor.com.

---

**PROSPECTIVE CLIENT FAQ**

**How long does implementation take, and how disruptive is it?** Most teams start in days, not months. Cursor builds on a familiar editor, so engineers are productive immediately. Enterprise rollout, including single sign-on and admin policy setup, typically completes within a quarter. There is no rip-and-replace; teams adopt alongside existing tools and standardize once value is proven.

**Does it integrate with our existing systems?** Yes. Cursor works with standard version control, identity providers for single sign-on, and existing developer workflows. The headless API lets teams invoke coding capability from CI pipelines and internal tools, not just the editor. Specific integration coverage for niche internal systems: Cursor team to research response.

**How is our code and data protected, and is it compliant?** Code is never used to train models. Enterprise plans offer auditable controls, data isolation, self-hosted or private-cloud options, and SOC 2 alignment. Security teams get full audit trails and policy enforcement, which is what unblocks rollout in regulated environments where earlier tools were rejected.

**What is the ROI and payback period?** Customers report meaningful gains in software shipped per engineer and faster onboarding, which together typically justify per-seat cost well within the first year. Exact payback depends on team size and salary base, but the core lever is doing more with existing headcount rather than hiring.

**How does pricing work?** Cursor is priced per engineer seat, with usage-based model consumption layered on top. Admin controls let leaders set per-team spending caps so AI costs stay predictable and governed. This replaces ungoverned individual subscriptions with one consolidated, visible line of spend.

**What support and onboarding is included?** Team and enterprise plans include onboarding support, admin setup assistance, and security review support. Larger accounts receive dedicated guidance for rollout, policy configuration, and adoption tracking.

---

**INTERNAL FAQ - Desirability, Feasibility, Viability**

**Desirability: What evidence do we have the ICP will pay for this?** Strong evidence on the core engineer job: bottom-up adoption and est $500M+ ARR by 2025 show daily-user love and willingness to pay. Weaker evidence on the governance and headless jobs, which are largely unbuilt. The thesis assumes proven love converts to durable enterprise budget, which is not yet validated.

**Desirability: Top 3 unvalidated assumptions about demand?** One, daily-user enthusiasm converts into durable enterprise contracts. Two, security and finance buyers will pay a premium for governance rather than accept provider-native controls. Three, spend per developer holds as inference costs and free alternatives pressure ARPU. All three require validation before they can be treated as facts.

**Desirability: What if the primary JTBD is wrong?** The core engineer velocity job is the safest bet and explains existing traction. The real risk is the strategic job migrating out of the editor toward model-provider command-line tools. If headless, programmatic execution is where value concentrates, owning the keystroke is not enough and the defensible job is orchestration.

**Feasibility: Key technical risks or dependencies?** Two structural dependencies: upstream foundation models (Anthropic, OpenAI), who now ship competing coding agents, and the editor substrate (VS Code, owned by Microsoft, which also owns Copilot). The governance, self-host, and headless API layer ("Row B") is the hard, largely unbuilt part on which the entire defensibility thesis rests.

**Feasibility: What capabilities must we build or acquire?** Self-hosting and private-cloud deployment, an enterprise admin and security console matching GitHub Enterprise, audit and no-training guarantees, and a first-class headless API and CLI. These are enterprise-grade control-plane capabilities, distinct from the consumer-grade editor excellence that drove early growth.

**Feasibility: Realistic timeline to MVP versus the press release vision?** The press release describes the fully governed, headless, self-hostable platform. Editor and codebase-aware agent capabilities exist today. The governance and headless layers are the multi-quarter build. Closing them within the 12 to 24 month window is the execution bet; the window to beat provider-native governance is open now but not guaranteed.

**Viability: What are the unit economics?** Customer acquisition cost is low due to bottom-up, prosumer-led adoption. The critical unknowns are post-inference gross margin (margin is exposed to upstream model costs) and enterprise net revenue retention. LTV and payback look strong only if margin holds and seat expansion converts; both are open diligence questions, not settled numbers.

**Viability: What revenue must this generate by Year 1, 2, 3?** Against an est $500M+ 2025 base, the planning SOM is est $1B to $1.5B ARR within 12 to 24 months, implying roughly a doubling. Year 3 viability depends on enterprise seat expansion, not prosumer volume, since prosumer ARPU is low and elastic to free alternatives.

**Viability: Biggest risk to the business model?** Forward integration by suppliers. Model providers commoditize the editor and capture usage data; Microsoft owns both the substrate and a bundled competitor. The moat is rented unless Cursor owns the workflow and control plane. Pricing pressure is the near-term risk (12 months); full account displacement is a 2 to 3 year, uncertain risk.

**Viability: Impact on PE exit story and valuation multiple?** At an est $9 to $10B valuation, the multiple holds only if Cursor proves platform lock-in rather than feature lead. Demonstrated enterprise NRR, durable post-inference margin, and control-plane stickiness support a strategic premium. Failure to ship Row B reframes Cursor as a feature vulnerable to commoditization, compressing both multiple and exit optionality.

---

Sources
- Amazon Working Backwards: https://www.aboutamazon.com/news/workplace/working-backwards - press release format and structure.
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - customer problem and switching-trigger framing for the problem paragraph and quotes.
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - internal FAQ structure.
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - moat disruption and control-plane framing for the viability and supplier-integration risk.