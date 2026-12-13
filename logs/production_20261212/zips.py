"""Stage 5 (P0 brief 20261213T074943Z): build the two Grade 10 zips from data/outputs/presentations_grade10_package (same layout as
logs/grade10/final_20261212_zips.py: README first, deflate), then count and check them. No model call."""
import hashlib,os,zipfile,collections
PK='data/outputs/presentations_grade10_package'
def files(skip_json):
    out=[]
    for dp,dn,fn in os.walk(PK):
        dn.sort()
        rel=os.path.relpath(dp,PK)
        if skip_json and (rel=='_json_for_lesson_editor' or rel.startswith('_json_for_lesson_editor'+os.sep)): continue
        for f in sorted(fn): out.append(os.path.relpath(os.path.join(dp,f),PK))
    out.sort(); out.remove('README.txt'); return ['README.txt']+out
def build(zp,root,skip_json):
    with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
        for r in files(skip_json): z.write(os.path.join(PK,r),root+'/'+r)
for zp,root,skip in (('data/outputs/presentations_grade10_package.zip','presentations_grade10_package',False),
                     ('data/outputs/presentations_grade10_teacher_package.zip','Teacher_package',True)):
    build(zp,root,skip)
    Z=zipfile.ZipFile(zp); names=Z.namelist()
    h=hashlib.sha256(open(zp,'rb').read()).hexdigest()
    pp=collections.Counter(n.split('/')[1] for n in names if n.endswith('.pptx'))
    pdf=collections.Counter(n.split('/')[1] for n in names if '/Presentations/' in n and n.endswith('.pdf') and '/Teacher_aids/' not in n)
    pre=collections.Counter(n.split('/')[1] for n in names if '/PrePost_Exam/' in n)
    aids=collections.Counter(n.split('/')[1] for n in names if '/Teacher_aids/' in n)
    print(f"{zp} entries {len(names)} bytes {os.path.getsize(zp)} sha256 {h} testzip {Z.testzip()} json {sum(n.endswith('.json') for n in names)}")
    print("   pptx",dict(pp),sum(pp.values())); print("   deck pdf",dict(pdf),sum(pdf.values())); print("   prepost",dict(pre),sum(pre.values())); print("   teacher_aids files",dict(aids),sum(aids.values()))
    subs=collections.Counter(tuple(n.split('/')[1:3]) for n in names if n.count('/')>=3 and not n.split('/')[1].startswith('_'))
    lp=collections.Counter(n.split('/')[1] for n in names if '/Lesson_plans/' in n)
    print("   sub-strand folders",len(subs),"; lesson-plan files",dict(lp))
