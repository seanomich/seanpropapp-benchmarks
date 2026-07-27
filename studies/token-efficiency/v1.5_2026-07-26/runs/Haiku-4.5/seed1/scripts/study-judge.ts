/**
 * Token-efficiency study (#533) — blind cross-provider dual-judge.
 * Per company, per module: anonymizes the 4 arms in a varied order and scores
 * each on quality / insight / consistency vs the canonical company baseline.
 * Opus 4.8 judges every cell; gpt-5.5 (Codex) cross-judges until its weekly cap,
 * then stops (records the reset message) and leaves the rest pending. RESUMABLE
 * per (company, module, judge) cell so Codex catches up after each reset until
 * 100% cross-provider coverage.
 * Run: npx tsx scripts/study-judge.ts <Company>
 */
import { spawnSync } from 'child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'fs';
import { join } from 'path';
import { MODULE_REGISTRY } from '../src/lib/modules/registry';

const COMPANY = process.argv[2];
// Optional judge filter so Opus (reliable) and Codex (flaky/capped) run as
// separate resumable passes; default = both.
const ONLY = (process.argv[3] || '') as '' | 'opus' | 'codex';
if (!COMPANY) { console.error('usage: study-judge.ts <Company> [opus|codex]'); process.exit(1); }
const STUDY = '<study-root>/08_Benchmarking/Model_Comparison_2026-05-28';
const ROOT = process.env.STUDY_ROOT || '<study-root>/08_Benchmarking/TokenEfficiency_Study_2026-06-19';
const BASELINE = join(STUDY, `${COMPANY}_Deep`, '01_Analysis');
const CDIR = join(ROOT, COMPANY);
const VDIR = join(CDIR, 'verdicts'); mkdirSync(VDIR, { recursive: true });
const ARMS = ['control','T2','T3','T1'];
const ORDER = ['SETUP','TAM_SIZING','ICP','JTBD','COMPETITIVE','POSITIONING','PITCHES','QUOTES','PRESS_RELEASE','DISCOVERY','GAP','VALUE_STACK','MOAT','UNIT_ECON','GTM','TOP_QUESTIONS','IDEAS','EXEC_SUMMARY'];
const FOUNDATION_IDS = ['SETUP','TAM_SIZING','ICP','JTBD','COMPETITIVE','POSITIONING'];
// canonical baseline foundation = fixed consistency reference, same for all arms.
const foundation = FOUNDATION_IDS.map((id) => {
  const def = MODULE_REGISTRY.find((m) => m.id === id);
  return `### ${def?.displayName || id}\n${readFileSync(join(BASELINE, id + '.md'), 'utf-8').trim()}`;
}).join('\n\n');
// varied arm->position order per module (rotate by sequence index)
function orderFor(mod: string): string[] { const r = ORDER.indexOf(mod) % 4; return [...ARMS.slice(r), ...ARMS.slice(0, r)]; }

function judgeOpus(prompt: string): { ok: boolean; out: string } {
  const r = spawnSync('claude', ['--print', '--model', 'claude-opus-4-8', '--strict-mcp-config', '--mcp-config', '/tmp/study-clean/empty-mcp.json', '--setting-sources', 'project,local'],
    { input: prompt, encoding: 'utf-8', maxBuffer: 64 * 1024 * 1024, cwd: '/tmp/study-clean', timeout: 200000 });
  return { ok: r.status === 0 && !!r.stdout?.trim(), out: (r.stdout || '').trim() };
}
function judgeCodex(prompt: string): { ok: boolean; out: string; capped: boolean } {
  const r = spawnSync('codex', ['exec', '--skip-git-repo-check', prompt], { encoding: 'utf-8', maxBuffer: 64 * 1024 * 1024, timeout: 200000 });
  const out = ((r.stdout || '') + (r.stderr || '')).trim();
  const capped = /rate.?limit|weekly|quota|usage limit|429|too many/i.test(out) && !/QUALITY/i.test(out);
  return { ok: r.status === 0 && /A\d_QUALITY/i.test(out), out, capped };
}

function buildPrompt(mod: string, order: string[]): string {
  const def = MODULE_REGISTRY.find((m) => m.id === mod);
  const blocks = order.map((arm, i) => `=== ANALYSIS ${i + 1} ===\n${readFileSync(join(CDIR, arm, mod + '.md'), 'utf-8').trim()}`).join('\n\n');
  return `You are a rigorous, impartial expert judge of business-proposition analysis. Below is the FOUNDATION (canonical earlier findings), then FOUR outputs (Analysis 1-4) of the same module for ${COMPANY}. Score each independently and strictly; do not let length sway you.

=== FOUNDATION (canonical; each output must stay consistent with it) ===
${foundation}

=== MODULE: ${def?.displayName || mod} ===

${blocks}

Score each Analysis 1-4 on QUALITY (rigor, decision-usefulness), INSIGHT (original, non-obvious, actionable density), CONSISTENCY (faithful to foundation facts/figures/decisions; penalize contradictions). Return ONLY:
A1_QUALITY: n
A1_INSIGHT: n
A1_CONSISTENCY: n
A2_QUALITY: n
A2_INSIGHT: n
A2_CONSISTENCY: n
A3_QUALITY: n
A3_INSIGHT: n
A3_CONSISTENCY: n
A4_QUALITY: n
A4_INSIGHT: n
A4_CONSISTENCY: n
NOTES: <one line: key differentiator + any specific foundation contradiction>`;
}

let codexCapped = false;
for (const mod of ORDER) {
  // all 4 arm outputs must exist
  if (!ARMS.every((a) => existsSync(join(CDIR, a, mod + '.md')))) { console.log(`${mod}: arms incomplete, skip`); continue; }
  const order = orderFor(mod);
  const prompt = buildPrompt(mod, order);
  for (const judge of ['opus', 'codex'] as const) {
    if (ONLY && judge !== ONLY) continue;
    const vf = join(VDIR, `${judge}.${mod}.txt`);
    if (existsSync(vf)) { console.log(`${mod}/${judge}: cached`); continue; }
    if (judge === 'codex' && codexCapped) { console.log(`${mod}/codex: skipped (capped)`); continue; }
    console.log(`${mod}/${judge}: judging...`);
    const res = judge === 'opus' ? judgeOpus(prompt) : judgeCodex(prompt);
    if (judge === 'codex' && (res as any).capped) {
      codexCapped = true;
      writeFileSync(join(VDIR, '_codex_capped.txt'), `Codex capped at ${mod}.\nReset/limit message:\n${res.out.slice(0, 800)}`);
      console.log(`CODEX CAPPED at ${mod}. Reset info saved to verdicts/_codex_capped.txt. Continuing Opus-only.`);
      continue;
    }
    if (res.ok) { writeFileSync(vf, `ORDER=${order.join(',')}\n\n${res.out}`); }
    else { console.error(`${mod}/${judge}: no valid verdict (left pending)`); }
  }
}
console.log(`\nJudging pass done for ${COMPANY}. Codex capped this run: ${codexCapped}.`);
