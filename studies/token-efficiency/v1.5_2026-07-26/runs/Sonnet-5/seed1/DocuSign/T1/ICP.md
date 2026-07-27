**ICP Definition**

Target org: existing DocuSign eSignature and/or IAM/CLM (ex-SpringCM) enterprise and upper-mid-market accounts, 1,000+ employees, dedicated legal ops function, 500+ contracts/year, English-language, North America/UK initially. This mirrors the SOM finding that cross-sell into the installed base, not net-new logos, drives near-term revenue.

Trigger events: CLM/eSign renewal cycle, legal ops headcount freeze under cost pressure, M&A-driven contract volume spike, visible redlining bottleneck (cycle time complaints), or a competitive RFP from Ironclad/Icertis/LinkSquares prompting a "why not upgrade what we have" defense.

Budget holder: VP/Head of Legal Operations or General Counsel typically owns CLM spend. In organizations pursuing platform consolidation, IT/procurement co-approves via vendor rationalization. Assumption, not yet validated: legal ops controls this budget line independent of procurement-led software consolidation initiatives.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | DocuSign Fit (1-5) |
|---|---|---|
| GC / Head of Legal Ops (Buying Office, H) | Reduce cycle time and outside counsel spend; prove legal ops ROI to CFO; consolidate vendors | 4 - owns budget, already a DocuSign relationship to expand |
| VP Procurement / Sales Ops (Buying Office, M) | Speed vendor/customer paper turnaround; reduce deal friction in revenue cycle; often separate budget from legal | 2 - different buying center, unproven whether Workspace sells here at all |
| Contract Manager / Legal Ops Analyst (Key User, M) | Manual redlining against playbooks is repetitive; wants AI to flag risk clauses, not replace judgment | 4 - direct daily-use fit if accuracy holds up |
| In-house Counsel / Paralegal (Key User, M) | Trust and liability concerns with AI-suggested redlines; needs audit trail and explainability | 3 - fit contingent on trust/accuracy, unverified |
| Integration Engineer / RevOps Admin (Agentic/Integration, L-M) | Wants CLM data and negotiation events piped into CRM/ERP via API; automate routine approvals | 3 - depends on API maturity, unconfirmed this session |
| Outside Counsel / Law Firm Partner (Key User, L) | Reviews high-stakes redlines; skeptical of client-side AI tools encroaching on billable work | 2 - deprioritized segment per SAM exclusions, adoption friction likely |

Agentic Tool Builder relevance (12mo): Low-to-moderate today. Integration engineers currently consume APIs for data sync, not autonomous negotiation. Within 12 months, expect early adopters building agents that auto-triage low-risk clauses (NDAs, standard MSAs) and escalate exceptions, similar to how agentic coding tools now handle routine PRs. Full autonomous negotiation remains 2-3+ years out and contested, given liability and trust barriers noted above.

**Who Are We Missing?**

The assumption that legal ops is the sole buyer is likely too narrow. Procurement and sales-ops functions independently negotiate contracts at volume and may buy negotiation tooling on separate budget, not as an IAM upsell, meaning this could compete for net-new budget rather than ride existing spend as assumed in the SOM. Also missing: a security/compliance reviewer persona (data residency, AI training-data use on client contracts) who can block deals late-stage in regulated industries (financial services, healthcare) regardless of legal ops enthusiasm.

**Sources**

- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - informs the buying-office adjacency question (procurement vs. legal ops budget)
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - framework used for persona jobs/pain points