---
name: controllo-cassa
description: Controllo di cassa RBR su iPratico, Tilby e altre casse. Giro del mattino sull'ultimo giorno chiuso con cruscotto a semafori, conti spariti senza incasso, storni e sconti, analisi delle cancellazioni e degli ammanchi mese per mese, test del dichiarato e test POS, come parlarne al titolare. Usala quando il consulente dice "controllo cassa del mattino", "cruscotto a semafori", "il titolare sospetta che manchino soldi", "qualcuno ruba?", "qualcuno cancella i conti", "conti svuotati", "tavoli spariti", "chi storna", "archiviati ed eliminati su Tilby", "test del dichiarato", "come lo dico al titolare". Non serve per il food cost o la merce che manca (foodcost-cliente) né per caricare il CDG (riconciliazione-dati-cliente).
---

# Controllo cassa

> Skill condivisa da Andrea Chirivì il 2026-10-12.
> Criterio sulle cancellazioni e frase al titolare: Leo Franco. Estrazione iPratico: Marco Cuccaro e Luciano Purpi.

## Perché esiste
Il bersaglio sono i **conti che spariscono senza scontrino e senza preconto**. Il blu preconto non è un
ammanco: è incasso per altra via. Quasi tutti gli allarmi si sciolgono con una lettura giusta dei dati:
prima si escludono gli errori di lettura, poi si guarda l'andamento, solo alla fine si parla col titolare.

## Prima di tutto
- **PIN personali.** Se più operatori usano lo stesso PIN l'analisi per persona **non vale**. Conti
  generici oscurati (mai cancellati), permessi di storno e sconto decisi dal titolare. Su iPratico:
  `estrai-dati-ipratico/references/scritture-portale.md`.
- **Dati da**: `estrai-dati-ipratico` (accesso, token, date, ritenzioni), `dati-delivery-portali`
  (ordini delle piattaforme), `crea-cdg-cliente` (costi per il pareggio), turni della settimana.
- **Lettura per cassa**: iPratico → `references/ipratico.md` · Tilby → `references/tilby.md`. Altre
  casse: stesso metodo, ma verifica se le righe cancellate restano dentro i totali.

## A. Il giro del mattino (ultimo giorno chiuso)
1. Leggi e **salva subito i grezzi**: totali, sessioni, chiusura Z, sospesi, storni e cassetto, tavoli
   e asporti, preconti e stampe, ordini. Su iPratico gli ordini restano ~3 giorni.
2. **Z mancante?** Può essere fatta ma non salita: manca la chiusura, non l'incasso.
3. **Classifica ogni ordine**: *chiuso* · *incassato per altra via* (blu preconto) · *liberato senza
   incasso* (nessuna sessione, nessun preconto, totale sopra zero). Solo il terzo è un segnale.
4. **Guarda la durata**: oltre 3 minuti con un tavolo vero = gente che ha consumato. 0-1 minuto senza
   tavolo = ordine lampo (personale, asporto annullato, delivery): si misura, non è un allarme.
5. Passa la checklist qui sotto **prima di allertare**.
6. Compila il cruscotto a semafori: `references/semafori-e-controllo-continuo.md`.

### Checklist degli errori di lettura
- [ ] Tavolo svuotato preso da solo (può essere un conto pagato alla romana)
- [ ] Tavolo **ribattuto** con un ordine nuovo, o secondo giro sullo stesso tavolo
- [ ] Divisioni e spostamenti di conto contati come storni
- [ ] Ordini lampo che sono asporti o delivery battuti solo per mandare la comanda
- [ ] Ordini arrivati da un'app esterna (API pubblica)
- [ ] Due ordini aperti sullo stesso tavolo
- [ ] Coperti azzerati contro semplice cambio di voce del coperto
- [ ] Registro stampe vuoto: **non è un'assoluzione**, può non essere attivo
- [ ] Residui dei giorni prima; tavoli con lo stesso nome in sale diverse

