# Le 15 mosse — schede operative

Ogni scheda: **Perché** (da dire al titolare) · **Decide il consulente** · **Fa Claude** · **Skill** · **Messaggi** (quelli che il consulente scrive a Claude; se il consulente non li usa, segui comunque i passi) · **È fatta quando** · **Errore tipico** · **Numero da guardare**.

Le parti tra [parentesi quadre] vanno chieste al consulente se non le hai già.

---

## Blocco 1 · I coperti subito

### Mossa 1 — TheFork
**Perché:** la gente su TheFork ha già deciso di mangiare fuori e sta scegliendo dove. Coperti in pochi giorni, nessun costo fisso, ogni coperto lascia una recensione.

**L'accensione non ha bisogno di Claude:** la fa il consulente parlando con il referente TheFork del cliente. Se il consulente ti chiede aiuto per accendere, dagli la lista qui sotto. Conto del coperto, misura della resa, chiusura di fasce e copia delle prenotazioni nel gestionale: `thefork-locale`.

**Le promo, sempre le stesse:**
- **Lancio:** 50% su tutto, tutti i giorni e tutte le fasce. Si compra visibilità: TheFork premia chi converte, il locale sale nei risultati, arrivano coperti e recensioni.
- **Dopo il lancio** (quando il locale si riempie nelle sere forti e le recensioni sono cresciute): 30% nelle fasce di inizio e fine servizio, 20% nelle fasce centrali.
- Coperti sotto controllo settimana per settimana: se calano si torna su, se tengono si può scendere ancora.

**Cosa chiedere al referente:** nome, categoria e tipo di cucina giusti (un locale che non fa più pizza non deve risultare «pizzeria», nemmeno nell'URL); foto vere e menù aggiornato; tutti gli slot aperti, anche quelli «morti»; lo sconto della fase; la commissione per coperto del contratto (serve per il MOLD diretto).

- **È fatta quando:** scheda corretta, slot aperti, sconto di lancio attivo.
- **Errore tipico:** togliere lo sconto troppo presto: si perde la posizione e la si ricompra il doppio.
- **Numero:** coperti TheFork a settimana per fascia, recensioni nuove.

### Mossa 2 — Delivery (solo se il locale si presta)
**Perché:** raccoglie una domanda che esiste già e porta fatturato in una settimana. Si fa solo se i piatti reggono il viaggio (pizza, panini, burger, primi robusti sì; carne al sangue e impiattamenti costruiti no) e la cucina regge il doppio flusso.

**Questa mossa non ha bisogno di Claude:** la fa il consulente con il referente delle piattaforme delivery.

**Le due promo:**
- **A · 2×1 sul prodotto più venduto**, con un leggero aumento di prezzo che copre il food cost del secondo pezzo. Aumento minimo = food cost del secondo pezzo ÷ (1 − commissione). Esempio: food cost € 1,50, commissione 30% → + € 2,14, arrotondato a + € 2,50.
- **B · 30% su tutto il listino** (da testare): prima si alza il listino delivery del 15%, poi si mette il 30%. Sul prezzo di partenza lo sconto reale è circa il 20% (1,15 × 0,70 = 0,805).
- Se il titolare non vuole ritoccare i prezzi, la promo non si fa.

- **È fatta quando:** decisione presa; se si fa, promo attiva con prezzi ritoccati.
- **Errore tipico:** il 2×1 allo stesso prezzo.
- **Numero:** ordini a settimana, margine per ordine dopo commissione. Per estrarre i dati dai portali: `dati-delivery-portali`.

### Mossa 3 — Il posizionamento
**Perché:** Google, sito, social e inserzioni devono già dirlo. La direzione c'è nel piano di sviluppo e nel menù nuovo: qui si chiude la promessa in una riga e si verifica che passi **le quattro regole** (se ne salta una, non regge):

| Regola | Domanda |
|---|---|
| 1 · Domanda | Tanta gente cerca quel tipo di cucina o quel piatto? Ricerche Google, guide, classifiche? |
| 2 · Margine | È uno dei piatti o delle categorie che dal menu engineering lasciano più margine in euro? Se se ne vendesse il 30% in più, il MOLD diretto salirebbe? |
| 3 · Credibilità | Cosa raccontiamo sul perché siamo diversi: preparazione, materia prima con nome e provenienza, premi con anno e giuria, recensioni. Prove, non aggettivi. Test della sostituzione: con il nome del concorrente la frase resta vera? Allora non è una prova |
| 4 · Scalabilità | Sta in una scheda tecnica o in una procedura, o solo nelle mani di una persona? |

**Decide il consulente:** la promessa, le tre prove, l'approvazione del titolare.
**Fa Claude:** legge e conta le recensioni, incrocia con il menu engineering, verifica la domanda in zona e i concorrenti, propone 2–3 promesse con il controllo delle quattro regole e il test della sostituzione, prepara la scheda di posizionamento.
**Skill:** strategia-marketing-rbr, analisi-reputazione-locale, market-discovery-ristorante, menu-engineering, relazione-rbr.

**Messaggio 1 · trovare la promessa**
> Cliente [nome, città]. Siamo alla mossa 3 della Guida Marketing RBR: il posizionamento. Materiale: piano di sviluppo in [file], menu engineering in [file]. Usa le skill strategia-marketing-rbr, analisi-reputazione-locale e market-discovery-ristorante. 1) Leggi le recensioni Google e TheFork degli ultimi 12 mesi e conta cosa citano di più: piatti, tipo di cucina, luogo, persone. 2) Dal menu engineering dimmi le tre categorie o i tre piatti che lasciano più margine in euro. 3) Verifica la domanda: quanto si cerca in zona quel tipo di cucina o quel piatto, e chi sono i tre concorrenti più forti. Poi proponimi 2 o 3 promesse in una riga; per ognuna dimmi se passa le quattro regole, con i numeri, e fai il test della sostituzione con i tre concorrenti.

