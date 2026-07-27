Hamilton Helmer's 7 Powers framework identifies the seven sources of durable competitive advantage that enable businesses to sustain above-normal returns over time.

**Cursor's Overall 7 Powers Posture**

Cursor has zero Powers at 3 or above. The company has no durable competitive advantages that would prevent margin erosion as code commoditizes and incumbents execute feature parity. Switching costs are minimal, rooted in implementation complexity rather than data lock-in or organizational embedding. Counter-positioning exists but is rapidly eroding as JetBrains ships multi-model support and GitHub could pivot from model lock-in within 6-9 months. Branding is strong among early adopters but absent in regulated enterprise segments where trust is the purchasing lever. Without defensible competitive power, Cursor's revenue depends on winning a narrow segment (speed-conscious developers) before Copilot closes the gap—a race Cursor will lose by 2028 unless enterprise switching costs are built immediately.

| Power | Score | Trend | Assessment |
|---|---|---|---|
| Counter-Positioning | **2** | ↓ | Cursor's model-agnostic, local-first position opposes GitHub's cloud-locked Copilot. JetBrains already matches; GitHub could pivot within 6-9 months. Advantage narrows as incumbents add multi-model support and reduce constraint. |
| Switching Costs | **2** | ↓ | Implementation friction (shortcuts, onboarding) creates weak stickiness. No data lock-in; team features (shared prompts, governance) underdeveloped. Code rearchitecture cost falling. Competitive feature parity eliminates switching reason. |
| Branding | **2** | → | Strong mindshare among early-adopter developers via NPS and word-of-mouth adoption. Zero enterprise trust (no SOC2, compliance credentials, vendor credibility). Regulatory domains require trust brand, not product brand. |
| Scale Economics | **2** | ↓ | Self-serve GTM has low scaling cost; model API costs commoditized across all vendors. No proprietary infrastructure advantage. Copilot's GitHub distribution scales cheaper. Advantage erodes as competitors leverage installed base. |
| Network Effects | **1** | → | Absent. Cursor is single-player developer tool, not marketplace or social platform. More users do not increase product value per user. Cross-client data benefits not present. |
| Cornered Resource | **1** | → | No exclusive data, regulatory licenses, or durable partnerships. Anthropic relationship undisclosed and likely non-exclusive. No proprietary datasets or domain expertise competitors cannot hire. |
| Process Power | **1** | ↓ | No operational rigor in customer success, audit, SLAs, or certification. Lack of process power is acute weakness vs. Microsoft/GitHub. Enterprise customers demand vendor maturity; Cursor delivers product only. |

**PART B - Replication Risks (DIY and Agentic)**

A skeptical CIO pitches DIY: "My 5-10 person engineering team could build a Cursor equivalent using VSCode, Ollama, Claude/Llama APIs, and GitHub Actions in 8-12 weeks at $30-50K cost. It delivers 75-80% of Cursor's functionality. Why pay $20/month per person when we can own the tool and customize it?"

This threat is credible on a 12-18 month horizon. Integrating open-source components (Continue.dev, LlamaIndex, Ollama) into a VSCode wrapper is within reach of a competent platform team. Cursor's defense rests on two factors: (1) Latency and UX polish remaining materially superior to DIY setups—a bar that erodes as the team optimizes their own stack. (2) Cursor shipping team/enterprise features (governance, audit, API/CLI) too expensive to DIY. If Cursor remains a speed layer only, the math shifts: $2,400 annual cost (10 people × $20/month × 12) for marginal latency gain. Teams choose control and customization. Cursor's only hedge is establishing switching costs exceeding DIY build cost. Without that, DIY pressure compresses ARPU 30-40% within 18 months as budget-conscious segments defect.

Agentic tools (Devin, Operator, Computer Use) represent a separate threat on 18-36 month horizon. If agents reach 25% adoption for routine scaffolding, the purchasing logic shifts from "how fast can developers code?" to "should agents code and humans review?" Cursor becomes obsolete as a developer speed tool. Mitigation requires API/CLI maturity (Q4 2026) and governance routing code between humans and agents by task complexity. Without this pivot, agent adoption hollows out TAM by 2028.

**PART C - Riskiest Assumptions for Cursor**

1. **Latency advantage remains material for 18+ months before Copilot parity.** For this to hold: Copilot must execute slower than Cursor or deprioritize IDE optimization (unlikely). Most likely outcome: GitHub closes the gap within 12 months, collapsing Cursor's positioning to "model flexibility" (secondary JTBD). Cursor's engineering quality is proven; Microsoft's execution speed is the variable. Credibility of holding latency advantage through 2027: 40%.

2. **Enterprise features (API/CLI, team collaboration, SOC2) ship fast enough to create switching costs before competitor parity.** Cursor must deploy production API by Q4 2026 and enterprise infrastructure by Q2 2027. Current roadmap unknown. If API slips to 2027, enterprise window closes before Copilot ships equivalents. Enterprise platform buildout is a different skill (compliance rigor, customer success) than core IDE. Team size and funding relative to scope present MEDIUM-HIGH execution risk. Credibility: 45%.

3. **Developers pay $20-1000/year per seat for model flexibility and autonomy over free alternatives.** This requires minimal SAY/DO gap. Discovery Plan flags this as unvalidated. Competitive Landscape shows Copilot free dominates despite lock-in concerns, suggesting revealed preference is convenience over autonomy. Early-adopter values may not generalize. Probability pricing holds above free through 2028: 35%.

**Overall Credibility:** Cursor shipped cohesive IDE and achieved PMF with individual developers (proven). Enterprise roadmap execution (process, compliance, organizational selling) is unproven. Company is 1-2 years old; enterprise transformations take 3-5 years. Funding ($60M Series A) covers 18-24 months at current burn but tight if undisciplined. Competitive risk from Microsoft/GitHub (100x+ resources) is severe. Credibility for delivering all three assumptions: 30-35%. Credibility for shipping at least one: 70-75%.

**Sources**

- Helmer's 7 Powers: https://7powers.com
- Competitive Landscape Assessment (prior module): Copilot timeline, JetBrains multi-model parity, GitHub distribution
- Positioning Statement (prior module): Latency and model flexibility as core value propositions
- Ideal Customer Profile and Jobs To Be Done (prior modules): Willingness-to-pay elasticity, developer autonomy vs. convenience
- Discovery & Validation Plan (prior module): Critical SAY/DO gap assumptions
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
- Gap Analysis (prior module): API/CLI and enterprise shipping timeline