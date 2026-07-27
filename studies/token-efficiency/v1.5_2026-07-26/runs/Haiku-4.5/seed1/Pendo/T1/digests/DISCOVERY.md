**NIHITO** (Nothing Important Happens In The Office): Validate with prospects/clients, not internal consensus.

**5 Load-Bearing Assumptions:**
1. Autonomous rollback trusted (no manual gates)
2. Bundling adoption w/o churn (Pendo ↔ LD)
3. VP Product values segment-driven rollouts
4. 6-month MVP: <100ms latency, <2% false-positive
5. Customer overlap <20%, Y1 churn <5%

**TAM/SOM:** Enterprise SaaS $100M+; $40–80M SOM. **Tracks:** Early Adopter (500–5k engineers, $50–500M ARR, 2–5 incidents/q, W1–4) validates faster; Core TAM (1k+ engineers, $500M+, weekly+, W3–8).

**Validation Matrix:**

| Assumption | Risk | Approach | Success |
|---|---|---|---|
| Rollback trusted | Commodity; Split.io | 8–10 VP Eng; 2–3 prototypes | <2% FP; 3+ approve; W4 pilot |
| Bundling no-churn | >30% overlap; −$8–40M | Win/loss (5–8 Pendo/LD); survey 20 | >70% fit; >60% interested; <5% churn |
| Segment diff'n | Status quo wins | 10–12 VP Prod; conjoint WTP | >40% interest; WTP >$20K |
| 6mo MVP | DIY commoditize | Tech spike; stress; audit | <100ms p99; <2% FP; M6 ship |
| <20% overlap, <5% Y1 churn | >30% overlap; SOM −30–50% | Data correlation; 16–20 refs | Confirmed; >$8M revenue |

**Interview: Autonomous Rollback (VP Eng)**
1. Last incident: detection, rollback time, impact?
2. Rollback vs fix-forward? Decision process, speedups?
3. Auto-rollback (15% conv drop, 2× latency) — approve-free? Concerns?
4. Worst-case failure, mitigation?
5. Current flag gaps?
6. 2-min detect+rollback+audit worth?