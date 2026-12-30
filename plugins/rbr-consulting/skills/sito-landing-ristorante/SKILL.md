---
name: sito-landing-ristorante
description: >-
  Landing page di una promo o campagna di un ristorante (offerta → modulo nel GHL del cliente → QR),
  più le regole comuni a siti e landing: moduli, tracciamento Pixel/GA4/Resmio, pop-up, colori del
  brand. Usala per "serve una landing page", "pagina per la promo", "landing della gift card", "QR della
  promo", "pop-up di cattura", "il pixel non traccia". Per un SITO COMPLETO nuovo usa
  sito-wordpress-ristorante; per un WordPress esistente sito-wordpress-cliente-mcp.
---

# Landing di campagna del ristorante

## Quando usarla
- Pagina di una singola offerta (coupon, gift card, riapertura, evento), QR di una promo.
- Collegare un modulo al CRM GHL del cliente, controllare il tracciamento, montare un pop-up.
- NON per: sito nuovo o da rifare → `sito-wordpress-ristorante`; SEO e pagine per sede → `seo-local-ristorante`; catena offerta → coupon → cassa → `campagna-locale` (la landing ne è un anello).

## Prerequisiti
- Dati reali del locale: nome, indirizzo, telefono, orari, foto, posizionamento.
- Sub-account GHL del cliente, operazioni sempre via MCP `ghl2-<cliente>`.
- Prenotazioni: widget **Resmio** se il cliente lo usa.
- Token mai in chiaro.

## File di questa skill
| File | Quando leggerlo |
|---|---|
| `references/pagine-form-tracciamento.md` | **Sempre prima di pubblicare**: checklist pagina (A3), regole hard (A4), moduli e CRM (A5), tracciamento e Resmio (A6), pop-up (A7) |
| `references/colori-brand.md` | Leggere i colori dal brand e verificare il contrasto |

## Costruire la landing

La landing è **un anello della catena** della skill `campagna-locale` (code → landing → QR → coupon iPratico → email GHL): leggi quella skill per la catena completa. Qui c'è solo come si COSTRUISCE la pagina.

### B1. Scegli il contenitore (non crearne uno nuovo)
- **Locale con sito WordPress** (es. Mister Pizza, Dirigì): le landing base esistono già e si **riusano parametrizzate** via querystring `?code=<code>&source=<source>` — non duplicare la pagina (regola di `campagna-locale`). ⚠️ Se la landing contiene l'embed classico Resmio, `source` non arriva alla prenotazione (vedi A6): aggiungi `utm=<landing>-<canale>` e verifica l'URL dell'iframe generato.
- **Cliente con WordPress fatto con `sito-wordpress-ristorante`**: pagina WordPress (template pagina piena, noindex) con il modulo `[rbr_modulo tipo="novita"]` del plugin rbr-moduli → contatto nel GHL del cliente con tag `form-novita` → workflow della promo. Una pagina riusata via querystring, non una per campagna.
- **Locale con sito statico GIÀ online col vecchio metodo** (es. Red Mike — solo manutenzione, nessun sito/landing nuovo così): pagina HTML dedicata dentro la cartella del sito (`output/siti/<slug>/<promo>.html`), deployata sullo stesso host. Su Caddy Oracle: `try_files` per URL puliti (`/riapertura` → `riapertura.html`) e `systemctl restart caddy` (mai reload).
- **Sito sull'hosting del cliente (Plesk/MisterDomain/FTP, non Oracle/Caddy)** (contributo di Andrea Chirivì, 2026-10-12): prima di dire che un locale non ha sito, controlla i domini nello stesso account del registrar e leggi i DNS (caso reale: dominio e hosting pagati e vuoti, A record su Vercel senza deploy). Correzione standard: A record sull'IP dell'hosting, CNAME `www`, certificato Let's Encrypt da Plesk per dominio, `www` e webmail. I DNS li digita il titolare: Claude legge e prepara. Plesk serve gli `.html` statici con `Cache-Control max-age=31536000` (un anno): ogni pagina statica va in una cartella sua con `.htaccess` (`Header always set Cache-Control "no-cache, must-revalidate"` + `ExpiresActive Off`), oppure si mette la versione nel nome del file — chi ha già aperto la pagina vecchia deve fare un refresh a mano. Per strumenti PHP già in servizio: carica una copia di prova (`api-nuovo.php`/`index-nuovo.html`), collauda con `&prova=`, sostituisci fuori servizio dopo l'ok del titolare e cancella le copie; `curl` via FTP tronca i file oltre ~16KB, quindi serve uno script Python di caricamento; l'host FTP si indica col nome di dominio, mai con l'IP (dopo un cambio DNS risponde "530 Login incorrect"); i file interni sono sempre `.php` con guardia 403.
- **Landing su funnel GHL** (dominio `offerta.<dominio>`, vedi `onboarding-cliente-ghl` Step 7) (contributo di Andrea Chirivì, 2026-10-12, completa i punti sotto): il page builder GHL è un iframe cross-origin (`page-builder.leadconnectorhq.com`) **che non si pilota**, e l'MCP gohighlevel non ha operazioni sui funnel. Funnel, step e path si creano; il contenuto lo incolla una persona **una volta**.
  - **L'HTML del blocco custom code** carica un file JS sul server del cliente (es. `/dati/eventi.js`), e da lì arrivano contenuti, tracciamento (pixel, banner cookie) e correzioni di testo. Nell'HTML resta una copia statica di scorta. Il contenuto si consegna come un **unico HTML autoconsistente**, CSS in un `<style>` dentro un `<div>` con id proprio, senza fogli esterni: si mette negli appunti e si incolla in un elemento Custom JS/HTML del builder; dopo l'incolla si toglie il padding della Section che lo contiene, altrimenti resta una striscia bianca in cima (⚠️ la correzione esatta non è ancora verificata su un conto in produzione). I dati che cambiano (eventi, offerte) stanno in un file `.js` sul server del cliente caricato con `<script src>`: con `fetch` dal dominio della landing verso quello del cliente si incappa nel CORS, quindi all'indirizzo si aggiunge `?t=` con un valore che cambia ogni 5 minuti, così la cache non serve dati vecchi.
  - L'URL `page-builder.leadconnectorhq.com` aperto da solo resta in caricamento infinito: gli serve l'handshake `postMessage` con la pagina madre, non provare ad aprirlo a parte né a pilotarlo.
  - **Verifica SEMPRE nel browser, mai con `curl`**: un `curl` sulla landing restituisce solo la copia statica di scorta. Nota: il form builder GHL invece SI pilota (il blocco custom code/page builder no).
  - **Canva** per le immagini della landing, **mai per fare la landing come immagine esportata** (niente form, non responsive, non tracciabile): la pagina si costruisce in HTML. Nel sub-account GHL, Canva non sta in Settings → Integrations (pagina bianca) ma in **App Marketplace → Canva → External Connection**; si usa da Media Storage → menu delle sorgenti in alto a sinistra → Canva ("Edit in Canva" / "Import to media library" sul singolo file). Prima di mettere sulla landing una locandina dall'archivio Canva, **leggi la data stampata dentro l'immagine**: un archivio può avere locandine di edizioni passate con date vecchie. Le regole grafiche delle locandine (non qui): tema candidato "locandine-eventi-canva", destinazione `adv-ristorante/references/creativita-eventi-offerte.md`.

