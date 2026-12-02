#!/usr/bin/env python3
"""Recalcula, desde las codificaciones y los conteos del paquete, las cifras del artículo
(estimaciones, intervalos y acuerdo entre codificadores) y las compara con las publicadas.

Uso (desde la carpeta del artículo):   python3 reproducir_estimaciones.py
No consulta OpenAlex: para volver a ejecutar las consultas, use reproducir_consultas.py.
Escribe datos/reproduccion_estimaciones.json con cada cifra recalculada y su comparación.

Reglas (secciones 3.4 a 3.6 del artículo):
- Pertinentes de un estrato = total del estrato x proporción pertinente de su muestra.
- Intervalo de Wilson al 95 % por estrato; el de una estimación que suma estratos es la suma.
- Línea 1, estrato de la expansión: la proporción y su intervalo se ponderan por el incremento
  de cada término (solo entran los términos con al menos un pertinente en su muestra).
- Acuerdo: alfa de Krippendorff nominal.
"""
import json, math, collections, re, unicodedata, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos')
J = lambda *p: json.load(open(os.path.join(D, *p), encoding='utf-8'))
TEX = open(os.path.join(os.path.dirname(D), 'articulo1_planteamiento_v1.tex'), encoding='utf-8').read()
OUT, FALLOS = [], []

def wilson(p, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    ph = p / n; d = 1 + z * z / n; c = ph + z * z / (2 * n)
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)

def norm(v):
    v = (str(v) if v is not None else '').strip().lower()
    return unicodedata.normalize('NFKD', v).encode('ascii', 'ignore').decode()

def alfa(pares):
    o = collections.Counter()
    for a, b in pares:
        a, b = norm(a), norm(b); o[(a, b)] += 1; o[(b, a)] += 1
    n = sum(o.values()); nc = collections.Counter()
    for (a, b), v in o.items(): nc[a] += v
    if n <= 1: return None
    Do = sum(v for (a, b), v in o.items() if a != b) / n
    De = sum(nc[a] * nc[b] for a in nc for b in nc if a != b) / (n * (n - 1))
    return None if De == 0 else 1 - Do / De

def comprobar(nombre, calculado, publicado, tol=0):
    """Compara lo recalculado con lo publicado en el artículo; registra el resultado."""
    def igual(a, b):
        if isinstance(a, (list, tuple)): return len(a) == len(b) and all(igual(x, y) for x, y in zip(a, b))
        if isinstance(a, (int, float)) and isinstance(b, (int, float)): return abs(a - b) <= tol + 1e-9
        return a == b
    ok = igual(calculado, publicado)
    OUT.append({'cifra': nombre, 'recalculado': calculado, 'articulo': publicado, 'coincide': ok})
    if not ok: FALLOS.append(nombre)
    print(f"{'OK  ' if ok else 'DIF '} {nombre}: recalculado {calculado} | artículo {publicado}")

# ============================================================== LÍNEA 1
print('\n=== Línea 1: Tabla 3 (pertinentes por dimensión, codificación ciega) ===')
R1 = J('linea1_ciego', 'codificacion_ciega.json')['registros']
CNT = J('linea1_ciego', 'rondaC_resultados_ciego.json')['conteos']
INC = dict(J('ronda2_resultados.json')['complemento_mcp']['incremento_revista'])
INC.update({'string theory landscape': 60, 'emergence of spacetime': 28, 'emergent spacetime': 37})
# Estrato A: semillas externas (total del estrato, muestra)
EST_A = {'seleccion_vacio': (470, 'r1c-n50'), 'metodologica': (70, 'r1-n20'), 'ontologica': (337, 'r1c-n50'),
         'metafisica': (183, 'r1c-n50'), 'epistemologica': (82, 'r1-n20'), 'representacional': (111, 'r1c-n50'),
         'formativa': (20, 'r1-n20')}
def tasa(f, clase):
    rs = [r for r in R1 if f(r)]
    return sum(r['clase'] == clase for r in rs), len(rs)
