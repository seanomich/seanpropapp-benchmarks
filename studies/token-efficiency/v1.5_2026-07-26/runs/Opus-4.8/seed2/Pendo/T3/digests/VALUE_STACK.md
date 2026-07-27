# DIGEST — Value Stack (Pendo + LaunchDarkly)

**Positioning (verbatim)**
- LaunchDarkly = System of Record (release state), est $150M ARR; outlook Holds (sticky eng incumbency).
- Pendo = System of Context (product behavior), est $200M ARR; Loser if dashboard-only — agents route around.
- Experimentation (Statsig, now inside OpenAI) = shared/contested seam; Loser, prices to zero.
- Commodity analytics (Amplitude, Mixpanel): Pendo Loser on price, Holds on governance.
- Horizontal release-plus-data API: est $0 today; Winner if shipped before agents standardize.
- **Precise placement:** Pendo = Commodity-to-Context Application today; LaunchDarkly = System of Record. Thesis = bet on moving up to Horizontal control-plane API layer they do not yet occupy.

**Cost Curve (decisions/timeline)**
- Code cost halves ~every 12 months.
- Cheapens: flag SDK/toggle UI, single-team experimentation, event dashboards ("good-enough" in <12 mo).
- More valuable: cross-estate identity/access/audit governance; joined flag→adoption→revenue attribution data; versioned callable API; trusted rollback in regulated environments.
- Experimentation pricing erodes within 12 mo; dashboard-only analytics weakens at 18-24 mo.
- **NON-NEGOTIABLE:** ship unified, versioned, callable API spanning release control + product data within ~12 mo, with shared SSO, RBAC, audit — before agents standardize on a competitor. Miss = synergy collapses to opportunistic cross-sell.

**Winners/Losers (1-3 yr)**
- Winners: cloud infra + foundation-model owners; governed control-plane API providers; sticky-audit systems of record (LaunchDarkly). Combined entity wins ONLY if it ships the API.
- Losers: dashboard analytics (Amplitude-style), pure experimentation tools, OSS-glue maintainers.
- Labor displaced near-term: analytics specialists, BI/dashboard builders, manual release-coordination.

**Jevons**
- Pendo today near commodity-pressure end. Converts to surplus capture only by owning the governed versioned API + proprietary cross-client attribution data every release must pass through.

ICP: digital-first enterprises, 500-10,000 employees, spend est $200K-1M+ annually.