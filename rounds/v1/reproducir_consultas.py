#!/usr/bin/env python3
"""Reproduce las consultas a OpenAlex del artículo «Representación y representado
en la física matemática» y compara los totales con el registro original.

Uso:
    python3 reproducir_consultas.py consultas_openalex_2026-10-29.json [--api-key CLAVE] [--salida nuevo.json]

Para cada consulta del registro:
  - vuelve a pedir la misma URL a la API de OpenAlex (con api_key si se da);
  - guarda el total actual y, en las muestras, los registros devueltos;
  - informa la diferencia con el total original.

El índice de OpenAlex cambia con el tiempo: un conteo es una instantánea fechada.
Diferencias pequeñas son esperables; diferencias grandes deben investigarse.
Solo usa la biblioteca estándar.
"""
import argparse
import json
import time
import urllib.parse
import urllib.request
from datetime import date


def pedir(url, api_key=None, reintentos=3):
    if api_key:
        sep = "&" if "?" in url else "?"
        url = f"{url}{sep}api_key={urllib.parse.quote(api_key)}"
    for i in range(reintentos):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # red, límite de tasa
            if i == reintentos - 1:
                raise
            time.sleep(2 * (i + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("registro")
    ap.add_argument("--api-key")
    ap.add_argument("--salida", default=f"consultas_openalex_{date.today()}.json")
    a = ap.parse_args()

    reg = json.load(open(a.registro, encoding="utf-8"))
    nuevo = {"fuente": reg["fuente"], "fecha": str(date.today()),
             "campo": reg["campo"], "registro_original": reg["fecha"], "consultas": []}
    for c in reg["consultas"]:
        d = pedir(c["url"], a.api_key)
        meta = d.get("meta", {})
        total = meta.get("count")
        fila = dict(c, total_original=c["total"], total=total)
        if c["tipo"] != "conteo":
            fila["registros"] = d.get("results") or d.get("group_by")
        if c["tipo"] == "conteo" and c["total"]:
            dif = (total - c["total"]) / c["total"] * 100
            fila["diferencia_pct"] = round(dif, 1)
            print(f"{c['total']:>8} -> {total:>8} ({dif:+.1f} %)  {c['cadena'][:80]}")
        nuevo["consultas"].append(fila)
        time.sleep(0.2)
    json.dump(nuevo, open(a.salida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Guardado en", a.salida)


if __name__ == "__main__":
    main()
