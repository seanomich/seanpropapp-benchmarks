#!/usr/bin/env python3
"""TokenEfficiency v1.5 stats recompute. ALL inference at 95% (two-sided t*=3.1824, df=3; TOST alpha=0.05).
Blended 2-judge, 4 tiers, 4 arms, 4 companies, 3 seeds, 18 modules.
Adds: Tokens In/Out per analysis per arm, Internal Cohesion (drift auditor) per arm w/ 95% CI,
Exec Summary Quality spotlight, per-module 95% sig markers.
Arms: control=Full, T2=Core-Kept, T3=Dependency-Aware(default), T1=Compact All."""
import os, re, math, json, statistics as st
from collections import defaultdict
# Root of the raw run directories (verdicts, measurements.jsonl, drift audits).
# Those inputs are NOT published in this repo (see README.md in this directory), so set
# this to your own copy to re-run. Kept parameterised rather than hardcoded so the script
# is a usable method record instead of a path that only resolves on one machine.
BM=os.environ.get("TOKENEFF_RUNS", os.path.join(os.path.dirname(__file__), "runs"))
DIRS={"TokenEfficiency_Study_2026-06-19":("Opus",1),"TokenEfficiency_Opus_seed2_2026-06-21":("Opus",2),"TokenEfficiency_Opus_seed3_2026-06-21":("Opus",3),
"TokenEfficiency_Study_Sonnet_CLEAN_2026-06-20":("Sonnet4.6",1),"TokenEfficiency_Sonnet_seed2_2026-06-21":("Sonnet4.6",2),"TokenEfficiency_Sonnet_seed3_2026-06-21":("Sonnet4.6",3),
"TokenEfficiency_Haiku_seed1_2026-06-22":("Haiku",1),"TokenEfficiency_Haiku_seed2_2026-06-28":("Haiku",2),"TokenEfficiency_Haiku_seed3_2026-06-28":("Haiku",3),
"TokenEfficiency_Sonnet5_seed1_2026-07-09":("Sonnet5",1),"TokenEfficiency_Sonnet5_seed2_2026-07-09":("Sonnet5",2),"TokenEfficiency_Sonnet5_seed3_2026-07-09":("Sonnet5",3)}

# LAYOUT RESOLUTION (added when this corpus was published).
# The keys above are the ORIGINAL working directory names, kept verbatim so this
# script remains the exact one that produced stats_output.txt. The published corpus
# uses a legible layout instead, <Model>/seed<N>/, because "Opus-4.8/seed2" tells a
# reader more than "TokenEfficiency_Opus_seed2_2026-06-21". If the published layout
# is present under BM, remap onto it; otherwise fall back to the original names, so
# the same script reproduces from either tree.
_PUBLISHED={"Haiku":"Haiku-4.5","Sonnet4.6":"Sonnet-4.6","Sonnet5":"Sonnet-5","Opus":"Opus-4.8"}
if os.path.isdir(os.path.join(BM,"Opus-4.8")):
    DIRS={os.path.join(_PUBLISHED[tier],"seed%d"%seed):(tier,seed)
          for (tier,seed) in DIRS.values()}
CO=["Tesla","Pendo","DocuSign","Cursor"]; TIERS=['Haiku','Sonnet4.6','Sonnet5','Opus']
ARMS=['control','T2','T3','T1']
ARMLABEL={'control':'Full','T2':'Core-Kept','T3':'Dependency-Aware','T1':'Compact All'}
MODS=['SETUP','TAM_SIZING','ICP','JTBD','COMPETITIVE','POSITIONING','PITCHES','QUOTES','PRESS_RELEASE','DISCOVERY','GAP','VALUE_STACK','MOAT','UNIT_ECON','GTM','TOP_QUESTIONS','IDEAS','EXEC_SUMMARY']
GROUND={'TAM_SIZING','ICP','COMPETITIVE','DISCOVERY','UNIT_ECON'}
SYNTH={'POSITIONING','GAP','VALUE_STACK','MOAT','GTM','TOP_QUESTIONS','EXEC_SUMMARY','JTBD'}
GEN={'PITCHES','QUOTES','PRESS_RELEASE','IDEAS'}
ALLM=GROUND|SYNTH|GEN
DOWN=[m for m in MODS if m!='SETUP']
TSTAR=3.18245          # two-sided 95%, df=3
ALPHA=0.05
V13COST={'Haiku':0.99,'Sonnet4.6':3.46,'Sonnet5':2.51,'Opus':2.96}
def parse(path,metric):
    t=open(path).read(); m=re.search(r'ORDER=([^\n]+)',t)
    if not m: return None
    order=m.group(1).split(','); out={}
    for a in range(1,5):
        i=re.search(rf'A{a}_{metric}:\s*(\d+\.?\d*)',t)
        if not i: return None
        out[order[a-1]]=float(i.group(1))
    return out
