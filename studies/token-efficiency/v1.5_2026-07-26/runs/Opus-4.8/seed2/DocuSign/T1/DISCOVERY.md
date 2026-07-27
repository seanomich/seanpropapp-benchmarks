**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive summary.** We are validating whether DocuSign can re-rate from "maturing signature utility" to "system of record for commercial decisions" by owning governed negotiation. The two load-bearing bets are (1) the IAM-renewal cross-sell attach rate that gates the est $40–120M ARR thesis, and (2) whether velocity-plus-trust is felt as daily value versus Microsoft Copilot's zero-switching-cost redlining in Word. We sequence Early Adopter validation first (weeks 1-4: legal-ops teams already DIY-ing redlines in Word/email, high pain, low switching cost) to generate fast signal and case studies, then Core TAM validation (weeks 3-8: mid-market legal + RevOps buyers in the existing base) to confirm the budget pool and attach economics that justify the investment.

**Top 5 riskiest assumptions**

| Assumption to Test | Risk if Wrong | Validation Approach (who + method) | Success Criteria & Timeline |
|---|---|---|---|
| Existing IAM/CLM accounts will attach the Workspace at a rate that produces est $40–120M ARR. **Core TAM. [Viability]** | Entire PE thesis collapses; this is the single most-unvalidated input gating the ARR range. | Interview 20-25 existing IAM renewal owners (Legal Ops, RevOps); test pricing with 5 live pilots tied to renewals; analyze historical IAM cross-sell precedent. Behavioral, not stated. | Greater than 15% of pilot accounts commit to paid attach at target ACV within 8 weeks; clear renewal-window trigger confirmed. |
| The core job is "get to signed faster without absorbing risk" (velocity + trust), not a new negotiation surface. **Both. [Desirability]** | Microsoft Copilot wins in Word at zero switching cost; standalone Workspace solves a secondary concern. | Interview 25-30 GC/Legal Ops + VP RevOps across base and prospects; interview Copilot/Word users who tried AI redlining; concept test scoring-vs-approved-positions. | 70%+ rank velocity+trust as top-2 job; majority say Copilot cannot score against their approved positions or carry to auditable signature. |
| Mid-market legal buyers will trust and adopt explainable AI scoring of redlines. **Early Adopter. [Desirability + Feasibility]** | Adoption stalls indefinitely; legal AI-distrust is the clearest persona need-vs-feature mismatch identified. | Prototype test plain-language explanations with 12-15 GCs/Contract Managers; observe whether they accept AI exception routing in a live pilot (behavioral). | Users accept/act on AI-flagged exceptions in 60%+ of cases without manual re-review by week 4 of pilot. |
| The corpus (cross-document approved-position history) is accurate and felt as daily value, not plumbing. **Core TAM. [Feasibility + Desirability]** | "Weakest manager negotiates like your GC" claim is unfounded; corpus moat is hollow. | Run accuracy benchmark on real anonymized client agreement sets; interview Contract Managers on whether cross-doc history changes daily decisions. | Scoring matches GC judgment in 80%+ of test redlines; users cite corpus as reason to stay. |
| Agentic builders need clause-level read/write + playbook APIs, and exposing them creates lock-in rather than leakage. **Early Adopter. [Feasibility + Viability]** | UI-only build leaks corpus moat to whoever owns the API; data-gravity advantage erodes within 12-24 months. | Interview 8-10 platform/integration engineers in fintech/tech accounts; test demand for clause-level endpoints and event hooks. | 5+ confirm they would build on DocuSign APIs over external LLM extraction; clear willingness to standardize on the corpus. |

Note on evidence type: assumptions 1 and 3 currently rest on attitudinal signal only and carry higher risk; both require behavioral validation via paid pilots, not surveys. Apply a 30-50% skepticism discount to any stated willingness-to-pay; confirm with actual attach commitments tied to renewals.

**Interview script for assumption #1 (IAM attach rate / Core TAM viability)** - the most devastating if wrong. Target: Legal Ops and RevOps leaders who own or influence a DocuSign IAM/CLM renewal.

1. Walk me through how a complex counterparty redline moves through your team today, from receipt to signature. Where does it stall?
2. When you last renewed or expanded DocuSign, who was in the room and what triggered the decision to add capabilities versus just renew?
3. If a tool scored every counterparty edit against your own approved positions and routed only real exceptions to a lawyer, what would change in that workflow, and what would not?
4. You already negotiate redlines in Word and email. What would have to be true for you to move that work into a DocuSign workspace instead?
5. Tell me about a time you evaluated a CLM or AI redline tool and did not buy. What killed it?
6. If this were a line item at renewal, who signs off, and what would they need to see to approve incremental spend on top of your current contract?
7. What would make you say no to this even if it worked exactly as described?

Probe throughout for revealed behavior (what they actually did at the last renewal, what they actually paid) over stated intent.

**Sources**
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework for classifying each assumption's risk type.
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - structuring the core-job validation in assumption #2.
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - API/data-gravity moat framing for assumption #5.
- [Hidden Revenue Leaks (Sean O'Neill)](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - testing assumptions and behavioral over attitudinal evidence.