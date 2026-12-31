# Changelog plugin rbr-consulting

Una sezione per versione. L'hook di sessione cerca la riga che comincia col numero della versione installata e la mostra
al consulente la prima volta: il titolo della sezione deve stare a inizio riga.

## v2.20.0 — 2026-12-31
- skill: aggiunge previsione-coperti-e-produzione (in prova)

## v2.19.0 — 2026-12-31
- wifi-portale: pagina statica + Netlify + Inbound Webhook (non più form GHL)
- Nuova skill eventi-serate-locale: calendario, misura e diagnosi serate

## v2.18.2 — 2026-12-30
- diagnosi-suite: credenziali mai in cartelle Drive col link
- riconciliazione-dati-cliente: schede gestionali di cassa minori
- adv-ristorante: brief locandine eventi/offerte + trappole Canva in diagnosi-suite

## v2.18.1 — 2026-12-30
- Aggiunta nota su Google Drive: togliere il link pubblico a un file può togliere l'accesso a tutta la cartella principale (skill cdg-fatture).

## v2.18.0 — 2026-12-30
- 6 skill nuove: piano-marketing-clienti-rbr (la guida v2.1 di Roberto, 15 mosse in ordine), percorso-cliente-rbr, thefork-locale, social-locale, controllo-cassa, consiglio-di-amministrazione.
- 120 contributi del team da ottobre a dicembre sono dentro le skill. Una skill sola per la carta: menu-grafica-rbr contiene anche la vecchia carta-menu-rbr. Il metodo siti di Leo è in sito-wordpress-ristorante.
- CDG: la riga 38 comprende gli extra come contributi figurativi, uguale in tutti i mesi e gli anni. Se in un CDG già consegnato gli extra erano stati tolti dalla formula, avvisate Marco prima di cambiarlo.
- Fatture: corretto lo script, le note di credito già negative finivano nei costi col segno sbagliato. Ricontrollate i mesi con note di credito caricati con cdg-fatture.
- Consenso marketing legato al premio: casella chiara e mai preselezionata, testo mostrato al consulente privacy del locale prima di accendere.

## v2.17.5 — 2026-12-14
- Fuse 5 proposte di Nicola: foto vere nelle grafiche ADV, coperti TheFork nei KPI, blocco sondaggio promo
- Dal mondo: nota GHL GPT-4.1->GPT-6 Sol (ritiro 15/12), avviso booking partner Google Business Profile

## v2.17.4 — 2026-12-10
- Nuovo metodo Perry Marshall (contributo di Luciano Purpi) in strategia-marketing-rbr/perry-marshall.md: lente 80/20 su clienti, piatti, keyword e annunci, scala dei prezzi verso l'alto, triangolo traffico-conversione-economia, diagnosi in 10 domande
- adv-ristorante: si tagliano termini e annunci che spendono senza prenotazioni (non quelli col CTR basso), triangolo frattale prima di alzare il budget, prova del cliente misterioso prima di toccare le offerte

## v2.17.3 — 2026-12-07
- GHL ritira GPT-4.1 in Conversation AI: controlla il modello sui bot clienti prima di modificarli (skill bot-risposte-ghl)

## v2.17.2 — 2026-11-16
- Nota su Meta: dal 12/11/2026 il Pixel conta anche conversioni on-device (fonti non ufficiali) — confronta sempre col dato onorate Resmio.
- GBP: pulsante Messaggio spostato accanto a Chiama su Maps e caricamento foto/post via Gemini (bollettino Google 5/11/2026).

## v2.17.1 — 2026-11-09
- Trappola WordPress aggiornata: && → &#038; anche sulla pagina grezza pubblicata (rimedi operativi)
- Regola Resmio+TheFork: dove mettere il widget quando un locale ha entrambi, trappola interruttore Online availability

