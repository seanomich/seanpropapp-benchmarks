**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

This plan validates the three load-bearing assumptions that determine whether Cursor's est $9B valuation thesis is achievable: that enterprise buyers will pay a meaningful premium above GitHub Copilot's $19 anchor through formal procurement, that Engineering Managers will internally champion procurement without mature ROI case studies, and that Staff/Principal Engineers can be converted from skeptics to endorsers with reproducible correctness evidence. All current growth is PLG (product-led growth) momentum from individual developers; enterprise conversion at scale is explicitly unvalidated and is the primary multiple lever. The Early Adopter track (weeks 1–4) targets AI/Agentic Engineers and mid-market SaaS teams where pain intensity is highest and switching costs lowest, generating the case study evidence enterprise procurement cycles require. Core TAM validation (weeks 3–8) then tests whether VP Engineering and enterprise buyers will convert at the premium pricing the investment thesis demands.

**SAY/DO Gap Note (B2B Context)**

Enterprise buyers consistently overstate willingness-to-pay in early discovery conversations. For every pricing assumption, treat interview responses as attitudinal evidence only. Behavioral validation (signed contracts, pilot conversion rates, expansion data) is required before treating stated WTP figures as confirmed.

**Discovery and Validation Plan**

| Assumption to Test | Risk if Wrong | Validation Approach (who + method) | Success Criteria & Timeline |
|--------------------|---------------|-------------------------------------|------------------------------|
| Enterprise buyers will pay $40–100+/seat (2–5x Copilot's $19 anchor) through formal procurement, not ungoverned shadow IT. Track: Both. **[Desirability + Viability]** | Valuation multiple collapses from 25–40x enterprise SaaS to 15–20x PLG peer; ARR targets require 3–5x more volume at current pricing | 12–15 interviews with VP Eng/CTO at 50–500 dev orgs; 5–8 deal-loss debriefs; review actual contract terms where accessible | ≥60% confirm willingness to pay 2x+ Copilot anchor; ≥3 enterprise contracts at Business tier or above; week 8 |
| Engineering Managers will internally champion Cursor through procurement without published ROI case studies; adoption has been exclusively bottom-up. Track: Core TAM. **[Desirability]** | PLG-to-enterprise conversion stalls; sales cycles exceed 6 months; direct sales investment compresses margins before scale is reached | 10–12 interviews with Eng Managers at orgs with individual Cursor adopters but no enterprise contract; identify what evidence they needed and what blocked escalation | ≥50% report they would escalate with 2–3 internal sprint velocity data points; ranked blocker list produced; week 4 |
| Staff/Principal Engineers will convert from skeptic to endorser when presented with a reproducible correctness benchmark. Track: Both. **[Desirability + Feasibility]** | De facto veto blocks team-wide rollout; individual adoption stays fragmented; enterprise contracts never reach 50+ seat thresholds; evidence library investment is mis-prioritized | 8–10 interviews with Principal/Staff Engineers who evaluated Cursor; 3–5 competitor customer interviews at Copilot and Windsurf shops; prototype a benchmark artifact and test credibility | ≥4 of 8 principals confirm benchmark clears their endorsement bar; 2–3 trusted evidence formats identified; week 6 |
| Enterprise compliance gaps (SOC 2 Type II, HIPAA, FedRAMP, on-prem) are the primary procurement blockers, not price or capability. Track: Core TAM. **[Feasibility + Viability]** | Engineering investment mis-allocated; 12–18 months of compliance buildout resolves the wrong problem; ARR targets slip 12+ months | 8–10 interviews with procurement decision-makers and DevOps/security gatekeepers in regulated sectors (fintech, healthcare, gov contractors); 5 deal-loss debriefs on stated vs. actual rejection reasons | Compliance cited as primary blocker in ≥50% of deal losses; secondary blockers ranked and sized; week 5 |
| Cursor can build a proprietary codebase intelligence flywheel from anonymized usage data before model commoditization eliminates pricing power. Track: Core TAM. **[Feasibility + Viability]** | Cursor becomes a commodity model API reseller; gross margin compresses to 20–30%; hyperscalers bundle equivalents into cloud contracts; exit multiple declines materially | 5–8 interviews with ML infrastructure engineers who have built similar indexing systems; competitive analysis of Continue.dev and Void; Cursor engineering job postings as a capability signal | ≥3 independent technical experts assess proprietary indexing as non-replicable within 12 months; timeline estimate confirmed; week 7 |

**Interview Script - Assumption 1 (Most Devastating if Wrong)**

Target: VP Engineering or CTO at a 50–500 developer organization who has evaluated or currently uses Cursor or GitHub Copilot. Aim for 12–15 subjects: a mix of current Cursor customers, Cursor evaluators who chose Copilot, and Copilot-only customers. Do not reveal the hypothesis being tested before the session ends.

1. "Walk me through how your team first started using AI coding tools and how that decision evolved. Who was involved at each stage?"

2. "What evidence did you need to see before taking this to procurement or signing an enterprise contract? What would have accelerated that process?"

3. "When you compared pricing across the tools you evaluated, how did you think about value per seat relative to productivity return? Was price a primary consideration or secondary?"

4. "Have you seen anyone internally make the case to the board or CFO for AI coding tool spend? What worked and what fell flat?"

5. "What would need to be true for you to pay three to four times your current AI coding tool budget per seat? What would that evidence look like?"

6. "Who in your organization most resisted adoption? What were their objections and how were those resolved, or not?"

7. "If a technically superior product approached you today with no enterprise case studies in your industry, what would it take to run a paid pilot?"

**Sources**

Frameworks:
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - risk classification applied to each assumption
- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - interview design grounded in JTBD from prior modules
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing methodology and SAY/DO gap framing

Prior module inputs:
- Future Press Release module: three explicitly unvalidated load-bearing assumptions carried forward verbatim
- JTBD module: Staff/Principal Engineer veto trigger and VP Eng board-narrative JTBD
- Competitive Landscape module: Continue.dev and Void as signals for proprietary flywheel feasibility window