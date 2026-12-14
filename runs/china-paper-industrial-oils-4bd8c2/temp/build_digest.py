import json, pathlib, re
r=pathlib.Path(__file__).parent
index=json.loads((r/'note-index-final.json').read_text(encoding='utf-8-sig'))['data']
active={n['id'] for n in index if n.get('status')!='deprecated'}
claims=[]
for p in r.glob('claims-*.json'):
    d=json.loads(p.read_text(encoding='utf-8-sig'))
    claims.extend(d if isinstance(d,list) else d.get('claims',[d]))
eligible=[c for c in claims if c.get('source_note_id') in active and c.get('quoted_support') and (c.get('confidence')=='high' or c.get('evidence_type') in ('empirical','statistical'))]
def group(c):
    s=' '.join(str(c.get(k,'')) for k in ('claim','stance_target','scope_conditions','source_note_id')).lower()
    if any(w in s for w in ('lubri','oil','filter','润滑','油品','液压油','gear','density')): return 5
    if any(w in s for w in ('province','provincial','基地','地址','geograph','located','cluster','浙江','福建','河南')): return 4
    if any(w in s for w in ('capacity','产能','commission','machines','lines','output','production','产量')): return 2
    if any(w in s for w in ('enterprises','firms','count','企业','plants','mills','bases')): return 1
    return 3
groups={i:[] for i in range(1,6)}
for c in eligible:groups[group(c)].append(c)
chosen=[]
for i,cs in groups.items():
    cs.sort(key=lambda c:(bool(c.get('numbers')),c.get('confidence')=='high',len(c.get('quoted_support',''))<400),reverse=True)
    per={};pick=[]
    for c in cs:
        sid=c['source_note_id']
        if per.get(sid,0)>=4:continue
        pick.append(c);per[sid]=per.get(sid,0)+1
        if len(pick)>=25:break
    chosen.extend(pick)
out=['# Evidence digest','',f'{len(chosen)} selected load-bearing claims from {len(claims)} total; source bodies remain authoritative. Quotes reproduced from claims, not translated. Analyst calculations and scenarios are not source findings.','']
names={1:'Number of producers and physical mills',2:'Capacity, output and commissioning',3:'Segmentation and specialization',4:'Geographic concentration',5:'Industrial oil potential and system boundaries'}
for i in groups:
    out+=['### Atomic item: '+names[i],'']
    for c in chosen:
        if group(c)!=i:continue
        out+=['- '+c['claim']+' ('+c.get('evidence_type','')+'; '+c.get('scope_conditions','')+')']
        out+=['  > '+line for line in c['quoted_support'].splitlines()]
        out+=['  [['+c['source_note_id']+']]','']
out+=['## Consensus and contested readings','']
for c in json.loads((r/'consensus-claims.json').read_text(encoding='utf-8-sig')):
    out+=['- [consensus] '+c['claim']+' '+ ' '.join('[['+s+']]' for s in c['sources'])]
for f in json.loads((r/'contradiction-graph.json').read_text(encoding='utf-8-sig'))[:5]:
    out+=['','### '+f['fight'],f['scope_overlap']]
    for side in ('side_a','side_b'):
        out+=['- '+f[side]['position']]
        candidates=[c for c in claims if c.get('source_note_id') in f[side]['sources'] and c.get('quoted_support')]
        if candidates:
            c=candidates[0]
            out+=['  > '+line for line in c['quoted_support'].splitlines()]
            out+=['  [['+c['source_note_id']+']]']
        else:out+=['  No structured exact quote for this reading; inspect named original source before quoting.']
out+=['','## Mandatory calibration','Conditional circulation-only 2.49/4.15/13.10kt/y excludes separate calender, auxiliary and pulp circuits. 471.17 hypothetical equivalents is not machine count. National whole-industry scenario needs independent site/machine counts and nonoverlapping blocks; unknown terms are not zero. No verified current national kg/t coefficient or physical establishment census. See comparisons.md and post-critic results.']
(r/'evidence-digest.md').write_text('\n'.join(out)+'\n',encoding='utf-8')
print({'total_claims':len(claims),'eligible':len(eligible),'selected':len(chosen),'by_group':{i:sum(group(c)==i for c in chosen) for i in groups}})
