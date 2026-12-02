"""Candidatos inductivos (protocolo 3.4): para cada dimensión, el conjunto de documentos es
registros codificados P (todas las rondas) + fuentes intensivas de la dimensión. Texto = título +
resumen + palabras clave de OpenAlex. Candidatos = palabras clave de las fuentes intensivas y
sintagmas de 2-3 palabras de los registros P. Se retienen los que aparecen en >=2 documentos y no
son ya semillas. El filtro no técnico / no genérico se aplica después, con motivo, en candidatos_r2_filtro.json."""
import json,re,collections
STOP=set("a an the of and or in on for to with by from as at is are be this that its it we our their which not but also can may into".split())
def txt(r):
    t=(r.get('title') or '')
    inv=r.get('abstract_inverted_index')
    if inv: t+=' '+' '.join(w for _,w in sorted((p,w) for w,ps in inv.items() for p in ps))
    t+=' '+' '.join(k['display_name'] for k in r.get('keywords') or [])
    return ' '.join(re.findall(r"[a-z][a-z\-/()0-9]*",t.lower()))
regs={}
for f in ['ronda1_resultados.json','ronda1b_resultados.json','ronda1c_resultados.json','ronda1d_resultados.json']:
    for c in json.load(open(f))['consultas']:
        for r in c.get('registros') or []:
            if r['id'] not in regs or r.get('abstract_inverted_index'): regs[r['id']]=r
V=json.load(open('vocabulario.json'))
seeds={t['termino'].lower().strip('"') for ts in V['dimensiones'].values() for t in ts}
docs=collections.defaultdict(dict); kwc=collections.defaultdict(set)
for c in json.load(open('codificacion.json'))['registros']:
    if c['clase']=='P': docs[c['dimension']][c['id']]=txt(regs[c['id']])
for c in json.load(open('ronda1c_resultados.json'))['consultas']:
    if c['etiqueta'].startswith('intensiva') and c.get('registros'):
        d=c['etiqueta'].split('|')[1]; r=c['registros'][0]
        docs[d]['I:'+r['id']]=txt(r); regs.setdefault(r['id'],r)
        kwc[d]|={k['display_name'].lower() for k in r.get('keywords') or []}
# deduplicar: el mismo trabajo como registro P y como fuente intensiva (o dos registros) cuenta una vez
def norm(t): return re.sub(r'[^a-z]','',t.lower())[:40]
for d in list(docs):
    vistos={};D={}
    for k,t in docs[d].items():
        r=regs.get(k[2:] if k.startswith('I:') else k) or {}
        key=norm(r.get('title') or k)
        if key in vistos: D[vistos[key]]+=' '+t; continue
        vistos[key]=k; D[k]=t
    docs[d]=D
out={}
for d,D in docs.items():
    pool=set(kwc[d])
    for k,t in D.items():
        if k.startswith('I:'): continue
        toks=t.split()
        for n in (2,3):
            for i in range(len(toks)-n+1):
                g=toks[i:i+n]
                if g[0] in STOP or g[-1] in STOP: continue
                pool.add(' '.join(g))
    res=[]
    for g in pool:
        if g in seeds: continue
        pat=re.compile(r'(?<![a-z])'+re.escape(g)+r'(?![a-z])')
        ids=[k for k,t in D.items() if pat.search(t)]
        if len(ids)>=2: res.append({'candidato':g,'docs':len(ids),'ids':ids})
    out[d]={'n_docs':len(D),'candidatos':sorted(res,key=lambda x:-x['docs'])}
json.dump(out,open('candidatos_r2.json','w'),ensure_ascii=False,indent=1)
for d,v in out.items(): print(d,v['n_docs'],len(v['candidatos']),[ (x['candidato'],x['docs']) for x in v['candidatos'][:70]])
