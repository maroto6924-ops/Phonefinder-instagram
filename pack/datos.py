"""Lee los telefonos publicados en phonefinder.es (lectura publica).
 python datos.py --horas 26                   lista los telefonos publicados en las ultimas 26 horas (revision diaria)
 python datos.py --desde 2026-12-24           lista los publicados desde ese dia
 python datos.py --desde 2026-12-24 --bajar D ademas guarda en D las fichas (fichas.json) y todas las fotos (orig/)"""
import argparse, base64, datetime as dt, json, os, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
B = 'https://firestore.googleapis.com/v1/projects/telefinder-ea033/databases/(default)/documents/'
CAMPOS = 'nombre marca anio datacion pais tipo materiales estado resumen historia funcionamiento venta creado archivado'.split()

def get(r):
    for i in range(3):
        try:
            with urllib.request.urlopen(B + r, timeout=60) as x: return json.load(x)
        except Exception:
            if i == 2: raise

def val(v):
    if not v: return None
    k, x = next(iter(v.items()))
    if k == 'arrayValue': return [val(i) for i in x.get('values', [])]
    if k == 'mapValue': return {a: val(b) for a, b in x.get('fields', {}).items()}
    return int(x) if k == 'integerValue' else x

def fichas():
    out, t = [], ''
    while True:
        r = get('museo_telefonos?pageSize=300' + ''.join('&mask.fieldPaths=' + c for c in CAMPOS) + ('&pageToken=' + urllib.parse.quote(t) if t else ''))
        for d in r.get('documents', []):
            f = {k: val(v) for k, v in d.get('fields', {}).items()}; f['id'] = d['name'].split('/')[-1]
            f['alta'] = dt.datetime.fromtimestamp(f['creado'] / 1000, dt.timezone.utc) if f.get('creado') else dt.datetime.fromisoformat(d['createTime'][:19] + '+00:00')
            if not f.get('archivado'): out.append(f)
        t = r.get('nextPageToken')
        if not t: return sorted(out, key=lambda f: f['alta'])

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--horas', type=float); a.add_argument('--desde'); a.add_argument('--bajar'); a = a.parse_args()
    F = fichas(); assert F, 'La web no ha devuelto ningun telefono'
    lim = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=a.horas) if a.horas else dt.datetime.fromisoformat((a.desde or '2000-01-01') + 'T00:00:00+00:00')
    N = [f for f in F if f['alta'] >= lim]
    print(f'{len(F)} telefonos en la web, {len(N)} nuevos')
    for f in N: print('NUEVO', f['alta'].date(), f['id'], '|', f['nombre'], '|', f.get('datacion') or f.get('anio'))
    if a.bajar:
        def una(j):
            i, n, p = j; r = f'{a.bajar}/orig/{i}/{n}.jpg'
            if os.path.exists(r): return
            os.makedirs(os.path.dirname(r), exist_ok=True)
            with open(r, 'wb') as h: h.write(base64.b64decode(val(get('museo_fotos/' + urllib.parse.quote(p))['fields']['full']).split(',', 1)[1]))
        T = []
        for f in F:
            d = get('museo_telefonos/' + f['id'] + '?mask.fieldPaths=fotos'); f['fotos'] = len(val(d.get('fields', {}).get('fotos')) or [])
            T += [(f['id'], n, p['id']) for n, p in enumerate(val(d.get('fields', {}).get('fotos')) or [], 1)]
            f['alta'] = str(f['alta'].date())
        with ThreadPoolExecutor(8) as ex: list(ex.map(una, T))
        json.dump(F, open(a.bajar + '/fichas.json', 'w'), ensure_ascii=False, indent=1); print(len(T), 'fotos en', a.bajar)
