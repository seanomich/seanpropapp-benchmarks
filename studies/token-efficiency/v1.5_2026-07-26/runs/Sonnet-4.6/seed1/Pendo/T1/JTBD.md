**Selected Personas for JTBD Deep Dive**

Applying B2B selection rules (min 2 Buying Office, min 2 User, 1 any), prioritising by budget control and pain intensity:

1. **VP Eng / Head of Platform** (Buying Office) - Primary LaunchDarkly budget holder; most acute release-safety pain
2. **CPO / VP Product** (Buying Office) - Primary Pendo budget holder; controls post-release roadmap investment
3. **Platform / DevOps Engineer** (User) - Technical LaunchDarkly champion; flag sprawl pain is daily and visceral
4. **Product Manager** (User) - Pendo champion closest to feature adoption decisions and iteration cycles
5. **Engineering Mgr / Release Lead** (Influencer) - Bridges both products; coordinates rollouts and owns the war-room problem

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional / Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Eng / Head of Platform | When I ship a major feature, I want controlled progressive rollout with instant kill-switch, so I can hit velocity targets without trading off uptime SLA | Fear of being named in the post-mortem; wants to be the exec who enabled speed without chaos | Strict release windows, env-var flags, heavy pre-prod testing, manual change-control | Production incident traced to uncontrolled rollout; SOC 2 audit flagging missing flag audit trail |
| CPO / VP Product | When I launch a feature, I want immediate behavioral adoption data tied to the release cohort, so I can defend roadmap priority with evidence rather than opinion | Anxiety that shipped features vanish with no signal; wants to be seen as data-driven, not intuition-led | Separate analytics tool (Amplitude/Mixpanel), manual SQL requests to data team, quarterly business reviews | Board pressure for feature ROI; a failed feature that consumed 6 months of eng with zero adoption data |
| Platform / DevOps Engineer | When I manage flags across multiple services, I want governance with clear ownership and automated stale-flag cleanup, so I can prevent flag sprawl from becoming a reliability incident | Embarrassment when legacy flags cause prod bugs; wants peer respect for clean, well-instrumented infra | Spreadsheets tracking flag status, manual code review for cleanup, Slack pings to locate flag owners | Security audit flagging unowned flags; a production incident caused by a stale flag no one remembers creating |
| Product Manager | When I release to a specific user segment, I want behavioral adoption data without filing an analytics ticket, so I can iterate in the next sprint rather than waiting three weeks | Frustration at dependency on data engineers for basic usage questions; wants to be seen as self-sufficient and evidence-driven | Proxy metrics (support tickets, NPS comments), asking data team for event queries, intuition from sales calls | Losing a roadmap debate for lack of behavioral evidence; a competitor PM who measures and iterates in the same week |
| Engineering Mgr / Release Lead | When I coordinate a staged rollout across multiple teams, I want a single view of active flags and early behavioral signals, so I can accelerate, pause, or rollback without convening a war room | Stress of weekend rollout calls with incomplete information; wants to be the calm, data-equipped coordinator rather than a reactive firefighter | Combination of Slack, internal dashboards, manual flag checks, and escalation calls with VP Eng | A botched rollout that triggers executive escalation; a peer organisation shipping 2x faster with progressive delivery |

**Critical Assessment**

The combined Pendo + LaunchDarkly proposition maps most cleanly to what the CPO and Product Manager actually need: a closed loop from targeted release to behavioral measurement. That is the strongest JTBD match in this analysis. The structural problem is that the VP Eng's primary job (release safety, flag governance, uptime) is already served adequately by LaunchDarkly as a standalone product; the acquisition does not obviously improve that job. Cross-sell requires both the engineering and product budget owners to align on a shared platform, but their jobs-to-be-done diverge rather than reinforce each other. The PM feels the pain of missing post-release data acutely, but the PM does not control the flag budget; the VP Eng controls the flag budget but does not feel the post-release analytics pain as urgently. This buyer misalignment is the sharpest JTBD risk for the combined proposition and should be the first hypothesis tested against actual customer conversations before any deal closes.

**Sources**

- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen JTBD framework applied to persona selection and primary/emotional job separation
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption-testing discipline applied to cross-sell JTBD alignment risk
- [Hidden Cost of Unusable B2B Software](https://www.linkedin.com/pulse/hidden-cost-unusable-b2b-software-sean-o-neill-mpiue/) - buyer persona divergence and cross-functional alignment friction