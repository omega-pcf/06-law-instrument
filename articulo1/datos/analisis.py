"""Genera las tablas de la sección 3.1 a partir de los archivos de datos (sin consultas).
Entradas: estimacion_estratos.json, final_series_lugares.json, pc1_final.json, codificacion.json.
Salidas: tablas/*.tex"""
import json,os,math
os.makedirs('tablas',exist_ok=True)
E=json.load(open('estimacion_estratos.json')); F=json.load(open('final_series_lugares.json')); P=json.load(open('pc1_final.json'))
NOM={'metodologica':'Metodológica','seleccion_vacio':'Selección de vacío','ontologica':'Ontológica (P)','metafisica':'Metafísica (kantiana)','epistemologica':'Epistemológica','representacional':'Representacional','formativa':'Formativa e institucional'}
ORD=['metodologica','seleccion_vacio','ontologica','metafisica','epistemologica','representacional','formativa']
fm=lambda x:f"{x:,.0f}".replace(',','\\,')
T=F['totales_revista_todos']; base=T['base'][0]
# ajuste por la ronda 3 (incrementos retenidos, pertinentes estimados)
# ajuste por la ronda 3: incremento de cada candidato retenido x tasa P de su muestra (de codificacion.json)
C=json.load(open('codificacion.json'))['registros']; INC3=json.load(open('ronda3_resultados.json'))['incremento_revista']
R3={}
for d in ORD:
    for cand,inc in INC3.items():
        rs=[r for r in C if r['dimension']==d and r.get('ronda')=='r3-incremento' and r.get('candidato')==cand]
        if rs: R3[d]=R3.get(d,0)+inc*sum(r['clase']=='P' for r in rs)/len(rs)
L=['\\begin{tabular}{lrrrrr}','\\toprule','Dimensión & Todos & Revista & \\% revista & Pertinentes (est.) & Por mil\\\\','\\midrule']
for d in ORD:
    tod=T[d][1]; rev=T[d][0]; pe=E[d]['pert_total']+R3.get(d,0)
    L.append(f"{NOM[d]} & {fm(tod)} & {fm(rev)} & {100*rev/tod:.0f} & {pe:.0f} & {1000*pe/base:.1f}".replace(".",",")+"\\\\")
L+=[f"\\midrule Corpus base & {fm(T['base'][1])} & {fm(base)} & {100*base/T['base'][1]:.0f} & & \\\\",'\\bottomrule','\\end{tabular}']
open('tablas/tab_dimensiones.tex','w').write('\n'.join(L))
per=F['periodos_revista_[n_dim,n_base,por_mil]']; ks=list(per['metodologica'])
L=['\\begin{tabular}{l'+'r'*len(ks)+'}','\\toprule','Dimensión & '+' & '.join(k.replace('-','--') for k in ks)+'\\\\','\\midrule',
   'Corpus base (revista) & '+' & '.join(fm(per['metodologica'][k][1]) for k in ks)+'\\\\']
for d in ORD: L.append(NOM[d]+' & '+' & '.join(f"{per[d][k][2]:.1f}".replace('.',',') for k in ks)+'\\\\')
L+=['\\bottomrule','\\end{tabular}']; open('tablas/tab_periodos.tex','w').write('\n'.join(L))
c=P['conteos']
L=['\\begin{tabular}{lrr}','\\toprule','Consulta & Todos & Revista\\\\','\\midrule',
f"$S\\wedge R$ & {fm(c['S_R']['todos'])} & {fm(c['S_R']['revista'])}\\\\",
f"$S\\wedge U$ & {fm(c['S_U']['todos'])} & {fm(c['S_U']['revista'])}\\\\",
f"$S\\wedge U\\wedge R$ & {fm(c['S_U_R']['todos'])} & {fm(c['S_U_R']['revista'])}\\\\",'\\bottomrule','\\end{tabular}']
open('tablas/tab_pc1.tex','w').write('\n'.join(L))
for f in os.listdir('tablas'): print('==',f); print(open('tablas/'+f).read())