def estimar_l1(dim, clase='P'):
    Na, ra = EST_A[dim]; I = CNT[dim]['I_rev']; Nc = CNT[dim]['C_rev']; Nb = max(I - Nc - Na, 0)
    pa, na = tasa(lambda r: r['dimension'] == dim and r['ronda'] == ra, clase)
    pc, nc = tasa(lambda r: r['dimension'] == dim and r['ronda'] == 'rC-campo-n50', clase)
    cands = sorted({r['candidato'] for r in R1 if r['dimension'] == dim and r['ronda'] == 'r2-incremento'})
    num = den = lo = hi = 0.0
    for c in cands:
        p_, n_ = tasa(lambda r: r['dimension'] == dim and r.get('candidato') == c, clase)
        if p_ >= 1:
            w = wilson(p_, n_); num += INC[c] * p_ / n_; den += INC[c]; lo += INC[c] * w[0]; hi += INC[c] * w[1]
    tb, lob, hib = (num / den, lo / den, hi / den) if den else (0, 0, 0)
    wa, wc = wilson(pa, na), wilson(pc, nc)
    est = Na * pa / na + Nb * tb + (Nc * pc / nc if nc else 0)
    return est, Na * wa[0] + Nb * lob + Nc * wc[0], Na * wa[1] + Nb * hib + Nc * wc[1]
BASE_REV, BASE_TODOS = 26546, 55094
T3 = {  # Tabla 3 del artículo: (clase, estimado redondeado como se publica, IC, por mil)
 'seleccion_vacio': ('P', 880, [642, 1113], 33.2), 'ontologica_conceptual': ('C', 208, [143, 281], 7.8),
 'metodologica': ('P', 190, [87, 364], 7.2), 'ontologica': ('P', 140, [84, 212], 5.3),
 'epistemologica': ('P', 47, [28, 66], 1.8), 'metafisica': ('P', 40, [22, 70], 1.5),
 'formativa': ('P', 36, [17, 65], 1.4), 'representacional': ('P', 17, [5, 53], 0.6)}
for k, (cl, est_pub, ic_pub, pm_pub) in T3.items():
    e, lo, hi = estimar_l1(k.replace('_conceptual', ''), cl)
    comprobar(f'T3 {k}: estimado', round(e, 1), est_pub, tol=5)       # el artículo redondea («unos 880», «unos 190»)
    comprobar(f'T3 {k}: IC 95 %', [round(lo), round(hi)], ic_pub)
    comprobar(f'T3 {k}: por mil (del estimado publicado)', round(1000 * est_pub / BASE_REV, 1), pm_pub, tol=0.05)

print('\n=== Línea 1: cruces S∧U∧R y S∧T ===')
PC1 = J('linea1_ciego', 'pc1_ciego.json'); m20 = [r for r in PC1 if r['muestra'] == 'pc1_n20']
c = collections.Counter(('P' if r['clase'] == 'P' else 'parcial' if r.get('parcial') else r['clase']) for r in m20)
comprobar('S∧U∧R muestra de 20: problema / parcial / de paso / especulativo', [c['P'], c['parcial'], c['T'], c['N']], [2, 3, 10, 5])
comprobar('S∧U∧R pertinentes estimados (38 x P/20)', round(38 * c['P'] / 20), 4)
w = wilson(c['P'], 20); comprobar('S∧U∧R IC 95 %', [round(38 * w[0]), round(38 * w[1])], [1, 11])
top = [r for r in PC1 if r['muestra'] == 'top25_citados']
comprobar('S∧U∧R pertinentes entre los 25 más citados', sum(r['clase'] == 'P' for r in top), 2)
comprobar('S∧U∧R sobre S∧U (%)', round(100 * 38 / 1284, 1), 3.0)
T1 = J('linea1_ciego', 'toy', 'toy_codif_c1.json'); T2 = J('linea1_ciego', 'toy', 'toy_codif_c2.json'); NT = 247
ct = collections.Counter(r['clase'] for r in T1); n = len(T1)
for cl, pub, ic in (('U', 178, [144, 204]), ('P', 5, [1, 26])):
    w = wilson(ct[cl], n)
    comprobar(f'S∧T clase {cl}: estimado', round(NT * ct[cl] / n), pub)
    comprobar(f'S∧T clase {cl}: IC 95 %', [round(NT * w[0]), round(NT * w[1])], ic)
