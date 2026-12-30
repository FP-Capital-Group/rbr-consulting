#!/usr/bin/env python3
"""Ottimizza le foto del cliente (WebP, lato lungo max 1600 px, trasparenza conservata) e le carica nei Media.

    python3 carica_foto.py cliente.env cartella_foto media.json [alt.json]

alt.json: {"nome-file-senza-estensione": "testo alternativo"}. Scrive media.json {"nome": {"id", "url"}}:
nella pagina si usa {{nome}}. Le foto già in media.json non si ricaricano. Nomi file parlanti (SEO).
Serve Pillow.
"""
import base64, io, json, os, sys
if len(sys.argv) < 4:
    sys.exit(__doc__)
from PIL import Image, ImageOps
from wp_bridge import WP

env, cartella, out = sys.argv[1:4]
alts = json.load(open(sys.argv[4], encoding='utf-8')) if len(sys.argv) > 4 else {}
media = json.load(open(out, encoding='utf-8')) if os.path.exists(out) else {}
wp = WP(env)
for f in sorted(os.listdir(cartella)):
    nome, ext = os.path.splitext(f)
    if ext.lower() not in ('.jpg', '.jpeg', '.png', '.webp') or nome in media:
        continue
    im = ImageOps.exif_transpose(Image.open(os.path.join(cartella, f)))
    trasparente = im.mode in ('RGBA', 'LA') or 'transparency' in im.info
    im = im.convert('RGBA' if trasparente else 'RGB')
    im.thumbnail((1600, 1600))
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=78, method=6)
    if nome not in alts:
        print('⚠️ manca il testo alternativo:', nome)
    r = wp.bridge('/media', 'POST', {'file_base64': base64.b64encode(buf.getvalue()).decode(), 'filename': nome + '.webp', 'alt': alts.get(nome, '')})
    media[nome] = {'id': r['id'], 'url': r['url']}
    print(r['id'], r['url'], len(buf.getvalue()) // 1024, 'KB')
    json.dump(media, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(out, len(media), 'foto')