## v2.17.0 — 2026-11-02
- 29 skill esistenti aggiornate con i casi reali verificati da Andrea Chirivì su tutto il plugin (12/10): fix, correzioni e migliorie operative.
- 2 skill nuove: menu-grafica-rbr (menu engineering avanzato + grafica carte da stampare) e bot-risposte-ghl (bot Conversation AI GHL per risposta automatica WhatsApp/IG/FB — attenzione, il pannello di test esegue azioni vere).

## v2.16.1 — 2026-10-12
- Contributi: il travaso dal Data Store ora cancella i record già copiati e legge oltre i primi 100 (il buffer da 1 MB si era riempito il 12/10). Niente da fare per voi.

## v2.16.0 — 2026-10-12
- Nuova skill sito-wordpress-ristorante: il sito del ristorante si fa SEMPRE su WordPress con dominio e hosting comprati e intestati al cliente (modello Cartabianca), mai su server RBR.
- Dentro: grafica pagina per pagina, prenotatore sempre in evidenza (TheFork senza commissione/Resmio), normative (footer P.IVA, privacy, cookie, allergeni), CRM GHL con 4 flussi pronti e plugin moduli rbr-moduli da caricare.
- sito-landing-ristorante: il vecchio metodo generatore + server di Marco è dismesso per i clienti.

## v2.15.1 — 2026-10-12
- Menu: nuova guida normativa ott 2026 (menu-engineering → references/normativa-menu.md) con checklist legale in 7 punti, collegata anche a carta-menu-rbr. Prima di consegnare una carta passate la checklist.
- Da sapere: menu solo QR non è a norma (serve sempre il cartaceo + menu con prezzi fuori); asterisco su OGNI piatto congelato (la nota generica da sola è frode per la Cassazione); coperto vietato nel Lazio; legge antifrode 75/2026: DOP, provenienze e 'fatto in casa' solo se documentati.
- Sito WordPress (rbr-moduli): campo compleanno nel modulo novità e mappa campi modulo → campi GHL configurabile.

## v2.15.0 — 2026-10-05
- Nuova skill checklist-marketing-rbr: il sistema marketing RBR dalla fonte di traffico al cliente che torna (21 fonti, setup per cliente nuovo, controllo settimanale/mensile/trimestrale, giro di verifica). Foglio di stato condiviso «RBR - Stato marketing clienti» + PDF della checklist.
- Wi-Fi con portale (Omada OC200 + EAP650 + form GHL): kit da comprare con link, setup e trappole. Titolare dei dati è il locale, RBR non è responsabile del trattamento.
- Correzioni: conferma e promemoria WhatsApp con un solo pulsante «Modifica o annulla» + ramo per chi risponde a parole; flussi che partono dal campo di stato, non dal tag; Google Ads: conversione principale = prenotazione onorata (il clic nel widget solo secondaria); sync TheFork solo come attività programmata.

## v2.14.1 — 2026-09-28
- GHL: nuovo Workflow Validation Gate + GPT-6 Sol/Luna nei nodi AI Agent/Workflow
- Make: nuova app nativa AI Toolkit (sentiment, categorizzazione, traduzione, riassunto)
- Meta: nuovo abbonamento Meta One (Business Agent AI, analytics estese) - da valutare solo su richiesta cliente

## v2.14.0 — 2026-09-23
- 8 skill nuove: analisi-reputazione-locale, ottimizzazione-tavoli-resmio, sistema-tracciamento-locale, agenti-vocali-deepagent (Luciano), analisi-acquisti-fornitore, analisi-venduto-fasce (Leo), whatsapp-ghl-locale (Andrea + Luciano), carta-menu-rbr (Marco).
- Fuse ~100 correzioni del team (Luciano, Andrea) in: Resmio, campagne coupon, adv/costo per prenotazione, Google Business, GHL (onboarding, mail funnel, Conversation AI), Pienissimo, iPratico, CDG, food cost, KPI, RFM.
- Nuovi riferimenti: trappole-strumenti (diagnosi-suite), modello base sotto-account GHL, collaudo catenaria, codici Resmio/iPratico, memory Fatture in Cloud e Cassa in Cloud.

