#!/usr/bin/env python3
"""src.html → src_en.html con le traduzioni SCRITTE in un dizionario. Si modifica sempre l'italiano, poi si rigenera.

    python3 traduci_en.py src.html en.json src_en.html      en.json: {"frase italiana": "English sentence"}

Sostituisce solo nodi di testo interi (>testo<) e attributi alt/aria-label/title/placeholder interi: con le
sottostringhe «Prenota» romperebbe «Prenota a Trento». I decimali 9,50 → 9.50 cambiano solo nel testo (in CSS e SVG
le virgole servono); i numeri con migliaia vanno scritti senza separatore. <style>, <script> e <svg> non si toccano:
le frasi dentro il JavaScript (mesi, messaggi) vanno tradotte a mano. Stampa ciò che resta da tradurre.
"""
import json, re, sys
if len(sys.argv) < 4:
    sys.exit(__doc__)
s = open(sys.argv[1], encoding='utf-8').read()
T = json.load(open(sys.argv[2], encoding='utf-8'))
usate, mancano = set(), []


def tr(t):
    k = re.sub(r'\s+', ' ', t).strip()
    if not k or k.startswith('[rbr_modulo'):
        return t
    if k in T:
        usate.add(k)
        return t[:len(t) - len(t.lstrip())] + T[k] + t[len(t.rstrip()):]
    if re.search(r'[A-Za-zÀ-ÿ]{2}', k):
        mancano.append(k)
    return re.sub(r'(?<!\d)(\d+),(\d{1,2})(?!\d)', r'\1.\2', t)


def attr(m):
    k = m.group(2)
    if k in T:
        usate.add(k); return f'{m.group(1)}"{T[k]}"'
    if k.strip():
        mancano.append(k)
    return m.group(0)


out, salta = [], None
for p in re.split(r'(<!--.*?-->|<[^>]+>)', s, flags=re.S):
    if p.startswith('<'):
        tag = re.match(r'</?\s*([a-zA-Z0-9]+)', p)
        nome = tag.group(1).lower() if tag else ''
        if salta:
            if p.startswith('</') and nome == salta:
                salta = None
        elif nome in ('style', 'script', 'svg') and not p.startswith('</') and not p.endswith('/>'):
            salta = nome
        elif nome:
            p = re.sub(r'(\s(?:alt|aria-label|title|placeholder)=)"([^"]*)"', attr, p)
        out.append(p)
    else:
        out.append(p if salta else tr(p))
open(sys.argv[3], 'w', encoding='utf-8').write(''.join(out))
for t, l in (('Senza traduzione', sorted(set(mancano))), ('Nel dizionario ma non nella pagina', sorted(set(T) - usate))):
    if l:
        print(f'{t} ({len(l)}):', *l, sep='\n  ')
