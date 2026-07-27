**ICP Definition**

Ideal target: Enterprise or upper-mid-market organizations (2,000+ employees) already on DocuSign IAM (eSignature + Navigator/Maestro), with an in-house legal function handling 500+ contracts/year and existing CLM spend to defend or expand. Geography: English-speaking/EU enterprise base where DocuSign already has GTM strength. Maturity signal: has outgrown manual redlining in Word/email but hasn't fully committed budget to a standalone negotiation-AI vendor (Ironclad, Robin AI, Spellbook).

Trigger events: renewal cycle on an incumbent CLM contract; legal team headcount freeze forcing "do more with the same lawyers"; M&A or vendor-contract surge creating a negotiation backlog; a visible cycle-time or leakage incident (missed clause, slow turnaround costing a deal).

Budget holder: General Counsel or VP/Head of Legal Operations for enterprise accounts (controls CLM/negotiation-tooling line item); Procurement or RevOps leadership for mid-market and sales-contract use cases, per the TAM segmentation in Prompt 2.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | DocuSign Fit (1-5) |
|---|---|---|
| GC / Head of Legal Ops, existing IAM customer (H) | Cut outside-counsel and internal review hours; reduce contract cycle time; justify incremental IAM spend to CFO | 4 - warm relationship and billing exist, but negotiation is unproven territory for DocuSign |
| VP Legal Ops, new-logo enterprise on Ironclad/Icertis/Agiloft (H) | Consolidate vendors; avoid re-negotiating a second CLM contract; wants proof before switching incumbent | 2 - no existing trust or contract; incumbents have switching-cost lock-in |
| Contract Manager / Legal Ops Analyst, daily redliner (M) | Wants fewer manual clause comparisons, fewer version-control errors, faster turnaround with attorneys | 4 - direct daily-use fit if AI redlining quality matches Ironclad/Robin AI |
| Procurement Lead, mid-market Commercial tier (M) | Standardize vendor paper, speed up MSA/NDA turnaround without dedicated legal-ops headcount | 3 - fit depends on simplified, lower-touch product tier not yet defined |
| Sales/RevOps Deal Desk Manager (M) | Faster order-form redlines, fewer legal escalations blocking deal close | 3 - adjacent to eSign base but negotiation depth may exceed sales-team needs |
| Integration Engineer / Platform Developer (L, Agentic) | Needs API/webhook access to embed negotiation-state data into CLM, CRM, or internal tools | 2 - unclear if a negotiation API even exists yet; purely hypothetical today |

The Agentic Tool Builder persona (developers embedding AI negotiation into internal workflows or third-party CLM stacks) has low relevance within 12 months: this initiative doesn't yet exist as a product, so no API surface has been defined. Relevance could rise quickly if DocuSign ships an IAM-native negotiation API, mirroring how Navigator's data layer already attracts integration interest.

**Who Are We Missing?**

The ICP assumes legal-ops-led buying, but sales/RevOps and procurement may adopt negotiation AI faster and with less review friction than legal, an overlooked beachhead. We're also missing outside counsel and law firms, who currently do much of this redlining work and could resist or bypass a client-side tool. Finally, no persona addresses IT/security reviewers, who gate any AI tool touching contract text and could stall enterprise deployment regardless of legal buy-in.

**Sources**
- Prior module: Market Sizing & TAM (Prompt 2) - segment sizing and accessibility used to rank personas by budget significance
- Prior module: Initial Framing (Prompt 1) - competitor set (Ironclad, Robin AI, Spellbook, Icertis) used to assess switching-cost fit for new-logo persona