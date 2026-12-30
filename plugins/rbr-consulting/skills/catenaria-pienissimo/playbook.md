# Playbook — Catenaria su Pienissimo Pro

Procedura operativa completa. Ordine consigliato: leggi le trappole, poi segui le fasi.

**Indice**
1. [Trappole dell'interfaccia](#1-trappole-dellinterfaccia)
2. [Accesso alle API](#2-accesso-alle-api)
3. [Creare le promozioni](#3-creare-le-promozioni)
4. [Tag di ingresso](#4-tag-di-ingresso)
5. [Preparare i testi](#5-preparare-i-testi)
5b. [Impaginazione grafica](#5b-impaginazione-grafica)
6. [Schemi dei nodi](#6-schemi-dei-nodi)
7. [Costruire e salvare](#7-costruire-e-salvare)
8. [Verifica e consegna](#8-verifica-e-consegna)
9. [Modificare una catenaria già attiva](#9-modificare-una-catenaria-già-attiva)
10. [Coupon e WhatsApp](#10-coupon-e-whatsapp)
11. [Account ereditato: promo e catenarie della gestione precedente](#11-account-ereditato-promo-e-catenarie-della-gestione-precedente)
12. [Primo controllo di resa](#12-primo-controllo-di-resa-a-catenaria-attiva)
13. [Importare contatti](#13-importare-contatti-date-consensi-tag)

---

## 1. Trappole dell'interfaccia

Cinque comportamenti non ovvi. Costano ore se li scopri sbattendoci contro.

**La sessione non si eredita.** Il token sta in `sessionStorage`, non nei cookie: ogni scheda
nuova è slogata e viene rimandata al login. Non puoi inserire tu le credenziali — fai fare
l'accesso all'utente nella scheda che userai, e non aprirne altre.

**Le impostazioni dei nodi si aprono col tasto destro.** Il doppio clic non fa niente.
Il clic destro fisico spesso non arriva: usa un evento sintetico.

```js
document.querySelector('.drawflow-node.nodo_if .drawflow_content_node')
  .dispatchEvent(new MouseEvent('contextmenu', {bubbles:true, cancelable:true, view:window}));
```

**Il primo clic dopo ogni navigazione viene ignorato.** Angular finisce di montare la vista
dopo il caricamento. Dopo ogni `navigate`, aspetta e poi ripeti l'intera sequenza di clic:
la prima passata non scrive niente. Verifica sempre leggendo i valori invece di darli per fatti.

```js
[...document.querySelectorAll('input')].slice(0,8).map(i => i.value)
```

**I menù a tendina sono `ng-select`, non `<select>`.** Vanno pilotati con `mousedown` +
evento `input`, e il testo di ricerca precedente resta nel campo: svuotalo prima, o
concatenerà. Non usare BackSpace ripetuti per pulire: a campo vuoto il BackSpace cancella
le voci già selezionate.

```js
const st = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;
const inp = sel.querySelector('input');
inp.dispatchEvent(new MouseEvent('mousedown',{bubbles:true}));
st.call(inp, 'TESTO'); inp.dispatchEvent(new Event('input',{bubbles:true}));
// poi clicca l'opzione con mousedown + click
```

Cicli lunghi vanno spezzati: oltre ~45 secondi l'esecuzione va in timeout. Fai blocchi da 8.

**Il widget di chat copre i pulsanti in basso a destra.** Nascondilo prima di cliccare
"Salva" nei pannelli laterali.

```js
document.querySelectorAll('[id^=zsiq],[class*=zsiq],#siqiframe').forEach(e => e.style.display='none');
```

---

## 2. Accesso alle API

Costruire ~155 nodi a drag & drop richiede ore ed è pieno di errori. Le API della piattaforma
accettano l'intera struttura in una chiamata sola.

**Base:** `https://backoffice.pnsapi.io/v4/backoffice`

| Endpoint | Uso |
|---|---|
| `/marketing/workflows/getWorkflows` | elenco catenarie (serve `versione=v2`) |
| `/marketing/workflows/getWorkflow` | struttura completa di una catenaria |
| `/marketing/workflows/saveWorkflow` | POST, salva la struttura |
| `/marketing/promo/getProMarketing` | elenco promozioni (coi parametri scritti a mano risponde 500: vedi §9) |
| `/clienti/getTags` | elenco tag |
| `/clienti/getClienti`, `/clienti/addTags`, `/clienti/saveCliente` | anagrafica, tag in blocco, singolo cliente (§13) |

**Il token non è leggibile direttamente.** Intercetta l'header `Authorization` da una
chiamata che la pagina fa comunque, e riusalo senza mai stamparlo.

```js
window.__cap = [];
const OO = XMLHttpRequest.prototype.open, OS = XMLHttpRequest.prototype.setRequestHeader,
      OSND = XMLHttpRequest.prototype.send;
XMLHttpRequest.prototype.open = function(m,u,...r){ this.__h={}; return OO.call(this,m,u,...r) };
XMLHttpRequest.prototype.setRequestHeader = function(k,v){ this.__h[k]=v; return OS.call(this,k,v) };
XMLHttpRequest.prototype.send = function(b){ window.__cap.push({h:this.__h}); return OSND.call(this,b) };
// poi naviga nel menù laterale (resta nella stessa pagina) e raccogli:
window.__auth = (window.__cap.find(x => x.h && x.h.Authorization) || {}).h;
```

Il token scade in fretta e ogni ricaricamento pagina azzera `window`: ricattura quando
ricevi un 401. La navigazione dentro il menù laterale invece conserva `window`, la barra
degli indirizzi no. Per portarti dietro dei dati tra ricaricamenti usa `localStorage`,
e ricordati di ripulirlo alla fine.

**Parametri comuni** — `id_multi` e `schema` sono specifici del locale e li leggi dalle
chiamate di rete che la pagina fa da sola:

```
schema=<schema>&ca=undefined&utente_modifica=admin&localiSelezionati=<id_multi>
&utente_loggato=undefined&tipo_utente=master&cod_univoco_login=<cod>
```

---

## 3. Creare le promozioni

Una per ogni blocco promo del funnel. Servono prima della catenaria: le mail devono
puntare al loro link coupon e le Condizioni devono poterle verificare.

`Marketing → Promozioni → +`

| Campo | Valore |
|---|---|
| Nome Interno | sigla riconoscibile, es. `LOB_2X1_BURGER` |
| Nome Pubblico | l'oggetto della mail promo |
| Codici Disponibili | `9999999` |
| Num. max utilizzi per coupon | `1` |
| Tipo Scadenza | `Giorni Validità` |
| Giorni Validità | `15` |

I 15 giorni non sono arbitrari: coprono esattamente il ramo remind (6 remind × 2 giorni),
così il coupon è ancora valido quando arriva l'ultimo promemoria.

Poi apri **Tipologia**:
- `Tipologia sconto`: **Valore** · **Percentuale** · **Omaggio** · **Aggiunta**
- `Prodotto da scontare`: multi-selezione dal listino POS. Per uno sconto sull'intero
  conto lascialo vuoto.

I nomi a listino spesso non coincidono con quelli nelle mail — cerca per parola chiave
prima di concludere che un prodotto non esiste (es. una "pinsa Piemontesina" può essere
a listino come `PIEMONTESINA`, senza prefisso).

**Il link coupon** compare dopo il salvataggio, in **Links e collegamenti → Link**, nella
forma `https://engine.pnsapi.io/v4/forms/viewPromo/?hashform=…`. Serve per le mail: prendilo
dal valore del campo, senza bisogno di leggerlo.

```js
const h = [...document.querySelectorAll('*')]
  .filter(e => e.children.length === 0 && /^Links e collegamenti$/.test(e.textContent.trim()));
h[0]?.click();
// poi leggi l'input che inizia con https://engine.pnsapi
```

**Non fermarti al coupon: la promozione ha due testi obbligatori** nel tab `MESSAGGI PROMO`,
e se restano vuoti il cliente che scarica il coupon trova una pagina bianca.

| Campo nel tab | Dove finisce | A cosa serve |
|---|---|---|
| Testo che appare sulla landing page | `testohtml` | la pagina **prima** del form: deve convincere a lasciare i dati |
| Testo che appare nel messaggio | `testo_custom` | il messaggio **dopo** il download, quello che porta il QR |
| Oggetto | `settings.oggetto` | oggetto di quel messaggio |

Il **QR lo aggiunge Pienissimo da solo**: non inserire `@@linkqrpromo@@`, o ne esci con due.

Sulla landing **non mettere il logo**: la piattaforma ne stampa già uno grande in cima alla
pagina, e il tuo comparirebbe subito sotto. Nel messaggio invece serve. Verificalo aprendo
il link della promozione: è l'unico modo per vedere davvero come viene.

Il salvataggio di questa pagina ha due trappole:
- il pulsante è `button.btn-circle.text-primary`, e la sua posizione cambia con lo scroll:
  trovalo nel DOM e chiamalo con `.click()` invece di cliccare a coordinate;
- **parte solo se il form è "sporco"**. Se stai scrivendo via API, tocca prima un editor
  (`document.execCommand('insertHTML', …)`), lascia salvare, e intercetta il payload: da lì
  modifichi `testohtml` / `testo_custom` e fai il POST.

L'oggetto fa storia a sé: **via API non si scrive**. Va impostato sul campo nella pagina
(setter nativo + eventi `input`/`change`, poi `.click()` sul pulsante), altrimenti resta vuoto.

Infine controlla `settings.remind.attivo`: sono i remind della piattaforma, che si sommano
ai remind della catenaria. Vanno lasciati spenti, o il cliente riceve due serie di solleciti.

---

## 4. Tag di ingresso

`Marketing → Tags → +`, nome parlante legato al funnel. È quello che il nodo Start ascolta.

Non assegnarlo ai contatti: lo fa l'utente quando decide di far partire il funnel.

Recupera `id_tag` da `/clienti/getTags` — serve nel nodo Start.

---

## 5. Preparare i testi

**Le uniche wildcard esistenti** sono `@@nome@@`, `@@cognome@@`, `@@email@@`,
`@@telefono@@`, `@@location@@`.

I funnel scritti a monte usano spesso anche `@@link@@` e `@@link_coupon@@`, che **in
Pienissimo non esistono**: se restano nel testo arrivano al cliente stampati così com'è.
Vanno sostituiti con collegamenti veri:

- `@@link@@` → il sito del locale
- `@@link_coupon@@` → il link coupon della promozione di quel blocco

```js
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
let b = esc(testo)
  .replace(/@@link@@/g, '<a href="' + sito + '" target="_blank">' + sito + '</a>')
  .replace(/@@link_coupon@@/g, '<a href="' + coupon + '" target="_blank">Scarica il coupon</a>')
  .split('\n').join('<br>');
```

Escapa l'HTML **prima** di inserire i tag `<a>`, altrimenti li rompi.

Carica i testi a blocchi con un separatore, molto più robusto che incollare JSON con
apostrofi e virgolette italiane:

```js
window.__addMails(`
###POS1|||Oggetto della mail
Ciao @@nome@@,
...corpo...
###POS2|||Altro oggetto
...
`);
```

---

## 5b. Impaginazione grafica

Il testo nudo funziona ma rende poco. `corpo_messaggio` accetta HTML completo — l'editor di
Pienissimo conserva tabelle, immagini e link — quindi conviene impaginare le mail come fa
la sezione Bozze: logo in testa, foto, testo, pulsanti.

**Le immagini prendile da quelle già caricate dal cliente**, non da fuori: sono approvate,
sono sul CDN di Pienissimo e non spariranno. Le trovi dentro le bozze esistenti.

```js
const urls = new Set();
for (const id of [/* id delle bozze */]) {
  const r = await window.__api('/marketing/bozze/getBozza', 'id_bozza=' + id);
  const bz = (p => Array.isArray(p) ? p[0] : p)(JSON.parse(r.body));
  [...(bz.corpo_messaggio || '').matchAll(/<img[^>]+src=["']([^"']+)["']/gi)]
    .forEach(m => urls.add(m[1]));
}
```

Poi **guardale prima di sceglierle**: rendile in una griglia nella pagina e fai uno
screenshot. Servono un logo (meglio la versione su fondo scuro), 4-6 foto o banner, e vanno
scartate quelle stagionali (Natale, San Valentino) che in un funnel perpetuo stonano.

**Struttura della mail** — tabelle e stili inline, che è l'unica cosa che i client di posta
rendono in modo affidabile: fascia nera col logo → foto a tutta larghezza → testo su fondo
bianco → pulsanti → fascia nera con il payoff e i contatti. Larghezza 600px.

**I pulsanti nascono dal testo, non si aggiungono sopra.** Ogni mail ha già la sua riga di
call to action (`Dai un'occhiata al menù 👉 <link>`): togli quella riga dal corpo e usane le
parole come etichetta del pulsante. Così il pulsante dice quello che diceva la mail e non
resta un link penzolante nel testo.

Un pulsante per mail, con la destinazione che cambia in base al tipo:
- mail promo e remind → *Scarica il coupon*, verso il link coupon della promozione
- mail di posizionamento → *Prenota il tuo tavolo*, verso un form di prenotazione dedicato

**Il form di prenotazione dedicato serve a sapere da dove arriva la prenotazione.** Non
riusare quello standard del locale: in quel caso le prenotazioni del funnel si mescolano a
tutte le altre e il ritorno diventa impossibile da leggere. Il cliente probabilmente lo fa
già — cerca in `Forms → Forms Prenotazioni` nomi come "promo 20% luglio": è quel pattern.

Il modo pulito è **duplicare** il form standard, non crearne uno da zero: eredita campi,
regole e testi che non conosci. Poi rinominalo col nome della campagna.

Due cose da controllare dopo la duplicazione, perché è lì che si sbaglia:
- **il duplicato nasce disattivo** — se lo lasci così il pulsante porta a un form spento;
- **verifica che il codice del link sia diverso** da quello del form originale, altrimenti
  la provenienza non si distingue davvero. Il parametro `hashform` è dell'account e resta
  uguale per tutti; quello che deve cambiare è `id`.

Usa il link della riga **Nuova Grafica** (`https://forms.pienissimo.pro/?hashform=…&id=…`).

```js
const btn = (b, primary) => '<a href="' + b.href + '" target="_blank" style="display:inline-block;' +
  (primary ? 'background:#c9a227;color:#111;border:2px solid #c9a227;'
           : 'background:#fff;color:#111;border:2px solid #111;') +
  'text-decoration:none;font-weight:bold;font-size:15px;line-height:1;' +
  'padding:14px 26px;border-radius:6px;margin:6px 5px;">' + b.label + '</a>';
```

Ruota le foto sull'indice della mail, altrimenti 57 mail identiche sembrano un errore.
Sposta il payoff finale dal corpo alla fascia nera, così non appare due volte.

**Verifica prima di salvare** che ogni mail abbia due pulsanti e due immagini, che le
mail promo puntino al coupon e che nessuna abbia perso testo:

```js
em.every(x => (x.data.corpo_messaggio.match(/margin:6px 5px;/g) || []).length === 2)
```

Se stai ritoccando una catenaria già salvata, **modifica solo `corpo_messaggio` dei nodi
`nodo_invia` e risalva l'oggetto così com'è**: nel frattempo il cliente potrebbe aver
aggiunto nodi a mano, e ricostruire da zero glieli cancellerebbe.

---

## 6. Schemi dei nodi

Struttura Drawflow: `struttura.drawflow.Home.data`, un oggetto con chiave = id numerico.

Ogni nodo: `{id, name, data, class, html, typenode:true, inputs, outputs, pos_x, pos_y}`
dove `class` e `html` valgono entrambi il nome del nodo.

**Collegamenti** — vanno scritti su entrambi i lati, altrimenti l'editor non disegna l'arco:

```js
nodes[from].outputs[out].connections.push({node: String(to), output: 'input_1'});
nodes[to].inputs.input_1.connections.push({node: String(from), input: out});
```

### nodo_start
```js
{ name:'nodo_start', udid, id_multi:['<id>'], ids_fidelity:[],
  tags:[{id_tag, tag, tipo:'custom', not_editable:false, visibile:true,
         id_multi:['<id>'], id_tag_custom:null}],
  text_custom_show:'<nome tag>', params_wa:{} }
```
Nessun input, un solo `output_1`.

### nodo_wait
```js
{ name:'nodo_wait', udid, id_multi:['<id>'], fidelityList:[], allActiveFidelity:[],
  tipo_attesa:'tempo', text_custom_show:'Dopo GG:3', gg_attesa:3,
  params_wa:{}, evento_scaduto:'' }
```

### nodo_invia
```js
{ name:'nodo_invia', udid, id_multi:['<id>'], fidelityList:[], allActiveFidelity:[],
  text_custom_show:'Email', tipo_invio:'1',
  nome_interno:'POS1',          // etichetta visibile sul nodo
  oggetto:'...', corpo_messaggio:'<html>',
  allowed_consenso_marketing:1, hide_unsubscribe_link:'0',
  allowed_only_wa_confermato_node_level:'DEF', params_wa:{} }
```
`tipo_invio`: `1` = Email · `2` = WhatsApp · `4` = Email + WhatsApp.
Con `4` serve anche un testo WhatsApp separato per ogni mail.

### nodo_if
```js
{ name:'nodo_if', udid, id_multi:['<id>'], fidelityList:[], allActiveFidelity:[],
  interazioni:{interazioni:[], massivi:null},
  promo_in:[{id_promozione, nome_promozione, nome_interno,
             nomeShow:'<interno> - <pubblico>', pwa:false, id_multi:['<id>']}],
  operatore_promo:'or',         // almeno una delle promo selezionate
  tipo_promo:'utilizzate',      // tutte | valide | utilizzate | scadute
  nome_interno:'CHECK PROMO1', params_wa:{} }
```
Due uscite: **`output_1` = Vero**, **`output_2` = Falso**.

`tipo_promo` è la scelta che conta: `utilizzate` continua i remind finché il coupon non
viene riscattato in sala, `valide` li ferma già allo scaricamento. In alternativa il nodo
può filtrare per tag (`tags[]` + `tipo_ricerca`) invece che per promozione.

---

## 7. Costruire e salvare

**Struttura della catena.** Il funnel alterna blocchi di posizionamento e blocchi promo:

```
Start
  → 3gg → POS → 3gg → POS …            (blocco posizionamento)
  → 2gg → PROMO → 2gg → Condizione     (blocco promo)
        Vero  → primo nodo del blocco successivo
        Falso → REM1 → 2gg → Condizione → … → REM6 → 2gg → Condizione
                                                 (Vero e Falso → blocco successivo)
```

Ogni blocco promo ha **7 Condizioni**: una dopo la promo e una dopo ciascuno dei 6 remind.
Le uscite Vero convergono tutte sul primo nodo del blocco successivo; dopo l'ultimo remind
ci convergono entrambe le uscite.

Le Condizioni puntano in avanti, a nodi non ancora creati: tienile in una lista di uscite
pendenti e collegale quando crei il primo nodo del blocco dopo.

Con 57 mail vengono **155 nodi**: 1 Start, 57 Invia, 62 Attendi, 35 Condizione.

**Layout** — posiziona su griglia (`x = 40 + col*250`, `y = 60 + riga*150`): posizionamento
in riga, blocchi promo con i remind incolonnati sotto. Non deve essere bello, deve essere
leggibile: l'utente può riordinare a mano.

**Salvataggio** — recupera prima il record esistente, sostituisci `struttura` e `settings`,
poi POST:

```js
w.settings  = {versione:'v2', tags:[id_tag], priorita:'20'};
w.attivo    = false;
w.struttura = {drawflow:{Home:{data: nodes}}};

await fetch('https://backoffice.pnsapi.io/v4/backoffice/marketing/workflows/saveWorkflow', {
  method:'POST',
  headers: Object.assign({'Content-Type':'application/json'}, window.__auth),
  body: JSON.stringify({ workflow:w, id_multi:'<id>', utente_modifica:'admin',
                         schema:'<schema>', localiSelezionati:['<id>'],
                         tipo_utente:'master', cod_univoco_login:'<cod>' })
});
```

Risposta attesa: `201` con `[{"id_workflow": <id>}]`.

Crea il contenitore della catenaria dall'interfaccia (`Catenaria → +`, dà l'id), poi
riempilo via API.

---

## 8. Verifica e consegna

Prima di dire che è fatto, controlla il grafo:

```js
// ogni nodo tranne lo Start ha almeno un ingresso
// nessuna uscita vuota, tranne l'ultima mail del funnel
// tutti i nodi raggiungibili partendo dallo Start
```

Poi rileggi la catenaria dal server e verifica che:
- il numero di nodi per tipo corrisponda
- nessuna mail abbia il corpo vuoto
- **nessun `@@link` sia rimasto** nei testi
- le mail promo e remind contengano il link coupon
- `attivo` sia `false`

Infine apri l'editor e guarda che i nodi si disegnino con i collegamenti, e apri un nodo
mail col tasto destro per controllare nome interno, oggetto e corpo.

**Consegna** dicendo esplicitamente che la catenaria è **non attiva** e che i contatti non
hanno ancora il tag: sono le due condizioni che devono verificarsi perché parta una mail,
e la scelta di quando spetta all'utente.

Elimina le catenarie di prova che hai creato e ripulisci le chiavi temporanee in
`localStorage`.

---

## 9. Modificare una catenaria già attiva

(contributo di Andrea, 10/09/2026)

Per riscrivere i testi di una catenaria ATTIVA senza fermarla e senza far perdere il segno a chi
è già dentro il funnel:

- Modifica **solo l'oggetto e i `<p>` della cella testo** dei `nodo_invia`: con `DOMParser` in-page
  individua la cella che contiene `Ciao @@nome@@,` e sostituisci i paragrafi. Pulsanti, link coupon,
  immagini, struttura e flag `attivo` non si toccano.
- Poi risalva **l'intero record** con `saveWorkflow` (lo stesso oggetto letto con `getWorkflow`).
- **Prima di scrivere: backup** del `getWorkflow` in `localStorage`. La sandbox del browser blocca il
  ritorno di stringhe che contengono URL: dagli script restituisci solo flag booleani (es.
  `{backup:true, nodi:155}`), non il JSON.
- `getProMarketing` risponde 500 se costruisci i parametri a mano: naviga su **Promozioni**,
  intercetta la chiamata che la pagina fa da sola (hook su `XMLHttpRequest`, §2) e riusane l'URL
  esatto con lo stesso header `Authorization`.
- **Verifica WhatsApp completa = tre posti**: `tipo_invio` dei nodi (`1` = email), `testo_wa` /
  `params_wa` nei settings delle promozioni, `settings.remind.attivo` delle promozioni. E in più
  la Modalità invio delle promozioni (§10).

---

## 10. Coupon e WhatsApp

(contributo di Andrea, 10/09/2026 — la regola "togli il canale marketing" del primo contributo è
stata superata dal secondo, verificato con 3 test end-to-end e con l'assistenza Pienissimo)

**Il coupon parte su WhatsApp alla compilazione del form ANCHE con tutti i campi testo WA vuoti**
(manda un default con COD, scadenza e QR): nella singola promozione non c'è interruttore.

**Per mandare i coupon solo via email** (e lasciare vivi sondaggi, catenarie compleanni e conferme
su WhatsApp): Impostazioni → Messaggi → rotellina rossa in alto a destra → sezione "Impostazioni
Promozioni" → **Modalità invio** di PR1/PR2/PR3 su **E-mail** → salva col floppy (senza salvataggio
si perde).

**Da NON fare:** togliere il canale "marketing" da WhatsApp → WhatsApp Pienissimo → Canali di invio
del numero. Se "marketing" è associato al numero, il QR parte su WhatsApp a prescindere; toglierlo
spegne però TUTTO il marketing WhatsApp. Lì non si toccano nemmeno prenotazioni/ordini, o si fermano
le conferme.

Se devi comunque lavorare sulla pagina Canali di invio:
- i due pulsanti in alto (floppy e +) sono invertiti nel DOM:
  `querySelectorAll('button.btn-circle.top-right-button-container')[1]` è il salva, `[0]` aggiunge un numero;
- il salvataggio vero è `saveAll()` → `POST /whatsapp/wa-save`; verifica con
  `GET /whatsapp/wa-server?id_multi=X`;
- i POST WhatsApp hanno un `cod_univoco_login` che ruota a ogni richiesta: non si replicano da fuori,
  va fatta scattare la chiamata dall'app. Le GET riusano l'`Authorization` recente;
- la X sul chip ng-select si toglie con `mousedown` + `mouseup` + `click` sintetici su `.ng-value-icon`.

**Log per verificare:** Statistiche → Logs → Messaggi (WhatsApp, con motivo dell'errore) e
Logs → E-mail. **Per ritestare** serve una promo diversa: il form promo ha un anti-doppione per
contatto + promo. Fai il test con un numero verificato, mai copiato da lead vecchi: un refuso nel
numero fa sembrare fallito l'invio WA (compare come errore in Logs → Messaggi). Dopo ogni modifica
alla Modalità invio, controlla in Logs → Messaggi che nessun PR1 parta più su WhatsApp.

**Alternativa a pagamento** (solo se il cliente vuole comunque i coupon su WhatsApp): profilo
WhatsApp a pagamento. 🟡 Il costo non è verificato, non proporlo senza prima controllarlo.

---

## 11. Account ereditato: promo e catenarie della gestione precedente

(contributo di Andrea, 12/10/2026)

Quando l'account Pienissimo arriva da una gestione precedente (agenzia, consulente uscente),
prima di costruire va fatta pulizia.

1. **Censisci** tutte le promo e catenarie ATTIVE. Per ogni promo segna nome interno, nome
   pubblico, `valore_sconto`, tipologia, giorni di validità, remind, distribuiti/usati e
   condizioni scritte nel messaggio. Per ogni catenaria segna il tag di Start e cosa manda. I
   nodi si leggono anche senza API: `contextmenu` sul `.drawflow-node` e lettura del pannello
   Impostazioni (§1).
2. **Trova da dove viene distribuita** ogni promo: una catenaria (tag di Start), il winback, un
   invio massivo, un link diretto, oppure un riquadro nella web app del locale (sezione
   Visibilità della promo, interruttore "Visibile su PWA": il checkbox `pwa` è nascosto nel DOM,
   va cliccato via JS, poi salvato col floppy in alto a destra — compare il toast "Promozione
   aggiornata", verifica a pagina ricaricata). Se dal backoffice il canale non si trova, chiedi
   al titolare dove la vedono i clienti.
3. **Controlla che `valore_sconto` corrisponda al nome.** Un nome pubblico può non coincidere col
   valore reale configurato.
4. **Spegni SOLO con l'ok esplicito** del consulente o del titolare, perché è una scrittura su un
   sistema del cliente. Catenaria: `details/<id>` → "Impostazioni generali" → toggle Attivo →
   "Aggiorna". Per la promo il percorso va registrato la prima volta che lo fai (non è annotato
   qui). Spegni le **promozionali** (sconti e catenarie che li distribuiscono). Lascia **ACCESE**
   quelle di servizio: compleanno, sondaggi, richiesta recensione, fidelity/punti, saluto
   WhatsApp, preventivi, visualizzazione menu — spegnerle ferma sondaggi e compleanni, e il
   titolare se ne accorge.
5. **I coupon già scaricati vanno onorati anche a promo spenta**, a mano se il QR non passa più
   in cassa dopo la disattivazione. Scrivilo nel messaggio al titolare, insieme all'elenco di
   cosa è stato spento e cosa resta acceso. Il messaggio è una bozza: la manda il consulente.

---

## 12. Primo controllo di resa (a catenaria attiva)

(contributo di Andrea, 12/10/2026)

**Dove si legge:** Statistiche → Email. La catenaria compare come "workflow adv", i coupon come
"promozione". Per ogni promo si leggono distribuiti/usati; i log stanno in Statistiche → Logs.

🟡 Un riferimento numerico di resa coupon (quota distribuiti/usati) è in verifica su un caso
cliente: prima di usarlo come benchmark RBR va riletto sul pannello Promozioni e confermato quale
promo rappresenti davvero.

---

## 13. Importare contatti: date, consensi, tag

(contributi di Leo Franco, 02/12/2026)

`Clienti → Importazione`, modello `esempio_importazioni.xlsx`. L'import è **asincrono** (arriva una mail
a fine operazione). Il backoffice si slogga a ogni ricaricamento: ci si muove solo coi clic.

**1. Prima: salva i consensi di chi c'è già.** L'import **sovrascrive**: se nel file la profilazione è
vuota o 0, la **spegne** a chi l'aveva attiva, e lo stesso vale per il marketing.
- Scarica i clienti con `GET /clienti/getClienti?pageSize=5000&currentPage=N` (più i parametri comuni
  del §2) e tieni una copia come backup.
- Per ogni riga del file che è già cliente, metti nel file **i consensi che ha già**, non altri. Un
  consenso che non risulta dato non si accende.

**2. Le date.** La colonna «data di nascita» vuole il formato cella `yyyy"-"mm"-"dd`. Con `gg/mm/aaaa`
l'anteprima si carica ma il pulsante **Importa resta grigio senza nessun messaggio**.

**3. La conferma GDPR** prima dell'invio è obbligatoria: è una dichiarazione del locale, si spunta solo
con l'ok del consulente o del titolare.

**4. Dopo: i tag si mettono via API.** L'import li **ignora**, sia nella colonna `tags` sia in «Aggiungi
tag» del passo Privacy e Marketing, per contatti nuovi ed esistenti.
- Riscarica i clienti, abbina per telefono e prendi gli `id_cliente_lista`; `id_tag` da `getTags`.
- `POST /clienti/addTags` con
  `{clients:"[id,…]", tagsToAdd:"[id_tag]", id_multi:["<locale>"], utente_modifica:"admin", schema, localiSelezionati, tipo_utente:"master", cod_univoco_login}`.
- Aggiunge senza togliere gli altri tag, si può ripetere senza danni, blocchi da 200.
- ⚠️ Se quel tag è l'**ingresso di una catenaria attiva**, metterlo fa partire mail vere: prima l'ok.

**5. Se qualcuno ha perso un consenso che aveva** (es. abbinato per email): `POST /clienti/saveCliente`
con `{cliente:{…oggetto da getClienti con profilazione:true}, utente_modifica, schema, localiSelezionati, tipo_utente, cod_univoco_login}`.
Solo per chi risulta attivo nel **backup** del punto 1. Poi verifica che tag e anagrafica siano rimasti
uguali.