RAW=defaultdict(dict)
for d,(tier,seed) in DIRS.items():
    for co in CO:
        vd=os.path.join(BM,d,co,"verdicts")
        for mod in MODS:
            for j in('opus','codex'):
                f=os.path.join(vd,f"{j}.{mod}.txt")
                if os.path.exists(f):
                    for metric in('INSIGHT','QUALITY'):
                        sc=parse(f,metric)
                        if sc:
                            for arm,v in sc.items(): RAW[(metric,tier,arm,co,seed,mod)][j]=v
def val(metric,tier,arm,co,seed,mod):
    v=RAW[(metric,tier,arm,co,seed,mod)]
    if 'opus' not in v or 'codex' not in v: return None
    return (v['opus']+v['codex'])/2
# ---------- measurements: cost + tokens ----------
COST=defaultdict(float); COSTN=defaultdict(int)
TIN=defaultdict(float); TOUT=defaultdict(float)   # (tier,arm,co,seed) -> summed est prompt tokens / output tokens
for d,(tier,seed) in DIRS.items():
    for co in CO:
        f=os.path.join(BM,d,co,"measurements.jsonl")
        if not os.path.exists(f): continue
        for line in open(f):
            line=line.strip()
            if not line: continue
            r=json.loads(line)
            k=(tier,r['arm'],co,seed)
            COST[k]+=r.get('cli_total_cost_usd',0.0); COSTN[k]+=1
            TIN[k]+=r.get('prompt_est_tokens',0); TOUT[k]+=r.get('output_tokens',0)
def cellmean(D_,tier,arm):
    xs=[D_[(tier,arm,co,s)] for co in CO for s in(1,2,3) if COSTN[(tier,arm,co,s)]>0]
    return sum(xs)/len(xs) if xs else float('nan')
def cost(tier,arm): return cellmean(COST,tier,arm)
def tin(tier,arm): return cellmean(TIN,tier,arm)
def tout(tier,arm): return cellmean(TOUT,tier,arm)
# ---------- drift / Internal Cohesion ----------
COH=defaultdict(dict)  # (tier,co,seed) -> {arm: score}
for d,(tier,seed) in DIRS.items():
    for co in CO:
        for arm in ARMS:
            f=os.path.join(BM,d,co,"drift",f"{arm}.json")
            if os.path.exists(f):
                try:
                    j=json.load(open(f))
                    COH[(tier,co,seed)][arm]=float(j['coherence_score'])
                except Exception: pass
def coh_mean(tier,arm):
    xs=[COH[(tier,co,s)][arm] for co in CO for s in(1,2,3) if arm in COH.get((tier,co,s),{})]
    return (sum(xs)/len(xs), len(xs)) if xs else (float('nan'),0)
def coh_delta_perco(tier,treat):
    out=[]
    for co in CO:
        xs=[COH[(tier,co,s)][treat]-COH[(tier,co,s)]['control'] for s in(1,2,3)
            if treat in COH.get((tier,co,s),{}) and 'control' in COH.get((tier,co,s),{})]
        out.append(sum(xs)/len(xs) if xs else float('nan'))
    return out
def coh_delta_pooled(treat):
    return [st.mean([st.mean([COH[(tier,co,s)][treat]-COH[(tier,co,s)]['control'] for s in(1,2,3)
        if treat in COH.get((tier,co,s),{}) and 'control' in COH.get((tier,co,s),{})]) for tier in TIERS]) for co in CO]
# ---------- stats ----------
def mean(xs): return sum(xs)/len(xs) if xs else float('nan')
def agg(metric,tier,arm,co,group):
    xs=[val(metric,tier,arm,co,s,m) for s in(1,2,3) for m in group if val(metric,tier,arm,co,s,m) is not None]
    return mean(xs)
def tci(per_co):
    m=mean(per_co); s=st.stdev(per_co); se=s/len(per_co)**0.5
    return m, m-TSTAR*se, m+TSTAR*se, se