**Messaggio 2 · consegnarla**
> Abbiamo scelto la promessa «[promessa]». Preparami la scheda di posizionamento da far approvare al titolare, come documento Word con la grafica RBR (relazione-rbr): promessa in una riga, tre prove ognuna con un numero, un nome o un anno, la frase dei camerieri, la prima riga del menù, la descrizione per Google, la bio di Instagram.

- **È fatta quando:** promessa approvata dal titolare, passa le quattro regole. Non si cambia per sei mesi.
- **Errore tipico:** posizionarsi su un aggettivo («qualità», «genuino»).
- **Numero:** quota di recensioni nuove che citano la promessa.

### Mossa 4 — Google e presenza online
**Perché:** metà della gente che entra in un ristorante ci arriva da Google Maps. Il profilo Google è la vera home page del locale, gratis. Prima di mandare traffico si chiudono le falle: stesso nome, indirizzo, telefono e sito ovunque.

**Decide il consulente:** approva categoria e descrizione; chiede al titolare foto e accessi; decide il budget della campagna sul nome.
**Fa Claude:** audit come un cliente (Google, Maps, TheFork, TripAdvisor, Restaurant Guru, PagineGialle, Yelp, Facebook, Instagram) con tabella delle falle; scheda Google (categoria principale sulla promessa + 2–3 secondarie, descrizione, attributi, orari e festivi, menù, link prenotazione, domande e risposte, 20–30 foto, un post a settimana); risposte alle recensioni; campagna Google Ads sul nome.
**Skill:** google-business-ristorante, seo-local-ristorante, risposte-recensioni-ai-ghl, adv-ristorante.

**Messaggio 1 · l'audit**
> Cliente [nome], indirizzo [indirizzo], telefono [numero], sito [indirizzo web]. Siamo alla mossa 4 della Guida Marketing RBR. Usa google-business-ristorante e seo-local-ristorante. Cerca il locale come lo cercherebbe un cliente su Google, Maps, TheFork, TripAdvisor, Restaurant Guru, PagineGialle, Yelp, Facebook, Instagram. Fammi una tabella delle falle (nome o categoria sbagliati, profili doppi, orari diversi, telefoni vecchi, foto vecchie, recensioni senza risposta): per ognuna cosa correggere, dove, e se lo puoi fare tu o serve il titolare.

**Messaggio 2 · la scheda Google**
> Ho aperto il profilo Google Business di [nome] e sono loggato. Usa google-business-ristorante. La promessa è «[promessa]». Imposta la categoria principale sulla promessa e due o tre secondarie, riscrivi la descrizione, controlla attributi, orari e orari speciali, menù e link di prenotazione, scrivi otto domande e risposte con quelle che arrivano al telefono. Mostrami tutto prima di salvare. Poi preparami i post Google delle prossime quattro settimane.