### B2. Struttura della pagina (dall'alto in basso)
1. **Headline con l'offerta** — il beneficio concreto subito: "Gift Card da 10€", "Pizza siciliana in omaggio". Niente giri di parole: tono asciutto RBR, al centro il codice e lo sconto.
2. **Posizionamento** — 1-2 righe su chi è il locale e perché (stesse regole palette/foto del template: toni caldi, foto ambiente vera).
3. **Prova sociale** — stelle + recensioni Google Places reali (se serve, filtrate client-side quando citano cose non più in menu — caso reale Red Mike/pizza).
4. **Form / CTA coupon** — nome, telefono e/o email (almeno uno), consenso marketing. Submit → plugin `rbr-moduli` o form GHL nativo sul WordPress del cliente (`/api/form-submit` solo sui vecchi siti statici già online) → contatto in GHL con tag campagna → parte la **catenaria** (email/WhatsApp col codice) lato CRM. La consegna del codice avviene DOPO il form, non in chiaro in pagina, se l'offerta va tracciata.
5. **Urgenza** — scadenza o quantità limitata SOLO se vera; ricorda che il coupon iPratico ha scadenza tecnica lunga e al pubblico non si comunicano regole di scadenza diverse dal frame di campagna.
6. **T&C in piccolo** — spesa minima, non cumulabile, una per tavolo: sempre esplicitati (caso reale Red Mike: minimo €45, no domicilio).

### B3. QR e distribuzione
- **QR verso la landing** (locandine, tavoli, vetrina): `https://quickchart.io/qr?size=800&text=<URL landing parametrizzato>` — l'URL DEVE portare `?code=&source=` così il canale resta tracciato.
- Non confonderlo col **QR da cassa** di `campagna-locale` (quello contiene il `code` in chiaro per lo staff): sono due QR con due scopi.
- Registra URL landing, code e QR nello Sheet master offerte del locale — è la sorgente di verità.
- **QR del menu al tavolo** (contributo di Andrea Chirivì, 2026-10-12, distinto dal QR della landing): menu HTML statico sull'hosting del dominio del locale. QR con correzione d'errore **H** che punta al dominio, non a una pagina specifica. Ogni piatto ha un `data-id` parlante; in fondo a `index.html` una lista JS `NASCOSTI = []` dove si aggiunge il `data-id` per oscurare un piatto finito senza ristampare — le sezioni svuotate spariscono da sole e il QR non cambia. Il vecchio URL va in redirect 301. Stampa: cartoncini A6 per i tavoli + cartello A4.