def tcdf3(x): return 0.5 + (1/math.pi)*(math.atan(x/math.sqrt(3)) + (math.sqrt(3)*x)/(3+x*x))
def sigflag(lo,hi): return (lo>0 or hi<0)
def tost(per_co,margin):
    m=mean(per_co); s=st.stdev(per_co); se=s/len(per_co)**0.5
    lo=m-TSTAR*se; hi=m+TSTAR*se
    pl=1-tcdf3((m+margin)/se) if se>0 else (0.0 if m>-margin else 1.0)
    pu=tcdf3((m-margin)/se) if se>0 else (0.0 if m<margin else 1.0)
    equiv=(pl<ALPHA and pu<ALPHA)
    if hi<0: verdict="PENALTY"
    elif lo>0: verdict="BENEFIT (sig+)"
    elif equiv: verdict="EQUIVALENT-TO-ZERO (free)"
    elif pl<ALPHA: verdict="NON-INFERIOR-only"
    else: verdict="INCONCLUSIVE (underpowered)"
    return dict(m=m,se=se,lo=lo,hi=hi,pl=pl,pu=pu,equiv=equiv,verdict=verdict)
def delta_perco_pooled(metric,treat,group):
    return [mean([agg(metric,t,treat,co,group)-agg(metric,t,'control',co,group) for t in TIERS]) for co in CO]
def delta_perco_tier(metric,tier,treat,group):
    return [agg(metric,tier,treat,co,group)-agg(metric,tier,'control',co,group) for co in CO]
def module_delta_perco(metric,tier,treat,mod):
    out=[]
    for co in CO:
        xs=[val(metric,tier,treat,co,s,mod)-val(metric,tier,'control',co,s,mod) for s in(1,2,3)
            if val(metric,tier,treat,co,s,mod) is not None and val(metric,tier,'control',co,s,mod) is not None]
        out.append(mean(xs) if xs else float('nan'))
    return out
def module_sig(metric,tier,treat,mod):
    per=module_delta_perco(metric,tier,treat,mod)
    if any(math.isnan(x) for x in per): return None
    m,lo,hi,se=tci(per); return sigflag(lo,hi), m, lo, hi
def mod_val(metric,tier,arm,mod):
    xs=[val(metric,tier,arm,co,s,mod) for co in CO for s in(1,2,3) if val(metric,tier,arm,co,s,mod) is not None]
    return mean(xs) if xs else float('nan')

OUT=[]
def p(s=""): OUT.append(s); print(s)

p("############ TIER ECONOMICS (Full arm) ############")
for tier in TIERS:
    i17=mean([val('INSIGHT',tier,'control',co,s,m) for co in CO for s in(1,2,3) for m in ALLM if val('INSIGHT',tier,'control',co,s,m) is not None])
    q17=mean([val('QUALITY',tier,'control',co,s,m) for co in CO for s in(1,2,3) for m in ALLM if val('QUALITY',tier,'control',co,s,m) is not None])
    cm,cn=coh_mean(tier,'control')
    p(f"{tier}: Insight={i17:.2f} Quality={q17:.2f} Cohesion={cm:.2f}(n={cn}) TokensIn={tin(tier,'control'):,.0f} TokensOut={tout(tier,'control'):,.0f} cliCost={cost(tier,'control'):.2f} v13cost={V13COST[tier]}")

p("\n############ TOKENS + COST PER ARM ############")
SCOST={}
for tier in TIERS:
    base=V13COST[tier]; cc=cost(tier,'control')
    SCOST[tier]={a: base*(cost(tier,a)/cc) for a in ARMS}
    for a in ARMS:
        sv=1-(tin(tier,a)+tout(tier,a))/(tin(tier,'control')+tout(tier,'control'))
        svin=1-tin(tier,a)/tin(tier,'control')
        p(f"  {tier:10s} {ARMLABEL[a]:16s} TokIn={tin(tier,a):9,.0f} TokOut={tout(tier,a):8,.0f} totalSave={sv*100:5.1f}% inSave={svin*100:5.1f}% est$={SCOST[tier][a]:.2f} cli$={cost(tier,a):.2f}")

p("\n############ COMPRESSION EFFECT, 95%% CI (df=3, t*=3.18245) ############")
for metric in('INSIGHT','QUALITY'):
    p(f"\n-- {metric} --")
    for treat in('T2','T3','T1'):
        per=delta_perco_pooled(metric,treat,ALLM); m,lo,hi,se=tci(per)
        p(f"  {ARMLABEL[treat]:16s} POOLED  d={m:+.2f} [{lo:+.2f},{hi:+.2f}] {'SIG' if sigflag(lo,hi) else 'n.s.'}")
        for tier in TIERS:
            pc=delta_perco_tier(metric,tier,treat,ALLM); mm,l,h,s=tci(pc)
            p(f"      {tier:10s} d={mm:+.2f} [{l:+.2f},{h:+.2f}] {'SIG' if sigflag(l,h) else 'n.s.'}")

