#!/usr/bin/env python3
"""Tabla A.3: territorio por secciones de MSC2020, en orden MSC (sin ranking: las secciones no se comparan, §3.3)."""
import json
D=json.load(open('linea2/registro/definicion_consultas_l2.json'))
E=json.load(open('linea2/registro/estimaciones_muestras_2026-10-30.json'))
NOM={'03':'Lógica matemática y fundamentos','05':'Combinatoria','06':'Orden y retículos','08':'Sistemas algebraicos generales',
'11':'Teoría de números','12':'Cuerpos y polinomios','13':'Álgebra conmutativa','14':'Geometría algebraica',
'15':'Álgebra lineal y teoría de matrices','16':'Anillos y álgebras asociativos','17':'Álgebras no asociativas (Lie)',
'18':'Teoría de categorías; álgebra homológica','19':'K-teoría','20':'Teoría de grupos (incl. representaciones)',
'22':'Grupos topológicos y de Lie','26':'Funciones reales','28':'Medida e integración','30':'Funciones de una variable compleja',
'31':'Teoría del potencial','32':'Varias variables complejas','33':'Funciones especiales','34':'Ecuaciones diferenciales ordinarias',
'35':'Ecuaciones en derivadas parciales','37':'Sistemas dinámicos y teoría ergódica','39':'Ecuaciones en diferencias y funcionales',
'40':'Sucesiones, series, sumabilidad','41':'Aproximaciones y desarrollos','42':'Análisis armónico en espacios euclídeos',
'43':'Análisis armónico abstracto','44':'Transformadas integrales','45':'Ecuaciones integrales','46':'Análisis funcional',
'47':'Teoría de operadores','49':'Cálculo de variaciones y optimización','51':'Geometría','52':'Geometría convexa y discreta',
'53':'Geometría diferencial','54':'Topología general','55':'Topología algebraica','57':'Variedades y complejos celulares',
'58':'Análisis global','60':'Probabilidad y procesos estocásticos','62':'Estadística','65':'Análisis numérico',
'68':'Ciencias de la computación','94':'Información y comunicación'}
fm=lambda n: f'{n:,}'.replace(',', '\\,')
L=[r'\small',r'\begin{longtable}{l>{\raggedright\arraybackslash}p{5.0cm}rrrr}',
r'\caption{Territorio: artículos de revista que relacionan un objeto de la gravedad cuántica con cada sección de MSC2020 (estimación sobre los estratos $S$ y agujeros negros, con muestras ciegas de 20 por estrato o censo; intervalo de Wilson al 95\,\%). Las secciones se buscan con frases de distinta especificidad, por lo que no se comparan entre sí (§\ref{sec:l2metodo}).}\label{tab:territorio}\\',
r'\toprule MSC & Sección & Revista $S$ & Revista a.\,n. & Pertinentes & IC 95\,\%\\\midrule\endfirsthead',
r'\toprule MSC & Sección & Revista $S$ & Revista a.\,n. & Pertinentes & IC 95\,\%\\\midrule\endhead']
for k in sorted(D['secciones_MSC']):
    v=E.get('sec:'+k,{})
    nS=v.get('S',{}).get('N',0); nB=v.get('BH',{}).get('N',0)
    est=sum(x['R_est'] for x in v.values()); lo=sum(x['IC95'][0] for x in v.values()); hi=sum(x['IC95'][1] for x in v.values())
    ic='---' if not v else f'{fm(lo)}--{fm(hi)}'
    pe='0' if est==0 else f'$\\sim${fm(est)}'
    L.append(f'{k} & {NOM[k]} & {fm(nS)} & {fm(nB)} & {pe} & {ic}\\\\')
L+= [r'\bottomrule',r'\end{longtable}',r'\normalsize']
open('tablas/territorio_A3.tex','w').write('\n'.join(L)+'\n'); print(len(L))
