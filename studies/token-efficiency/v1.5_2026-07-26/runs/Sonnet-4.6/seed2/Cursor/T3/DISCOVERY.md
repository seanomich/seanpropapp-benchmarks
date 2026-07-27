**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

This plan validates three load-bearing claims from the press release: that CTOs will pay a meaningful premium over near-zero bundled Copilot, that persistent org-specific indexing ships inside 18 months, and that security leads unblock procurement once private VPC is available. If CTO willingness-to-pay collapses at the Copilot bundling moment, the $9B valuation thesis collapses with it. Two tracks run in sequence: Early Adopter (Engineering Managers, 50-200 devs, weeks 1-4) to generate fast behavioral evidence on velocity gains, then Core TAM (CTOs, 200+ devs, weeks 3-8) to test whether those gains survive enterprise procurement scrutiny.

**Early Adopter Track:** Engineering Managers at Series B/C SaaS and fintech companies, 50-200 developers, VS Code primary IDE, with 3+ devs already on personal Cursor accounts. Budget authority exists without enterprise procurement. Copilot renewal cycle creates a natural compare-and-switch moment. Fastest path to behavioral evidence.

**Core TAM Track:** CTOs and VP Engs at 200-2,000-developer digital-native companies. The $50K-500K/yr deals required to reach $400-500M ARR. Validation here answers: will the large market pay what the valuation requires?

**Top 5 Riskiest Assumptions**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria and Timeline |
|---|---|---|---|
| CTOs pay $40+/user/mo over near-zero bundled Copilot. **Both tracks. [Desirability + Viability]** | Price ceiling anchors at Copilot bundled cost; ACV collapses; $9B thesis fails entirely. | 15 CTO/VP Eng interviews (Core TAM). Probe: what measurable outcome justifies a separate budget line when Copilot is already paid for? Require concrete WTP number, not stated preference. | 8 of 15 describe a quantified ROI threshold and a credible budget path. Weeks 3-6. |
| Persistent org-specific codebase indexing ships in 12-18 months. **Core TAM. [Feasibility]** | Stateless architecture persists; switching cost stays near zero; data moat thesis never materializes; Copilot bundling arrives first. | Internal engineering deep-dive plus 3 external ML infrastructure engineers with codebase-embedding-at-scale experience. Map full dependency chain. | Engineering panel confirms no unresolved blocker beyond known compute cost. Weeks 1-3. |
| Security and compliance leads unblock procurement once private VPC ships. **Core TAM. [Desirability + Feasibility]** | VPC ships but security leads still block; regulated mid-market stays inaccessible despite roadmap investment; capital is wasted. | 10 interviews with InfoSec leads at fintech and SaaS companies that evaluated or chose Tabnine. Ask: what exactly must a private VPC deployment include to pass your review? | 6 of 10 name a concrete, achievable checklist with no disqualifying residual blocker. Weeks 2-5. |
| Customers attribute measurable DORA gains to Cursor at a level that sustains CTO procurement. **Core TAM. [Desirability + Viability]** | CTOs see velocity improvement but cannot isolate Cursor as cause; no defensible ROI; procurement stalls at CFO review. | 8 interviews with Engineering Managers at companies 6+ months into adoption. Request sprint data before/after. Ask how they would present ROI to their CFO today. | 5 of 8 can produce or describe data isolating Cursor-attributable improvement. At least 3 would present to CFO unprompted. Weeks 4-7. |
| OpenAI's Windsurf acquisition does not create a model supply conflict forcing a costly API pivot. **Both tracks. [Feasibility + Viability]** | OpenAI de-prioritizes Cursor API access post-acquisition; gross margin compresses materially; model dependency becomes an existential risk. | Review OpenAI API terms for competitive-use restrictions. Interview 3 AI infrastructure advisors. Model gross margin impact of full pivot to Anthropic and Gemini as fallbacks. | No contractual restriction found. Credible fallback path confirmed. Margin impact of full pivot modeled and acceptable. Weeks 1-2. |

**Interview Script: Assumption 1 (CTO Willingness to Pay Premium Over Bundled Copilot)**

This is the most dangerous assumption. A CTO who says "yes in principle" but defers at procurement is a false positive. Design each question to surface behavioral intent, not stated preference.

1. Walk me through the last developer tooling decision your team made. Who drove it, who approved spend, and what made you switch from the previous tool?

2. GitHub Copilot is included in your M365 contract at near-zero marginal cost. What would it take to approve a separate $100,000+ annual line item for a competing tool?

3. If a developer tool increased sprint completion by 15-20 percentage points, how would you know? What data would you have access to, and who would need to validate it?

4. Describe the last time a junior developer ramp-up cost your team significant senior engineer time. What was the actual cost in weeks and how did you measure it?

5. What does your security team require before approving a third-party tool with access to your production codebase?

6. If your three best senior engineers called a tool transformational, what additional evidence would you need before making it a formal company standard?

7. Who else would be involved in a $100K+ developer tooling decision, and what objection would be hardest to overcome?

**Sources**

- [IDEO Design Thinking - Desirability, Feasibility, Viability](https://designthinking.ideo.com) - DFV framework for assumption classification
- [Jobs To Be Done, HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD lens applied to interview script design
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing rigor applied to validation success criteria
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - feasibility framing for the indexing architecture assumption