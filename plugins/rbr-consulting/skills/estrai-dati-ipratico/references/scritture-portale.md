# iPratico: scritture sul portale

Tocca la cassa di un locale aperto. Accesso, token, shopId e controllo dell'account sono quelli di
`SKILL.md`. Per i codici promo: `campagna-locale/references/codici-resmio-ipratico.md`.

## Regole prima di ogni scrittura
1. **Anteprima e ok esplicito** del cliente o del consulente: cosa cambia, valore vecchio → nuovo, su
   quale locale. Un ok vale per quella modifica, non per le successive.
2. **Mai cancellare** operatori, prodotti, menu o listini: si oscurano o si nascondono.
3. Controlla l'**account attivo** subito prima di scrivere (vedi Prerequisiti in `SKILL.md`).
4. Fai la GET e **salva il valore vecchio**, così si torna indietro.
5. Nel portale "Aggiorna" in alto si preme solo PRIMA di iniziare: butta le modifiche non salvate. Esc
   chiude i pannelli senza salvare.
6. Dopo la scrittura rileggi sempre con una GET, poi prova in cassa.

## Ricetta di scrittura via backend
- Token `window.idUsr` nudo, `channel=lct_<SHOPID>`.
- `PUT /<risorsa>/<id>` con body `{...value, cas}`: `cas` è quello letto con la GET. Il server fa il
  merge e tiene i campi assenti.
- ⚠️ Un **207 non vuol dire applicato**: conta solo la rilettura.

## Operatori e PIN
- **Censimento**: `GET /business-members`, per vedere chi c'è e quanti condividono lo stesso PIN.
- **Creazione** dal portale: modali via jQuery, campi via JS, checkbox iCheck, poi "Salva e chiudi".
- **PIN personali**: `PUT /business-members/<id>`. Dopo il cambio si riavvia o si sincronizza l'app sui
  tablet. I PIN li decide il titolare e **non si scrivono mai** in chat, report o documenti condivisi.
- **Togliere un operatore dal tablet senza cancellarlo**: in `allowedApplications` sostituisci
  `com.ipratico.eat` con `com.ipratico.waiter` (`digitaltip` viene rifiutato con un 207). Dal form del
  portale ci sono due bug: serve almeno un'app spuntata e gli operatori con foto non si salvano.

## Menu componibili (Experience, menu a scelta)
- Stanno in *Prodotti / Menù componibili*, non in *Anagrafiche → Prodotti*. Si salvano **sezione per
  sezione**.
- ⚠️ Salvando dal portale, i prodotti **nascosti escono dalla sezione**: conta i prodotti prima e dopo.
- Le sezioni si scrivono anche con `PUT /products/<id>` (utile per copiare una tendina su più menu).
- Un menu nuovo va creato prima dal form, che dopo ogni Salva **azzera l'IVA**: ricontrollala.
- Verifica: `log.modifiedDate` e numero di `modules[].products`.
- **Da componibile a prodotto a forfait**: `isModular=false`, poi un **secondo PUT** per togliere i
  moduli rimasti. Un componibile senza sezioni dà errore in cassa.

## Listini
- Il prezzo vive sul prodotto (`pricesArray`), il listino è solo un nome. Si crea con
  `POST /price-lists` (body piatto): finisce sul canale aziendale ma compare sul POS del locale.
- ⚠️ Un prodotto **senza voce su quel listino non si può vendere**: non diventa 0. Ogni prodotto nuovo
  va aggiunto anche lì.
- Scritture in massa: a blocchi riprendibili, col `cas` preso dalla lista. `productCodes` con un codice
  vuoto dà HTTP 400.

### Menu evento a forfait — DA COLLAUDARE
Il menu è un prodotto semplice a prezzo pieno; cibo e bevande vanno a 0 € su un listino dedicato (voce
scritta su **tutti** i prodotti, menu esclusi). Così l'incasso è giusto e i consumi restano nei dati.
Il collaudo in cassa non è chiuso: prima di usarlo prova un tavolo e controlla che il menu faccia il suo
prezzo e che i piatti a 0 compaiano con la quantità nei dati del giorno. Lo sconto sull'intero tavolo
azzera anche il menu. Verifica prima se l'omaggio è permesso dai permessi del locale.

## Tasti sconto del tastierino
Massimo 8, si configurano **solo dall'iPad master**. Lo sconto per categoria si calcola al momento
dell'inserimento. Il tasto sconta in una riga unica sul subtotale e si legge per nome in
`statistics/orders` (`variation.name`).

## Varianti obbligatorie (verificate solo via API)
Pescano solo dagli **ingredienti-varianti**, non dai gruppi "Varianti senza costo". Si creano come
ingredienti a costo 0, si agganciano con `isMandatory` e si verificano su `articleComponents`. Nel form:
pulsanti `input submit`, multiselect da scegliere per etichetta della sezione, dialoghi impilati nella
pagina.

## Prodotti e menu vecchi
Si nascondono (`isHidden=true`), non si cancellano mai: si perderebbero le statistiche.

## Pasti del personale
Come batterli è una domanda per il **commercialista**, da fare prima di configurare. Qui non c'è una
regola fiscale.

## Collaudo
- [ ] Account giusto, anteprima mostrata, ok ricevuto, valore vecchio salvato
- [ ] Rilettura con GET uguale all'atteso
- [ ] "Aggiorna dati" sul tablet e tavolo di prova insieme al locale
- [ ] Controllo nei dati lo **stesso giorno** (`statistics/orders` tiene solo ~3 giorni)

(contributo di Andrea Chirivì, 2026-10-12; controllo dell'account attivo: Luciano Purpi)
