**ICP Definition**

Target org: mid-market to enterprise SaaS/tech companies (200–5,000 employees), North America/EMEA, running continuous deployment with separate product and engineering functions. Maturity signal: already paying for either a PLG analytics tool or a feature-flag/experimentation tool, evidencing budget for the category.

Trigger events: platform rationalization mandates (CFO-driven tool consolidation), renewal misalignment (LD and Pendo contracts expiring within the same 6-month window), org friction between product and engineering over release visibility, or a competitive displacement scare (Statsig/Optimizely bundling threat cited in prior TAM module).

Budget holder: fragmented by design. Mid-market deals typically close through VP Product/CPO; enterprise platform-engineering deals close through VP Engineering/Platform or CTO. The TAM module flagged buyer overlap as unverified, this fragmentation is the central commercial risk, not a footnote.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Pendo Fit (1-5) |
|---|---|---|
| VP Product/CPO, mid-market PLG SaaS (Buying Office, H) | Owns Pendo renewal; wants roadmap-to-release traceability; pain: no visibility into what engineering ships vs. what's flagged live | 4 - core existing Pendo buyer; upsell path is a smaller lift than net-new |
| VP Engineering/Platform, enterprise (Buying Office, H) | Owns LD renewal; wants safe progressive rollout, incident rollback speed; pain: separate procurement process, skeptical of "product" tool creep into eng budget | 2 - unproven whether this buyer accepts a Pendo-owned bundle post-acquisition |
| Product Manager (Key User, M) | Ships features, needs adoption data tied to flag status; pain: stitching Pendo dashboards with LD flag states manually today | 4 - direct beneficiary of combined workflow if integration executes |
| Platform/DevOps Engineer (Key User, M) | Manages flag hygiene, kill-switches, rollout percentages; pain: tool sprawl, alert fatigue | 3 - values reliability over product-analytics framing |
| Developer/Integration Engineer (Agentic/Integration, L-M) | Consumes LD SDKs/APIs programmatically; increasingly building agentic pipelines that toggle flags via API rather than UI | 3 - "Agentic Tool Builder" relevance is real but early; within 12 months expect API-first flag control to grow, not full UI displacement (partial function shift, not business-model disruption) |
| IT/Procurement, non-software enterprise digitizing (Buying Office, M) | Vendor consolidation, security review, cost control; pain: unclear which department owns this spend | 2 - hardest segment to convert; TAM module scored this "Low" accessibility |

**Who Are We Missing?**

The persona list assumes product and engineering will co-adopt one vendor; TAM data doesn't confirm this. We're likely missing a Security/Compliance persona (flag-based access control has audit implications) and a RevOps/FinOps persona increasingly deciding SaaS consolidation regardless of end-user preference. Open-source-tooling adopters (Flagsmith, Unleash, GrowthBook users) are excluded from SAM but represent a price-sensitive segment worth monitoring, not ignoring.

**Sources**
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - framing persona pain points