## v2.13.0 — 2026-09-03
- Versione 'solo skill' per la consegna al team: 31 skill, regole RBR e comandi. I collegamenti (GoHighLevel, Google Ads, Make, Meta, fogli) verranno attivati in una versione successiva, senza reinstallare nulla.

## v2.12.0 — 2026-09-03
- Le chiavi RBR viaggiano cifrate dentro il plugin (AES-256). La competenza rbr-chiavi contiene solo la chiave della cassaforte: la carichi una volta e non cambia mai. Quando Marco aggiorna un accesso o aggiunge un cliente, arriva con l'aggiornamento del plugin senza fare nulla.

## v2.11.0 — 2026-09-03
- Chiavi RBR come Competenza personale: carichi una volta lo zip rbr-chiavi (Personalizza → Competenze) e il plugin trova gli accessi a ogni chat, su Mac, Windows e cloud. Niente setup, niente cartelle, niente organizzazione.

## v2.10.2 — 2026-09-02
- Marketplace privato del team: il plugin arriva dall'organizzazione con gli accessi già dentro (fogli, GHL, Google Ads, Make). Niente setup, niente cartelle, funziona uguale su Mac, Windows e cloud.

## v2.10.1 — 2026-09-02
- Windows: il plugin cerca il file chiavi anche in ~/mnt/.claude e tra gli allegati della chat (uploads), oltre che nella cartella di lavoro.

## v2.10.0 — 2026-09-02
- Windows: Cowork lavora in un ambiente Linux con Python già pronto, ma nuovo a ogni chat. Le chiavi RBR ora vivono nella tua cartella di lavoro Cowork (file rbr-chiavi.json, ce lo mette /rbr-setup) e il plugin le carica da solo a ogni avvio. Su Mac non cambia nulla.
- Dai a Cowork una cartella di lavoro (icona cartella) prima di /rbr-setup: è lì che finiscono file e chiavi.

## v2.9.5 — 2026-09-02
- Fogli Google dei clienti: in /rbr-setup rispondi 'fogli' e Claude installa le librerie, prende le chiavi e fa una prova di lettura reale prima di dirti che sei pronto. Ogni foglio cliente va condiviso come Editor con il service account RBR.

