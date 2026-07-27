**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive summary.** We are validating whether Cursor's enterprise willingness-to-pay survives the "free Microsoft bundle" objection and whether the governed, multi-model automation substrate is a real budget line rather than a nice-to-have, because those two answers determine whether this is a platform multiple or a commoditizing-tool multiple. The Early Adopter track (weeks 1-4) targets digital-native scale-ups and agentic tool builders already wiring lab CLIs by hand, producing fast PMF signal and case studies. The Core TAM track (weeks 3-8) then stress-tests the enterprise/mid-market budget pool that justifies the est $29B thesis. Sequence early-adopter evidence first, then use it to de-risk the enterprise pitch.

**Top 5 riskiest assumptions**

| Assumption to Test | Risk if Wrong | Validation Approach (who + method) | Success Criteria & Timeline |
|---|---|---|---|
| Enterprises pay a premium over bundled Copilot at scale **[Core TAM] [Desirability + Viability]** | Thesis collapses to a price-elastic prosumer tool; multiple compresses | Interview 15-20 VP Eng/CTO + procurement at 50-2,000-dev orgs, incl. 5+ who chose Copilot over Cursor; run side-by-side merged-PR trials | 8+ confirm a quantified throughput gap justifying premium; 3+ signed/renewed enterprise deals. Wks 3-8 |
| Governed multi-model agent substrate is a fundable budget line **[Core TAM] [Desirability + Feasibility]** | Differentiation reduces to UX gloss labs can copy; no durable moat | Interview 10-12 Platform/DevEx Leads + agentic builders; concept-test a governable agent API/CLI spec against real CI/CD needs | 6+ name a current budget or active DIY workaround; 3+ commit to a design-partner pilot. Wks 2-6 |
| Codebase retrieval stays meaningfully ahead of single-model CLIs **[Both] [Feasibility]** | Core wedge erodes as Claude Code/Codex close the gap | Blind head-to-head on prospects' own large repos (Cursor vs lab CLI); measure accuracy, edit acceptance, rework | Cursor wins on 7+ of 10 repos on measured task success, not preference. Wks 1-5 |
| Agentic builders prefer governed Cursor agents over raw lab CLIs **[Early Adopter] [Desirability]** | Automation layer ceded to suppliers; value migrates off-platform | Interview 12-15 integration engineers already scripting Anthropic/OpenAI CLIs; prototype-test governed agent calls in their pipelines | 7+ switch a real workflow to the prototype and cite governance/audit as the reason. Wks 1-4 |
| Blended ARPU of $300-500/dev holds vs usage pass-through **[Core TAM] [Viability]** | SAM/SOM and gross margin overstated; unit economics break | Analyze anonymized cohort billing (seat vs usage), NRR, gross margin; price-sensitivity interviews with renewing accounts | Realized blended ARPU and NRR support the SAM model after margin leakage. Wks 4-8 |

**Evidence-type note (SAY/DO).** This is B2B-digital, so prioritize revealed behavior over stated intent. Assumptions 1, 3, and 5 must be validated behaviorally (paid trials, repo head-to-heads, actual billing/NRR cohorts), not on stated willingness-to-pay. Treat any "we would pay/switch" interview answer as attitudinal and discount stated WTP 30-50%; only a signed trial, a migrated workflow, or a renewal counts as confirmation. Assumption 4 is highest-leverage early signal because it is observable: did they move a real pipeline or not.

**Interview script - Assumption 1 (most devastating if wrong): "Enterprises pay a premium over the bundled Copilot default."**
Target: VP Eng / CTO and procurement at 50-2,000-developer orgs, including accounts that evaluated Cursor and chose Copilot.

1. Walk me through the last time you changed or renewed an AI coding tool. Who was in the room, and what actually decided it?
2. You already have Copilot bundled in your Microsoft/GitHub agreement. Talk me through how you think about paying separately for a coding tool on top of that.
3. The last time engineering wanted a tool outside the bundle, what did finance, security, or procurement ask before approving it? What killed or slowed it?
4. How do you measure whether an AI coding tool is working today? If you cannot measure it, how do you decide it is worth the spend?
5. If a side-by-side on your own codebase showed a 20-25% merged-PR throughput gain, what specifically would have to be true for you to pay a premium, and what would still block it?
6. Describe a tool you pay extra for despite a cheaper bundled option existing. What justified that exception, and does the same logic apply here?
7. What worries you about standardizing on a startup whose core input is controlled by the labs and Microsoft you would be paying to avoid?

Probe for revealed behavior (contracts signed, budgets moved, trials run), not hypothetical intent. Note every "I would" answer as attitudinal and require a behavioral follow-up: would you run a paid quarter-long trial now?

**Sequencing.** Weeks 1-4: Early Adopter track (assumptions 4 and 3) builds behavioral proof and reference logos. Weeks 3-8: Core TAM track (assumptions 1, 2, 5) converts that evidence into enterprise validation. If the Early Adopter track returns weak signal on assumption 4, escalate it before funding the enterprise motion: it is the leading indicator of disintermediation risk.

Sources:
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - risk-type classification of each assumption
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - interview-script and switching-trigger framing
- Build vs Buy (S. O'Neill): https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - DIY/assembly threat behind assumption 4
- Hidden Revenue Leaks (S. O'Neill): https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/ - testing assumptions over internal consensus
- Prior modules (Future Press Release Internal FAQ, Competitive Landscape, JTBD, ICP, Market Sizing) - source assumptions, personas, and budget pools validated here