---
name: thefork-locale
description: "Il canale TheFork di un ristorante, dai due lati: i soldi (sconto di lancio, margine del coperto scontato, commissione, quanti clienti nuovi servono per andare in pari, quando scendere, come riportarsi il cliente) e l'operatività nel Manager (leggere le prenotazioni, copiarle nel gestionale senza doppioni, disdette, chiudere una fascia o una serata, sconto contestato). Usala quando il consulente dice «attiviamo TheFork», «il 50% conviene?», «quanto ci costa davvero», «porta clienti nuovi o si prende i nostri?», «spegniamolo e vediamo», «quando scendiamo dal 50%», «Festival sì o no», «importa i TheFork», «allinea TheFork e Resmio», «chiudi TheFork stasera», «fasce a mezz'ora», «lo sconto non gliel'hanno fatto»."
---

# TheFork di un locale: conto, lancio, misura, sincronizzazione

> Skill condivisa da Andrea Chirivì il 2026-10-12.
> Linea di lancio e di uscita: Roberto Falcon (guida v2.1, mossa 1). Sync come attività programmata: Luciano Purpi. La guida ufficiale è `piano-marketing-clienti-rbr`: se qui e là si contraddicono, vale quella.

## Perché esiste
TheFork è la prima mossa del piano, ma di solito nessuno ne misura la resa. Il criterio non è quanto costa: è **quante persone in più porta**, e quanto margine lasciano.

**Resta fuori:** recensioni → `analisi-reputazione-locale`; widget senza commissione sul sito → `sito-wordpress-cliente-mcp` e `sito-wordpress-ristorante`; riassetto dei tavoli e POST su Resmio → `ottimizzazione-tavoli-resmio`; codici sconto in cassa → `campagna-locale` §4.

## Cosa chiedere (un solo messaggio)
1. Contratto: commissione (percentuale sul prezzo medio dichiarato più canone, oppure fissa a coperto), cosa ne è esente (widget, sito, social, offline), eventuali primi coperti gratis, disdetta.
2. Accesso a TheFork Manager: il login lo fa il consulente o il cliente.
3. Food cost %, scontrino medio diviso fra cibo e bevande/coperto.
4. Cassa in uso e gestionale prenotazioni; la sala copia già a mano le prenotazioni TheFork?
5. Lista clienti nel CRM, per distinguere il cliente nuovo da quello già vostro.

---

## Parte 1 — I soldi

### 1. Il conto del coperto scontato
- Lo sconto pesa **sul cibo**; bevande e coperto di norma no (si controlla nel contratto e in cassa).
- Margine a coperto = (cibo scontato + bevande + coperto, netto IVA) − food cost pieno − commissione.
- **Pareggio**: quota minima di clienti davvero nuovi = 1 − (margine TheFork ÷ margine a prezzo pieno). Sotto quella quota lo sconto costa più di quanto porta. Sale col food cost e con lo sconto; si calcola per fascia, non in media.
- `python3 scripts/conto_coperto.py --help` fa il conto e la tabella 50/30/20%. Formule ed esempio: `references/conto-e-misura.md`.
- Al titolare si dice in **coperti**, non in percentuali.

