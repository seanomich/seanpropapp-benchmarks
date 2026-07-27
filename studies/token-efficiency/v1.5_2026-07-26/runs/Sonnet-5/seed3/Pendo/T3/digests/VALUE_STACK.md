**DIGEST — Value Stack Module**

**Definitions**
- Value Stack: maps value creation/capture across ICP's tech ecosystem (compute→apps).
- Code Cost Curve: cost of equivalent code output halves ~every 12 months (GenAI-driven).
- Jevons Paradox: cheaper resource → total consumption rises, not falls.

**Current state (pre-integration)**
- End Customer (VP Eng/CPO): pays est **$80K-150K/yr combined**, two separate vendor relationships; non-zero value capture (release confidence, adoption visibility).
- Internal IT/Platform Eng: captures value via cost avoidance — DIY flag toggling using OpenFeature + Copilot/Cursor, built in **weeks**.
- Vertical SaaS w/ real moats (Amplitude, Contentsquare): premium pricing on analytics depth; est. hundreds of $M revenue each.
- Pendo & LaunchDarkly: currently separate Systems of Record; stated ambition = fuse into joined **System of Context** (flag state↔business outcome) — **unproven** (per Gap Analysis).
- Harness: operates as Horizontal Platform (CI/CD+flags+experimentation) — **most direct threat today**.

**Value Stack table (7 layers)**: End Customer / Internal DIY / Vertical SaaS Moats / System of Record-Context / Focused Apps (Statsig, AI-native) / Commodity App SaaS (AWS AppConfig, OSS) / Horizontal Platform (Harness/Split) — each with 24-mo outlook (Holds/Winner/Loser as specified).

**Key strategic judgment**: Pendo/LaunchDarkly sits between System of Record and aspirational Vertical SaaS Moat — currently functions as vulnerable **Focused Application bundle** until causal join ships.

**Timeline decision**: 12mo — basic toggle differentiation vanishes; 18-24mo — if causal join unshipped (Gap Analysis: 12-24mo build est.), Harness likely captures enterprise segment by default; 36mo — durable advantage needs data network effects.

**Winners**: Amplitude, Statsig (OpenAI distribution), Harness. **Losers**: AWS AppConfig, OSS flag tools, manual dashboard-stitching analytics labor. **Verdict**: Pendo/LD must ship causal model within 12mo or risk sliding to loser/commodity SKU.