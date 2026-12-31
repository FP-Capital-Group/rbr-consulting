---
name: eventi-serate-locale
description: >-
  Calendario, comunicazione e misura delle serate a tema di un locale (musica dal vivo, quiz, menu per
  gruppi) — un format per giorno della settimana, finestra di prenotazione e metro T−3, spinta a pagamento
  solo sulla serata principale, arrivi scaglionati per non affogare la cucina, diagnosi della serata scarica
  e correzione degli errori sul materiale pubblicato. Usa questa skill quando l'utente chiede "calendario
  eventi del mese", "la serata live non riempie", "quando comunico il concerto", "ads sugli eventi", "quiz
  in un bar", "biglietto o menu libero per l'evento", "menu per gruppi a forfait" o "SIAE col coperto
  alzato". Non copre: i turni del personale (`mappa-turni`, `personale-oggi-domani`), l'incastro dei tavoli
  di stasera (`ottimizzazione-tavoli-resmio`), il cartellone del sito (`sito-landing-ristorante`), le
  locandine pubblicitarie (`adv-ristorante`), il massivo WhatsApp di invito (`whatsapp-ghl-locale`).
---

# Eventi e serate a tema di un locale

> ⚠️ **Stato: in validazione.** Metodo costruito su un solo locale cliente RBR più due locali non clienti
> usati come banco di prova. Prima di dirlo "verificato" serve un secondo caso RBR. I numeri senza fonte
> precisa (es. la finestra di prenotazione) vanno sempre ricontrollati prima di citarli a un cliente.
> (contributo di Andrea Chirivì, 2026-10-12 — fonti: lavoro su un locale cliente RBR e due locali non
> clienti; nota su "redditività vera del venerdì live" di Luciano Purpi, già in `adv-ristorante`)

## Il criterio
Una serata si giudica sui **coperti seduti e sul margine in più**, mai sulla copertura del post sui
social. Ogni attribuzione (fonte ads, QR, passaparola) è un **pavimento**: conta meno prenotazioni di
quelle vere, mai di più.

## Passo 1 — Conviene? Il conto della serata (differenziale)
Non si guarda l'incasso della serata da solo: si confronta con una sera "normale" senza evento, stesso
giorno della settimana, stessa stagione. Schema: incasso serata − IVA − materia prima in più − artista e
SIAE − ore extra (da timbratura) = margine in più dell'evento. Ripetere il conto separando alta e bassa
stagione: un venerdì con concerto può rendere **meno** di un venerdì normale, se il costo extra supera
l'incasso in più. Dettagli e caso anonimizzato: `references/conto-della-serata.md`.

## Passo 2 — Il calendario dei format
Un format fisso per ogni giorno della settimana (es. quiz il martedì, musica dal vivo il venerdì), con
una ricorrenza dichiarata (fisso ogni settimana, o una volta al mese). La spinta a pagamento (ads) va
**solo sulla serata principale della settimana**; le altre restano organiche.

## Passo 3 — La capacità
Arrivi scaglionati sul reparto più lento: un primo turno presto (es. 19:30) libera i posti prima del
picco live; le comitive grandi si mettono più tardi (es. 22:00). Sul gestionale (Resmio) si mette un
limite di coperti per quarto d'ora nell'ora di punta, non solo un tetto di serata — vedi
`ottimizzazione-tavoli-resmio` per l'incastro dei tavoli.

## Passo 4 — Il materiale
Una fonte sola di verità per landing e sito (mai copie sparse che si disallineano). Gli eventi passati
spariscono da soli dal calendario pubblico. Ogni evento ha una firma che lo identifica (nome format +
data), il genere musicale sempre scritto, foto vere del locale (mai stock). Checklist completa:
`references/inventario-materiale.md`.

## Passo 5 — Calendario di pubblicazione
Ancorato all'**evento**, non al mese solare: il cartellone esce il giorno 1, poi per ogni serata un post
+ storia il lunedì, storia il mercoledì e il venerdì. Se la prima serata del ciclo cade nel mese
precedente, il cartellone esce comunque prima di quella data. Regola del formato per i social (vale anche
per `social-locale`): storie durante la settimana, carosello riepilogativo del mese — mai la locandina
grezza nel feed. Dettagli: `references/calendario-pubblicazione.md`.

## Passo 6 — Spinta a pagamento (Meta)
Un gruppo di inserzioni per serata: pubblico freddo acceso 7 giorni prima, pubblico caldo da mercoledì a
venerdì, un solo URL per inserzione (mai più varianti sulla stessa serata, altrimenti i dati si
spezzano). Soglia operativa: sotto una certa soglia di costo per coperto si alza il budget, sopra un'altra
soglia più alta si rivede l'offerta prima di alzare la spesa — i valori esatti vanno tarati locale per
locale, non copiati da qui. Struttura, budget e trappole (incluse le soglie indicative):
`references/staffetta-meta-eventi.md`.

## Passo 7 — Misura per serata
Fonte parlante dedicata (`<canale>-eventi-<serata>-<mezzo>`), lettura il giorno dopo dall'API del
gestionale di cassa, e una quota sempre dichiarata come "non attribuita" (mai forzare il 100% a una
fonte). Vedi `sistema-tracciamento-locale` per l'impianto generale di misura.

## Passo 8 — La serata scarica: diagnosi del mattino
Alla stessa ora di ogni mattina, guarda il **metro T−3**: i coperti già prenotati tre giorni prima,
confrontati con le serate passate dello stesso format (mai il valore assoluto da solo). Se sotto il
previsto: massivo con locandina e landing tracciata, più storie/reel lo stesso giorno, e si rimisura il
giorno dopo. Soglie e tabella del metro T−3: `references/finestra-e-metro-T3.md`.

## Passo 9 — Correggere un errore sul materiale
Prima cosa: fare l'inventario di **tutti** i posti dove vive il materiale dell'evento (locandina, sito,
post programmati, post pubblicati, creatività delle inserzioni, promemoria storie, stampa). Un post che
ha già preso interazioni non si cancella per un dettaglio sbagliato: si corregge la didascalia sul posto.
Checklist: `references/inventario-materiale.md`.

## Formati da provare (non ancora procedura)
- Serata fissa con **quiz a squadre e break-even** dichiarato: `references/format-serata.md` [DA PROVARE]
- **Biglietto a prezzo fisso** invece del menu libero: `references/format-serata.md` [DA VERIFICARE]
- **Menu evento per gruppi a forfait**, anche come listino "EVENTO" a 0 € su iPratico per i piatti
  inclusi: `references/format-serata.md` [DA CONFERMARE IN CASSA]

## SIAE
Il coperto alzato nelle serate con musica dal vivo può far uscire il locale dal forfait e farlo
considerare un ingresso a pagamento. **[RISCHIO DA VERIFICARE con l'agenzia SIAE del locale]** prima di
alzare il coperto per un evento: non è una conferma, è un avviso. Dettagli: `references/siae.md`.

## Regole che non si violano
- Mai citare numeri di un locale specifico (coperti, incassi, percentuali) senza prima averli
  anonimizzati o confermati col consulente di quel locale.
- Mai dichiarare il metodo "verificato su più locali clienti RBR": oggi è validato su un solo cliente RBR.
- Il metro T−3 e il conto differenziale sono anche in `previsione-coperti-e-produzione` quando esiste:
  non duplicare, rimandare.

## Definition of Done
Prima di consegnare un calendario eventi o una diagnosi di serata a un cliente: il conto differenziale è
fatto (Passo 1), la fonte di misura è dichiarata con la quota non attribuita (Passo 7), e nessun numero
di un altro locale è finito nel materiale del cliente.