p("\n############ INTERNAL COHESION effect, 95% CI ############")
for treat in('T2','T3','T1'):
    per=coh_delta_pooled(treat); m,lo,hi,se=tci(per)
    p(f"  {ARMLABEL[treat]:16s} POOLED d={m:+.2f} [{lo:+.2f},{hi:+.2f}] {'SIG' if sigflag(lo,hi) else 'n.s.'}")
    for tier in TIERS:
        pc=coh_delta_perco(tier,treat)
        if any(math.isnan(x) for x in pc):
            p(f"      {tier:10s} INSUFFICIENT DATA {pc}")
            continue
        mm,l,h,s=tci(pc)
        cm,_=coh_mean(tier,'control'); tm,_=coh_mean(tier,treat)
        p(f"      {tier:10s} {cm:.1f}->{tm:.1f} d={mm:+.2f} [{l:+.2f},{h:+.2f}] {'SIG' if sigflag(l,h) else 'n.s.'}")

p("\n############ TOST at alpha=0.05 ############")
for margin in(0.25,0.5):
    p(f"===== margin +/-{margin} =====")
    for metric in('INSIGHT','QUALITY'):
        for treat in('T2','T3','T1'):
            per=delta_perco_pooled(metric,treat,ALLM); r=tost(per,margin)
            p(f"  {metric:8s} {ARMLABEL[treat]:16s} d={r['m']:+.2f} 95%CI[{r['lo']:+.2f},{r['hi']:+.2f}] p_low={r['pl']:.4f} p_up={r['pu']:.4f} -> {r['verdict']}")

p("\n############ TASK GROUPS (Dependency-Aware pooled), 95% ############")
for metric in('INSIGHT','QUALITY'):
    for gname,g in[('FACT-HEAVY',GROUND),('SYNTH',SYNTH),('GEN',GEN)]:
        per=delta_perco_pooled(metric,'T3',g); m,lo,hi,se=tci(per)
        r25=tost(per,0.25)
        p(f"  {metric:8s} {gname:10s} d={m:+.2f} [{lo:+.2f},{hi:+.2f}] {'SIG' if sigflag(lo,hi) else 'n.s.'}  TOST0.25={r25['verdict']}")
p("-- FACT-HEAVY per treatment (pooled), 95% --")
for treat in('T2','T3','T1'):
    for metric in('INSIGHT','QUALITY'):
        per=delta_perco_pooled(metric,treat,GROUND); m,lo,hi,se=tci(per)
        p(f"  {ARMLABEL[treat]:16s} {metric:8s} d={m:+.2f} [{lo:+.2f},{hi:+.2f}] {'SIG' if sigflag(lo,hi) else 'n.s.'}")

p("\n############ EXEC_SUMMARY spotlight (both metrics), 95% ############")
for metric in('INSIGHT','QUALITY'):
    p(f"-- {metric} --")
    for tier in TIERS:
        row=f"  {tier:10s}"
        for arm in ARMS: row+=f" {ARMLABEL[arm]}={mod_val(metric,tier,arm,'EXEC_SUMMARY'):.2f}"
        p(row)
    for tier in TIERS:
        for treat in('T2','T3','T1'):
            s=module_sig(metric,tier,treat,'EXEC_SUMMARY')
            if s: p(f"    {tier:10s} {ARMLABEL[treat]:16s} d={s[1]:+.2f} [{s[2]:+.2f},{s[3]:+.2f}] {'SIG95' if s[0] else 'n.s.'}")
    # pooled across tiers, exec summary only
    for treat in('T2','T3','T1'):
        per=delta_perco_pooled(metric,treat,{'EXEC_SUMMARY'}); m,lo,hi,se=tci(per)
        p(f"    POOLED {ARMLABEL[treat]:16s} d={m:+.2f} [{lo:+.2f},{hi:+.2f}] {'SIG' if sigflag(lo,hi) else 'n.s.'}")

