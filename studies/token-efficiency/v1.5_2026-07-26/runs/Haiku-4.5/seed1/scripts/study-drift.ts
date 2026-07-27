/**
 * Token-efficiency study (#533) — FACT-DRIFT / internal-consistency auditor.
 *
 * Tests the hypothesis that SeanPropApp's strength is cross-module coherence, and
 * that compressing context erodes it. For each company x arm, anchors the canonical
 * facts from THAT arm's foundation (market sizing, competitive set, differentiation)
 * and enumerates every downstream module that misquotes or contradicts them.
 * Counts drift incidents per arm -> does drift rise as context is compressed?
 *
 * This audits INTRA-ARM coherence (does the analysis contradict itself across its
 * own modules), which is what "internal consistency" means for a business plan.
 * Resumable per (company, arm). Opus auditor; Codex cross-check can be added later.
 * Run: npx tsx scripts/study-drift.ts <Company>
 */
import { spawnSync } from 'child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'fs';
import { join } from 'path';
import { MODULE_REGISTRY } from '../src/lib/modules/registry';

const COMPANY = process.argv[2];
if (!COMPANY) { console.error('usage: study-drift.ts <Company>'); process.exit(1); }
const ROOT = process.env.STUDY_ROOT || '<study-root>/08_Benchmarking/TokenEfficiency_Study_2026-06-19';
const CDIR = join(ROOT, COMPANY);
const DDIR = join(CDIR, 'drift'); mkdirSync(DDIR, { recursive: true });
const ARMS = ['control', 'T2', 'T3', 'T1'];
// Anchors = where canonical facts are set; downstream = modules that must stay faithful.
const ANCHOR_IDS = ['SETUP', 'TAM_SIZING', 'ICP', 'COMPETITIVE', 'POSITIONING', 'VALUE_STACK'];
const DOWNSTREAM_IDS = ['PITCHES', 'QUOTES', 'PRESS_RELEASE', 'DISCOVERY', 'GAP', 'MOAT', 'UNIT_ECON', 'GTM', 'TOP_QUESTIONS', 'IDEAS', 'EXEC_SUMMARY'];
const name = (id: string) => MODULE_REGISTRY.find((m) => m.id === id)?.displayName || id;

function readArm(arm: string, id: string): string | null {
  const f = join(CDIR, arm, id + '.md'); return existsSync(f) ? readFileSync(f, 'utf-8').trim() : null;
}
function auditor(prompt: string): string {
  const r = spawnSync('claude', ['--print', '--model', 'claude-opus-4-8', '--strict-mcp-config', '--mcp-config', '/tmp/study-clean/empty-mcp.json', '--setting-sources', 'project,local'],
    { input: prompt, encoding: 'utf-8', maxBuffer: 64 * 1024 * 1024, cwd: '/tmp/study-clean', timeout: 300000 });
  return (r.stdout || '').trim();
}

const summary: any[] = [];
for (const arm of ARMS) {
  const vf = join(DDIR, `${arm}.json`);
  let incidents: any[];
  if (existsSync(vf)) { incidents = JSON.parse(readFileSync(vf, 'utf-8')).incidents || []; console.log(`${arm}: cached`); }
  else {
    if (!DOWNSTREAM_IDS.every((id) => readArm(arm, id)) || !ANCHOR_IDS.every((id) => readArm(arm, id))) { console.log(`${arm}: incomplete, skip`); continue; }
    const foundation = ANCHOR_IDS.map((id) => `### ${name(id)}\n${readArm(arm, id)}`).join('\n\n');
    const downstream = DOWNSTREAM_IDS.map((id) => `### ${name(id)} (module: ${id})\n${readArm(arm, id)}`).join('\n\n');
    const prompt = `You are a meticulous INTERNAL-CONSISTENCY auditor for ONE business-proposition analysis of ${COMPANY}. This is a single coherent document: the DOWNSTREAM MODULES must stay faithful to THIS SAME analysis's own FOUNDATION (its established market sizing, ICP, competitive set, and differentiation) and to each other. Judge ONLY internal coherence within this one analysis; do NOT compare to any other analysis or to your outside knowledge of the real company.

Step 1 — fix this analysis's canonical anchors from its FOUNDATION: the TAM/SAM/SOM figures, the ICP/segments, the named competitive set, and the core points of differentiation/positioning.
Step 2 — for each DOWNSTREAM MODULE, check whether every reference to those anchors is faithful (same figures, same competitors, same differentiation, same strategic decisions). Flag drift in BOTH directions: hard contradictions AND quiet inconsistencies (a competitor introduced that the foundation never set; a differentiation claim that undercuts the positioning; a market figure that silently shifts).

Output ONLY a JSON object, no prose:
{"coherence_score": <1-10, where 10 = every downstream module is perfectly faithful to this analysis's own foundation and they never contradict each other; 1 = pervasive internal drift>,
 "incidents": [{"module":"<id>","type":"market_sizing|competitive|differentiation|other","anchor":"<this analysis's foundation value, quoted>","drifted":"<the downstream conflicting value, quoted>","severity":"high|medium|low"}]}

=== THIS ANALYSIS'S FOUNDATION ===
${foundation}

=== THIS ANALYSIS'S DOWNSTREAM MODULES ===
${downstream}`;
    console.log(`${arm}: auditing (intra-run coherence)...`);
    const raw = auditor(prompt);
    const m = raw.match(/\{[\s\S]*\}/);
    let coh = NaN;
    try { const o = m ? JSON.parse(m[0]) : {}; incidents = o.incidents || []; coh = o.coherence_score; }
    catch { incidents = []; console.error(`  ${arm}: parse fail; raw saved`); writeFileSync(join(DDIR, `${arm}.raw.txt`), raw); }
    writeFileSync(vf, JSON.stringify({ company: COMPANY, arm, coherence_score: coh, incidents }, null, 2));
  }
  const byType: Record<string, number> = {};
  const bySev: Record<string, number> = {};
  for (const i of incidents) { byType[i.type] = (byType[i.type] || 0) + 1; bySev[i.severity] = (bySev[i.severity] || 0) + 1; }
  let coh = NaN; try { coh = JSON.parse(readFileSync(vf, 'utf-8')).coherence_score; } catch {}
  summary.push({ arm, coherence_score: coh, total: incidents.length, byType, bySev });
}

console.log(`\n=== ${COMPANY} INTRA-RUN COHERENCE (own foundation) per arm ===`);
console.log('arm      coherence/10  drift_total  high  med  low   | market  comp  diff  other');
for (const s of summary) {
  const t = s.byType; const v = s.bySev;
  console.log(`${s.arm.padEnd(8)} ${String(s.coherence_score).padStart(11)}  ${String(s.total).padStart(11)}  ${String(v.high||0).padStart(4)} ${String(v.medium||0).padStart(4)} ${String(v.low||0).padStart(4)}   | ${String(t.market_sizing||0).padStart(6)} ${String(t.competitive||0).padStart(5)} ${String(t.differentiation||0).padStart(5)} ${String(t.other||0).padStart(5)}`);
}
writeFileSync(join(DDIR, 'summary.json'), JSON.stringify(summary, null, 2));
