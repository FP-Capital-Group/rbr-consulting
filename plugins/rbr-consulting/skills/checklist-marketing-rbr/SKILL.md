---
name: checklist-marketing-rbr
description: >-
  La checklist master del sistema marketing RBR: cosa controllare e come si monta, dalla fonte di
  traffico al cliente che torna. Tre modi d'uso: (1) SETUP di un cliente nuovo (accessi, CRM GHL,
  servizio, tracciamento, coupon, fonti di traffico, recensioni, crescita, collaudo); (2)
  CONTROLLO settimanale, mensile e trimestrale che chiude con max 3 azioni; (3) STATO: cosa è
  attivo e cosa manca su un cliente, con aggiornamento del foglio "RBR - Stato marketing clienti".
  Mappa 21 fonti di traffico: dove atterrano, come firmano il canale, cosa parte dopo. L'ordine
  delle mosse sta in piano-marketing-clienti-rbr. Usala quando il consulente dice "checklist
  marketing", "cosa manca a X", "fammi il giro di verifica di X", "controllo mensile", "setup
  marketing del cliente nuovo", "quali fonti di traffico attiviamo", "stato marketing clienti",
  "aggiorna il foglio di stato", "wi-fi marketing", "sondaggio clienti", "perché il cliente non ha
  contatti nel CRM".
---

# Checklist marketing RBR

> v1.0, 03/10/2026: bozza Claude (memorie + skill) fusa con la checklist di Luciano Purpi (verifiche sul
> campo su Mister Pizza, Dirigì, Barresi, Red Mike, Noolas, Duilio, Geb Garden, Love), approvata da Marco.
> Il documento completo è in `references/checklist-master.md`: **leggilo prima di lavorare**.
> **Ordine delle mosse e criterio per passare alla successiva:** `piano-marketing-clienti-rbr` (guida ufficiale v2.1, 15 mosse). Questa checklist dice **cosa controllare e come è montato**, la guida dice **cosa viene prima**. Se si contraddicono vale la guida.
> **Offerte pubblicizzate su Meta** (degustazioni, menù, serate, coupon): segui `references/regola-offerte-meta.md` — modulo Meta → WhatsApp + email subito → 3 promemoria, offerta da prenotare ≠ coupon (regola Marco 07/12/2026).
> Versione PDF impaginata RBR (da girare a colleghi o mostrare al cliente): `references/Sistema_Marketing_RBR_Checklist_v1.pdf` (⚠️ è la v1.0 di ottobre: su TheFork, sondaggi, offerte e fidelity vale questa skill, non il PDF).
> Migliorie integrate il 12/10/2026 da verifica sul campo di Andrea Chirivì (con contributi di
> Roberto Falcon, Luciano Purpi e Leo) — vedi nota in testa a `references/checklist-master.md`.

## La regola che tiene insieme tutto
Ogni fonte di traffico deve:
1. **atterrare** in un posto che cattura il contatto;
2. **lasciare la firma del canale** sulla prenotazione;
3. **far partire qualcosa dopo**.

Se una delle tre manca, quella è spesa, non marketing.

**Le 3 misure standard RBR:**
- **costo per prenotazione** (onorata);
- **% di coperti con un contatto nel CRM**;
- **imbuto del coupon**: consegnati → scaricati → riscattati.

CPC, CTR e like non sono risultati. Sopra a tutte c'è il **MOLD diretto**: è il numero con cui si giudica ogni mossa.

**L'ordine tecnico non si salta:** accessi → CRM → servizio → tracciamento → coupon provato → fonti gratuite → pubblicità. Mai comprare traffico prima che CRM e servizio reggano. Vale dentro l'ordine commerciale delle 15 mosse, e il marketing parte solo col cancello chiuso (conto economico, turni, food cost, menu nuovo, KPI).

