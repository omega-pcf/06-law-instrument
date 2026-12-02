#!/usr/bin/env python3
"""Construye el registro de consultas de la línea 2 (formato de reproducir_consultas.py)
a partir de definicion_consultas_l2.json y de los conteos obtenidos.
Uso: python3 construir_registro_l2.py conteos.json salida.json
conteos.json: {"<clave>": [revista, todos]} con claves 'base:S', 'base:BH', 'base:BHS',
'rel:<r>:S', 'rel:<r>:BH', 'rel:<r>:BHS', 'sec:<s>:S', ... (BH = black hole ∧ q; BHS = black hole ∧ S ∧ q;
estrato BH NOT S = BH − BHS)."""
import json, sys, urllib.parse
D = json.load(open(sys.argv[0].rsplit('/', 1)[0] + '/definicion_consultas_l2.json' if '/' in sys.argv[0] else 'definicion_consultas_l2.json'))
C = json.load(open(sys.argv[1]))
S = D['base_S']; B = '("black hole" OR "black holes")'
def cadena(estr, q):
    if estr == 'S': return S if q is None else f'{S} AND ({q})'
    if estr == 'BH': return B if q is None else f'{B} AND ({q})'
    if estr == 'BHS': return f'{B} AND {S}' if q is None else f'{B} AND {S} AND ({q})'
def url(c, rev):
    f = 'title_and_abstract.search:' + urllib.parse.quote(c) + (',primary_location.source.type:journal' if rev else '')
    return 'https://api.openalex.org/works?per_page=1&filter=' + f
items = [('base', None)]
items += [(f'rel:{k}', ' OR '.join(v['semillas'] + v['expansion_retenida'])) for k, v in D['relaciones_hipotesis'].items()]
items += [(f'sec:{k}', ' OR '.join(v)) for k, v in D['secciones_MSC'].items()]
out = {'fuente': 'API de OpenAlex (con clave al ejecutar; la clave no se registra)', 'fecha': D['fecha'],
       'campo': D['campo'], 'consultas': []}
for k, q in items:
    for estr in ('S', 'BH', 'BHS'):
        key = f'{k}:{estr}'
        if key not in C: continue
        c = cadena(estr, q)
        for i, rev in enumerate((True, False)):
            out['consultas'].append({'tipo': 'conteo', 'clave': key, 'solo_revista': rev, 'cadena': c,
                                     'semilla': None, 'total': C[key][i], 'url': url(c, rev)})
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(out['consultas']), 'consultas')
