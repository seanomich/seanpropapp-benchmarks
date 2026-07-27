# DIGEST — Gap Analysis

**Core judgment**
- Gap is severe and overwhelmingly NON-technical. Hardware/manufacturing scale (Tesla's edge) = smallest part of gap.
- Critical path: autonomous human-contact safety → regulatory clearance → liability underwriting → EHR/nurse-call integration. None closeable in <24–36 months.
- **Press release date (June 2028) is the assumption most at risk, not the feature set.**

**MSP (decision)**
- Supervised, single/narrow-task fleet displacing a calculable agency-labor line.
- In scope: 1–2 structured non-ambulatory-risk tasks (supervised repositioning OR scheduled supply/meal transport within a wing); human-on-site supervision; immutable per-action audit log; liability-transfer contract for certified task only; basic nurse-call + scheduling integration; RaaS metered billing below local agency aide rate.
- Out of scope: unsupervised op, full ambulation/fall-catch, free-form household, home, companionship, payer reimbursement (operator pays from labor budget).
- Wins by clearing two vetoes: COO (defensible $/care-hour) + DoN (bounded, insured, supervised task). No reimbursement dependency.

**Critical gaps (effort/risk)**
- Non-teleoperated contact autonomy — **XL**, binding feasibility constraint, cannot be cut. FSD-to-manipulation transfer may not generalize.
- Safety cert + liability underwriting — **XL**, 2–4yr slog (TÜV/UL, per-market); certify one narrow task first.
- Care-orchestration / EHR-nurse-call integration — **L**, Build or partner; if unclosed → single-wing only, forfeit fleet moat.
- At-scale unit cost below agency labor — **M**, most likely to close (Tesla curve); risk = supervision overhead.

**v1 non-negotiable**: bounded autonomous contact-adjacent task + supervision; narrow cert; liability-transfer; audit log; cost-per-care-hour below agency rate; nurse-call/scheduling integration.
**Cut from v1**: payer reimbursement (Japan LTCI, German Pflege, US Medicaid); home/adult-child; companionship; full ambulation/unsupervised fall response; multi-task generality; "care utility" framing.
**Gray zones (flagged)**: 1:1 vs 1:many supervision (drives unit economics); lower-safety-bar beachhead (post-discharge, disability/veteran) vs eldercare; build vs partner orchestration; acquire vs build clinical/regulatory team.

**Gap table**: Non-teleop contact=Critical/Build; cert+liability=Critical/Build+Partner; orchestration API=Major/Build-or-Buy; per-hour cost audited=Major/Build; payer RaaS=Major(cut v1)/Partner.