i1 = {r['id']: r for r in T1}
comprobar('S∧T acuerdo del segundo codificador', [sum(i1[r['id']]['clase'] == r['clase'] for r in T2), len(T2)], [9, 10])
comprobar('S∧T técnicos clasificados solo por título', [sum(r['clase'] == 'T' and r['solo_titulo'] for r in T1), ct['T']], [8, 13])

print('\n=== Línea 1: acuerdo entre codificadores ===')
por = collections.defaultdict(list)
for r in R1: por[(r['id'].split('/')[-1], r['dimension'])].append(r)
F4 = J('linea1_ciego', 'l1_fiabilidad_agente4.json')
pp = [(por[(f['id'], f['dimension'])][0], f) for f in F4]
comprobar('L1 ciego vs ciego: n', len(pp), 170)
comprobar('L1 alfa de clase', round(alfa([(a['clase'], b['clase']) for a, b in pp]), 2), 0.90)
mf = [(a, b) for a, b in pp if b['dimension'] == 'metafisica']
comprobar('L1 metafísica: n y alfa (P frente a no P)', [len(mf), round(alfa([(a['clase'] == 'P', b['clase'] == 'P') for a, b in mf]), 2)], [21, 0.65])
LR = J('linea1_ciego', 'lista_recodificacion_l1.json')
pc = [por[(l['id'], l['dimension'])][0] for l in LR]
comprobar('L1 primera clasificación (no ciega) vs ciega: alfa', round(alfa([(r['clase'], r['clase_claude']) for r in pc]), 2), 0.76)

print('\n=== Línea 1: Tabla de periodos y estatus de publicación ===')
SP = J('linea1_ciego', 'series_periodos_metodo.json'); base = SP['base']
TP = {'seleccion_vacio': [73.8, 69.6, 86.1, 1.2], 'ontologica': [14.4, 21.8, 31.9, 2.2], 'metodologica': [64.4, 81.7, 111.8, 1.7],
      'epistemologica': [2.0, 4.4, 6.0, 3.1], 'metafisica': [5.9, 10.6, 13.5, 2.3], 'formativa': [10.9, 9.0, 6.5, 0.6],
      'representacional': [14.5, 14.4, 15.2, 1.05]}
for d, pub in TP.items():
    pm = [round(1000 * SP[d][i + 1] / base[i], 1) for i in range(3)]
    cambio = (1000 * SP[d][3] / base[2]) / (1000 * SP[d][1] / base[0])
    comprobar(f'Periodos {d}: por mil y cambio', pm + [round(cambio, 2 if d == 'representacional' else 1)], pub)
TOT = J('linea1_ciego', 'final_series_lugares_ciego.json')['totales_revista_todos']
PCT = {'seleccion_vacio': 44, 'metafisica': 30, 'metodologica': 28, 'representacional': 28, 'formativa': 28, 'epistemologica': 18, 'ontologica': 17}
for d, pub in PCT.items(): comprobar(f'Estatus {d}: % en revista', round(100 * TOT[d][0] / TOT[d][1]), pub)
comprobar('Estatus corpus base: % en revista', round(100 * TOT['base'][0] / TOT['base'][1]), 48)

# ============================================================== LÍNEA 2
print('\n=== Línea 2: estimaciones por estrato (Tablas 4 y 5) ===')
REG = lambda *p: J('linea2', 'registro', *p)
M = REG('codificacion_l2_muestras_2026-10-30.json'); LM = REG('lista_muestras.json')
NTOT = {}
for l in LM:
    if 'ronda' not in l: NTOT[(l['item'], l['estrato'])] = l['total_revista']
