#!/usr/bin/env python3
"""Client per il plugin rbr-bridge-sito e per la REST di WordPress (metodo di Leo Franco).

File .env del cliente (chmod 600, MAI in un repository), valori tra virgolette:
    BASE_URL="https://www.sitocliente.it"      esatto come site_url: con/senza www sbagliato i POST diventano GET
    WP_USER="utente"
    WP_APP_PASSWORD="xxxx xxxx xxxx xxxx"      password per le applicazioni
    RBR_TOKEN=""                               alternativa: Strumenti → RBR Bridge

    python3 wp_bridge.py cliente.env GET /rbr-bridge/v1/status
    python3 wp_bridge.py cliente.env POST /rbr-bridge/v1/cache/purge '{}'
"""
import base64, json, ssl, sys, urllib.error, urllib.request

try:
    import certifi  # il Python di python.org su macOS non trova i certificati di sistema
    CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    CTX = ssl.create_default_context()


class _NienteRedirect(urllib.request.HTTPRedirectHandler):
    """Un 301 trasformerebbe il POST in GET: sembra riuscito ma non salva niente. Meglio fermarsi."""
    def redirect_request(self, *a, **k):
        return None


def leggi_env(path):
    cfg = {}
    for riga in open(path, encoding='utf-8'):
        riga = riga.strip()
        if riga and not riga.startswith('#') and '=' in riga:
            k, _, v = riga.partition('=')
            cfg[k.strip()] = v.strip().strip('"').strip("'")
    return cfg


class WP:
    def __init__(self, env):
        c = leggi_env(env)
        self.base = c['BASE_URL'].rstrip('/')
        if not self.base.startswith('https://') and not self.base.startswith(('http://127.0.0.1', 'http://localhost')):
            sys.exit('BASE_URL deve essere https://')
        self.h = {'User-Agent': 'Mozilla/5.0 RBR-sito'}  # senza, alcuni hosting lasciano appesa la chiamata
        if c.get('RBR_TOKEN'):
            self.h['X-RBR-Token'] = c['RBR_TOKEN']
        else:
            self.h['Authorization'] = 'Basic ' + base64.b64encode(f"{c['WP_USER']}:{c['WP_APP_PASSWORD']}".encode()).decode()
        self.apri = urllib.request.build_opener(_NienteRedirect, urllib.request.HTTPSHandler(context=CTX)).open

    def call(self, path, metodo='GET', body=None, timeout=90):
        h, dati = dict(self.h), None
        if body is not None:
            dati, h['Content-Type'] = json.dumps(body).encode(), 'application/json'
        req = urllib.request.Request(self.base + '/wp-json' + path, data=dati, method=metodo, headers=h)
        try:
            with self.apri(req, timeout=timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 307, 308):
                sys.exit(f'Redirect verso {e.headers.get("Location")}: correggi BASE_URL (www / https).')
            sys.exit(f'Errore {e.code} su {metodo} {path}: {e.read().decode(errors="replace")[:600]}')

    def bridge(self, path, metodo='GET', body=None):
        return self.call('/rbr-bridge/v1' + path, metodo, body)


if __name__ == '__main__':
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    r = WP(sys.argv[1]).call(sys.argv[3], sys.argv[2].upper(), json.loads(sys.argv[4]) if len(sys.argv) > 4 else None)
    print(json.dumps(r, indent=1, ensure_ascii=False)[:4000])
