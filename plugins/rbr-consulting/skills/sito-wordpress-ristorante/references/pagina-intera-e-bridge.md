# Pagina intera col bridge — l'alternativa tecnica al tema a blocchi

(contributo di Leo Franco, 04/11/2026; codice ridotto, irrobustito e provato in WordPress Playground il 30/12/2026:
⚠️ al primo sito vero annota qui l'esito)

## Quando sì e quando no
La strada normale resta il **tema a blocchi** (`tema-a-blocchi.md`): il cliente cambia testi e foto da solo.
La pagina intera (un solo file HTML+CSS+JS) conviene per un one-page da mettere online in fretta, con grafica già
approvata come bozza e modifiche che farà sempre il consulente. **Dillo al cliente prima**: dall'editor di WordPress
quella pagina non si modifica. Non usarla con un sito che ha già un plugin SEO attivo senza decidere chi scrive title e
description (escono doppi).

## Cosa c'è nella skill
| File | Cosa fa |
|---|---|
| `assets/rbr-bridge-sito.zip` | plugin 1.5.0: pagina intera, foto, SEO, svuota cache. Solo amministratori, nessuna rotta pubblica |
| `scripts/wp_bridge.py` | client REST (password per applicazioni o token); si ferma sui redirect www/https |
| `scripts/crea_pagine.py` | sito NUOVO: template senza header/footer, pagine IT/EN, home, icona 512 px. Si rifiuta se c'è già una home |
| `scripts/carica_foto.py` | foto in WebP max 1600 px con trasparenza e testo alternativo → `media.json` |
| `scripts/traduci_en.py` | genera l'inglese da un dizionario di frasi scritte |
| `scripts/pubblica_pagina.py` | backup, pubblica, riscarica e controlla gli script |

Il bridge 1.4.0 di Leo (già su alcuni siti) ha le stesse rotte ma non è nel plugin: lasciava a un utente «autore» il
modo di pubblicare codice, cancellava qualsiasi contenuto dalla rotta dei menu e aveva un modulo pubblico che mandava
solo una mail. **I due non vanno attivi insieme**; passando da 1.4.0 a 1.5.0 le pagine grezze e la SEO vanno ripubblicate.

## Procedura
1. *Plugin → Carica* `rbr-moduli.zip` e `rbr-bridge-sito.zip`; permalink «Nome articolo» (serve per `/en/`).
2. *Utenti → Profilo → Password per le applicazioni*. Se l'accesso dà 401 (hosting nginx/Plesk che toglie
   l'header) → *Strumenti → RBR Bridge → Genera token* (scade dopo 30 giorni). Le credenziali stanno in un `.env` sul
   computer (`chmod 600`), mai in chat né nel repository. A lavoro finito si revocano.
3. `python3 scripts/wp_bridge.py cliente.env GET /rbr-bridge/v1/status`. `BASE_URL` deve essere uguale a `site_url`,
   www compreso: con un redirect 301 il POST diventa GET, sembra riuscito e non salva niente.
4. «In costruzione» e «Scoraggia i motori di ricerca» accesi, poi
   `python3 scripts/crea_pagine.py cliente.env "Nome Locale" --en --icona logo-chiaro.png`.
5. `python3 scripts/carica_foto.py cliente.env foto/ media.json alt.json` (nomi file parlanti).
6. Un solo `src.html` con i segnaposto `{{nome-foto}}`: da lì escono la bozza da far approvare e la versione online.
   Mai due file da tenere allineati a mano. Il nastro «BOZZA» si toglie prima di pubblicare.
7. **Moduli**: nel punto giusto scrivi `[rbr_modulo tipo="prenotazione"]` (o `evento`, `contatto`, `novita`): il
   plugin lo esegue e il contatto arriva nel **GHL del cliente**. Mai un `<form>` scritto a mano.
8. `python3 scripts/pubblica_pagina.py cliente.env src.html <ID> media.json`.
9. Inglese: `python3 scripts/traduci_en.py src.html en.json src_en.html`, poi pubblica sulla pagina EN. Si modifica
   sempre l'italiano e si rigenera. Le frasi dentro il JavaScript (mesi, messaggi) si traducono a mano.
10. SEO, IT e EN: `POST /rbr-bridge/v1/seo/<ID>` con `title`, `description`, `og_image`, `og_locale`, `lang`
    (`it-IT` / `en-GB`: con `en` anche i moduli escono in inglese), `hreflang` `{it, en, x-default}`, `jsonld`. Formula del
    title → `seo-local-ristorante` §2. Qui l'inglese è una pagina vera `/en/`: TranslatePress non serve.

## Regole di costruzione della pagina
- Azzera i margini del tema: `.wp-site-blocks{padding:0}` e
  `.wp-site-blocks>*,.entry-content>*,.is-layout-flow>*{margin-block:0!important}` (sennò fasce vuote sopra e sotto la nav).
- `img{height:auto}`, altrimenti l'attributo `height` stira le foto. Font caricati dal sito; se non è possibile,
  fonts.bunny.net (server UE), mai Google Fonts.
- `section{scroll-margin-top:<altezza nav>}`, `scroll-margin-top:120px` sui campi: la barra fissa non copre titoli e campi.
- Pop-up e parti nascoste: immagini con `loading="eager"`.
- Selettore lingua aggiunto dopo: occupa circa 125 px. Misura la nav nelle due lingue appena sopra il punto in cui
  compare l'hamburger.
- Bollini («novità», «piccante») all'inizio della descrizione, non nel nome del piatto: a 360 px coprono il prezzo.
- Icona dei cookie iubenda sopra la barra mobile: `html body .iubenda-tp-btn[data-tp-float]:not(#x){bottom:84px!important}`.
- **Sito Elementor esistente**: il kit globale vince sugli stili della pagina anche col template Canvas. Avvolgi tutto
  in `<div id="rbr">` e metti `#rbr` davanti a ogni selettore; togli prima i commenti davanti a `@media`, sennò il
  browser scarta il blocco.
- Ottimizzatori che trasformano gli accenti in entità anche dentro gli script: nelle stringhe JS usa gli escape
  `\u00ec`, `\u20ac`.

## Prima di correggere una pagina già online
Leggi `GET /raw/<ID>` e confrontala col tuo `src.html`: il file sul computer può essere rimasto indietro. Lo script
salva comunque la versione precedente in `backup-<ID>-<ora>.html`.
