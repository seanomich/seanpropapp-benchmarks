# DIGEST: Cursor Proposition-Analysis

## Five Load-Bearing Questions & Decisions

**Q1: Velocity Multiplier (2-3x claimed vs actual)**
- **Decision:** Weighted estimate 1.7-2x (refactoring 2-2.5x, architecture 1.5-2x, implementation 1-1.2x)
- **Risk:** Semantic indexing = 30-40% of gain; deferred to v1.5
- **Impact:** Pricing tier: $20-40/mo if 2-3x verified; $10-15/mo if <1.5x. Margin swing: 50-70%

**Q2: VS Code Fork Viability**
- **Decision:** Microsoft prioritizes bundling over openness. Fork faces material friction Q4 2027. Risk: **HIGH**
- **Requirement:** Ship semantic indexing + agentic API by month 15 or viability collapses
- **Impact:** 100% of GTM depends on fork stability; fork failure = 30-40% TAM contraction

**Q3: SMB Switching Friction**
- **Decision:** Friction scored 6-7/10 (moderate-high). GitHub lock-in stronger than modeled
- **TAM revision:** $800M–1.2B actual (vs. $1.8B base estimate). Realistic conversion: 8-12% of available SMB
- **Impact:** SMB = $1.8–2.2B of $2.5–3.5B TAM; worse-case contracts TAM 40-50%

**Q4: Defensible Moat (month 18 deadline)**
- **Decision:** Semantic indexing = highest ROI. Ship v1.5 by month 15; agentic API v2.0 by month 18
- **Cost ceiling:** $15-20/mo cost-to-serve. Microsoft parity in 18mo forces pricing to $10-15/mo commodity unless moat ships
- **Impact:** $2-3B sustainable exit vs. $300-500M acqui-hire hinges entirely on moat clarity

**Q5: Anthropic Model Cost & Quality**
- **Decision:** Pricing stable through 2026; expect 15-25% increase 2027. OSS gap remains 15-20%
- **Action:** Abstract model layer by month 6; secure multi-year Anthropic pricing commitment; define OSS escape clause trigger

## Five Priority Actions

| Action | Owner | Deadline | Success Gate |
|--------|-------|----------|--------------|
| 1. Lock velocity hypothesis: 20-30 production pilots | VP Product + Head of Eng | Week 3-4 | 70%+ report 2-3x; 50%+ cite multi-turn #1 |
| 2. Publish fork resilience roadmap + Microsoft engagement status | CTO | Week 2 | Fork stability through 2027; native IDE migration timeline published |
| 3. Run 8-10 SMB pilots; measure switching friction + ROI | VP Sales + PM | Week 6-8 | 8-10 pilots signed; friction scores recorded; ROI calculator complete |
| 4. Define single moat bet; publish product roadmap | Founder + VP Product | Week 2-3 | Public statement of moat strategy with timeline |
| 5. Secure multi-year Anthropic pricing; benchmark Llama 3.1 vs. Claude | CEO + ML Eng | Week 1-3 | Pricing letter signed; benchmarks (refactoring, debugging, architecture) complete |