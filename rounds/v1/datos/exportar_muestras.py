import json, os
D = os.path.dirname(os.path.abspath(__file__))

def texto(inv):
    if not inv:
        return ""
    pos = []
    for w, ps in inv.items():
        for p in ps:
            pos.append((p, w))
    return " ".join(w for _, w in sorted(pos))

def filas():
    r1 = json.load(open(os.path.join(D, "ronda1_resultados.json")))
    for c in r1["consultas"]:
        e = c.get("etiqueta", "")
        if e.endswith("|muestra") and e.split("|")[1] != "formativa" and c.get("registros"):
            yield e.split("|")[1], c["registros"]
    r1b = json.load(open(os.path.join(D, "ronda1b_resultados.json")))
    for c in r1b["consultas"]:
        if c.get("etiqueta") == "r1|formativa|muestra":
            yield "formativa", c["registros"]

out = []
for dim, regs in filas():
    out.append(f"\n===== {dim} ({len(regs)}) =====\n")
    for r in regs:
        src = ((r.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        ab = texto(r.get("abstract_inverted_index"))[:1200]
        out.append(f"id: {r['id']}\nyear: {r.get('publication_year')}\nsource: {src}\ntitle: {r.get('title')}\nabstract: {ab}\n")
open(os.path.join(D, "muestras_r1.txt"), "w").write("\n".join(out))
