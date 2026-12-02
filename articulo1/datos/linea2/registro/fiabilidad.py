#!/usr/bin/env python3
"""Alfa de Krippendorff (nominal) entre dos codificadores, para clase (R/T/N),
pertinencia binaria (R vs no R) y, en los registros que ambos codifican R, lados y uso."""
import json, collections, unicodedata
def norm(v):
    v = (v or "").strip().lower()
    v = unicodedata.normalize("NFKD", v).encode("ascii", "ignore").decode()
    return {"si": "si", "yes": "si"}.get(v, v)
def alfa_nominal(pares):
    # pares: lista de (a, b) con ambos valores presentes
    o = collections.Counter()
    for a, b in pares:
        a, b = norm(str(a)), norm(str(b)); o[(a, b)] += 1; o[(b, a)] += 1
    n = sum(o.values())
    nc = collections.Counter()
    for (a, b), v in o.items(): nc[a] += v
    if n <= 1: return None
    Do = sum(v for (a, b), v in o.items() if a != b) / n
    De = sum(nc[a] * nc[b] for a in nc for b in nc if a != b) / (n * (n - 1))
    return None if De == 0 else round(1 - Do / De, 3)
def main():
    F = json.load(open('fiabilidad_agente5.json'))
    M = json.load(open('codificacion_l2_muestras_2026-10-30.json'))
    S = json.load(open('recod_S_A.json')) + json.load(open('recod_S_B.json'))
    Sidx = {r['indice']: r for r in S}
    out = {}
    for origen in ('muestras', 'recod_S', 'todos'):
        pares = []
        for f in F:
            if origen != 'todos' and f['origen'] != origen: continue
            o = M[f['pos']] if f['origen'] == 'muestras' else Sidx.get(f['pos'])
            if o: pares.append((o, f))
        cl = [(o['clase'], f['clase']) for o, f in pares]
        rb = [(o['clase'] == 'R', f['clase'] == 'R') for o, f in pares]
        both = [(o, f) for o, f in pares if o['clase'] == f['clase'] == 'R']
        out[origen] = {'n': len(pares), 'acuerdo_clase': round(sum(a == b for a, b in cl) / len(cl), 3) if cl else None,
                       'alfa_clase': alfa_nominal(cl), 'alfa_R_vs_noR': alfa_nominal(rb),
                       'n_ambos_R': len(both),
                       'alfa_lados': alfa_nominal([(o['lados'], f['lados']) for o, f in both]),
                       'alfa_uso': alfa_nominal([(o['uso'], f['uso']) for o, f in both])}
    json.dump(out, open('fiabilidad_resultados.json', 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
if __name__ == '__main__': main()