## v2.9.4 — 2026-09-02
- /rbr-setup ora prepara il computer da solo: su Windows installa Python 3 se manca (o crea l'alias python3 se hai quello di python.org), su Mac attiva gli strumenti Apple. Poi chiede se vuoi collegare anche GHL, Google Ads, Make e fogli: puoi dire 'non ora'.

## v2.9.3 — 2026-09-02
- Condividere quello che impari funziona appena installato il plugin, senza setup e senza chiavi (anche su Windows): 'condividi quello che ho imparato' → arriva a Marco, che decide cosa entra nel plugin di tutti.

## v2.9.2 — 2026-09-02
- Supporto Windows completo: Regole RBR e Conoscenza live si caricano anche su PC (nessuna dipendenza da openssl o comandi Unix), tool GHL/Google Ads/Make funzionano con Python 3 del Microsoft Store.
- Su Windows installa Python 3 dal Microsoft Store: serve per le skill che producono file (Excel, PDF) e per /rbr-setup.

## v2.9.1 — 2026-09-02
- Consegna al team (3/9/2026): il plugin funziona appena installato; /rbr-setup serve solo a chi usa GoHighLevel, Google Ads, Make o i fogli Google dei clienti.
- Quello che impari lo dici a Claude ('condividi quello che ho imparato'): arriva a Marco, che decide cosa entra nel plugin di tutti.

## v2.9.0 — 2026-09-02
- Nuova skill estrai-dati-ipratico: incassi Z, coperti, prodotti, margini e canali di un cliente da iPratico Cloud senza API key (sessione del portale nel browser). Chiedi 'tira giù gli incassi di [cliente] da iPratico'.
- Windows: le Regole RBR e la Conoscenza live ora si caricano anche su PC (hook di sessione unificato).
- Installazione senza setup: i server GHL/Google Ads/Make non mostrano più errori finché non fai /rbr-setup.

## v2.8.1 — 2026-09-02
- Nuovo comando /rbr-pubblica (per Marco): pubblica subito una versione a tutti i consulenti in un colpo (pull, versione, changelog, PR, merge, Conoscenza live, Telegram).
- Ogni lunedì esce SEMPRE una versione nuova, anche solo per allineare tutti: se non vedi novità nelle skill, le novità del team sono in Conoscenza live.

## v2.8.0 — 2026-09-02
- **Setup tutto in Cowork, niente Terminale.** I tool GoHighLevel (7 clienti), Google Ads e Make sono dichiarati nel plugin e prendono le chiavi dal tuo Mac (`~/.claude/rbr/`) tramite un ponte: dopo `/rbr-setup` e una chat nuova funzionano sia in Cowork sia in Claude Code, senza configurare nulla a mano.
- Chi ha già fatto il setup con una versione precedente: rilancia `/rbr-setup` una volta (scrive il nuovo file chiavi), poi apri una chat nuova. Al primo avvio Cowork chiede di consentire i server MCP del plugin: sì.
- Nuovo cliente GHL: ora richiede anche una riga nel plugin (release del lunedì o immediata da Marco), oltre alle chiavi.

## v2.7.10 — 2026-09-02
- I repo GitHub sono passati dall'account personale di Marco all'organizzazione aziendale **FP Capital Group**: marketplace `https://github.com/FP-Capital-Group/rbr-consulting`, sorgente privato `FP-Capital-Group/rbr-suite`.
- Chi ha già installato il plugin non deve fare nulla: il vecchio indirizzo reindirizza al nuovo e gli aggiornamenti continuano ad arrivare. Nuove installazioni: usare il nuovo URL.

## v2.7.9 — 2026-09-02
- Contributi consulenti fusi: trabocchetti wizard nuovo account Google Ads, verifica pixel con ID reale post-deploy (blur-trick Resmio) in `adv-ristorante` e `sito-landing-ristorante`.
- Novità dal mondo: MCP ufficiale GHL multi-account (da validare) e Ask AI campagne Meta in bozza, WhatsApp Click-to-Chat come obiettivo Meta, Insight GBP per superficie (Maps AI/AI Overviews), tolleranza 5% sanzioni collegamento cassa-POS (D.Lgs 148/2026), terza tranche CCNL Pubblici Esercizi da giugno 2026, Claude nel provider AI nativo di Make.

## v2.7.8 — 2026-09-02
- Novità annunciate all'avvio: la prima sessione dopo un aggiornamento mostra questo changelog.
- Chiedi "cosa c'è di nuovo nel plugin" per il dettaglio di qualsiasi versione.

## v2.7.7 — 2026-09-02
- Pubblicazione sul marketplace via pull request + merge (unico trigger della sync in Cowork).

## v2.7.0 → v2.7.6 — 2026-09-02
- Distribuzione dal marketplace pubblico GitHub `FP-Capital-Group/rbr-consulting`, nessun
  segreto nel pacchetto: le chiavi (GHL, Google Ads, Make, service account, Telegram) le
  installa `/rbr-setup` da `rbr-chiavi.json` (Drive condiviso, letto da solo via connettore).
- `/rbr-setup` step 0 chiavi + check visibile Conoscenza live + scansione skill del consulente.
- Hook `auto_update.py` (aggiornamento locale per Claude Code CLI).
- Rimosso Playwright ovunque.

## v2.6.0 — 2026-09-02
- Skill `scansione-skill` + comando `/rbr-scansione`: inventario delle skill del consulente e
  condivisione col team di quelle utili.
- Conoscenza live iniettata automaticamente a ogni sessione (hook `conoscenza_live.py`).
- Report del lunedì a doppio canale (Sheet + Telegram).