## Il foglio di stato
[RBR - Stato marketing clienti](https://docs.google.com/spreadsheets/d/1CeZDWC3kyyof9N0bLuO0gaWghmWO8IgfMIHP82OoqGo/edit) (ID `1CeZDWC3kyyof9N0bLuO0gaWghmWO8IgfMIHP82OoqGo`). Ha tre tab:

- **Stato**: 39 voci × 12 clienti (colonne D–O, intestazioni in riga 3, voci nelle righe 4–42, percentuale in riga 43). Valori ammessi (menu a tendina):
  - `sì`, `a metà`, `da fare`;
  - `?` = mai verificato, NON vuol dire che manca;
  - `non serve`, `bloccato`.
- **Controllo mensile**: una riga per cliente per mese. Si compilano spesa ads, prenotazioni, coperti, coperti con contatto e coupon; costo per prenotazione, % copertura e % riscatto sono formule. Si chiude con le 3 azioni.
- **Prossime mosse**: cliente, mossa, sezione, responsabile, scadenza, stato (`da fare` / `in corso` / `fatto`).

Accesso: condiviso con Marco, Luciano e il service account `fp-cdg-service@fp-cdg-automation.iam.gserviceaccount.com` (vedi `cdg-fatture/google-accessi.md`).

Trappole del foglio:
- ⚠️ La lingua del foglio è **it_IT**: le formule si scrivono con il **punto e virgola** e i nomi italiani (`SE`, `CONTA.SE`, `CONTA.VALORI`, `LUNGHEZZA`). Con le virgole esce `#ERROR!`.
- Cliente nuovo = nuova colonna dopo l'ultima. Poi va estesa la riga 43, e con lei le convalide e i colori.
- Si scrive cella per cella, **mai sovrascrivere il foglio intero**.

## Modo 1: SETUP di un cliente nuovo
Segui `references/checklist-master.md` sez. 3 nell'ordine. **Prima degli accessi, fai l'onboarding
di Roberto** (sez. 3.0a): foto di partenza congelata (MOLD, coperti/incasso, contatti, recensioni,
Profilo Google, spesa marketing, chi fa cosa oggi) + kickoff di un'ora col titolare. Senza foto non
si dimostra il risultato. Per ogni blocco usa la skill operativa:

| Blocco | Skill da usare |
|---|---|
| 3.0a Onboarding: foto di partenza + kickoff | — (vedi sopra) |
| 3.0 Accessi (anche foto router, cellulare di chi riceve gli avvisi, informativa privacy) | — (chiedere al cliente in un solo messaggio) |
| 3.0b Uscita da un'agenzia esterna (se presente) | — (sequenza in `references/checklist-master.md` sez. 3.0b) |
| 3.1 CRM: sub-account, ponte, campi, tag, flussi 01–09, dominio mail | `onboarding-cliente-ghl` |
| 3.1 WhatsApp + 3.2 Servizio: conferma, promemoria, orecchio, STOP | `whatsapp-ghl-locale` |
| 3.3 Tracciamento | `sistema-tracciamento-locale`, `google-ads-conversione-controllo`, `analytics-ristorante` |
| 3.4 TheFork (mossa 1: conto, lancio al 50%, misura, sync) | `thefork-locale` |
| 3.4 Meta + Google Ads | `adv-ristorante` (strategia: `strategia-marketing-rbr`, mercato: `market-discovery-ristorante`) |
| 3.4 Profilo Google | `google-business-ristorante` |
| 3.4 Sito / SEO / landing | `sito-wordpress-ristorante` (sito nuovo), `sito-landing-ristorante`, `sito-wordpress-cliente-mcp`, `seo-local-ristorante` |
| 3.4 Agente vocale | `agenti-vocali-deepagent` |
| 3.4 Bot Conversation AI | `bot-risposte-ghl` |
| 3.4 Wi-Fi con portale | `references/wifi-portale.md` (in questa skill) |
| 3.4 Coupon / QR / campagne | `campagna-locale`; quale promo: `strategia-marketing-rbr/references/scrigno-promo.md` |
| Guide / lead magnet (mossa 15) | `strategia-marketing-rbr/references/lead-magnet.md` |
| Social del locale (mossa 6) | `social-locale`; analisi del profilo: `strategia-marketing-rbr/references/analisi-profilo-instagram.md` |
| 3.5 Reputazione | `risposte-recensioni-ai-ghl`, `analisi-reputazione-locale` |
| 3.5 Sondaggi di soddisfazione e profilazione (mosse 12 e 13) | `references/sondaggi-standard.md` (in questa skill) |
| 3.6 Benvenuto, newsletter, lancio (mossa 10) e catenaria | `funnel-email-crm` + `mail-funnel-ghl`; Pienissimo: `catenaria-pienissimo` |
| 3.6 Segmentazione / riattivazione | `segmentazione-rfm` |
| Problemi tecnici | `diagnosi-suite` |

**Fine setup.** Per ogni fonte accesa:
1. fai una prenotazione di prova (contatto VERO, mai un numero inventato);
2. verifica su Resmio il canale e il codice;
3. verifica in GHL che il contatto sia nato con la fonte.

Poi compila la colonna del cliente nel foglio e la **Scheda cliente** (sez. 5 del master) nella memoria del cliente.

## Modo 2: CONTROLLO RICORRENTE
Sez. 4 del master (dove sono anche i dettagli di metodo citati sotto).
- **Settimana**:
  - conversazioni senza risposta (devono essere zero) — presidiata da una persona precisa prima di ogni invio di massa, eventualmente con una sentinella ogni 10 minuti nelle ore di servizio;
  - richieste del bot inserite su Resmio;
  - chiamate DeepAgent fallite;
  - negative trattenute;
  - sync TheFork vivo;
  - errori nei flussi;
  - annunci bocciati e landing in 404;
  - **provenienze**: prenotazioni per canale, zero col dominio del sito come source, controllo su un orologio che non dipende da un Mac acceso;
  - cruscotto in 5 numeri: arrivati, coupon usati/scaricati, prenotazioni da Google, % senza fonte, speso al giorno;
  - nelle prime settimane dopo ogni accensione, anche: Statistiche WhatsApp, cruscotto dell'agente, contatori dei TAG, Conversazioni → Non letto.
- **Mese**: si riempie una riga in «Controllo mensile».
  - costo per prenotazione per canale;
  - % coperti con contatto, **% coperti prenotati** (su quelli battuti in cassa) e **% prenotazioni senza fonte**;
  - tavoli aperti in cassa contro tavoli sul gestionale;
  - imbuto coupon (consegnati → scaricati → riscattati → **tornati**);
  - qualità del numero WhatsApp;
  - media delle recensioni in arrivo;
  - coerenza di orari, menu e prezzi su tutti i canali;
  - **riunione mensile**: MOLD contro l'anno prima, coperti reali contro i break-even, spesa/provvigioni sul fatturato, contatti nuovi per fonte, iscritti/visite fidelity — contro la foto di partenza, non contro la sola attività fatta.
- **Trimestre**:
  - soglie della catenaria;
  - offerta d'ingresso che rende di più;
  - budget per stagione e per lingua;
  - pulizia degli accessi, col metodo in `references/checklist-master.md` sez. 4;
  - RFM;
  - analisi reputazione.

Ogni giro chiude con **massimo 3 azioni**, ognuna con il numero che la giustifica, scritte con lo
schema **CHECK → ACTION → CONTROL → NEXT**. Le azioni vanno in «Prossime mosse».

## Modo 3: STATO / giro di verifica
1. Leggi la colonna del cliente nel tab Stato.
2. Per ogni `?` e `a metà` verifica davvero, API-first:
   - GHL via `ghl2-<cliente>`;
   - Google Ads e Meta via MCP;
   - Resmio e iPratico via API;
   - il browser solo come ultima risorsa.
3. Prepara l'anteprima delle celle da cambiare (voce, valore vecchio → nuovo, prova) e mostrala al consulente.
4. Dopo l'ok scrivi solo quelle celle.
5. I buchi diventano righe in «Prossime mosse».

**Variante estesa** (contributo di Andrea Chirivì), quando il giro standard sulle 39 voci del
foglio non basta: 1) requisiti presi da tutte le fonti (Roberto, Leo, Marco, Luciano, Mastermind,
chat consulenti, skill); 2) mancanze grezze; 3) mancanze distinte; 4) verifica su file e dal vivo;
5) priorità P1/P2/P3. Esce: a che mossa della guida v2.1 siamo (la prima il cui «È fatta quando» non è vero), dove siamo nella roadmap, il cancello che
blocca, 3-4 leve. Si ricontrolla a 30 giorni.

