**GTM Diagnosis**
Cursor must prove individual developer velocity gains (2-3x) in production before scaling to SMB or enterprise; presently, the freemium-to-paid conversion funnel is unvalidated, forcing an either/or choice between viral adoption (if 5-8% convert quickly) or pivot to light sales motion (if conversion caps below 3%).

**Current GTM Baseline**
Limited public signal. Cursor likely operates as freemium PLG via GitHub integration and direct download, with organic/word-of-mouth dominance (no documented sales org). Individual tier ($20/mo) and team tier ($40/user/mo) suggest self-serve SMB expansion post-beachhead proof. Enterprise deferred (no compliance/SOC2). Deal size: individuals $240/year; SMB $3K-$8K/team/year. Sales cycle: individuals <1 week; SMB 4-8 weeks; enterprise 12-24 weeks (post-compliance).

**Initiative Fit and GTM Reconsideration**
The AI-native coding initiative IS Cursor's core product. Existing freemium PLG motion is appropriate: individuals adopt via free trial, velocity proof drives $20/mo conversion, team features enable SMB $40/user/mo expansion. No motion change required for v1. Enterprise expansion (post-SOC2, month 18+) will require partner/sales-led motion; deferred.

**Beachhead and Deferrals**
**Beachhead: Individual developers (fit score 5) + principal engineers (fit score 4).** Why now: zero CAC via freemium, lowest friction switching (no IT approval), peer word-of-mouth is cheapest acquisition, velocity proof accrues immediately (1-2 weeks). Activation trigger: new project or refactoring sprint.

**Deliberately defer: Mid-market and enterprise.** Why: compliance gaps (no SOC2/audit/on-premise) and GitHub/Microsoft bundling lock-in make near-term ROI negative. Enterprise expansion post-v1.5 (month 18-24). SMB expansion follows individual beachhead (month 6-12) once retention >50% D90 and velocity proof is locked.

**Recommended Motion and Channels**
**Primary motion:** Product-Led Growth (PLG-by-ACV, Wes Bush). At $240/year (individual), PLG is the only viable motion; sales expense exceeds LTV. At $3K-$8K/team (SMB), self-serve PLG with light inbound sales once velocity proof is locked.

**Channels by AIDA stage:**
- **Awareness (Month 1-2):** GitHub discovery, ProductHunt, Hacker News, developer Twitter/Reddit. Messaging: "2-3x faster refactoring with Claude reasoning." Target: 10K+ organic reach.
- **Interest (Month 1-8):** Free tier demos, YouTube walkthroughs, dev blogs, GitHub Discussions. Messaging: "See velocity gains in first sprint." Target: 50%+ free users explore pro features within 30 days.
- **Desire (Month 2-12):** Feature gates (team collab locked), in-app prompts, SMB case studies, metrics dashboards. Messaging: "Your team is 40% more productive-unlock collab." Target: 5-8% free-to-pro within 6 months.
- **Action (Month 1-24):** 1-click GitHub auth, 2-week free trials, team invites, annual discount (20%). Target: <2min time-to-value.

**Whole-Product Readiness (B2B-Digital Frame)**
**Rank order, most critical first:**

1. Multi-turn conversational persistence: project-scoped state, code references (core moat, highest priority).
2. GitHub integration depth: bidirectional auth, PR context, CI/CD feedback (essential workflow embedding).
3. Team collaboration features: shared context, code review integration, basic audit (needed for SMB $40/user/mo tier).
4. Onboarding/education: guided walkthrough, prompt library, YouTube tutorials (reduces SMB churn).
5. Community/social proof: Discord, GitHub Discussions, testimonials, metrics dashboard (boosts word-of-mouth).
6. Performance/reliability SLAs: 99.5%+ uptime, <5sec latency, model failover.
7. Security/data governance (lite): encrypted local indexing, no model training on code, GDPR compliance (low-medium priority for v1).

