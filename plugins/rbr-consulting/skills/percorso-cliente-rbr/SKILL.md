---
name: percorso-cliente-rbr
description: In che ordine si lavora su un cliente RBR, dall'avvio al rinnovo. Check List di avvio in 4 riunioni, richiesta dati mensile, punto del lavoro, 3-4 leve una alla volta, preparazione della call, cliente deluso o che vuole disdire, stagionale, rinnovo, quando un cliente si può dire partito e a chi dare il tempo. Usala quando il consulente dice "cliente nuovo", "prima riunione", "Check List di avvio", "cosa chiedo al cliente", "mail del giorno 12", "a che punto siamo con X", "dove sono fermo", "prepara la call", "il cliente vuole disdire", "rinnovo", "cliente stagionale", "una tantum numeri", "è partito?", "a chi do la priorità". Per il CRM usa onboarding-cliente-ghl, per il setup marketing checklist-marketing-rbr.
---

# Percorso cliente RBR

> Skill condivisa da Andrea Chirivì il 2026-10-12.
> Road Map e Check List di avvio: Leo Franco. Leve, ordine dei lavori, stati del cliente: Roberto Falcon.

Le altre skill dicono **come** si fa un lavoro. Questa dice **quale** lavoro viene prima, cosa blocca il
successivo e a che punto è il cliente.

## 1. L'avvio: 4 riunioni
Quattro regole: si segue l'ordine · uno step incompleto **blocca** il successivo · si spunta **davanti al
cliente** · nessun compromesso sugli accessi. Eccezione: se il cliente parte prima con menu e marketing,
la Check List si compila comunque e i dati si raccolgono in parallelo.

Per il consulente le riunioni sono 4, per il cliente 3 (la sua prima è la nostra seconda).

| Riunione | Cosa si chiude | Skill |
|---|---|---|
| **1. On boarding** | Farlo parlare. "Qualità" e "autenticità" non valgono come risposta; target "tutti" = posizionamento non chiaro. Si consegna la Road Map Cliente e si fissa **subito** la data della 2 | `strategia-marketing-rbr` |
| **2. Conto economico, 24 mesi** | Fatture, extra fornitori, buste paga, extra dipendenti, ricavi, extra ricavi | `riconciliazione-dati-cliente` → `cdg-fatture`, `analisi-buste-paga` → `crea-cdg-cliente` |
| **3. Analisi economica** | Venduto per categorie, coperti mensili, pranzo/cena, giorni, food cost, contratti e turni | `analisi-venduto-fasce`, `foodcost-cliente`, `mappa-turni`, `analisi-modello-business` |
| **4. Accessi** | 12 canali **provati uno per uno** | `checklist-marketing-rbr` |

Voci, canali e regole del documento per il cliente: `references/check-list-avvio.md`.

**Buchi che si ripetono**: riunione 4 mai chiusa, food cost per porzione assente, personale incompleto,
extra mai dati spontaneamente, richiesta mensile mai attivata. Controllali per primi.

## 2. Ogni mese
- **Giorno 12**: mail fissa di richiesta dati, con accordi presi con commercialista e consulente del
  lavoro; sollecito se non arrivano. Claude prepara la bozza, **la manda il consulente**, mai in automatico.
  Il testo standard non esiste ancora: va validato da Leo.
- Il conto economico del mese si chiude **dopo il 12 del mese successivo**, quando sono arrivate le
  fatture. *(Roberto Falcon, contributo di Andrea Chirivì, 2026-12-07)*

## 3. Il punto del lavoro (interno, separato dal documento del cliente)
- Fatto contro le 4 riunioni. **"Dove sono fermo"** = prima riunione non chiusa.
- **"Prossimi passi"** = prime 3 voci aperte.
- Stato del cliente (sezione 5).

## 4. Le leve
- **Ordine dei lavori: conti → efficienza (menu, turni) → crescita.**
- **3-4 leve per cliente, una alla volta**, ognuna col suo "è fatto quando…". Si finisce prima di aprire
  la successiva; la prima versione buona si consegna.
- **Prima i risultati, poi i soldi.**
- Le mosse di marketing e il piano da mostrare al cliente: `piano-marketing-clienti-rbr`.
- **Il contratto decide le priorità.** Con un fisso si parte dalle leve che si vedono subito (TheFork,
  menu) e intanto si fanno i conti. Con garanzia o compenso a sviluppo la **base di confronto si fissa
  per iscritto all'inizio**: stessi mesi dell'anno prima e definizione di margine (`crea-cdg-cliente`,
  "Contratto a sviluppo").
- **Una tantum "numeri"**: conto economico → analisi economica (fasce, turni, personale) → food cost
  fatto dal cliente → relazione con le azioni (`relazione-rbr`) → proposta del percorso.

Le condizioni contrattuali non stanno nel plugin: chiedile a Roberto o Marco.

## 5. Quando un cliente è "partito"
**Partito non vuol dire "gli abbiamo fatto TheFork e il menu".** Vuol dire che i conti del locale sono
migliorati così tanto che il titolare guadagna anche se il consulente rallenta. Si giudica sul risultato
in euro, non sul lavoro fatto. Soglie e priorità fra i clienti sono interne: chiedile a Roberto o Marco.

*(Roberto Falcon, contributo di Andrea Chirivì, 2026-12-07)*

## 6. Prima della call
1. Leggi chat, vocali e call registrate (`riconciliazione-dati-cliente/references/chat-e-vocali.md`).
2. Elenco **promesso / consegnato / mai partito**. Verifica che sia partito davvero: scoprirlo in call è
   la trappola più comune.
3. Controlla i dati già arrivati **prima** di chiederli.
4. Il prossimo appuntamento spesso sta nei "prossimi passi" dell'ultima call, non in calendario: le date
   si contano dal giorno della call.
5. Non reagire come a una novità a un fatto che il cliente ha già comunicato. Niente promesse "in
   giornata" se non sono certe.

## 7. Clienti a rischio e rinnovo
- **Deluso**: prima un mese di risultati visibili, poi la proposta.
- **Vuole disdire**: porta un **numero confrontabile**; prima verifica la spesa pubblicitaria reale.
- **Stagionale in chiusura**: proponi lavoro sull'attività che resta aperta.
- **Prima del rinnovo**: chiudi i nodi economici aperti e informati sull'orizzonte del cliente.

## Definition of Done
**Avvio**: 4 riunioni chiuse nell'ordine · 12 canali provati · base di confronto scritta se il compenso è
a sviluppo · richiesta del giorno 12 attiva.
**Call**: elenco promesso/consegnato/mai partito · nessuna domanda su dati già arrivati · leva del momento
col suo "è fatto quando" · data della prossima riunione.
**Rinnovo**: numero confrontabile ricontrollato sulla fonte · nodi economici chiusi · stato deciso.
