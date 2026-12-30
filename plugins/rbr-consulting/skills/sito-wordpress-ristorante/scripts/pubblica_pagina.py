#!/usr/bin/env python3
"""Pubblica una pagina HTML intera (HTML+CSS+JS) col plugin rbr-bridge-sito, poi la riscarica e la controlla.

    python3 pubblica_pagina.py cliente.env src.html ID_PAGINA [media.json]

- {{nome-foto}} → URL di media.json; toglie <title> e description in testa (si impostano con /seo/{id})
- prima di sovrascrivere salva la versione online in backup-<ID>-<ora>.html
- controlla ogni <script> con node, sul sorgente e sulla pagina pubblicata: uno script rotto spegne menu e moduli
- avvisa se resta un modulo che non è [rbr_modulo …]: i contatti devono arrivare nel GHL del cliente
"""
import json, os, re, shutil, subprocess, sys, tempfile, time, urllib.request
if len(sys.argv) < 4:
    sys.exit(__doc__)
from wp_bridge import CTX, WP


def controlla_js(html, dove):
    if not shutil.which('node'):
        print('⚠️ node non installato: script non controllati'); return
    for i, js in enumerate(re.findall(r'<script>(.*?)</script>', html, re.S)):
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as t:
            t.write(js)
        r = subprocess.run(['node', '--check', t.name], capture_output=True, text=True)
        os.unlink(t.name)
        if r.returncode:
            sys.exit(f'❌ {dove}: script {i} con errori\n{r.stderr[:800]}')


env, src, pid = sys.argv[1], sys.argv[2], int(sys.argv[3])
s = open(src, encoding='utf-8').read()
for k, v in (json.load(open(sys.argv[4], encoding='utf-8')) if len(sys.argv) > 4 else {}).items():
    s = s.replace('{{' + k + '}}', v['url'])
resto = sorted(set(re.findall(r'\{\{([\w-]+)\}\}', s)))
if resto:
    sys.exit('Segnaposto senza valore: ' + ', '.join(resto))
s = re.sub(r'\A\s*<title>.*?</title>\s*', '', s, flags=re.S)
s = re.sub(r'\A\s*<meta name="description"[^>]*>\s*', '', s, flags=re.S)
if re.search(r'<form\b', s):
    print('⚠️ c\'è un <form> scritto a mano: usa [rbr_modulo tipo="…"], sennò il contatto non arriva nel GHL del cliente')
if re.search(r'href="[^"]*\.pdf', s):
    print('⚠️ c\'è un link a un PDF: il PDF del menu non si mette online')
controlla_js(s, 'sorgente')
wp = WP(env)
prima = wp.bridge(f'/raw/{pid}')
if prima['enabled']:
    nome = f'backup-{pid}-{time.strftime("%Y%m%d-%H%M%S")}.html'
    open(nome, 'w', encoding='utf-8').write(prima['html'])
    print('versione precedente salvata in', nome)
print(wp.bridge(f'/raw/{pid}', 'POST', {'html': s}))
# indirizzo SENZA parametri (?v=… salta la cache) e con lo user-agent completo di un browser vero
url = wp.call(f'/wp/v2/pages/{pid}?_fields=link')['link']
ua = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
try:
    pub = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': ua}), context=CTX, timeout=60).read().decode('utf-8', 'replace')
except Exception as e:
    sys.exit(f'🟡 Salvata, ma {url} non si legge da fuori ({e}): se è «in costruzione» controlla dal link di anteprima.')
controlla_js(pub, 'pagina pubblicata')
corpo = re.sub(r'\[rbr_modulo\b[^\]]*\]', '\0', s).split('\0')
print('✅ online e identica al sorgente:' if all(c in pub for c in corpo) else '⚠️ online ma DIVERSA dal sorgente (cache o plugin che riscrive):', url)