G = collections.defaultdict(list)
for r in M: G[(r['item'], r['estrato'])].append(r)
S20 = REG('codif_sec20_2026-11-01.json')                 # la sección 20 se recodificó el 1 de noviembre
for es in ('S', 'BH'): G[('sec:20', es)] = [r for r in S20 if r['estrato'] == es]
def estrato(N, rs, censo=False):
    n = len(rs); Rr = sum(r['clase'] == 'R' for r in rs)
    if censo: return Rr, Rr, Rr
    w = wilson(Rr, n)
    return (round(N * Rr / n) if n else 0), round(N * w[0]), round(N * w[1])
def item(k):
    e = lo = hi = 0
    for es in ('S', 'BH'):
        if (k, es) in NTOT:
            a, b, c2 = estrato(NTOT[(k, es)], G[(k, es)]); e += a; lo += b; hi += c2
    return e, lo, hi
EST2 = {k: item(k) for k in sorted({k for k, _ in NTOT})}
# Geometría no conmutativa: se suma el incremento del candidato «noncommutative spacetime» (lote 6)
L6 = REG('codif_lote_6.json'); e, lo, hi = EST2['rel:gnc_F1']
for l in LM:
    if l.get('ronda') == 'verificacion_ciega_r1' and l['item'] == 'rel:gnc_F1':
        a, b, c2 = estrato(l['total_revista'], [r for r in L6 if r['item'] == 'rel:gnc_F1' and r['estrato'] == l['estrato']])
        e += a; lo += b; hi += c2
EST2['rel:gnc_F1'] = (e, lo, hi)
# Métodos que relacionan teorías: censo del conjunto C, sin el duplicado W4234532314
MT = REG('codif_metodos_teorias_2026-11-01.json')
censo = [r for r in MT if r['conjunto'] == 'C' and r['id'] != 'W4234532314']
EST2['rel:metodos_teorias'] = estrato(None, censo, censo=True)
T4 = {'rel:matrices_aleatorias': (815, [558, 998]), 'rel:automorfas_langlands': (297, [207, 358]), 'rel:gnc_F1': (213, [144, 268]),
      'rel:amplitudes_periodos': (136, [75, 207]), 'rel:zeta_L': (105, [69, 131]), 'rel:categorias_topos': (32, [20, 45]),
      'rel:primos': (28, [14, 46]), 'rel:metodos_teorias': (17, [17, 17]), 'rel:razon_aurea': (5, [2, 10]),
      'rel:separaciones': (46, [8, 215])}
for k, (est, ic) in T4.items():
    comprobar(f'T4 {k}: estimado', EST2[k][0], est); comprobar(f'T4 {k}: IC 95 %', list(EST2[k][1:]), ic)
# Tabla 5: se lee del propio artículo y se compara fila por fila
filas = re.findall(r"^(\d\d) & [^&]+ & ([\d\\,]+) & ([\d\\,]+) & (?:\$\\sim\$)?([\d\\,]+) & ([\d\\,]+--[\d\\,]+|---)\\\\", TEX, re.M)
num = lambda s: int(s.replace('\\,', ''))
malas = []
for sec, ns, nb, est, ic in filas:
    k = 'sec:' + sec; calc = EST2.get(k, (0, 0, 0))
    pub_ic = [0, 0] if ic == '---' else [num(x) for x in ic.split('--')]
    tot = [NTOT.get((k, 'S'), 0), NTOT.get((k, 'BH'), 0)]
    if not (calc[0] == num(est) and list(calc[1:]) == pub_ic and tot == [num(ns), num(nb)]):
        malas.append((sec, {'recalculado': [tot, calc], 'articulo': [[num(ns), num(nb)], num(est), pub_ic]}))