**Messaggio 3 · recensioni e nome**
> Usa risposte-recensioni-ai-ghl e attiva le risposte automatiche alle recensioni Google di [nome] nel tono RBR; per le negative preparami le bozze e aspetta il mio ok. Poi con adv-ristorante crea su Google Ads la campagna sul nome del locale, [5] euro al giorno. Non pubblicarla finché non approvo.

- **È fatta quando:** nessuna falla aperta, categoria sulla promessa, foto caricate, primo post uscito, recensioni tutte risposte, campagna sul nome accesa.
- **Errore tipico:** ignorare il tema ricorrente delle recensioni negative (attese, porzioni): va sistemato prima di portare volume.
- **Numero:** visualizzazioni, chiamate, indicazioni, prenotazioni dalla scheda.

### Mossa 5 — Sito con SEO e pop-up
**Perché:** è dove atterra tutto quello che pagheremo dopo. Chi arriva deve capire in 5 secondi la promessa e prenotare in un tocco da telefono. Il sito si fa sempre sull'hosting e sul dominio del cliente, mai su server RBR.

**Decide il consulente:** sistemare o rifare; il regalo del pop-up (coupon dell'offerta del mese o benvenuto della fidelity).
**Fa Claude:**
- *Prima delle campagne:* titolo con la formula di `seo-local-ristorante` §2; PRENOTA fisso visibile da telefono; pagina Prenota; telefono cliccabile; GA4, pixel Meta e conversione sulla prenotazione (rispettando il banner cookie), testati con una prenotazione di prova.
- *Poi:* sito leggibile da telefono, promessa e tre prove in prima schermata, menù in testo, una pagina per ogni ricerca della gente, dati strutturati Restaurant, versione inglese se arrivano turisti, Search Console e mappa del sito, pop-up con modulo nome/email/WhatsApp/CAP/data di nascita collegato al CRM.
**Skill:** seo-local-ristorante, sito-wordpress-cliente-mcp (sito esistente), sito-wordpress-ristorante (sito nuovo), analytics-ristorante, google-ads-conversione-controllo.

**Messaggio 1 · sistemare o rifare?**
> Cliente [nome], sito [indirizzo web]. Siamo alla mossa 5 della Guida Marketing RBR. Promessa: «[promessa]». Usa seo-local-ristorante e fai l'audit del sito come lo vede un cliente da telefono e come lo vede Google: titoli e descrizioni, velocità, leggibilità da telefono, pulsante prenota, menù in testo o solo PDF, dati strutturati, Search Console. Dimmi se conviene sistemarlo (sito-wordpress-cliente-mcp) o rifarlo (sito-wordpress-ristorante), perché, e quanto lavoro serve.

**Messaggio 2 · il minimo prima delle campagne**
> Collegati al sito WordPress di [nome] con sito-wordpress-cliente-mcp e guidami nel collegamento. Mi servono: titolo con la formula di seo-local-ristorante (categoria + città, poi il nome); PRENOTA fisso in alto visibile da telefono; pagina Prenota con [TheFork / modulo del CRM]; telefono cliccabile. Poi con analytics-ristorante e google-ads-conversione-controllo installa GA4, pixel Meta e la conversione sulla prenotazione rispettando il banner cookie. Alla fine facciamo una prenotazione di prova e mi mostri che è registrata.

**Messaggio 3 · SEO e pop-up**
> Ora il SEO del sito di [nome] con seo-local-ristorante: una pagina per ogni cosa che la gente cerca ([ricerche]), ognuna con titolo, descrizione e foto proprie; promessa in prima schermata con le tre prove; menù in testo; dati strutturati; versione inglese delle pagine principali; Search Console e mappa del sito. Poi il pop-up con [regalo] e modulo nome, email, WhatsApp, CAP, data di nascita collegato al CRM. Mostrami le pagine prima di pubblicarle.

- **È fatta quando:** da telefono in 5 secondi si capisce la promessa e si prenota in un tocco; la prenotazione di prova è nelle conversioni.
- **Errore tipico:** comprare traffico verso un sito che non converte.
- **Numero:** click su PRENOTA e telefono, contatti dal pop-up (sotto il 2% si riscrive).

---

## Il problema: il locale ha una lista?
Conta i contatti con email o WhatsApp **e consenso marketing** (CRM, export prenotazioni, vecchie liste, struttura ricettiva collegata).
- **≥ 1.000** → strada «lista»: 10 → 11 → 6 → 7 → 8 → 9.
- **< 1.000** → strada «senza lista»: 6 → 7 → 8 → 9 → 10 → 11.

> Cliente [nome]. Usa checklist-marketing-rbr. Conta i contatti nel CRM [GoHighLevel / Pienissimo / Cooperto / altro] e nelle fonti [export prenotazioni, vecchie liste, struttura ricettiva]: quanti con email, quanti con WhatsApp, quanti con consenso marketing, da dove arrivano. Siamo sopra o sotto i 1.000? Quale ordine seguiamo per le mosse da 6 a 11?

---

## Blocco 2 · Acquisizione

### Mossa 6 — Social media manager con il posizionamento
**Perché:** il posizionamento entra in testa per ripetizione; i social sono il posto per ripeterlo ogni giorno, e le inserzioni hanno bisogno di video e foto veri. Fuori si affida **solo la produzione**: strategia, brief e campagne restano RBR.

**Decide il consulente:** chi gira e pubblica; approva brief e calendario; diritti d'uso del materiale anche per le inserzioni, scritti nel contratto.
**Fa Claude:** brief (promessa, prove, quattro filoni — processo, persona, territorio, prova — con esempi, temi vietati, tono, formati, frequenza, chi approva); elenco riprese per ogni offerta (9:16, 4:5, foto, cosa si vede nei primi 3 secondi, date di consegna); controllo mensile del calendario; scelta del materiale per le inserzioni.
**Skill:** strategia-marketing-rbr (per la fotografia di partenza del profilo: `references/analisi-profilo-instagram.md`), relazione-rbr.

**Messaggio 1 · il brief**
> Cliente [nome]. Siamo alla mossa 6 della Guida Marketing RBR. Il social media manager è [nome]. Promessa: «[promessa]», prove: [prove]. Usa strategia-marketing-rbr e scrivimi il brief da consegnargli: promessa, prove, i quattro filoni con tre esempi di post ciascuno, temi vietati, tono, formati, frequenza, chi approva e quando. Aggiungi l'elenco delle riprese per le offerte [offerte] con formati 9:16, 4:5 e foto, cosa si vede nei primi 3 secondi e le date di consegna. Scrivi che i diritti d'uso valgono anche per le inserzioni. Preparalo come Word con la grafica RBR.

**Messaggio 2 · ogni mese**
> Ecco il calendario del mese del social media manager di [nome]: [allegato]. Controllalo post per post sulla promessa e sul tono RBR, dimmi cosa tenere e cosa cambiare e scrivimi la risposta da mandargli.

- **È fatta quando:** brief consegnato, primo calendario approvato, materiale della prima offerta in cartella.
- **Errore tipico:** lasciare la strategia all'agenzia.
- **Numero:** costo per contatto delle inserzioni fatte col loro materiale (i follower sono l'ultimo numero).

### Mossa 7 — Meta Ads: offerte di acquisizione
**Perché:** su Meta nessuno cerca un ristorante: gli interrompi la serata. L'offerta è l'aggancio per farlo entrare la prima volta e prendere il contatto. Una offerta al mese, sulle sere deboli, con il conto fatto prima. Eccezione per il primo lancio di **esperienze** (menu degustazione, percorsi): se ne provano 3-4 insieme e si tiene quella che parte (metodo di Roberto del 07/12/2026, in `adv-ristorante` §3).

**Il percorso:** inserzione (apre con la promessa, chiude con l'offerta) → modulo istantaneo con **nome, email, WhatsApp, CAP, data di nascita** (mai altri campi, oltre alla casella del consenso) → schermata finale con pulsante **«Prenota ora»** verso la pagina Prenota → coupon subito via email e WhatsApp → sequenza ai giorni 2, 5, 23. Il CAP separa chi abita vicino da chi non verrà mai e dice quanto allargare il raggio; la data di nascita alimenta il compleanno della fidelity.

**Coupon o offerta da prenotare?** Il percorso qui sopra è quello del coupon. Una degustazione o una serata a prezzo fisso non ha codice: manda alla pagina per prenotare e usa i promemoria di `checklist-marketing-rbr/references/regola-offerte-meta.md`.

**Decide il consulente:** le tre offerte per tre mesi (una alla volta); prezzo e regole (sere valide, cosa è escluso, scadenza); budget (partenza € 15–20 al giorno).
**Fa Claude:** conto dell'offerta e tetto del costo per prenotazione; testi (3 versioni); campagna e modulo (raggio massimo 20 km, età di partenza 25–60 da stringere coi CAP); collegamento al CRM con tag, CAP e data di nascita; coupon sul gestionale; sequenza; test completo; report del lunedì.
**Skill:** foodcost-cliente, strategia-marketing-rbr, adv-ristorante, campagna-locale, sistema-tracciamento-locale, whatsapp-ghl-locale, mail-funnel-ghl.

**Messaggio 1 · il conto**
> Cliente [nome]. Siamo alla mossa 7 della Guida Marketing RBR. Offerta: [cosa c'è dentro], [prezzo] a persona, valida [sere]. Usa foodcost-cliente e strategia-marketing-rbr: con le schede ricetta in [file] calcola costo e margine per coperto, il tetto del costo per prenotazione con [2,5] coperti a prenotazione e dimmi se regge. Se non regge, proponimi come aggiustarla.

**Messaggio 2 · la campagna**
> Ho aperto Gestione inserzioni di Meta di [nome] e sono loggato. Usa adv-ristorante e campagna-locale. Crea una campagna con modulo istantaneo: campi nome, email, WhatsApp, CAP e data di nascita, nient'altro; nella schermata finale il pulsante «Prenota ora» verso [pagina Prenota]. Pubblico: raggio [km, max 20] da [indirizzo], età [25–60], budget [euro] al giorno. Scrivi tre versioni del testo che aprono con la promessa «[promessa]» e chiudono con l'offerta, con il materiale in [cartella]. Non pubblicare: mostrami l'anteprima.

**Messaggio 3 · dopo il modulo**
> Usa sistema-tracciamento-locale, whatsapp-ghl-locale e mail-funnel-ghl. Collega il modulo al CRM di [nome] con tag [OFFERTA], CAP e data di nascita. Crea il coupon [CODICE] sul gestionale, valido 30 giorni. Sequenza: coupon subito via email e WhatsApp, poi giorni 2, 5 e 23 nel tono RBR; chi prenota esce. Poi test completo con il mio numero: modulo → pagina Prenota → coupon → contatto nel CRM.

**Messaggio 4 · ogni lunedì**
> Campagna [offerta] di [nome]: spesa, contatti, costo per contatto, prenotazioni, coupon riscattati e costo per prenotazione contro il tetto di [euro]. Se siamo sopra il tetto da due settimane, dimmi cosa cambiare.

- **È fatta quando:** test completo passato e campagna accesa con l'ok del consulente.
- **Errore tipico:** offerta senza conto fatto prima, o modulo senza sequenza.
- **Numero:** costo per prenotazione contro il tetto; poi quanti tornano una seconda volta senza offerta.

### Mossa 8 — Google Ads
**Perché:** chi cerca «ristorante + zona» sta decidendo adesso. La campagna sul nome è già accesa dalla mossa 4: qui si va sulle ricerche della categoria.

**Decide il consulente:** budget; si scala solo sotto il tetto.
**Fa Claude:** parole chiave dalla promessa + zona (anche in inglese se arrivano turisti), raggio ~20 km, parole escluse, tre annunci con promessa e prove, estensioni chiamata/sede/prenotazione, conversione = prenotazione o chiamata, controllo giornaliero.
**Skill:** adv-ristorante (tre gruppi: nome, generiche, posizione), google-ads-conversione-controllo.

> Cliente [nome], [indirizzo]. Siamo alla mossa 8 della Guida Marketing RBR. Promessa: «[promessa]». Usa adv-ristorante e proponimi la campagna di ricerca: parole chiave dalla promessa più la zona, raggio [20] km, parole escluse, tre annunci, estensioni. Budget [euro] al giorno. La conversione è la prenotazione o la chiamata, mai il click. Non pubblicare finché non approvo.

> Usa google-ads-conversione-controllo: verifica che la conversione sulla prenotazione registri dopo il consenso cookie e imposta il controllo giornaliero. Ogni lunedì dimmi costo per prenotazione e parole da escludere.

- **È fatta quando:** conversioni registrate, prima settimana sotto il tetto.
- **Errore tipico:** misurare i click invece delle prenotazioni.
- **Numero:** costo per prenotazione.

### Mossa 9 — Food blogger
**Perché:** credibilità presa in prestito. Viene dopo Google Ads perché rende di più quando il locale è già trovabile e prenotabile.

**Decide il consulente:** quale blogger e quanto pagare; diritti d'uso pattuiti prima.
**Fa Claude:** ricerca e confronto di 10 creator della zona (conta la provenienza del pubblico, non i follower: 8.000 in provincia valgono più di 200.000 in Italia); messaggio di proposta e brief sulla promessa; codice tracciabile sulle sere deboli.
**Skill:** strategia-marketing-rbr, campagna-locale.

> Cliente [nome], zona [zona]. Siamo alla mossa 9 della Guida Marketing RBR. Trovami dieci food blogger e creator che pubblicano sulla zona e confrontali: follower, provenienza del pubblico se visibile, ultimi video sui ristoranti, costo indicativo. Consigliami i tre migliori.

> Abbiamo scelto [blogger]. Scrivimi il messaggio da mandargli e il brief del video sulla promessa «[promessa]» (cosa si vede, cosa dice, diritti d'uso). Poi con campagna-locale crea il codice [CODICE] sul gestionale, valido [sere deboli].

- **È fatta quando:** video uscito, codice attivo, diritti d'uso scritti.
- **Errore tipico:** scegliere sui follower.
- **Numero:** codici riscattati, costo per coperto.

---

## Blocco 3 · Lista e ritorno

### Mossa 10 — Newsletter + lancio mensile
**Perché:** riempie il locale senza comprare traffico. Con 2.000 contatti anche l'1% sono 20 coperti la sera che decidi tu. Ogni invio ripete la promessa a gente che ha già pagato.

| Cosa | Quando | Contenuto |
|---|---|---|
| Benvenuto | ogni nuovo contatto: giorni 0, 3, 6, 9, 14 | chi siamo, la prova più forte, le persone, invito alla fidelity, ultimo richiamo |
| Newsletter | una a settimana, stesso giorno | un'idea sola sulla promessa, mai sconti, chiude con l'invito alla fidelity |
| Lancio | una volta al mese | offerta sulla sera più debole, scadenza vera, posti limitati, codice sul gestionale |

Schema del lancio: apre la promessa, mai l'offerta → una prova → l'invito → offerta nell'ultimo terzo o nel P.S.; mai «sconto», «promo», «gratis» o percentuali in oggetto e prima riga. Timing: weekend → giovedì alle 18; sere infrasettimanali → 2–3 giorni prima. Un'offerta che non regge il margine per coperto non parte.

**Decide il consulente:** l'offerta del mese (partendo dal buco, non dall'offerta); approva i testi.
**Fa Claude:** scrive benvenuto, newsletter e lanci; fa il conto; carica nel CRM, imposta automazioni e codici; programma e legge i risultati.
**Skill:** funnel-email-crm, mail-funnel-ghl (GoHighLevel), catenaria-pienissimo (Pienissimo), whatsapp-ghl-locale, campagna-locale, foodcost-cliente, strategia-marketing-rbr.

> Cliente [nome]. Siamo alla mossa 10 della Guida Marketing RBR. Promessa: «[promessa]», prove: [prove], firma: [titolare]. Usa funnel-email-crm e strategia-marketing-rbr: scrivi i cinque messaggi di benvenuto (giorni 0, 3, 6, 9, 14) in email e WhatsApp, e il calendario delle prime dodici newsletter con le prime quattro per intero. Io → tu, una sola richiesta, la promessa in ognuno. Mostrameli prima di caricarli.

> Carica tutto nel CRM di [nome] (mail-funnel-ghl se GoHighLevel, catenaria-pienissimo se Pienissimo, whatsapp-ghl-locale per WhatsApp). Benvenuto automatico per ogni nuovo contatto, newsletter ogni [giorno] alle [ora]. Tutto spento finché non facciamo un test su un contatto di prova.

> Lancio di [mese] per [nome]. La sera più debole è [giorno] con [numero] coperti. Proponimi l'offerta, fai il conto con foodcost-cliente, scrivi email e WhatsApp secondo lo schema del lancio, crea il codice con campagna-locale. Programma l'invio [quando] ma aspetta il mio ok.

- **È fatta quando:** benvenuto provato, prima newsletter partita, primo lancio con codice.
- **Errore tipico:** mandare l'offerta da sola: chi risponde al prezzo torna solo per il prezzo.
- **Numero:** coperti per lancio, codici riscattati, aperture, disiscrizioni.

### Mossa 11 — Fidelity
**Perché:** la frequenza è la leva più economica. 1.000 clienti da 1 a 2 visite l'anno × € 29,51 = € 29.500 di MOLD diretto senza comprare traffico. Modello da copiare: manuale «Amici dei Vecchi Amici» (ottobre 2026, chiederlo a Roberto).

**Regole del modello:** una visita = un punto; il saldo non si azzera mai (premi a 0 punti); premio di benvenuto con valore percepito alto e food cost basso; soglie raggiungibili (3ª, 6ª, 10ª visita) e uno sconto per sempre per chi arriva lontano; compleanno; riattivazioni a 30, 60, 90 giorni; un messaggio automatico al giorno al massimo; la sala propone la tessera a ogni tavolo nuovo e registra la visita la sera stessa; WhatsApp da un numero dedicato del locale, mai da un numero personale.

**Decide il consulente:** premi, soglie, regalo di compleanno.
**Fa Claude:** costo di ogni premio; tessera, livelli e premi nel CRM collegati alla cassa; tutti i messaggi (benvenuto, dopo ogni visita, «ancora due», «alla prossima offro io», «com'era?», compleanno, riattivazioni); scheda per la sala; test con tessera di prova.
**Skill:** foodcost-cliente, whatsapp-ghl-locale, segmentazione-rfm, strategia-marketing-rbr.

> Cliente [nome]. Siamo alla mossa 11 della Guida Marketing RBR. Voglio la fidelity sul modello «Amici dei Vecchi Amici»: visita = punto, saldo mai azzerato. Con foodcost-cliente e il menu engineering in [file] proponimi regalo di benvenuto, premi alla 3ª, 6ª e 10ª visita, uno sconto per sempre per chi arriva lontano e il regalo di compleanno: valore percepito alto, costo basso. Dammi il costo reale di ogni premio e quanto ha speso il cliente per arrivarci.

> Abbiamo deciso: [premi]. Imposta nel CRM di [nome] tessera, livelli e premi, collegati alla cassa se possibile. Scrivi tutti i messaggi automatici email e WhatsApp e la scheda da stampare per la sala. Tieni tutto spento finché non portiamo una tessera di prova al primo premio.

- **È fatta quando:** la tessera di prova riceve premi e messaggi giusti; la sala propone la tessera e registra le visite.
- **Errore tipico:** primo premio troppo lontano.
- **Numero:** iscritti al mese, visite per iscritto contro non iscritti.

---

## Blocco 4 · Ascolto e costruzione lunga

### Mossa 12 — Sondaggio di soddisfazione
**Perché:** con la macchina che gira arrivano clienti nuovi: il sondaggio dice come si trovano e dove li perdi, prima che finisca in una recensione. Il rapporto qualità-prezzo predice il ritorno.

**Fa Claude:** modulo nel CRM con voto 1–10 una voce alla volta (gentilezza, attenzione e cura, velocità, comfort, qualità del piatto, presentazione, porzione, varietà, rapporto qualità-prezzo); in coda «come possiamo migliorare?», «come ci hai conosciuto?», CAP, mese di nascita; nome/email/WhatsApp obbligatori; buono € 5 con codice; QR per tavolo, menù e scontrino; frase per i camerieri («se ci lasci un voto, la prossima volta hai 5 euro da spendere»); riassunto mensile incrociato con le recensioni. **Il link a Google non va mai in questo flusso**: premio e recensione insieme sono un incentivo vietato da Google; la richiesta di recensione parte in un messaggio separato, a tutti e senza premio (contributo di Nicola, 27/11/2026).
**Skill:** checklist-marketing-rbr (`references/sondaggi-standard.md`), analisi-reputazione-locale, strategia-marketing-rbr.

> Cliente [nome]. Siamo alla mossa 12 della Guida Marketing RBR. Crea nel CRM il sondaggio di soddisfazione standard RBR [voci come sopra], buono di 5 € con codice, QR per tavolo, menù e scontrino e la frase per i camerieri. Dal mese prossimo, ogni primo lunedì, riassumimi i voti e le frasi che si ripetono e incrociali con le recensioni usando analisi-reputazione-locale.

- **È fatta quando:** QR su tavoli e scontrino, la sala lo consegna con il conto, prime risposte lette in riunione.
- **Errore tipico:** sondaggio senza incentivo: lo compilano solo gli arrabbiati.
- **Numero:** voti per voce, soprattutto qualità-prezzo e velocità.

### Mossa 13 — Sondaggio di profilazione (a 1.000 contatti)
**Perché:** sotto i 1.000 contatti le risposte sono troppo poche. Una volta sola: con chi vengono, quante volte, cosa apprezzano, cosa li farebbe tornare, quanto si aspettano di spendere, come vogliono ricevere le offerte, come ci hanno conosciuto (le otto domande standard RBR).

> Cliente [nome], la lista ha superato i 1.000 contatti. Siamo alla mossa 13 della Guida Marketing RBR. Prepara il sondaggio di profilazione con le otto domande standard RBR, mail e WhatsApp d'invio con un regalo per chi risponde, richiamo dopo cinque giorni. Aspetta il mio ok prima di inviare. Poi leggi le risposte aperte una per una e contami le tre parole più frequenti su «cosa apprezzi» e su «cosa ti farebbe tornare»; con segmentazione-rfm dividi la lista e dimmi cosa cambiare nelle offerte del trimestre.

- **È fatta quando:** almeno 80 risposte e le tre parole per domanda in riunione.
- **Errore tipico:** riassumere a sentimento invece di contare.

### Mossa 14 — Wi-Fi
**Perché:** costa poco ma è lento: raccoglie contatti al ritmo dei coperti, per anni. Con terrazza o dehors rende di più.

> Cliente [nome], locale di [coperti], [con/senza] terrazza. Siamo alla mossa 14 della Guida Marketing RBR. Usa checklist-marketing-rbr, parte Wi-Fi: dimmi cosa comprare con link e costo, scrivi le istruzioni per il tecnico, poi imposta la pagina di accesso (email + mese di nascita, consenso privacy) con il contatto nel CRM taggato «fonte-wifi» e il benvenuto della fidelity. Alla fine facciamo un accesso di prova.

- **È fatta quando:** il contatto di prova entra nel CRM con il tag e riceve il benvenuto.
- **Errore tipico:** chiedere troppi dati.

### Mossa 15 — Le guide (lead magnet)
**Come si fa nel dettaglio:** `strategia-marketing-rbr/references/lead-magnet.md`.

**Perché:** chi non è pronto a prenotare oggi lascia comunque il contatto, a costo più basso di un'offerta. Ogni guida è una prova del posizionamento; niente quiz.

Tipi: guida al prodotto («La guida alla bistecca perfetta»), ricettario del territorio, guida al posto («[paese] in un giorno», da regalare anche a Comune, Pro Loco, B&B), guida firmata (es. dal sommelier), guida all'occasione («Come si organizza una cena importante»). Una alla volta, le cinque in 3–4 mesi.

> Cliente [nome]. Siamo alla mossa 15 della Guida Marketing RBR. Vogliamo la guida «[titolo]» legata alla promessa «[promessa]». Preparami venti domande per intervistare [chef / titolare / sommelier] in due ore.

> Ecco le risposte [trascrizione] e le foto in [cartella]. Scrivi la guida (8–10 pagine) nel tono RBR, impaginala in PDF con il logo del locale e chiudila con un invito riservato sulle sere deboli. Poi, come nella mossa 7, crea modulo e campagna su Meta con adv-ristorante (nome, email, WhatsApp, CAP, data di nascita), tagga il contatto con il nome della guida e imposta con funnel-email-crm la sequenza: giorno 0 la guida, poi 2, 5, 8 (invito) e 15. Niente online senza il mio ok.

- **È fatta quando:** guida online, contatti taggati, sequenza attiva.
- **Numero:** costo per contatto, prenotazioni dalla sequenza. Obiettivo: 1.500–2.000 contatti in sei mesi.

(contributo di Roberto Falcon, 30/12/2026 — guida v2.1, ottobre 2026)