### 2. Lancio
- **50% su tutto, tutti i giorni e tutte le fasce**: si compra visibilità, TheFork premia chi converte.
- Prima di accendere, la scheda: nome, categoria e tipo di cucina giusti (anche nell'URL), foto vere, menu aggiornato coi prezzi, tutti gli slot aperti.
- Dal primo giorno: QR della fidelity sul tavolo e invito in lista nella risposta alla conferma.
- Experience, menu fissi, carta oro e coupon **non si sommano** allo sconto: va scritto e detto alla sala.
- Stagionali: si apre a inizio stagione, è una semina.
- Il piano di uscita si scrive il giorno del lancio.

### 3. Uscita e regime
- Si scende quando il locale si riempie nelle sere forti e le recensioni sono cresciute: **30% a inizio e fine servizio, 20% nelle fasce centrali**.
- Si parte dalle sere forti e si guardano i coperti ogni settimana: se calano si torna su, se tengono si può scendere ancora.
- Riferimento della v1.0 per «è il momento»: pieno stabile, 250-300 recensioni, 1.000 contatti in lista. È un orientamento, non un cancello.
- Errore tipico: togliere lo sconto troppo presto. Si perde la posizione e la si ricompra il doppio.
- 🟡 **Festival e promozioni vincolanti**: il team non ha una regola unica. Si leggono i vincoli (durata, sconto minimo, giorni) e si decide col conto del punto 1.
- 🟡 **«Presenta un ristorante»** (200 € a chi presenta e 200 € al nuovo): detto a voce, da verificare col referente TheFork.

### 4. Misurare la resa, a mese chiuso
1. Prenotazioni onorate e commissioni reali dal Manager.
2. **Sconto reale dalla cassa**, mai dalla percentuale dell'offerta: quella sovrastima il costo.
3. Nuovo o già vostro: telefono ed email contro il CRM. La maggiore frequenza dei già vostri è un tetto, non una prova.
4. Comportamento dei tavoli TheFork contro gli altri: ordinano di più, bevono meno e restano meno sui casi visti; va ricontrollato sul locale.
5. Quota di nuovi contro il pareggio del punto 1. Se la sala era già piena in quella fascia, i coperti TheFork non sono in più.

Metodo d'incrocio per iPratico, Cassa in Cloud e Z Menu: `references/conto-e-misura.md`.

### 5. «Spegniamolo e vediamo»
Il test non regge: nello stesso periodo cambiano stagione, meteo ed eventi, e si perde la posizione. Al suo posto si riduce lo sconto dove il cliente in più è certamente poco (servizi già pieni) e si guardano i **coperti totali** del locale, non quelli TheFork. Col titolare che lo odia si decide su margine e persone in più, non sull'antipatia per lo sconto.

### 6. Riportarsi il cliente
QR della fidelity al tavolo, benvenuto a chi è conosciuto solo via TheFork, buono per la **prenotazione diretta** (`strategia-marketing-rbr/references/scrigno-promo.md`), widget senza commissione sul sito. In segmentazione si segna chi arriva solo dall'aggregatore.

---

## Parte 2 — Il Manager

### 7. Passo zero: quale locale stai leggendo
Errore già successo: importate le prenotazioni di un altro cliente.
- Apri sempre l'URL `/booking/<data>/<uuid>` del locale: se l'uuid non è il suo, **fermati**.
- Controprova: i nomi di una data recente già presente nel gestionale devono combaciare. Cognomi che non sono del posto = stop.
- Un profilo Chrome per cliente.

### 8. Leggere, copiare, propagare
Procedura e snippet in `references/lettura-e-sync.md`. Le regole:
- si legge dal GraphQL interno della pagina loggata, filtrando per `operationName`;
- si confronta per **id TheFork**, poi marcatore, telefono (ultime 9 cifre) e cognome nello stesso giorno; si rilegge subito prima di ogni scrittura;
- se la sala inserisce a mano, si avvisa prima di toccare; dalle 18 si segnala soltanto, salvo richiesta;
- si riportano anche **disdette, cambi di data e di persone**; dal gestionale verso TheFork non torna niente da solo;
- gira come **attività programmata**, mai come ciclo nel browser (un caso: 41 ore fermo).

### 9. Impostazioni e casi di sala
Chiudere una fascia o una serata, fasce a mezz'ora, «lo sconto non gliel'hanno fatto»: `references/impostazioni-e-trappole.md`. Le modifiche permanenti si fanno solo con l'ok del titolare.

## Definition of Done
- [ ] Conto del coperto e pareggio fatti per fascia, con la commissione del contratto vero
- [ ] Lancio al 50% con piano di uscita scritto; scheda corretta e slot aperti
- [ ] QR della fidelity al tavolo dal primo giorno
- [ ] Misura fatta a mese chiuso, con lo sconto reale di cassa
- [ ] Se si sincronizza: locale verificato, nessun doppione, disdette propagate, N attive su TheFork = N col marcatore nel gestionale, nessuna mail partita ai clienti per errore

(contributo di Andrea Chirivì, 12/10/2026, con Roberto Falcon e Luciano Purpi)
