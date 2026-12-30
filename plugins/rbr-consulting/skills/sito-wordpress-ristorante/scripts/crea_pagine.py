#!/usr/bin/env python3
"""Prepara un WordPress NUOVO per la pagina intera: template senza header/footer del tema, pagine IT ed EN, home.

    python3 crea_pagine.py cliente.env "Nome Locale" [--en] [--icona logo-chiaro.png]

Si ferma se il sito ha già una home statica o se è visibile ai motori di ricerca: è pensato per un sito nuovo,
con «in costruzione» acceso. Scrive pagine.json {"it": ID, "en": ID} accanto al file .env.
Tema a blocchi → template «pagina-intera»; Elementor → «elementor_canvas»; altro tema classico → si ferma.
"""
import argparse, base64, io, json, os, sys
from wp_bridge import WP

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('env'); a.add_argument('nome'); a.add_argument('--en', action='store_true'); a.add_argument('--icona')
a = a.parse_args()
wp = WP(a.env)
st = wp.bridge('/status')
if st['front_page_id'] and st['show_on_front'] == 'page':
    sys.exit(f"Il sito ha già una home (pagina {st['front_page_id']}): non la tocco.")
if st['visibile_ai_motori']:
    sys.exit('Il sito è visibile ai motori di ricerca: accendi prima «in costruzione» e «Scoraggia i motori di ricerca».')
if st['elementor_active']:
    tpl = 'elementor_canvas'
elif st['block_theme']:
    # st['tema'] è lo slug vero (twentytwentyfive): ricavarlo dal nome crea il template su un tema inesistente
    wp.call('/wp/v2/templates', 'POST', {'slug': 'pagina-intera', 'theme': st['tema'], 'title': 'Pagina intera',
            'content': '<!-- wp:post-content {"layout":{"type":"default"}} /-->'})
    tpl = 'pagina-intera'
else:
    sys.exit('Tema classico senza Elementor: serve un tema a blocchi.')
ids = {}
for lang, slug, titolo in (('it', 'home', a.nome), ('en', 'en', a.nome + ' – English')):
    if lang == 'it' or a.en:
        r = wp.call('/wp/v2/pages', 'POST', {'title': titolo, 'slug': slug, 'status': 'publish', 'template': tpl, 'content': ''})
        ids[lang] = r['id']
        print(lang, r['id'], r['link'])
json.dump(ids, open(os.path.join(os.path.dirname(os.path.abspath(a.env)), 'pagine.json'), 'w'))
wp.call('/wp/v2/settings', 'POST', {'show_on_front': 'page', 'page_on_front': ids['it'], 'title': a.nome, 'timezone': 'Europe/Rome'})
for p in wp.call('/wp/v2/pages?slug=sample-page,pagina-di-esempio&_fields=id'):  # sennò finisce nella sitemap
    wp.call(f"/wp/v2/pages/{p['id']}", 'POST', {'status': 'draft'})
if a.icona:  # quadrato 512 px: un logo rettangolare verrebbe tagliato
    from PIL import Image
    lg = Image.open(a.icona).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((440, 440))
    q = Image.new('RGB', (512, 512), (31, 26, 22)); q.paste(lg, ((512 - lg.width) // 2, (512 - lg.height) // 2), lg)
    b = io.BytesIO(); q.save(b, 'PNG', optimize=True)
    r = wp.bridge('/media', 'POST', {'file_base64': base64.b64encode(b.getvalue()).decode(), 'filename': 'icona-sito.png', 'alt': a.nome})
    wp.call('/wp/v2/settings', 'POST', {'site_icon': r['id']})
    print('icona', r['id'])
