# Fatture in Cloud e Aruba: prendere i dati per il CDG

Per CSV del cassetto fiscale vale la procedura di `SKILL.md`. Qui: cosa serve al CDG quando le
fatture stanno su Fatture in Cloud (FIC) o Aruba, e come leggere lo scadenzario senza sbagliare.
Login e credenziali li mette il consulente o il cliente, mai Claude.

## 1. Accesso a FIC
- Il consulente si fa invitare come **sottoutente in lettura**. ⚠️ Prima di leggere controlla
  l'azienda nel selettore in alto a sinistra: spesso se ne apre un'altra.
- In alternativa app privata con **token manuale** in sola lettura. Un'app può vedere più aziende
  spuntando le "Aziende collegate"; il company id va sempre indicato.
- `401 invalid_token`: il token va **rigenerato**, rifare il login non lo rianima. "Rigenera" spegne
  tutte le copie: un solo file per token, fuori dal repo. Se il token non vede l'azienda, usa la
  sessione web.

## 2. Cosa si prende
| Serve per | Dove in FIC | Va in |
|---|---|---|
| Costi | Spese **+ note di credito** (tab a parte) | `cdg-fatture` |
| Ricavi giorno per giorno | Corrispettivi | `riconciliazione-dati-cliente` → `crea-cdg-cliente` |
| Altri ricavi | Fatture emesse: l'aliquota IVA aiuta a capire che ricavo è | `crea-cdg-cliente` (riga 2) |
| Righe articolo | XML delle fatture | `analisi-acquisti-fornitore`, `foodcost-cliente` |

## 3. Export dal portale
- "Seleziona tutto" sui mesi, poi XLS (lettura del file malformato: vedi `SKILL.md`, caso FIC).
- ⚠️ **Le note di credito non sono nell'export Spese**: stanno in un tab a parte, con imponibile già
  negativo (il widget dell'assistenza può coprire il bottone). Senza, i costi sono troppo alti.
- L'export è per documento, senza righe articolo.

## 4. API v2: trappole
- Quota oraria: `403 USAGE_LIMIT_REACHED` con `retry-after` → una routine alla volta.
- Ordina con `sort=-date`. Le note di credito sono `type=passive_credit_note` (`credit_note` dà 422).
- P.IVA con `zfill(11)`, nomi con `html.unescape`. In pandas `groupby` perde le righe con chiave vuota.
- `measure` è vuoto: l'unità sta nel nome dell'articolo. Il token non legge le bolle.

## 5. Prima di scrivere "zero" o "manca"
- Spese a zero non vuol dire nessuna spesa: guarda **"Da registrare"**. Se la registrazione in blocco
  fallisce, leggi gli XML.
- Guarda la data dell'ultima fattura registrata per fornitore: visti ritardi fino a 12 giorni. Un
  fornitore ricorrente con l'ultima fattura vecchia = fatture non registrate, non acquisti a zero.

## 6. Scadenzario: cosa vale per il CDG
- **"Scaduto" vuol dire "da riconciliare", non arretrato.** Se nessuno registra i pagamenti tutte le
  rate restano `not_paid` (visto: 555 su 555). Non mostrarlo al cliente come debito e non scriverlo
  nel "Saldo debiti" finché non è confrontato con gli estratti conto di **tutti** i conti pagatori.
- Le scadenze vere stanno in `received_documents → payments_list.due_date`; `payment_terms.days`
  vale sempre 0 e non si usa.
- Il debito verso un singolo fornitore si calcola come in `riconciliazione-dati-cliente` §2.
- Il CDG dice l'utile, non la cassa: le scadenze non cambiano il mese di competenza dei costi, e rate
  e finanziamenti stanno sotto l'EBITDA. Il foglio Finanziario non si tocca (`crea-cdg-cliente`).

## 7. Aruba Fatturazione Elettronica
- **Elenco** ricevute/emesse: report Excel dal portale (popup da autorizzare; `.xls` OLE2, si legge
  con `xlrd`), oppure `advancedSearch` chiamato con `Ext.Ajax.request` dalla pagina (un `fetch` nudo
  dà 401).
- **Righe articolo**: `ExtractXmlInvoiceReceived` restituisce l'XML in base64, si legge con
  `DOMParser` (`DettaglioLinee`).
- L'output del tool JS si tronca: un solo download con tutto dentro, chiesto prima al consulente.

**Fuori da qui** (non ancora collaudati, non prometterli): proiezione delle uscite, riconciliazione
automatica con la banca, estratti conto chiesti in massa ai fornitori.

(contributo di Andrea Chirivì, 2026-10-12)
