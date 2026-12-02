"""Candidatos de expansión: sintagmas de 1-3 palabras en título+resumen de los registros
codificados P de cada dimensión, con frecuencia de documentos >= MIN_DOCS."""
import json,re,sys,collections
MIN_DOCS=int(sys.argv[1]) if len(sys.argv)>1 else 2
STOP=set("""a an the of and or in on for to with by from as at is are be been this that these those its it we our their which not but also can may into than such between within about over under via using use used new two one more most other its there here how what why when where who whose has have had was were will would should could do does did""".split())
def texto(rec):
    t=rec.get('title') or ''
    inv=rec.get('abstract_inverted_index')
    if inv:
        pos=sorted((p,w) for w,ps in inv.items() for p in ps)
        t+=' '+' '.join(w for _,w in pos)
    return t.lower()
regs={}
for f in ['ronda1_resultados.json','ronda1b_resultados.json','ronda1c_resultados.json','ronda1d_resultados.json']:
    for c in json.load(open(f))['consultas']:
        for r in c.get('registros') or []:
            if r['id'] not in regs or r.get('abstract_inverted_index'): regs[r['id']]=r
cod=json.load(open('codificacion.json'))['registros']
pordim=collections.defaultdict(list)
for c in cod:
    if c['clase']=='P': pordim[c['dimension']].append(regs[c['id']])
out={}
for d,rs in pordim.items():
    df=collections.Counter()
    for r in rs:
        toks=re.findall(r"[a-z][a-z\-]+",texto(r))
        grams=set()
        for n in (1,2,3):
            for i in range(len(toks)-n+1):
                g=toks[i:i+n]
                if g[0] in STOP or g[-1] in STOP or len(''.join(g))<4: continue
                grams.add(' '.join(g))
        df.update(grams)
    out[d]={'n_pertinentes':len(rs),'candidatos':[(g,k) for g,k in df.most_common() if k>=MIN_DOCS]}
json.dump(out,open('candidatos_r2.json','w'),ensure_ascii=False,indent=1)
for d,v in out.items():
    print(d,v['n_pertinentes'],[g for g,_ in v['candidatos'][:60]])