### B4. Test velocità e mobile (prima di pubblicare)
- **Lighthouse mobile** sulla landing: le foto sono la causa n.1 di lentezza — comprimi/ridimensiona, no lazy sull'hero.
- Test da smartphone vero (o browser tool): form compilabile, tastiera che non copre i campi, CTA raggiungibile senza zoom.
- **Test form end-to-end**: submit di prova → contatto appare in GHL col tag giusto (via MCP `ghl2-<cliente>`) → catenaria parte → poi CANCELLA il contatto di test.

---

## Regole RBR & trabocchetti
- ⚠️ **Siti e landing nuovi dei clienti: solo sul WordPress/hosting del cliente** (skill `sito-wordpress-ristorante`), mai sui server di Marco. Le regole hard del template (palette, foto menu, FormSubmit, lazy) valgono uguale.
- ⚠️ **FormSubmit bandito**, palette fredda vietata, foto menu mai per indice cieco: regole hard, non preferenze.
- ⚠️ **Landing WordPress = riuso parametrizzato**, mai pagina duplicata per ogni campagna.
- ⚠️ **Mai token/PIT in chiaro** nel repo condiviso: `.env` + MCP `ghl2-<cliente>` per ogni operazione GHL.
- ⚠️ **Prima di spendere** (hosting, domini, API): avvisare Marco con stima costi e attendere ok.
- ✅ Emoji di sistema RBR nei report: ✅ ok · 🟡 conferma richiesta · ⚠️ attenzione · ❌ errore · 💭 memoria aggiornata.

## Definition of Done (checklist di pubblicazione)
- [ ] Sito/landing **live in HTTPS** e raggiungibile (200) all'URL definitivo — non solo in locale
- [ ] **Mobile ok**: Lighthouse mobile decente (foto ottimizzate, no lazy sull'above-the-fold), form usabile da smartphone, hamburger/nav funzionanti
- [ ] **Schema.org `Restaurant` valido** (test con validator.schema.org) con NAP reale (se è un sito)
- [ ] **Form testato end-to-end**: submit di prova → email/Telegram ricevuti → contatto in GHL col tag giusto → catenaria partita → contatto di test cancellato
- [ ] **Link prenotazione funzionante**: form nativo o widget Resmio caricato e prenotabile; `tel:` cliccabile
- [ ] **Tag Manager e Pixel controllati per primi** (un solo contenitore, ID del cliente, tag dopo il consenso, prenotazione di prova vista arrivare), esito nella scheda cliente
- [ ] **Tracciamento attivo**: Pixel con ID reale (no placeholder); eventi GA4 concordati e verificati in DebugView (🟡 se GA4 non concordato con Marco, segnalarlo esplicitamente, non installare alla cieca); widget Resmio con `referrerpolicy` sull'iframe e `?utm=`/`gclid` verificati **via API Resmio su una prenotazione di prova** (`booking_request_parameters` non vuoto) — **mai dal solo codice installato**, perché il widget legge solo `document.referrer` dentro un iframe; nessun blur-trick come conversione primaria
- [ ] **Palette** letta da sito/logo e contrasto ≥ 4,5:1 verificato su ogni coppia testo/sfondo
- [ ] **Verifica visiva** fatta: foto-categoria menu coerenti, palette calda, hero degno; recensioni pertinenti e T&C presenti
- [ ] Landing di campagna: URL parametrizzato `?code=&source=`, QR generato, tutto registrato nello Sheet master (il resto della catena → skill `campagna-locale`)
- [ ] **Checklist Mossa 5** (Piano v2.1): title con la formula di `seo-local-ristorante` §2 + description vera, prima schermata promessa+prove, pulsante Prenota fisso in alto, menu scritto in pagina (PDF mai online né linkato), soglia 2% di conversione sul pop-up (vedi A3/A7)
- [ ] **Pop-up di cattura** (se presente): tutto in una schermata su desktop e mobile, nessuna regola CSS del pop-up vecchio rimasta, salvataggio del modulo GHL verificato con `curl` esterno (vedi A7)
- [ ] **Modulo testato anche da iPhone con Safari**: compilato, pagina ricaricata a campi pieni, pulsante/calcolo si accende davvero e la richiesta arriva nei log del server (vedi A5)
- [ ] **GHL: upsert del contatto verificato senza `tags`**, tag aggiunti con chiamata additiva separata (vedi A5)
