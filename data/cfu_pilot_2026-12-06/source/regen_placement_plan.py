"""Regenerate data/p1_to_p2_2026-12-07/CFU_PLACEMENT_PLAN_2026-12-09.csv and MANIFEST CFU counts from substrands/*.json.
Run from the repo root: python3 data/cfu_pilot_2026-12-06/source/regen_placement_plan.py"""
import json,glob,collections,csv
led=json.load(open('data/id_ledger.json'))['units']
UID={v['module']:k for k,v in led.items() if v['status']=='active'}
dur={}
for f in glob.glob('data/outputs/v2/*/*/*_data.json'):
    try: d=json.load(open(f))
    except Exception: continue
    for l in d.get('LESSONS',[]): dur[l['lessonId']]=str(l.get('duration')).split(' (')[0]
hdr=['module','unitId','subject','unit','lesson','lessonId','lessonLength','cfuCapForLesson','cfuOrderInLesson','phaseTag','code','deckStatus','reason','when']
rows=[];viol=[]
mp='data/cfu_pilot_2026-12-06/MANIFEST.json';m=json.load(open(mp))
for f in sorted(glob.glob('data/cfu_pilot_2026-12-06/substrands/*.json')):
    d=json.load(open(f)); mod=d['module']
    if d.get('unitId')!=UID[mod]:  # stamp the permanent unitId (a rebuild from the sources drops it)
        out={}
        for k,v in d.items():
            out[k]=v
            if k=='module': out['unitId']=UID[mod]
        d=out; json.dump(d,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
    c=collections.Counter(x['lessonId'] for x in d['cfus'])
    for lid,k in c.items():
        if k>(1 if dur.get(lid,'').startswith('40') else 2): viol.append((mod,lid,k))
    order=collections.Counter()
    for x in d['cfus']:
        order[x['lessonId']]+=1; D=dur.get(x['lessonId'],'?')
        rows.append([mod,UID[mod],d['subject'],d['unit'],x['lesson'],x['lessonId'],D,1 if D.startswith('40') else 2,order[x['lessonId']],x.get('phaseTag',''),x['code'],'BUILD','',x['when']])
    for x in d.get('reserveCfus',[]):
        rows.append([mod,UID[mod],d['subject'],d['unit'],x['lesson'],x['lessonId'],dur.get(x['lessonId'],'?'),'','',x.get('phaseTag',''),x['code'],'RESERVE (do not build)',x.get('reserveReason',''),x['when']])
    for r in m['rows']:
        if r['module']==mod: r['cfus']=len(d['cfus'])
json.dump(m,open(mp,'w'),indent=2,ensure_ascii=False);open(mp,'a').write('\n')
with open('data/p1_to_p2_2026-12-07/CFU_PLACEMENT_PLAN_2026-12-09.csv','w',newline='') as fh:
    w=csv.writer(fh);w.writerow(hdr);w.writerows(rows)
print(collections.Counter(r[10] for r in rows),'violations',viol)
