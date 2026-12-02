"""Estimación por estratos (protocolo 3.4 bis). Revista.
A = unión de semillas externas (muestra r1c-n50 o r1-n20).
B = incremento de los candidatos de la ronda 2 = (I - C) - A; tasa P = combinada de sus muestras/censos.
C = vocabulario del campo restante (muestra rC-campo-n50 o censo).
Pertinentes estimados = sum(N_estrato x P_estrato / n_estrato)."""
import json,collections,math
R=json.load(open('codificacion.json'))['registros']
cnt=json.load(open('rondaC_resultados.json'))['conteos']
A={'seleccion_vacio':(470,'r1c-n50'),'metodologica':(70,'r1-n20'),'ontologica':(337,'r1c-n50'),'metafisica':(183,'r1c-n50'),'epistemologica':(82,'r1-n20'),'representacional':(111,'r1c-n50'),'formativa':(20,'r1-n20')}
def rate(f):
    rs=[r for r in R if f(r)]; return sum(r['clase']=='P' for r in rs),len(rs)
def wilson(p,n,z=1.96):
    if n==0: return (0,1)
    ph=p/n; d=1+z*z/n; c=ph+z*z/(2*n); h=z*math.sqrt(ph*(1-ph)/n+z*z/(4*n*n)); return ((c-h)/d,(c+h)/d)
INC=json.load(open('ronda2_resultados.json'))['complemento_mcp']['incremento_revista']
INC.update({'string theory landscape':60,'emergence of spacetime':28,'emergent spacetime':37})
out={}
for d,(Na,ra) in A.items():
    I=cnt[d]['I_rev']; Nc=cnt[d]['C_rev']; Nb=max(I-Nc-Na,0)
    pa,na=rate(lambda r:r['dimension']==d and r['ronda']==ra)
    pb,nb=rate(lambda r:r['dimension']==d and r['ronda']=='r2-incremento')
    # tasa de B ponderada por el incremento de cada candidato (no agrupada)
    cands={r.get('candidato') for r in R if r['dimension']==d and r['ronda']=='r2-incremento'}
    num=den=0
    for c in cands:
        p_,n_=rate(lambda r:r['dimension']==d and r.get('candidato')==c)
        if p_>=1: num+=INC[c]*p_/n_; den+=INC[c]
    tasaB=num/den if den else 0
    pc,nc=rate(lambda r:r['dimension']==d and r['ronda']=='rC-campo-n50')
    est={'A':Na*pa/na,'B':Nb*tasaB,'C':Nc*pc/nc if nc else 0}
    tot=sum(est.values())
    out[d]={'I_rev':I,'I_todos':cnt[d]['I_todos'],'estratos':{'A':[Na,pa,na],'B':[Nb,pb,nb],'C':[Nc,pc,nc]},
      'pert_est':{k:round(v,1) for k,v in est.items()},'pert_total':round(tot,1),'pct_revista':round(100*tot/I,1),
      'aporte_C_pct':round(100*est['C']/tot,1) if tot else 0,
      'ic95_C':[round(Nc*x,1) for x in wilson(pc,nc)]}
json.dump(out,open('estimacion_estratos.json','w'),ensure_ascii=False,indent=1)
print(f"{'dim':18}{'I_rev':>7}{'A':>12}{'B':>12}{'C':>12}{'total':>8}{'%':>6}")
for d,v in out.items():
    e=v['estratos'];p=v['pert_est']
    print(f"{d:18}{v['I_rev']:>7}"+''.join(f"{f'{e[k][1]}/{e[k][2]}→{p[k]}':>12}" for k in 'ABC')+f"{v['pert_total']:>8}{v['pct_revista']:>6}")