p("\n############ SETUP variance + correlation ############")
for tier in TIERS:
    means=[mod_val('INSIGHT',tier,arm,'SETUP') for arm in ARMS]
    allruns=[val('INSIGHT',tier,arm,co,s,'SETUP') for arm in ARMS for co in CO for s in(1,2,3) if val('INSIGHT',tier,arm,co,s,'SETUP') is not None]
    p(f"  {tier:10s} strat-means {[f'{x:.2f}' for x in means]} range={max(means)-min(means):.2f} run sd={st.pstdev(allruns):.2f} min={min(allruns):.1f} max={max(allruns):.1f}")
xs=[]; ysd=[]; ydelt=[]
for tier in TIERS:
    for co in CO:
        for s in(1,2,3):
            xset=val('INSIGHT',tier,'control',co,s,'SETUP')
            if xset is None: continue
            down=[val('INSIGHT',tier,'control',co,s,m) for m in DOWN if val('INSIGHT',tier,'control',co,s,m) is not None]
            if not down: continue
            deltas=[val('INSIGHT',tier,'T3',co,s,m)-val('INSIGHT',tier,'control',co,s,m) for m in DOWN
                    if val('INSIGHT',tier,'T3',co,s,m) is not None and val('INSIGHT',tier,'control',co,s,m) is not None]
            xs.append(xset); ysd.append(mean(down)); ydelt.append(mean(deltas) if deltas else float('nan'))
def pearson(a,b):
    pairs=[(x,y) for x,y in zip(a,b) if not math.isnan(x) and not math.isnan(y)]
    n=len(pairs)
    if n<3: return float('nan'),n
    ax=[q[0] for q in pairs]; ay=[q[1] for q in pairs]
    mx=mean(ax); my=mean(ay)
    num=sum((x-mx)*(y-my) for x,y in pairs)
    den=(sum((x-mx)**2 for x in ax)*sum((y-my)**2 for y in ay))**0.5
    return (num/den if den else float('nan')), n
gap_setup=[]; gap_down=[]
for tier in TIERS:
    for co in CO:
        for s in(1,2,3):
            sc=val('INSIGHT',tier,'control',co,s,'SETUP'); st3=val('INSIGHT',tier,'T3',co,s,'SETUP')
            if sc is None or st3 is None: continue
            dc=[val('INSIGHT',tier,'control',co,s,m) for m in DOWN if val('INSIGHT',tier,'control',co,s,m) is not None]
            dt3=[val('INSIGHT',tier,'T3',co,s,m) for m in DOWN if val('INSIGHT',tier,'T3',co,s,m) is not None]
            if not dc or not dt3: continue
            gap_setup.append(st3-sc); gap_down.append(mean(dt3)-mean(dc))
def tstat(r,n): return r*math.sqrt((n-2)/(1-r*r)) if abs(r)<1 else float('inf')
r1,n1=pearson(xs,ysd); r2,n2=pearson(xs,ydelt); r3,n3=pearson(gap_setup,gap_down)
p(f"  r(SETUP, downstream)={r1:+.3f} t={tstat(r1,n1):+.2f} df={n1-2}  [crit 95% ~2.013]")
p(f"  r(SETUP, T3-Full delta)={r2:+.3f} t={tstat(r2,n2):+.2f}")
p(f"  r(SETUP gap, downstream gap)={r3:+.3f} t={tstat(r3,n3):+.2f}")

p("\n############ MODULE-LEVEL 95% SIG CELLS (Insight, per tier x treat) ############")
for tier in TIERS:
    for treat in('T2','T3','T1'):
        for mod in MODS:
            s=module_sig('INSIGHT',tier,treat,mod)
            if s and s[0]:
                p(f"  SIG95 {tier:10s} {ARMLABEL[treat]:16s} {mod:14s} d={s[1]:+.2f} [{s[2]:+.2f},{s[3]:+.2f}]")

# dump json for table generation
DUMP={'scost':SCOST,
 'tokens':{tier:{ARMLABEL[a]:{'in':tin(tier,a),'out':tout(tier,a)} for a in ARMS} for tier in TIERS},
 'cli':{tier:{ARMLABEL[a]:cost(tier,a) for a in ARMS} for tier in TIERS},
 'coh':{tier:{ARMLABEL[a]:coh_mean(tier,a)[0] for a in ARMS} for tier in TIERS}}
json.dump(DUMP,open("/private/tmp/claude-501/-Users-seanomich-Code/d5882624-85f2-4d63-a0c3-11995d4d4fcc/scratchpad/v15_dump.json","w"),indent=1)
open("/private/tmp/claude-501/-Users-seanomich-Code/d5882624-85f2-4d63-a0c3-11995d4d4fcc/scratchpad/v15_stats_out.txt","w").write("\n".join(OUT))
p("\nDONE")
