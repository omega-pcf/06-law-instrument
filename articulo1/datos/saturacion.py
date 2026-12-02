"""Regla de paro (protocolo 3.4.3): incremento pertinente estimado < 5 % de la dimensión.
Pertinentes estimados = conteo en revista x proporción P de su muestra codificada. Suma de
candidatos = cota superior (los candidatos de una dimensión pueden solaparse)."""
import json,collections,sys
C=json.load(open('codificacion.json'))['registros']
base={'seleccion_vacio':(470,'r1c-n50'),'metodologica':(70,'r1-n20'),'ontologica':(337,'r1c-n50'),
      'metafisica':(183,'r1c-n50'),'epistemologica':(82,'r1-n20'),'representacional':(111,'r1c-n50'),'formativa':(20,'r1-n20')}
inc=json.load(open('ronda2_resultados.json'))['complemento_mcp']['incremento_revista']
inc.update({'string theory landscape':60,'emergence of spacetime':28,'emergent spacetime':37,'empirically unconfirmed':0,'Cassirer':0})
def prop(f):
    rs=[r for r in C if f(r)]; return sum(r['clase']=='P' for r in rs),len(rs)
out={}
for d,(n,ronda) in base.items():
    p,m=prop(lambda r:r['dimension']==d and r['ronda']==ronda)
    est=n*p/m
    cands=sorted({r['candidato'] for r in C if r['dimension']==d and r['ronda']=='r2-incremento'})
    filas=[];tot=0
    for c in cands:
        pc,mc=prop(lambda r:r['dimension']==d and r.get('candidato')==c)
        e=inc[c]*pc/mc if mc else 0
        filas.append({'candidato':c,'incremento':inc[c],'P':pc,'n':mc,'retenido':pc>=1,'pert_est':round(e,1)})
        if pc>=1: tot+=e
    out[d]={'union_revista':n,'P':p,'n':m,'pert_est':round(est,1),'candidatos':filas,
            'incremento_pert_est':round(tot,1),'pct':round(100*tot/est,1) if est else None,
            'satura':(tot/est<0.05) if est else True}
json.dump(out,open('saturacion_r2.json','w'),ensure_ascii=False,indent=1)
for d,v in out.items(): print(d,v['union_revista'],f"{v['P']}/{v['n']}",v['pert_est'],'| inc',v['incremento_pert_est'],v['pct'],'% satura' if v['satura'] else '% sigue')