comprobar('T5 territorio: filas leídas del artículo', len(filas), 46)
comprobar('T5 territorio: filas que no coinciden', [m[0] for m in malas], [])
for m in malas: print('     ', m)
comprobar('T5 secciones con trabajos pertinentes', sum(1 for s, *_ , in filas if EST2.get('sec:' + s, (0,))[0] > 0), 43)

print('\n=== Línea 2: técnica o estructura, separaciones, circularidad ===')
z = [r for es in ('S', 'BH') for r in G[('rel:zeta_L', es)] if r['clase'] == 'R']
comprobar('PC4 zeta: uso como técnica / trabajos de la clase relación', [sum(norm(r['uso']) == 'tecnica' for r in z), len(z)], [19, 26])
# Clase relación: muestras de las relaciones y secciones (con la sección 20 recodificada), incremento de
# geometría no conmutativa (lote 6) y censo de métodos que relacionan teorías.
Rm = [r for rs in G.values() for r in rs if r['clase'] == 'R'] + [r for r in L6 if r['clase'] == 'R'] + [r for r in censo if r['clase'] == 'R']
comprobar('PC7 trabajos de la clase relación en las muestras y censos', len(Rm), 803)
comprobar('PC7 invocan una separación demostrada', sum(norm(r['separacion']) in ('si', 'sí') for r in Rm), 4)
comprobar('PC8 plantean la circularidad', sum(norm(r['circularidad']) in ('si', 'sí') for r in Rm), 0)

print('\n=== Línea 2: acuerdo entre codificadores ===')
F5 = REG('fiabilidad_agente5.json'); RS = REG('recod_S_A.json') + REG('recod_S_B.json'); Sidx = {r['indice']: r for r in RS}
pp = [((M[f['pos']] if f['origen'] == 'muestras' else Sidx[f['pos']]), f) for f in F5]
amb = [(a, b) for a, b in pp if a['clase'] == b['clase'] == 'R']
comprobar('L2 n de la submuestra', len(pp), 417)
comprobar('L2 alfa de clase', round(alfa([(a['clase'], b['clase']) for a, b in pp]), 2), 0.75)
comprobar('L2 alfa técnica o estructura', round(alfa([(a['uso'], b['uso']) for a, b in amb]), 2), 0.69)
comprobar('L2 alfa de lado', round(alfa([(a['lados'], b['lados']) for a, b in amb]), 2), 0.58)
C1 = J('linea2', 'codificacion_l2.json')['registros']; LS = REG('lista_recodificacion_S.json')
ci = {(r['relacion'], r['id'], r['ronda']): r for r in C1}
pp = [(ci[(l['item'].replace('rel:', ''), l['id'], l['ronda'])], Sidx[l['indice']]) for l in LS]
comprobar('L2 primera clasificación (no ciega) vs ciega: n y alfa', [len(pp), round(alfa([(a['clase'], b['clase']) for a, b in pp]), 2)], [500, 0.61])
C2 = REG('fiabilidad_2026-11-01_codificador2.json'); idx = {}
for r in MT + S20 + REG('codif_metodos_incremento_ms_2026-11-01.json'): idx.setdefault(r['id'], r)
pp = [(idx[c['id']], c) for c in C2]; amb = [(a, b) for a, b in pp if a['clase'] == b['clase'] == 'R']
comprobar('L2 métodos y sección 20 (1 nov): n, alfa de pertinencia', [len(pp), round(alfa([(a['clase'] == 'R', b['clase'] == 'R') for a, b in pp]), 2)], [18, 1.0])
comprobar('L2 métodos y sección 20 (1 nov): n y alfa de técnica o estructura', [len(amb), round(alfa([(a['uso'], b['uso']) for a, b in amb]), 2)], [9, 0.15])

json.dump(OUT, open(os.path.join(D, 'reproduccion_estimaciones.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"\n{len(OUT) - len(FALLOS)} de {len(OUT)} cifras coinciden con el artículo.")
if FALLOS:
    print('No coinciden:'); [print('  -', f) for f in FALLOS]
sys.exit(1 if FALLOS else 0)
