**Selected Personas (5)**

1. **Engineering Manager (mid-market)** - Controls $5-10K team tool budget; evaluates Copilot alternatives; makes purchase decision with <4 week sales cycle; strongest ROI case per ICP analysis.

2. **Senior / Principal Engineer (mid-market)** - Uses IDE 6-8 hours/day; solves complex multi-file problems; influences team adoption; strong fit for Cursor's multi-file reasoning advantage.

3. **Individual Developer / Early-career Engineer** - Largest freemium funnel; viral adoption driver; uses AI coding tools daily; price-sensitive $10-20/month buyer; represents majority of addressable users.

4. **VP Engineering / CTO (mid-market scale)** - Budget authority for company-wide rollout ($50K+/year); approves team-level standardization; represents upgrade path from individual adoption; validates ROI at scale.

5. **AI-Native Development Team Lead (emerging)** - Builds products requiring agentic code generation and multi-file synthesis; needs API/programmatic access; represents differentiation opportunity if product invests in integration layer.

---

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|---------|---------|---------|---------|
| Engineering Manager (mid-market) | When scaling team 25-50% YoY, I want faster code development without increasing headcount, so I can hire selectively and reduce retention risk. | Wants reputation as high-leverage manager who optimizes for output, not just scale. Anxious competitors' teams ship faster with smaller headcount. | GitHub Copilot ($10/mo or bundled), manual code review processes, hiring to meet velocity targets. | 15-20% productivity lift evidence from pilot; team pricing under $30/seat; audit logging for CFO compliance sign-off. |
| Senior / Principal Engineer (mid-market) | When solving complex multi-file refactors or unfamiliar code, I want AI that understands full architectural context, so I can focus on design decisions rather than mechanical implementation. | Wants to maintain reputation as trusted problem-solver and technical authority. Anxious about replacement risk and loss of technical depth. | Copilot for snippets, manual deep code reading, asking junior engineers, pair programming on difficult problems. | Demonstrably superior multi-file reasoning on actual patterns; measurably faster resolution time; community validation from senior engineers. |
| Individual Developer / Early-career Engineer | When building features or learning a new codebase, I want AI that generates better code faster than I could manually, so I can ship quickly and remain competitive in job market. | Wants to feel cutting-edge and capable, not behind peers. Anxious about job security if AI commoditizes junior work. Wants visibility as early adopter. | Copilot, Stack Overflow, ChatGPT in browser, asking senior engineers, YouTube tutorials. | Price under $12/month; visibly superior code quality vs Copilot; social proof from engineers on Twitter; free tier remains free. |
| VP Engineering / CTO (mid-market scale) | When responsible for 50-150 engineers, I want measurable data on how AI tools impact team velocity, so I can allocate engineering budget efficiently and forecast headcount. | Wants to be strategic and data-driven, not reactive. Anxious about vendor lock-in with GitHub/OpenAI. Wants reputation for wise technology adoption. | GitHub Copilot (bundled), CodeWhisperer, JetBrains AI Assistant, homegrown productivity tracking, consultant assessments. | ROI case studies from comparable-scale customers; integrations with CI/CD and security; SOC 2 compliance; pilot with dedicated support. |
| AI-Native Dev Team Lead (emerging) | When building products with agentic code generation at the core, I want API access to multi-file context and reasoning, so I can integrate Cursor's capabilities into my product without rebuilding. | Wants to be innovative and forward-thinking, shipping faster via integration rather than DIY. Anxious that standalone IDE vendor won't commit to API long-term. | Homebrew OpenAI API integration, GitHub Copilot API, building custom agentic layer on base LLMs. | Stable, documented API for code generation and multi-file context; transparent pricing for high-volume use; public roadmap commitment. |

**Agentic / Integration Requirement**

If Cursor cannot expose code generation, multi-file context, and agentic reasoning via a stable, documented API, the AI-Native Development Team Lead persona cannot adopt Cursor at scale. This segment represents 10-15% of SAM within 18-24 months as agentic workflows mature. Absence of API support signals Cursor is positioned as a standalone IDE, not a platform, which limits revenue ceiling and defensibility.

**Critical Assessment**

Cursor is solving multiple distinct problems, but problem intensity and market size diverge sharply. The Primary JTBD for the Engineering Manager (productivity at scale) and Senior Engineer (complex multi-file problems) is real and intense—Copilot handles these poorly today, and Cursor's value is direct. However, these personas exist in a small market (mid-market technical teams). The Individual Developer's JTBD is weaker: Copilot already solves this at half the price, and price elasticity will suppress adoption unless Cursor achieves visible superiority. The VP Engineering JTBD centers on ROI visibility and compliance, but Cursor lacks the infrastructure (audit, support, integration) to satisfy this job; this is the largest budget pool but lowest near-term capture probability. The critical risk: Cursor is strongest where the market is smallest, weakest where it's largest. If Copilot closes the multi-file reasoning gap within 12 months, the primary JTBD for 60% of addressable users evaporates, and Cursor must fall back on UX or pricing—neither of which are structural moats. The agentic API persona is a differentiation opportunity but requires sustained product investment.

**Sources**

- Christensen, Clayton M., "Know Your Customers' Jobs to Be Done": https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- Prior Cursor proposition modules: ICP Analysis, Market Sizing & TAM
- O'Neill, Sean, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (moat defensibility; feature convergence risk)