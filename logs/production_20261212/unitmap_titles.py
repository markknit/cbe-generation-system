import json,glob,collections,sys,os
apply='--apply' in sys.argv
root='data/presentations_specs_grade10'
tot=0;chg=0;out={};problems=[]
for ud in sorted(glob.glob(root+'/*/*')):
    unit='/'.join(ud.split('/')[-2:])
    specs=sorted(glob.glob(ud+'/L*.spec.json'),key=lambda p:int(os.path.basename(p)[1:].split('.')[0]))
    S={p:json.load(open(p,encoding='utf8')) for p in specs}
    lens=collections.Counter(len(s.get('unit_map_titles') or []) for s in S.values())
    N=lens.most_common(1)[0][0]
    shared=[];ties=[]
    for i in range(N):
        c=collections.Counter(s['unit_map_titles'][i] for s in S.values() if len(s.get('unit_map_titles') or [])==N)
        top=c.most_common(); best=top[0][1]
        tied=[t for t,k in top if k==best]
        if len(tied)>1:
            own=specs[i] if i<len(specs) else None   # lesson i+1's own deck
            ownt=S[own]['unit_map_titles'][i] if own and len(S[own].get('unit_map_titles') or [])==N else None
            pick=ownt if ownt in tied else sorted(tied,key=lambda t:(len(t),t))[0]
            ties.append((i+1,[(t,k) for t,k in top[:3]],pick,'own deck' if ownt in tied else 'shortest'))
            shared.append(pick)
        else: shared.append(top[0][0])
    diff=[os.path.basename(p) for p,s in S.items() if s.get('unit_map_titles')!=shared]
    tot+=len(S); chg+=len(diff)
    out[unit]={'n_lessons_in_map':N,'length_counts':dict(lens),'shared':shared,'ties':ties,'decks_changing':diff}
    print(f"{unit}: {len(S)} decks, map length {dict(lens)}, change {len(diff)}, ties {ties}")
    assert N==len(S), (unit,N,len(S))
    if apply:
        for p,s in S.items():
            if s.get('unit_map_titles')!=shared:
                s['unit_map_titles']=list(shared); json.dump(s,open(p,'w',encoding='utf8'),indent=1,ensure_ascii=False)
print('total',tot,'changing',chg)
json.dump(out,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
