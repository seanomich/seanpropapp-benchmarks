**ICP Definition**

Ideal target: venture-backed or PE-owned software companies and digital-native enterprises with 50-2,000+ engineers, cloud-native stacks, VS Code or JetBrains already in use, and English-first engineering culture (per SAM definition, North America/Europe/English-speaking APAC). Maturity signal: teams already paying for at least one AI coding tool (Copilot trial or paid seats), indicating budget line exists and habituation has started.

Trigger events: a Copilot renewal cycle exposing dissatisfaction with autocomplete-only capability; a high-visibility internal pilot where a team "goes rogue" on Cursor via expensed individual subscriptions, forcing IT to formalize or block it; a new CTO/VP Eng mandate to boost velocity metrics; or M&A/scale-up moments requiring rapid onboarding of engineers into a common toolchain.

Budget holder: VP Engineering or CTO for org-wide deals ($10K-2M+); individual developer expense/corporate card for prosumer self-serve. Security/compliance functions act as gatekeepers, not funders, in regulated verticals.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Engineering / CTO (Buying Office, H) | Justify tooling spend against velocity/retention metrics; avoid vendor lock-in to Microsoft; needs security sign-off path | 3 - strong demand pull, but enterprise security/SSO maturity still catching up to Copilot |
| Platform/DevEx Lead (Buying Office, H) | Standardize tooling, manage rollout, own the Copilot-vs-Cursor bake-off; cares about admin controls and cost predictability | 3 - usage-based pricing shift (per prior module) complicates cost forecasting, a real objection |
| Senior/Staff Engineer (Key User, M) | Wants agentic multi-file execution and model choice (Claude/GPT/Gemini) over single-vendor autocomplete; frustrated by Copilot's narrower agent mode | 5 - core product strength; this persona drives bottom-up advocacy |
| Individual/Prosumer Developer (Key User/self-serve buyer, H for own purchase) | Personal productivity, low-friction signup, model flexibility; price-sensitive at renewal | 4 - PLG engine works, but retention depends on perceived value over free/cheap alternatives (Copilot free tier, Claude Code, Cline) |
| Security/Compliance Officer (Gatekeeper, H veto in regulated verticals) | Data residency, code-exfiltration risk to third-party model APIs, audit trail | 2 - unresolved: Cursor routes to external model vendors, a harder sell than Microsoft's enterprise data-handling terms |
| Integration/Platform Engineer (Agentic/Integration, M) | Wants Cursor's agent orchestrated via CI/CD, API-triggered multi-file tasks, not just interactive IDE use | 3 - emerging; Cursor's agent APIs are less mature than Claude Code/Codex CLI's CLI-first design |

The "Agentic Tool Builder" persona (engineers embedding Cursor's agent into internal pipelines rather than using it interactively) is nascent but rising in relevance within 12 months, as agentic execution becomes a larger share of spend (per Market Sizing module). Cursor's IDE-first design is a weaker fit here than CLI-native competitors (Claude Code, Codex CLI), a material product-gap risk given this persona sits directly in the disintermediation path.

**Who Are We Missing?**

Two segments risk being under-weighted. First, engineering managers optimizing for onboarding/ramp-time of junior and contractor engineers, an unvalidated but plausible high-volume use case not captured above. Second, platform/SRE teams evaluating Cursor for infrastructure-as-code and non-application codebases, a different JTBD than application development. The regulated-vertical gatekeeper's veto power is likely understated here; if data-residency objections are as common as anecdotal enterprise sales patterns suggest, the $1-2B regulated segment (per TAM table) may be effectively inaccessible without a dedicated on-prem/VPC offering, a gap not yet confirmed against Cursor's actual product roadmap.