## Regole che valgono per tutti (sez. 6 del master)
**Offerte**
- A tutta la lista: newsletter settimanale senza sconti e **un solo lancio al mese**, sulla sera più debole, con il conto fatto prima (mossa 10).
- Fidelity a soglie di visita dichiarate: 3ª, 6ª, 10ª (mossa 11).
- **Sconto individuale automatico solo a chi ha smesso di venire**, e mai prima di 90 giorni dalla visita. A 30 e 60 giorni si manda un motivo per tornare, senza sconto.
- Tetto delle offerte individuali automatiche: 3 gesti all'anno a testa, di cui al massimo 1 sconto. Il lancio mensile e i premi della fidelity non contano.
- Freno: chi torna 3 volte di fila solo con lo sconto esce dalle offerte per 12 mesi.

**Messaggi di prenotazione**
- Mai chiedere di confermare.
- Conferma e promemoria hanno **un solo pulsante, «Modifica o annulla»**, che porta al link di gestione Resmio.
- Mai messaggi di notte o mentre i clienti sono a tavola.

**Contenuti e destinatari**
- Nei messaggi automatici solo cose sempre vere.
- Il premio **a sorpresa** ai fedeli non è uno sconto e non nomina il numero di visite; quelli della fidelity invece sono dichiarati prima.
- Campagne solo a chi ha il `consenso-marketing`.
- Anteprima al cliente prima di qualunque invio.