## B. Sospetto di ammanchi
**1. Dati da chiedere, in un solo messaggio**, e da salvare grezzi: riepilogo mensile di cassa
(scontrinato, non scontrinato o archiviato, eliminati); righe eliminate con **chi cancella**; righe di
vendita; incassi giornalieri segnati dal titolare; estratti POS e Satispay; permessi utenti della cassa;
turni con chi era in cassa; giorni di presenza del titolare.

**2. Le cancellazioni sono come un costo fisso: costanti. L'allarme è il salto.** Serve una serie mese
per mese di almeno 6-12 mesi, mai un mese da solo, più una soglia mensile di avviso.

**3. Non sommare fenomeni diversi.** Scomponi il "cancellato": quote di conti divisi · correzioni su
conti poi scontrinati · correzioni su conti chiusi altrove · ribattuti o spostati · **tavoli svuotati e
mai chiusi**. Solo l'ultima voce è materia di sospetto, ed è un **tetto**, non una perdita certa. Il blu
preconto non si somma mai alla Z.

**4. Il segnale tipico**: il non scontrinato crolla mentre gli eliminati salgono. Si legge contro le
presenze del titolare, chi **cancella** (non chi ha battuto) e l'ora (a fine pasto).

**5. Test del dichiarato**, mese per mese: cassa (scontrini + non scontrinato) + spariti, contro quanto
segna il titolare. Tre esiti: i soldi gli arrivano comunque · spariscono anche per lui · il dichiarato
sta sotto la cassa.

**6. Test POS**: incassato elettronico **maggiore** del battuto elettronico = conto pagato con carta e
poi cancellato. Non dipende dalla parola di nessuno.

**7. Telecamere**: l'orologio è spesso sfasato. Misura lo scarto su uno scontrino di ora nota, converti
l'ora di cassa (attenzione alle API in UTC), controlla anche la data e rimisura dopo qualche settimana.

### Errori da non rifare
- Coperti cancellati ≠ ammanco: fra persone e coperti battuti c'è uno scarto strutturale.
- "Chiuso" è lo stato al giorno dell'estrazione, può cambiare.
- Il test "il prodotto riappare su un altro conto" non vede i conti divisi.
- Niente percentuali senza fonte né numeri sentiti in riunione e non ricontrollati.
- Oltre i giorni di ritenzione si sa solo se un conto è stato scontrinato o no: il blu preconto non si
  distingue più. **Va detto**, mai spacciare il totale per ammanco.

## C. Portarlo al titolare
- **Solo a voce** (regola di `relazione-rbr`, "Mai per iscritto al cliente"): né cifra né causa in
  messaggi, chat o relazioni.
- La frase: «**qualcuno sta cancellando, tu lo sai?**». Mai «ci stai fregando».
- Niente nomi di operatori, soprattutto se il campo dice chi ha *battuto* e non chi ha cancellato.
- Niente numeri fragili: prima si ricontrollano e si allineano fra consulenti.
- Per iscritto vanno solo regole e controlli: permessi di cancellazione, motivo obbligatorio, PIN
  personali, controllo giornaliero o mensile.

## Confini
Merce che manca, teorico contro reale: `foodcost-cliente/references/caccia-allo-spreco-teorico-vs-reale.md`
· endpoint e date: `estrai-dati-ipratico` · sconti e pareggio settimanali: `kpi-sheet-cliente`.

## Stato
Metodo provato su **un** locale iPratico (39 giornate). Soglie **da tarare** per ogni locale; manca il
collaudo su un secondo. Il plugin non contiene script per il cruscotto: si compila col metodo.

## Definition of Done
- [ ] Grezzi salvati lo stesso giorno
- [ ] Checklist degli errori di lettura passata prima di ogni allarme
- [ ] "Cancellato" scomposto per natura, niente somme di fenomeni diversi
- [ ] Serie di almeno 6-12 mesi prima di parlare di ammanco
- [ ] PIN condivisi verificati prima di qualunque lettura per operatore
- [ ] Numeri ricontrollati; al titolare solo a voce, senza nomi
