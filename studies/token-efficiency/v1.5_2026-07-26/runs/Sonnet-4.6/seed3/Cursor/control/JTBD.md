**Selected Personas**

Five personas selected; rationale for each:

1. **Enterprise VP Engineering** (Buying Office) - largest deal sizes (est $500K+ ARR per account); their conversion determines whether the enterprise thesis holds.
2. **Mid-Market Engineering Manager** (Buying Office) - fastest path to team licenses; the practical bridge from PLG to ARR durability.
3. **Individual Pro Developer** (User) - PLG engine; strongest product-market fit; upstream source of all team expansion.
4. **CISO / Head of Security** (Buying Office blocker) - controls enterprise deal closure; reveals the compliance infrastructure Cursor must build to unlock the highest-value segment.
5. **DevOps / Platform Engineer** (Agentic/User) - represents the agentic workflow layer Claude Code and Devin directly target; their adoption defines Cursor's 12-24 month competitive position.

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| Enterprise VP Engineering | When I face board pressure on headcount efficiency, I want measurable AI productivity proof, so I can justify flat hiring without missing delivery targets | Anxiety: accountability for a failed $500K AI commitment. Social: the leader who made the smart AI bet before peers did | GitHub Copilot enterprise plan; JIRA/PR cycle-time dashboards; manual benchmarking reports to the board | Audited productivity data (PR throughput, cycle time) that survives CFO scrutiny, plus IP indemnification terms that neutralize legal veto |
| Mid-Market Engineering Manager | When onboarding engineers while keeping a flat team at pace, I want AI across my full stack with no setup friction, so I can avoid headcount requests | Anxiety: sprint misses while competitors ship faster with smaller teams. Social: the technically sharp manager who found the leverage point | GitHub Copilot individual licenses; fragmented VS Code extensions; Notion onboarding docs | A team trial showing measurable onboarding time reduction within 30 days, at a price point expenseable without finance approval |
| Individual Pro Developer | When I am deep in a complex codebase, I want AI that understands full repository context, so I can move from problem to working code without constant context-switching | Anxiety: feeling slower than peers who adopted AI tooling earlier. Social: using the tool serious engineers choose, not the employer-bundled Microsoft default | GitHub Copilot (file-level context only); ChatGPT in a browser tab; manual repo search | One session where Cursor solves a context-dependent problem Copilot cannot - the "it understands the whole repo" moment |
| CISO / Head of Security | When legal requires AI vendor approval, I want verified proof that source code stays private and meets compliance standards, so I can approve tooling without audit risk | Anxiety: signing off on a tool that causes a source code leak or IP claim. Social: security-forward, not the person who blocked engineering productivity | Blanket prohibition on AI coding tools pending policy; ad-hoc legal review per vendor | SOC 2 Type II report, written IP indemnification clause, and data residency option - all three in one vendor packet cleared by legal |
| DevOps / Platform Engineer | When I automate infrastructure and CI/CD pipelines, I want stable AI APIs to call programmatically, so I can embed AI assistance in automated workflows without a GUI dependency | Anxiety: building on an API surface that changes without notice. Social: the engineer who modernized the platform intelligently, not the one who created fragile AI-dependent tooling | Claude Code via terminal; custom scripts calling OpenAI or Anthropic APIs directly; no agentic Cursor integration available today | A published, stable, versioned agent API with rate limits sufficient for production pipeline use |

**Agentic/Integration Note**

The DevOps / Platform Engineer's JTBD exposes Cursor's most structurally exposed flank: the product is GUI-first, and programmatic access is nascent. Claude Code and Devin are explicitly positioned for terminal-first and pipeline-embedded agentic workflows - the exact job this persona is trying to complete. Without a published, versioned agent API within 12 months, Cursor loses the infrastructure layer before it is even contested, leaving enterprise platform teams with no viable path to systematic AI integration through Cursor and every incentive to standardize on terminal-native alternatives.

**Critical Assessment**

Cursor's PLG growth confirms strong product-market fit for the Individual Pro Developer's functional JTBD: codebase-context quality is the wedge that drove est $200M ARR. However, the two personas controlling the largest budget pools - Enterprise VP Engineering and CISO - have primary jobs that are not about code completion quality; they need risk elimination, auditable ROI, and contractual protection, none of which the current product addresses with confidence. The Mid-Market Engineering Manager is the one persona whose job Cursor solves cleanly enough to convert without enterprise-grade compliance packaging, which suggests mid-market is the actual growth engine today rather than true enterprise. For the $9B valuation to be defensible, Cursor must build the compliance, indemnification, and audit infrastructure that converts a $20/month Pro subscriber into a $500K multi-year enterprise contract; that build is expensive, operationally intensive, and the single variable most likely to determine whether the current valuation is a floor or a ceiling.

**Sources**

- [Jobs To Be Done (Clayton Christensen)](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD framework applied throughout persona analysis
- Prior module outputs (ICP, Initial Framing, Market Sizing) - persona definitions, ARR estimates, and competitive context
- [Cursor Business Tier](https://cursor.com/pricing) - pricing and enterprise feature set used to assess switching triggers
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - framework for testing JTBD assumptions against actual behavior rather than stated intent