"""Parse TinyFish fetch_content outputs and merge into ronda1_resultados.json.
Usage: python3 parsear_tinyfish.py <tinyfish_result_file> [...]
Strips any api_key param from URLs; matches to input queries by URL."""
import json, re, sys, os
from urllib.parse import urlsplit, parse_qsl, urlencode, urlunsplit, unquote

D = os.path.dirname(os.path.abspath(__file__))
RONDA = os.environ.get('RONDA', 'ronda1')  # e.g. RONDA=ronda1b
INP = os.path.join(D, RONDA + '_consultas.json')
OUT = os.path.join(D, RONDA + '_resultados.json')

def norm(u):
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query, keep_blank_values=True) if k != 'api_key']
    return (s.netloc, s.path, tuple(sorted(q)))

def load_out():
    if os.path.exists(OUT):
        return json.load(open(OUT))
    c = json.load(open(INP))['consultas']
    return {"fecha": "2026-10-30", "fuente": "API de OpenAlex (con clave)", "ronda": 1,
            "consultas": [dict(x) for x in c]}

def clean(t):
    if isinstance(t, dict):  # format=json: document tree with a code child
        t = ''.join(c.get('text', '') for c in t.get('children', []))
    t = t.strip()
    t = re.sub(r'^```[a-zA-Z]*\s*', '', t)
    t = re.sub(r'\s*```$', '', t)
    t = t.replace('\\_', '_')
    # undo markdown escapes that are not valid JSON escapes (e.g. \* \' \[ \#)
    return re.sub(r'(?<!\\)((?:\\\\)*)\\([^"\\/bfnrtu])', r'\1\2', t)

def parse_results(raw):
    d = json.loads(raw)
    if isinstance(d, list):  # MCP content wrapper
        d = json.loads(d[0]['text']) if d and 'text' in d[0] else d
    return d.get('results', []), d.get('errors', [])

def main(paths):
    out = load_out()
    idx = {norm(c['url']): c for c in out['consultas']}
    for p in paths:
        res, errs = parse_results(open(p).read())
        for r in res:
            c = idx.get(norm(r['url']))
            if c is None:
                print('NO MATCH', r['url'].split('&api_key')[0]); continue
            try:
                j = json.loads(clean(r['text']))
            except Exception as e:
                c['error'] = 'parse: %s' % e; continue
            c.pop('error', None)
            c['total'] = j['meta']['count']
            if 'group_by' in c['url']:
                c['grupos'] = [{'key': g['key'], 'count': g['count']} for g in j.get('group_by', [])]
            if 'sample' in c['url']:
                c['registros'] = j.get('results', [])
            elif c['etiqueta'].startswith('intensiva'):
                c['registros'] = j.get('results', [])[:1]
        for e in errs:
            c = idx.get(norm(e.get('url', '')))
            if c is not None and 'total' not in c:
                c['error'] = str(e.get('error', e))[:300].replace('api_key', 'k')
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
    done = sum('total' in c for c in out['consultas'])
    print('done', done, 'of', len(out['consultas']))

def from_transcript(jsonl, tmpdir):
    """Extract inline fetch_content tool results from a session .jsonl transcript."""
    paths = []
    for n, l in enumerate(open(jsonl)):
        m = json.loads(l).get('message', {})
        c = m.get('content') if isinstance(m, dict) else None
        if not isinstance(c, list): continue
        for x in c:
            if x.get('type') != 'tool_result' or not isinstance(x.get('content'), list): continue
            for t in x['content']:
                s = t.get('text', '')
                if s.lstrip().startswith('{') and '"results"' in s and 'api.openalex' in s:
                    p = os.path.join(tmpdir, 'tr_%d.json' % n); open(p, 'w').write(s); paths.append(p)
    return paths

def attach_abstracts(etiqueta, paths):
    """Attach abstract_inverted_index from /works/<id> fetches to the records of row `etiqueta`."""
    out = load_out()
    row = next(c for c in out['consultas'] if c['etiqueta'] == etiqueta)
    got = {}
    for p in paths:
        res, errs = parse_results(open(p).read())
        for r in res:
            wid = urlsplit(r['url']).path.rsplit('/', 1)[-1]
            try:
                got[wid] = json.loads(clean(r['text'])).get('abstract_inverted_index')
            except Exception as e:
                got.setdefault(wid, None); print('BROKEN', wid, str(e)[:80])
    fails = []
    for rec in row['registros']:
        wid = rec['id'].rsplit('/', 1)[-1]
        if wid not in got:
            fails.append(wid)
        rec['abstract_inverted_index'] = got.get(wid)
    row['abstracts_nota'] = {'recuperados': sum(1 for r in row['registros'] if r['abstract_inverted_index']),
                             'sin_abstract_en_openalex_o_fallo': [r['id'].rsplit('/',1)[-1] for r in row['registros'] if not r['abstract_inverted_index']],
                             'fetch_roto': [w for w in got if got[w] is None and w in fails] + fails}
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
    print(row['abstracts_nota'])

if __name__ == '__main__':
    if sys.argv[1] == '--abstracts':
        attach_abstracts(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == '--transcript':
        main(from_transcript(sys.argv[2], sys.argv[3]))
    else:
        main(sys.argv[1:])
