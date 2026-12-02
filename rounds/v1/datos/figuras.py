#!/usr/bin/env python3
"""Figuras de Resultados (demirregularidades). Lee los archivos de datos; escribe PDF y PNG en datos/figuras/."""
import json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ACC, GRIS, TXT, TXT2 = '#2a78d6', '#a8a6a0', '#0b0b0b', '#52514e'
plt.rcParams.update({'font.family':'serif','font.size':9,'axes.edgecolor':TXT2,'axes.labelcolor':TXT2,
    'xtick.color':TXT2,'ytick.color':TXT2,'axes.spines.top':False,'axes.spines.right':False})
def guardar(fig,nombre):
    fig.tight_layout(); fig.savefig(f'figuras/{nombre}.pdf'); fig.savefig(f'figuras/{nombre}.png',dpi=160); plt.close(fig)

# --- Línea 1: atención por dimensión (pertinentes estimados, revista)
E1=json.load(open('linea1_ciego/estimacion_estratos_ciega.json'))
nom={'seleccion_vacio':'Selección de vacío','metodologica':'Metodológica','ontologica':'Ontológica (filosófica)',
     'metafisica':'Metafísica','epistemologica':'Epistemológica','formativa':'Formativa','representacional':'Representacional'}
filas=[(nom[k],E1[k]['pert_total']) for k in nom if k in E1]
filas.sort(key=lambda x:x[1])
fig,ax=plt.subplots(figsize=(5.6,2.6))
ys=range(len(filas))
ax.barh(list(ys),[v for _,v in filas],color=[ACC if n=='Representacional' else GRIS for n,_ in filas],height=0.6)
ax.set_yticks(list(ys)); ax.set_yticklabels([n for n,_ in filas])
for y,(n,v) in zip(ys,filas): ax.text(v+12,y,f'≈{v:.0f}',va='center',color=TXT,fontsize=8)
ax.set_xlabel('Artículos de revista que tratan como tema cada dimensión\n(teoría de cuerdas o gravedad cuántica; estimación por estratos, codificación ciega)')
guardar(fig,'f1_dimensiones')

# --- Línea 1: embudo de PC1
P=json.load(open('linea1_ciego/pc1_final_ciego.json')) if False else None
pasos=[('Teoría de cuerdas o\ngravedad cuántica ($S$)',26546),('… y unificación ($S\\wedge U$)',1284),
       ('… y representación\n($S\\wedge U\\wedge R$)',38),('… que la tratan\ncomo problema',4)]
fig,ax=plt.subplots(figsize=(5.6,2.4))
ys=list(range(len(pasos)))[::-1]
ax.barh(ys,[v for _,v in pasos],color=[GRIS,GRIS,GRIS,ACC],height=0.6); ax.set_xscale('log')
ax.set_yticks(ys); ax.set_yticklabels([n for n,_ in pasos])
for y,(n,v) in zip(ys,pasos): ax.text(v*1.15,y,f'{v:,}'.replace(',',' '),va='center',color=TXT,fontsize=8)
ax.set_xlabel('Artículos de revista (escala logarítmica)'); ax.set_xlim(1,1e5)
guardar(fig,'f2_embudo')

# --- Línea 2: lo dicho y lo no dicho
E2=json.load(open('linea2/registro/estimaciones_muestras_2026-10-30.json'))
def suma(d):
    est=lo=hi=0
    for v in d.values():
        if isinstance(v,dict) and 'R_est' in v:
            est+=v['R_est']; ic=v.get('IC95',[v['R_est'],v['R_est']]); lo+=ic[0]; hi+=ic[1]
        elif isinstance(v,dict):
            a,b,c=suma(v); est+=a; lo+=b; hi+=c
    return est,lo,hi
rn={'matrices_aleatorias':'Matrices aleatorias y modelos','automorfas_langlands':'Formas automorfas y Langlands',
    'gnc_F1':'Geometría no conmutativa y $\\mathbb{F}_1$','amplitudes_periodos':'Amplitudes y períodos',
    'zeta_L':'Zeta y funciones $L$','separaciones':'Separaciones demostradas','categorias_topos':'Categorías y topos',
    'primos':'Primos','metodos_teorias':'Métodos que relacionan teorías','razon_aurea':'Razón áurea'}
rel=[(rn[k],)+suma(E2['rel:'+k]) for k in rn]
rel.sort(key=lambda x:x[1])
ausentes=['$\\mathbb{F}_1$ (en física)','Multiplicación real','Sistema de Bost–Connes','Punto fijo de Lawvere','Grupo de Galois cósmico']
fig,(ax,ax0)=plt.subplots(2,1,figsize=(5.6,4.4),gridspec_kw={'height_ratios':[len(rel),len(ausentes)]})
for y,(n,e,lo,hi) in enumerate(rel):
    ax.plot([max(lo,1),hi],[y,y],color=GRIS,lw=2,solid_capstyle='round')
    ax.plot(e,y,'o',color=TXT2,ms=6)
ax.set_yticks(range(len(rel))); ax.set_yticklabels([r[0] for r in rel]); ax.set_xscale('log'); ax.set_xlim(0.8,2000)
ax.set_xlabel('Artículos de revista, escala log. (estimación e IC 95 %)')
ax.set_title('Relaciones de la hipótesis',fontsize=9,loc='left',color=TXT)
for y,n in enumerate(ausentes): ax0.text(0.02,y,'0',color=ACC,fontsize=10,fontweight='bold',va='center',transform=ax0.get_yaxis_transform())
ax0.set_yticks(range(len(ausentes))); ax0.set_yticklabels(ausentes); ax0.set_ylim(-0.6,len(ausentes)-0.4)
ax0.set_xticks([]); ax0.spines['bottom'].set_visible(False)
ax0.set_title('Objetos que unen géneros (física, en revista)',fontsize=9,loc='left',color=TXT)
guardar(fig,'f3_dicho_no_dicho')
print({r[0]:r[1:] for r in rel})

# --- Línea 1: series por periodo (por mil del corpus base de revista del periodo)
SP=json.load(open('linea1_ciego/series_periodos_metodo.json'))
per=SP['periodos']; base=SP['base']
nomS={'metodologica':'Metodológica','seleccion_vacio':'Selección de vacío','ontologica':'Ontológica','representacional':'Representacional',
      'metafisica':'Metafísica','formativa':'Formativa','epistemologica':'Epistemológica'}
fig,ax=plt.subplots(figsize=(5.6,3.0))
xs=range(len(per))
for k,n in nomS.items():
    ys=[SP[k][i+1]/base[i]*1000 for i in range(len(per))]
    c=ACC if k=='representacional' else GRIS
    ax.plot(list(xs),ys,'-o',color=c,lw=2,ms=4,zorder=3 if c==ACC else 2)
    ax.text(len(per)-1+0.08,ys[-1],f'{n} ({ys[-1]:.1f})'.replace('.',','),va='center',fontsize=7.5,color=TXT if c==ACC else TXT2)
ax.set_xticks(list(xs)); ax.set_xticklabels([p.replace('-','–') for p in per]); ax.set_xlim(-0.2,len(per)+0.9)
ax.set_ylabel('Artículos de revista por mil\ndel corpus base del periodo')
guardar(fig,'f4_series')