## Trappole più care (sez. 8 del master, elenco completo lì)
- **Profilo Google:** orari sbagliati (Barresi, ~7–8k € persi).
- **Google Ads:** conversione = clic nel widget, invece della prenotazione onorata.
- **Meta:** pixel dentro l'iframe GHL.
- **Resmio:** `widget.js` riscrive il canale.
- **Flussi GHL:**
  - tag che si sommano, invece dell'innesco sul campo di stato;
  - bot senza azione «Attiva un flusso di lavoro»;
  - SMS alla sala senza sistema telefonico;
  - richiesta recensione mai partita.
- **Coupon:** riscatto senza meccanismo in sala (Noolas 646 → 60).
- **Recensioni:** premio e link a Google nello stesso messaggio = incentivo vietato.
- **TheFork:** sync lanciato nel browser, invece che come attività programmata.

## Wi-Fi con portale
È la leva che porta la copertura dei contatti dal ~40% all'85–90% (insieme al QR in cassa). Rende col tempo: nella guida è la mossa 14, non si anticipa alle prime.
- **Kit:** EAP650 (amazon.it/dp/B09TYX13F2, ~100 €) + controller OC200 (amazon.it/dp/B07GX6GVB6, ~110 €, **obbligatorio**) + switch se servono porte.
- **Cosa non funziona:** i router degli operatori (Vodafone Station, Optima ADB).
- **Setup completo, domini pre-accesso e trappole:** `references/wifi-portale.md`.
- **Privacy:** titolare è il locale, **RBR non è responsabile del trattamento**. Il consenso marketing è sempre facoltativo, il Wi-Fi non può dipendere da quello.

## Definition of Done
- [ ] Setup: ogni blocco 3.0–3.7 verde o segnato `non serve` con il motivo
- [ ] Una prenotazione di prova per ogni fonte accesa, verificata su Resmio e su GHL
- [ ] Colonna del cliente aggiornata nel foglio di stato (nessun `?` sulle voci toccate)
- [ ] Scheda cliente compilata nella memoria del cliente
- [ ] Prossime mosse scritte, con responsabile e scadenza
