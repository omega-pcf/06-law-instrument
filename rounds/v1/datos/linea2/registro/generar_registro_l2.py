#!/usr/bin/env python3
"""Genera el registro de consultas de la línea 2 (URL exactas, sin clave) a partir de
definicion_consultas_l2.json, en el formato que lee reproducir_consultas.py.
Estratos: S (base) y BH = ("black hole" OR "black holes") NOT S, calculado como
(BH ∧ q) − (BH ∧ S ∧ q) para evitar la precedencia ambigua de NOT."""
import json, urllib.parse
D = json.load(open('definicion_consultas_l2.json', encoding='utf-8'))
S = D['base_S']; B = '("black hole" OR "black holes")'
def url(cadena, revista):
    f = 'title_and_abstract.search:' + urllib.parse.quote(cadena, safe='')
    if revista: f += ',primary_location.source.type:journal'
    return 'https://api.openalex.org/works?per_page=1&filter=' + f
items = [('base', None)]
items += [('rel:' + k, ' OR '.join(v['semillas'] + v['expansion_retenida'])) for k, v in D['relaciones_hipotesis'].items()]
items += [('sec:' + k, ' OR '.join(v)) for k, v in D['secciones_MSC'].items()]
try: prev = json.load(open('_res_S_raw.json'))
except FileNotFoundError: prev = {}
try: BHd = json.load(open('_res_BH_raw.json'))['datos']
except FileNotFoundError: BHd = {}
cons = []
for k, q in items:
    variantes = {'S': S if q is None else f'{S} AND ({q})',
                 'BH': B if q is None else f'{B} AND ({q})',
                 'BH_y_S': f'{B} AND {S}' if q is None else f'{B} AND {S} AND ({q})'}
    for est, cad in variantes.items():
        for j, rev in ((0, True), (1, False)):
            tot = (prev.get(k, [None]*4)[j] if est == 'S'
                   else BHd.get(k, [None]*4)[j] if est == 'BH' else BHd.get(k, [None]*4)[2 + j])
            cons.append({'tipo': 'conteo', 'id': k, 'estrato': est, 'solo_revista': rev,
                         'cadena': cad, 'semilla': None, 'total': tot, 'url': url(cad, rev)})
for k, v in D.get('consultas_discusion', {}).items():
    if k == 'nota': continue
    for rev, tot in ((True, v['total_revista']), (False, v['total_todos'])):
        cons.append({'tipo': 'conteo', 'id': 'disc:' + k, 'estrato': 'todo_OpenAlex', 'solo_revista': rev,
                     'cadena': v['cadena'], 'semilla': None, 'total': tot, 'url': url(v['cadena'], rev)})
json.dump({'fuente': 'API de OpenAlex', 'fecha': D['fecha'], 'campo': D['campo'],
           'nota': 'Totales tomados el 2026-10-30. Estrato BH = BH − BH_y_S.',
           'consultas': cons}, open('consultas_openalex_l2_2026-10-30.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(cons), 'consultas')
