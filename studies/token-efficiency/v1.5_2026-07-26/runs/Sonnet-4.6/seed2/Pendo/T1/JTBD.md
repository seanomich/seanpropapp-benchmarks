**Selected Personas**

1. CTO/VP Engineering - Primary LaunchDarkly economic buyer; highest ACV segment; controls release risk architecture and engineering tool budget
2. CPO/VP Product - Primary Pendo budget owner; cross-sell pivot point; joint sign-off gatekeeper for any combined deal
3. DevOps/SRE/Platform Engineer - Highest daily LaunchDarkly contact; flag debt and incident response pain is most acute; drives renewal and flag proliferation
4. Product Manager - Core Pendo power user; sits at the seam of both products; the persona whose JTBD naturally bridges behavioral measurement and release decisions
5. Security/Compliance Engineer (FSI) - Elevated by the regulated-vertical expansion thesis; LaunchDarkly audit log and RBAC differentiation gates high-ACV enterprise deals in FSI and healthcare

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| CTO / VP Engineering | When I ship code continuously, I want one control plane for release exposure and behavioral impact, so I can maintain velocity without production incidents | Eliminate "did that deploy cause the outage?" anxiety; be seen as the CTO who brought engineering maturity without slowing delivery | LaunchDarkly for flags, Datadog for incidents, Pendo separately; no native layer linking flag state to user behavior | A production incident traced to an uncontrolled rollout; peer CTO referral post-incident at an enterprise leadership event |
| CPO / VP Product | When I roll out a feature, I want flag state linked to usage and sentiment natively, so I can make a defensible go/no-go decision without writing SQL | Eliminate fear of shipping features no one uses; be perceived as a data-driven product leader, not a HiPPO (highest-paid person's opinion) | Manual LaunchDarkly log export plus Pendo dashboards; no native join; analysis lives in a slide deck, not a system | A CPO peer challenge ("what did users actually think during beta?") with no clean answer in the room |
| DevOps / SRE / Platform Engineer | When I manage hundreds of flags across microservices, I want one audit view of flag state and rollout history, so I can diagnose incidents without grepping logs | Eliminate 2am anxiety about which flags are live in which environment; be the engineer who killed flag debt before it killed the platform | Spreadsheets, Terraform state, and Slack threads during incident response; flag state is tribal knowledge | A rollback that took 45 minutes because flag ownership was undocumented; team adopting an internal developer platform standard |
| Product Manager | When I present a rollout recommendation to the CPO, I want adoption curves overlaid on flag rollout percentage, so I can show rigor, not opinion | Eliminate fear of being blamed for a bad rollout; be seen as the PM who decides with evidence, not instinct | Screenshot Pendo charts, note cohort flag state manually, paste into a slide; fragile and not reproducible | Asked post-rollout why adoption is low, with no tooling to distinguish "wrong users got it" from "wrong feature" |
| Security / Compliance Engineer (FSI) | When I face a SOC 2 or HIPAA audit, I want an immutable record of flag changes and user segment exposures, so I can satisfy auditors without a manual evidence sprint | Eliminate audit anxiety; be the person who made compliance a non-event rather than a six-week fire drill | LaunchDarkly audit log exported to PDF manually; Pendo session data pulled separately; no unified chain of custody | A failed audit finding citing inadequate change control; new regulatory mandate requiring feature-level access logs |

**Critical Assessment**

The combined platform has genuine JTBD complementarity for the DevOps and Security personas, where pain is acute, quantifiable, and closely matched to LaunchDarkly's core capability. The investor risk lies in the cross-product JTBD: linking flag state to behavioral data addresses a secondary job for both the CTO (who buys LaunchDarkly to prevent incidents, not to understand users) and the CPO (who buys Pendo to understand users, not to manage flags). The unified "experiment-and-measure" narrative only becomes the PRIMARY job for organizations already past reactive release management and into systematic experimentation - est 20-25% of the TAM today. The acquisition does not solve the wrong problem; it solves a real problem at the wrong maturity level for most of the addressable market, meaning the cross-sell thesis requires the market to catch up to the platform rather than the other way around. Near-term ARR uplift will come from DevOps incident prevention and FSI compliance personas; the CPO-led experiment-and-measure JTBD is the 24-36 month prize, not the immediate value driver.

**Sources**

JTBD framework:
- [Jobs To Be Done (Christensen, HBR)](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Framework for structuring functional, emotional, and social job dimensions per persona

Assumption stress-testing (Critical Assessment):
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - Applied to surface the maturity-level gap between platform vision and current buyer JTBD