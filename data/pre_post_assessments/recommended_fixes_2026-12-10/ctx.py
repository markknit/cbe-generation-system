import sys, json, re, glob
ROOT='/home/markk/ares/cbe-generation-system'
mod=sys.argv[1]; lesson=sys.argv[2]; kws=[k.lower() for k in sys.argv[3:]]
js=open(f'{ROOT}/generators/data/{mod}_data.js',encoding='utf-8').read()
od=re.search(r'"?outputDir"?\s*:\s*[\'"]([^\'"]+)',js).group(1)
f=glob.glob(f'{ROOT}/data/outputs/{od}/*_data.json')[0]
d=json.load(open(f,encoding='utf-8'))
def flat(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from flat(v,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from flat(v,path+f'[{i}]')
    elif isinstance(o,str): yield path,o
L=d['LESSONS']
sel=[l for l in L if str(l.get('lessonNumber',l.get('number','')))==lesson] if lesson!='all' else L
if not sel: print('keys',list(L[0].keys())[:20]); sys.exit()
for l in sel:
    for p,t in flat(l):
        if p.endswith(('resourceLinks',)) or 'resourceLinks' in p: continue
        tl=t.lower()
        if not kws or any(k in tl for k in kws):
            print(f"[L{l.get('lessonNumber',l.get('number'))}{p}] {t[:700]}")
