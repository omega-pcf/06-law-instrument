#!/usr/bin/env python3
"""Genera el apéndice A (matriz del vocabulario de las dos líneas y consultas principales) en
tablas/apendice_A.tex, a partir de los archivos de definición y de resultados. Sin consultas."""
import json, os
UNI = {'ζ': '$\\zeta$', 'χ': '$\\chi$', 'θ': '$\\theta$', 'φ': '$\\varphi$', 'π': '$\\pi$', '≤': '$\\le$', '≥': '$\\ge$', '→': '$\\to$', '×': '$\\times$', '–': '--', '—': '---', '…': '...'}
def limpio(s):
    for k, v in UNI.items(): s = s.replace(k, v)
    return s
os.makedirs('tablas', exist_ok=True)
V1 = json.load(open('linea1_ciego/vocabulario_ciego.json'))
F1 = json.load(open('linea1_ciego/final_series_lugares_ciego.json'))['totales_revista_todos']
D2 = json.load(open('linea2/registro/definicion_consultas_l2.json'))
V2 = json.load(open('linea2/vocabulario_l2.json'))
E2 = json.load(open('linea2/registro/estimaciones_muestras_2026-10-30.json'))
S2 = json.load(open('linea2/registro/_res_S_raw.json')); B2 = json.load(open('linea2/registro/_res_BH_raw.json'))['datos']
tt = lambda s: '\\texttt{' + s.replace('\\', '').replace('_', '\\_').replace('&', '\\&').replace('#', '\\#') + '}'
fm = lambda x: f"{x:,}".replace(',', '\\,')
NOM = {'seleccion_vacio': 'Selección de vacío', 'metodologica': 'Metodológica', 'ontologica': 'Ontológica',
       'metafisica': 'Metafísica', 'epistemologica': 'Epistemológica', 'representacional': 'Representacional',
       'formativa': 'Formativa e institucional'}
def origen1(t):
    f = t.get('fuente', '')
    if f.startswith('SEP') or f.startswith('PhilPapers'): return 'semilla (' + ('SEP' if f.startswith('SEP') else 'PhilPapers') + ')'
    if f.startswith('ronda'): return 'expansión (' + f.split(' (')[0] + ')'
    return 'vocabulario del campo'
L = ['\\small', '\\begin{longtable}{>{\\raggedright\\arraybackslash}p{6.2cm}>{\\raggedright\\arraybackslash}p{3.4cm}>{\\raggedright\\arraybackslash}p{4.0cm}}',
     '\\caption{Línea 1: vocabulario por dimensión, con origen y estado de cada término.}\\label{tab:matriz}\\\\',
     '\\toprule Término & Origen & Estado\\\\\\midrule\\endfirsthead', '\\toprule Término & Origen & Estado\\\\\\midrule\\endhead']
for d, nom in NOM.items():
    r, a = F1[d]
    L.append(f'\\multicolumn{{3}}{{l}}{{\\textbf{{{nom}}} \\quad unión final: {fm(r)} en revista, {fm(a)} en todos}}\\\\')
    for t in V1['dimensiones'][d]:
        est = t.get('estado', 'incluido')
        if 'precision_ciega' in t and not est.startswith('excluido'): est = 'incluido; precisión ' + t['precision_ciega']
        elif 'precision_ciega' in t: est = est.split(' (')[0] + ' (' + t['precision_ciega'] + ')'
        if 'evidencia' in t: est += ' (' + t['evidencia'] + ')'
        L.append(f"{tt(t['termino'])} & {origen1(t)} & {est}\\\\")
    L.append('\\midrule')
L[-1] = '\\bottomrule'; L += ['\\end{longtable}', '\\normalsize']
R2 = {'zeta_L': 'Zeta y funciones $L$', 'primos': 'Primos', 'automorfas_langlands': 'Formas automorfas y Langlands',
      'gnc_F1': 'Geometría no conmutativa y $\\mathbb{F}_1$', 'categorias_topos': 'Categorías y topos',
      'matrices_aleatorias': 'Matrices aleatorias', 'razon_aurea': 'Razón áurea', 'separaciones': 'Separaciones',
      'amplitudes_periodos': 'Amplitudes y períodos', 'metodos_teorias': 'Métodos que relacionan teorías'}
L += ['', '\\small', '\\begin{longtable}{>{\\raggedright\\arraybackslash}p{7.4cm}>{\\raggedright\\arraybackslash}p{6.2cm}}',
      '\\caption{Línea 2: términos de cada relación y su origen. Corpus base $S$ y estrato de agujeros negros (§\\ref{sec:metodos}).}\\label{tab:matriz2}\\\\',
      '\\toprule Término & Origen\\\\\\midrule\\endfirsthead', '\\toprule Término & Origen\\\\\\midrule\\endhead']
src = {k: {t['termino']: t['fuente'] for t in v} for k, v in V2['relaciones'].items()}
for k, nom in R2.items():
    s = S2['rel:' + k]; b = B2['rel:' + k]
    L.append(f'\\multicolumn{{2}}{{l}}{{\\textbf{{{nom}}} \\quad unión en revista: $S$ {fm(s[0])}; agujeros negros {fm(b[0]-b[2])}}}\\\\')
    rel = D2['relaciones_hipotesis'][k]
    for term in rel['semillas']:
        o = src.get(k, {}).get(term, 'vocabulario del campo')
        L.append(f"{tt(term)} & {o.replace('&','\\&').replace('_','\\_')}\\\\")
    for term in rel['expansion_retenida']:
        L.append(f"{tt(term)} & expansión (regla de sintagmas)\\\\")
    L.append('\\midrule')
L[-1] = '\\bottomrule'; L += ['\\end{longtable}', '\\normalsize']
L += ['', 'Las secciones de MSC2020 se buscaron con frases tomadas literalmente de sus nombres y de los nombres de sus clases de tres caracteres; las frases, las excluidas por ambigüedad o por precisión nula y los totales de cada sección están en el archivo de definición de la línea~2.']
open('tablas/apendice_A.tex', 'w').write(limpio('\n'.join(L)))
print('ok', len(L))
