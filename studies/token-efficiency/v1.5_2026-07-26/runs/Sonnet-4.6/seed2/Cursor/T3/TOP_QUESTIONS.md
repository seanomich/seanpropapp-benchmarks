**PART A - Top 5 Questions That Most Affect This Proposition's Value**

**Q1. Will CTOs commit enterprise budget to Cursor at $40+/user/month once GitHub Copilot is bundled into M365 at near-zero marginal cost?**

**Why It Matters:** This is the central load-bearing assumption for the $9B valuation. A positive answer means Cursor can grow toward $400-500M ARR at defensible ACV. A negative answer means the business is a prosumer tool with an 8-12x ARR multiple ceiling, not a 20-30x infrastructure multiple.

**How to Answer It:** Run 15 structured CTO interviews with explicit procurement scenario testing (not stated intent; behavioral commitment with budget path required).

**Current Best Guess:** Unvalidated. $100M+ ARR confirms Senior Developer willingness to pay; CTO procurement at scale has no comparable evidence base yet.

---

**Q2. Can Cursor ship persistent, org-specific codebase indexing within 18 months without inference costs compressing gross margin below 60%?**

**Why It Matters:** This is the sole architectural path to switching costs above zero and the only credible counterargument to Copilot bundling on price. Without it, the data moat thesis and 20-30x exit multiple are structurally unsupported.

**How to Answer It:** Conduct an internal engineering deep-dive plus review by three external ML infrastructure engineers with production-scale RAG indexing experience.

**Current Best Guess:** Technically feasible; compute cost at org scale is the unresolved variable. No evidence of a fundamental blocker, but no validated margin impact model exists.

---

**Q3. Will OpenAI maintain arms-length, non-preferential API pricing and availability for Cursor post-Windsurf acquisition?**

**Why It Matters:** OpenAI is both primary model supplier and now a direct competitor. API degradation or preferential Windsurf routing would increase Cursor's COGS by 10-15 margin points with no short-term mitigation, undermining both gross margin and the model-agnostic positioning.

**How to Answer It:** Legal review of current API terms, plus structured scenario modeling of full Anthropic/Gemini fallback pricing impact on unit economics.

**Current Best Guess:** No contractual restriction identified to date, but the commercial incentive to preference Windsurf is structural and already in motion. Confidence: low.

---

**Q4. Once private VPC deployment is available, will security and compliance leads unblock enterprise procurement or introduce a new set of residual blockers?**

**Why It Matters:** Private VPC is modeled as the gate to regulated mid-market enterprise (250-2,000 developers in fintech and SaaS). If security leads move the goalposts post-VPC (HIPAA eligibility, FedRAMP, data residency outside VPC), the 12-18 month investment unlocks a smaller TAM than modeled.

**How to Answer It:** Interview 10 InfoSec leads at companies that evaluated Tabnine for on-prem, specifically to surface the full compliance checklist before building.

**Current Best Guess:** SOC 2 Type II plus private VPC resolves the primary blocker for SaaS/fintech; HIPAA and FedRAMP remain separate gates for healthcare and government, both out of scope for the beachhead.

---

**Q5. Can Cursor instrument and attribute DORA velocity gains to Cursor adoption in a way that survives CFO-level procurement scrutiny within 18 months?**

**Why It Matters:** Without a proprietary DORA dataset, the CTO pitch rests on customer testimonials and vendor-produced case studies, neither of which closes a $500K procurement. With it, Cursor owns category proof that no competitor can replicate and the "infrastructure vs. perk" classification becomes defensible at board level.

**How to Answer It:** Instrument sprint completion, PR cycle time, and deployment frequency inside the product now, starting with the five beachhead lighthouse accounts, to begin cohort accumulation.

**Current Best Guess:** 18-month minimum to accumulate statistically credible cohort data. Clock starts only when instrumentation is live.

---

**PART B - Top 5 Action Items (Next 30 Days)**

**Action 1. Commission a legal and commercial review of the OpenAI API agreement and model fallback cost model.**

**Owner:** CFO plus external AI infrastructure advisor.

**Why Now:** The Windsurf acquisition is closed. Every day without a modeled fallback scenario is unquantified margin risk on the core investment thesis.

**Success Metric:** Documented worst-case COGS impact under full OpenAI API loss; Anthropic and Gemini fallback pricing validated; no undisclosed contractual restrictions identified.

**Dependency:** Informs Q3 above; prerequisite to credible gross margin guidance in any investor data room.

---

**Action 2. Initiate SOC 2 Type II audit engagement with a qualified auditor.**

**Owner:** Head of Security or interim CISO.

**Why Now:** The audit cycle runs 9-12 months independent of engineering execution. Every month of delay is a month added to the enterprise unlock timeline.

**Success Metric:** Signed engagement letter with auditor; scope document covering cloud infrastructure, access controls, and data handling; kick-off completed.

**Dependency:** Prerequisite to private VPC credibility and the beachhead enterprise segment.

---

**Action 3. Deploy inference cost instrumentation across all product tiers to establish real gross margin by usage cohort.**

**Owner:** Engineering lead plus Finance.

**Why Now:** Current 60-80% gross margin range is modeled, not measured. Investment thesis confidence requires actual per-session inference cost data before the next fundraise or diligence process.

**Success Metric:** Per-seat, per-session inference cost tracked by tier (Pro, Business, Enterprise trial); blended gross margin calculated from real data, not estimates.

**Dependency:** Informs pricing migration sequence and the hybrid compute-credit model decision.

---

**Action 4. Run 15 structured CTO willingness-to-pay interviews using behavioral scenario design (not stated preference surveys).**

**Owner:** Head of Enterprise Sales or a specialist B2B research firm.

**Why Now:** Q1 is the single highest-impact unvalidated assumption in the $9B thesis. Validation or invalidation reshapes go-to-market sequencing, pricing architecture, and exit framing.

**Success Metric:** 8 of 15 CTOs articulate a specific ROI threshold and a credible procurement path at $40+/user/month versus bundled Copilot.

**Dependency:** Findings directly inform the beachhead ICP refinement and whether the enterprise overlay or PLG-first sequencing is correct.

---

**Action 5. Identify and qualify five shadow IT conversion accounts (organizations with 3+ existing personal Cursor accounts) and initiate a structured 90-day trial with sprint velocity instrumentation.**

**Owner:** Sales Development Representative plus Customer Success.

**Why Now:** Shadow IT conversion is the lowest-CAC enterprise entry path and the fastest way to begin DORA cohort accumulation before SOC 2 is complete.

**Success Metric:** Five accounts enrolled in 90-day instrumented trials; baseline sprint completion and PR cycle time recorded at week one; at least two accounts include an Engineering Manager actively sponsoring the trial.

**Dependency:** Earliest source of real DORA data; lighthouse accounts for category co-authorship; unblocked by SOC 2 if accounts are already self-serve users.

---

**Sources**

Frameworks applied:
- [Hamilton Helmer's 7 Powers](https://7powers.com) - defensibility scoring referenced throughout PART A questions
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and value stack framing informing Q2 (gross margin gate) and Q5 (DORA dataset moat)
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing methodology applied to behavioral interview design in Action 4

Prior module outputs used as primary evidence base: Initial Framing, ICP, JTBD, Competitive Landscape, Value Stack, Moat Deep Dive, Unit Economics, Gap Analysis, Discovery Plan.