Explicitly deferred: agentic API (v1.5), SOC2/audit/on-premise (v1.5), proprietary semantic indexing (v1.5).

**Leading Indicators and First Moves**
**First moves (parallel, weeks 1-12):**

1. **Velocity proof sprint (Week 2-4):** 15-20 paired-programming pilots. Measure 3 workflows (refactoring, debugging, architecture). Success threshold: 60%+ show 2-3x gains; 70%+ identify multi-turn as #1 differentiator.

2. **Freemium funnel optimization (Week 1-2, ongoing):** GitHub integration, landing-page personalization, feature tour, team-trial flow. Success threshold: 5-8% free-to-pro within 6 months.

3. **SMB pilot cohort (Week 3-6):** 5-8 SMB teams. Measure team velocity, ROI, NPS, GitHub lock-in friction. Success threshold: 50%+ see 10-15% velocity lift.

4. **Platform resilience (Week 2, quarterly):** Validate fork compatibility; publish native IDE roadmap by month 3. Measure fork-agnostic adoption %; monitor Microsoft Copilot shipping velocity.

**Green/yellow/red thresholds:** Velocity 2-3x (green) / 1.5-2x (yellow) / <1.5x (red, pivot messaging). Freemium conversion 5-8%+ (green) / 3-5% (yellow) / <3% (red, pivot pricing). SMB velocity 10-15%+ (green) / 5-10% (yellow) / <5% (red, recheck product fit). Fork stability: public roadmap + fork-agnostic >25% (green) / delayed or fork-only >75% (red, accelerate native IDE).

**Pitfalls**
1. **Premature enterprise sales.** Launches sales-led push before PLG is proven. Cost: $500K+ in reps on $240 per-user TAM. Risk: destroy freemium messaging, burn cash. Decision: freeze enterprise hiring until v1.5 compliance stack ships.

2. **Spread channels across Awareness + Interest without closing Desire/Action.** Lands ProductHunt + Hacker News (50K signups) but 2% free-to-pro conversion. Mistaken: "channel is bad." Reality: missing Desire (feature gates, in-app upsell) and Action (credit-card friction). Decision: don't increase top-of-funnel spend until bottom-of-funnel is locked at 5%+.

3. **Messaging misaligned with motion.** Markets as "beats Copilot" (comparison) but sells via freemium (ease + quick wins). Free users don't compare; they adopt if week-one ROI is obvious. Decision: separate playbooks-freemium emphasizes speed/simplicity, sales emphasizes governance/agentic API.

4. **Model concentration ignored.** Cursor's 2-3x claim depends entirely on Claude API quality/pricing. If Anthropic doubles pricing or Llama 3.1+ matches Claude within 6 months, unit economics collapse. Decision: ship model abstraction layer (week 1-2), enable Llama benchmarking by week 4, publish multi-model roadmap by week 8.

5. **Velocity proof sacrificed for features.** Begins shipping team analytics, audit trails, agentic API, SOC2 before proving 2-3x velocity. Reality: core promise unvalidated; diluted focus kills beachhead. Decision: all product roadmap halts (except velocity proof + onboarding) until week 12 checkpoint is locked.

6. **VS Code fork catastrophe unmanaged.** GTM is 100% dependent on fork compatibility. Microsoft can restrict APIs at month 12-18. Decision: publish native IDE roadmap + fork-resilience milestones TODAY; monitor Microsoft Copilot shipping; maintain exec visibility on fork viability monthly.

**Sources**
- Wes Bush, "The Art of SaaS Packaging & Pricing" (PLG-by-ACV motion selection for low-ACV B2B)
- Geoffrey Moore, *Crossing the Chasm* (beachhead sequencing and Whole Product framework)
- Clayton Christensen, "Know Your Customers' Jobs-to-Be-Done," Harvard Business Review (JTBD framework)
- Sean O'Neill, "When Code Gets Cheap, What Comes After SaaS?" (model concentration risk; commodity pricing pressure as GenAI models converge)