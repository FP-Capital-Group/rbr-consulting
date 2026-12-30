# Programmare nel Social Planner di GoHighLevel

*(contributi di Luciano Purpi, 2026-10-18, per il pannello, e di Andrea Chirivì, 2026-10-12, per l'API)*

⚠️ Tutto quello che è qui sotto pubblica davvero. Prima l'ok su testo, immagine, giorno e ora.

## 1. I canali sono collegati?

- Marketing → Social Planner → Impostazioni: Instagram e pagina Facebook del locale. È un
  collegamento **diverso** da quello in Integrazioni: farne uno non fa l'altro (vedi
  `onboarding-cliente-ghl`, Step 7bis).
- Il collegamento dura **59 giorni** (osservato): annota la scadenza e metti un promemoria una settimana prima. Il
  login Meta per ricollegare lo fa il consulente o il titolare. Per sapere se è scaduto davvero conta
  `isExpired`, non la data `expire`.
- Se non è collegato: Meta Business Suite, oppure a mano dal telefono del titolare.

## 2. Dal pannello

1. Nuovo post → Crea nuovo post → seleziona gli account → testo → primo commento con gli hashtag.
2. **Immagine**: icona immagine → «Carica dall'unità» → cerca per nome. **Video**: icona videocamera.
   ⚠️ L'ordine delle card in libreria **cambia a ogni apertura**: zoom prima di cliccare.
3. **Video verticale**: scegli **Reel** sia in «Opzioni Facebook» sia in «Opzioni di Instagram»;
   «Mostra nel feed» resta acceso.
4. Pubblica ▾ → Pianifica post → giorno (zoom di verifica sul giorno evidenziato) → ore, minuti,
   AM/PM → conferma → avviso «Il post è stato creato».

## 3. File grandi

Il caricamento dal browser in automazione si ferma a **10 MB**. Due strade:
- lo carica **a mano il consulente**: è la prima scelta;
- **da URL**: Contenuti multimediali → Carica → **Carica URL** → Importa → spunta «Ho il diritto di
  utilizzare questo materiale» (solo se è vero) → Importa. Il file deve stare su un indirizzo
  pubblico: si mette online solo con l'ok del consulente, per il tempo dell'importazione, poi si toglie.

⚠️ Se un controllo di sicurezza dell'assistente blocca il caricamento, **ci si ferma e lo fa il
consulente**: la via da URL serve per il limite di peso, non per aggirare un blocco.
⚠️ Se per ospitarlo usi un sito con deploy dichiarativo (es. Netlify con elenco di file e funzioni),
ciò che manca dal deploy **sparisce dal sito**: dopo averlo tolto verifica che pagine e funzioni
rispondano ancora 200.

## 4. Via API

Provato con un connettore personale: **da verificare** con le istanze `ghl2-<cliente>` del team. Prima
`search_operations`, poi `describe_operation`.

- `create-post` con `type` post, story o reel; `userId` e `createdBy` uguali all'id della location;
  immagini per URL pubblico; più `accountIds` nella stessa chiamata; stato `draft` o `published`.
- **`scheduleDate` è in UTC** (Italia +1 o +2) ed è rifiutata se l'ora è già passata: controlla con
  `date -u`. Una storia «adesso» = `published` con l'ora corrente in UTC, esce in 1-3 minuti.
- **Storia**: 1080×1920 e **nessuna didascalia** (errore 422), tutto quello che deve dire sta dentro
  l'immagine. Una locandina 4:5 si ricompone su sfondo sfocato.
- **Musica, sticker, sondaggi e link non si mettono via API.** O storia a mano dall'app, o video con
  l'audio già dentro (audio originale, mai brani protetti).

## 5. Correggere e togliere

- `edit-post` del connettore risultava rotto. Modifica e cancellazione funzionano solo sui post
  **ancora programmati**.
- ⚠️ Su un post **già uscito** la cancellazione risponde ok ma **su Instagram il post resta**: si
  toglie a mano dall'app, il lato Facebook da Meta Business Suite.
- Un post che ha già preso like non si cancella per un dettaglio: si corregge la didascalia dall'app.
  L'immagine dentro un carosello uscito non si cambia.
- Carosello programmato: la lettura via API può mostrare **una sola immagine** e il carosello uscire
  intero (un caso verificato). Si controlla dopo l'uscita.

## 6. Storie a mano

Il promemoria nel calendario del locale deve bastare a sé stesso: immagine pronta, musica, link
tracciato, orario prima del servizio, avviso 15 minuti prima. Le storie automatiche corrispondenti si
tolgono **prima**, altrimenti escono doppie.

## 7. Verifica (obbligatoria)

Vista elenco `social-planner/planner?tab=post-list&fromDate=…&toDate=…`: ogni post «Programmato» con
data e ora giuste. Dopo ogni caricamento confronta il file online con quello locale. Poi aggiorna la
colonna Stato del calendario.
