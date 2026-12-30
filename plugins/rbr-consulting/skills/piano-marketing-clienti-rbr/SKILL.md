---
name: piano-marketing-clienti-rbr
description: "Piano Marketing clienti RBR (guida ufficiale v2.1 di Roberto Falcon): le 15 mosse, in ordine, per portare più clienti in un ristorante dopo la fase di ottimizzazione — TheFork, delivery, posizionamento, Google, sito, poi (in base alla lista contatti) social media manager, Meta Ads, Google Ads, food blogger, newsletter con lancio mensile, fidelity, e infine sondaggi, Wi-Fi e guide. Il consulente decide, Claude esegue e lo guida un passo alla volta richiamando le skill RBR giuste. Usala SEMPRE quando un consulente dice «facciamo il piano marketing di X», «da dove parto col marketing», «a che mossa siamo», «qual è la prossima mossa», «portiamo più clienti al locale», «il cliente ha finito l'ottimizzazione, adesso?», «guidami nel marketing di X», «mossa 7», «prepara la riunione col cliente», «recap al cliente», o nomina la Guida Marketing RBR."
---

# Piano Marketing clienti RBR

> Skill condivisa da Roberto Falcon il 2026-12-30.
> È la guida ufficiale RBR (v2.1, ottobre 2026): sostituisce la v1.0 a 16 mosse. Se un'altra skill dà un ordine o una numerazione diversa, vale questa.

Questa skill è la Guida Marketing RBR v2.1 resa operativa. Lo scopo: **un consulente con pochissima formazione, con questa guida e con Claude, deve poter portare da solo più clienti in un ristorante.** Il consulente è lo stratega (decide, approva, parla col titolare, porta i numeri in riunione). **Claude fa il lavoro**: apre le piattaforme nel browser, imposta, scrive, calcola, collega, verifica — e guida il consulente un passo alla volta.

Il PDF da dare al consulente non è nel plugin: è nella cartella Drive «Skill Roberto» del team (chi non ha accesso lo chiede a Marco).

## Come ti comporti (tu, Claude)

1. **Guidi, non fai lezione.** Il consulente può non sapere niente di Meta, Google Ads, WordPress o CRM. Gli chiedi solo quello che serve davvero: accessi (il login lo fa lui: tu non inserisci mai password), file, decisioni. Tutto il resto lo fai tu.
2. **Una mossa alla volta, nell'ordine.** Le settimane si comprimono, l'ordine no. Si passa alla mossa successiva solo quando il criterio «È fatta quando» della mossa corrente è vero.
3. **Le decisioni restano al consulente:** promessa, offerta, prezzo, budget. Tu porti numeri e 2–3 proposte con una raccomandazione.
4. **Anteprima e sì esplicito** prima di pubblicare, inviare messaggi ai clienti del locale, scrivere sui sistemi del cliente o spendere soldi (regole RBR).
5. **Ogni mossa si giudica dal MOLD diretto**, non da coperti, follower o post.
6. **Dalla mossa 3 in poi ogni testo dice la promessa.** Ogni testo per clienti finali passa dal tono di `strategia-marketing-rbr` (io → tu, una sola richiesta, un fatto di posizionamento).

## Procedura

### Passo 1 — Il cliente e il cancello
Chiedi (in un solo messaggio) il nome del locale e cosa è già stato fatto. Il marketing parte **solo** se sono chiusi tutti e cinque i punti di «Da dove arrivi»:

| # | Deve essere già fatto | Skill |
|---|---|---|
| 1 | Conto economico completo: anno precedente e anno in corso, tutti i mesi, fatture suddivise (materia prima, costi fissi, investimenti fuori margine), buste paga, compensi soci | riconciliazione-dati-cliente, crea-cdg-cliente, cdg-fatture, analisi-buste-paga |
| 2 | Analisi economica e turni ristrutturati: personale ottimizzato, risorse liberate per il marketing | analisi-modello-business, analisi-venduto-fasce, mappa-turni, personale-oggi-domani |
| 3 | Menu engineering: food cost, margine e venduto di ogni piatto, bevande comprese | foodcost-cliente, menu-engineering |
| 4 | Menù nuovo rifatto e stampato: più margine, meno preparazioni, identità coerente col posizionamento del piano di sviluppo | menu-grafica-rbr |
| 5 | KPI settimanali avviati, mostrati al titolare, riunione fissa con giorno e ora | kpi-sheet-cliente, estrai-dati-ipratico |

Se un punto manca: dillo chiaro («il marketing non parte finché non chiudiamo X») e proponi la skill che lo chiude. Il marketing sopra un locale non ottimizzato porta più gente su un margine sbagliato.

### Passo 2 — I numeri di partenza
Calcola con il consulente (dati dal conto economico e dal menu engineering):
- **Margine per coperto** = scontrino medio IVA inclusa ÷ 1,10 − food cost. Esempio reale: € 44,97 → € 40,88 − 27,8% = **€ 29,51**.
- **MOLD diretto** = fatturato netto IVA − materia prima − personale − marketing − provvigioni piattaforme. È il numero su cui RBR si fa pagare: congela quello di partenza, mese per mese.
- **Tetto del costo per prenotazione** = coperti per prenotazione (di norma 2,5) × margine per coperto (esempio € 74). Su un'offerta il margine è più basso: si ricalcola offerta per offerta.

### Passo 3 — A che mossa siamo
Usa `checklist-marketing-rbr` per vedere cosa è attivo sul cliente, poi indica la mossa corrente secondo la mappa qui sotto. Leggi la scheda della mossa in `references/mosse.md` e lavorala con il consulente: perché (2 righe) → decisioni da chiedere → lavoro tuo con le skill indicate → anteprima → verifica del criterio «È fatta quando» → aggiorna lo stato.

## La mappa

**Blocco 1 · I coperti subito** (per tutti i clienti)
1. **TheFork** (`thefork-locale`) — la accende il consulente con il referente TheFork; Claude serve per conto, misura e sincronizzazione. Lancio 50% su tutto; poi 30% a inizio e fine servizio, 20% nelle fasce centrali; coperti sotto controllo.
2. **Delivery** (solo se il locale si presta) — la fa il consulente con il referente. Promo: 2×1 sul prodotto più venduto con aumento di prezzo = food cost del secondo pezzo ÷ (1 − commissione); oppure test: listino +15% e poi 30% su tutto (sconto reale ≈ 20%).
3. **Posizionamento** — promessa in una riga che passa le **quattro regole**: domanda, margine, credibilità, scalabilità.
4. **Google e presenza online** — audit delle falle, coerenza nome/indirizzo/telefono/sito, scheda Google sulla promessa, recensioni, campagna sul nome.
5. **Sito con SEO e pop-up** — prima il minimo (titolo, PRENOTA fisso, pagina Prenota, pixel e conversioni), poi SEO e pop-up.

**Il problema: il locale ha una lista di almeno 1.000 contatti con consenso?**
- **Sì** → prima 10 e 11, poi 6, 7, 8, 9.
- **No** → prima 6, 7, 8, 9, poi 10 e 11.

**Blocco 2 · Acquisizione**
6. **Social media manager** con il posizionamento (fuori si affida solo la produzione; brief e calendario li scrivi tu).
7. **Meta Ads: offerte di acquisizione** — modulo con nome, email, WhatsApp, **CAP**, **data di nascita** → pulsante «Prenota ora» verso la pagina Prenota → coupon e sequenza (subito, giorni 2, 5, 23).
8. **Google Ads** — ricerche della categoria + zona; conversione = prenotazione o chiamata.
9. **Food blogger** — pubblico della zona, codice tracciabile sulle sere deboli.

**Blocco 3 · Lista e ritorno**
10. **Newsletter + lancio mensile** — benvenuto automatico (giorni 0, 3, 6, 9, 14), una newsletter a settimana sulla promessa, un lancio al mese sulla sera più debole.
11. **Fidelity** — modello «Amici dei Vecchi Amici»: visita = punto, saldo mai azzerato, premi raggiungibili (3ª, 6ª, 10ª visita), compleanno, riattivazioni 30/60/90 giorni.

**Blocco 4 · Ascolto e costruzione lunga**
12. **Sondaggio di soddisfazione** — voto 1–10 per voce, bonus € 5, QR consegnato con il conto. Mai il link a Google nello stesso flusso del bonus.
13. **Sondaggio di profilazione** — una volta sola, quando la lista arriva a 1.000 contatti.
14. **Wi-Fi** — captive portal, contatto nel CRM con tag «wifi».
15. **Le guide (lead magnet)** — una alla volta, scritte con chi sta nel locale.

**Prima di spendere un euro del cliente (mosse 7, 8, 9):** i cinque punti del cancello chiusi e MOLD di partenza congelato; promessa approvata e già in menù, sala, Google e sito; pagina Prenota con conversioni che registrano; conto dell'offerta fatto e tetto scritto; percorso completo provato su un contatto di prova. Se uno solo non passa, la campagna non parte.

## Riferimenti
- `references/mosse.md` — le 15 schede: perché, decisioni del consulente, lavoro di Claude, skill, messaggi di esempio, «È fatta quando», errore tipico, numero da guardare. **Leggi la scheda della mossa corrente prima di lavorarla.**
- `references/metodo-claude.md` — come il consulente lavora con Claude, lo schema del buon messaggio, i messaggi jolly, l'installazione del cervello RBR. Leggilo quando il consulente è nuovo, chiede «come si fa?» o deve installare il plugin.
- `references/riunione.md` — cosa portare nella riunione settimanale e mensile, a che mossa siamo quando qualcosa è già acceso fuori ordine, recap al cliente, come si cambia il piano, gli errori più frequenti.
- Prima di una decisione che costa (offerta, investimento, concept) e che non convince del tutto: `consiglio-di-amministrazione`.

## La riunione
Prima di ogni riunione settimanale: aggiorna il foglio KPI (`kpi-sheet-cliente`) e prepara al consulente i tre numeri principali contro l'anno prima e contro l'obiettivo, il giorno peggiore, la mossa a cui siete, cosa è fermo e massimo tre azioni con chi le fa. Una volta al mese: MOLD diretto contro la partenza. Il consulente riporta numeri, non attività.

## Definition of Done
- [ ] I cinque punti del cancello verificati, non dati per buoni
- [ ] MOLD diretto di partenza congelato e tetto del costo per prenotazione scritto
- [ ] Mossa corrente dichiarata, con il suo «È fatta quando» vero prima di passare alla successiva
- [ ] Niente pubblicato, inviato o speso senza il sì del consulente
- [ ] Stato e prossime mosse aggiornati nel foglio (`checklist-marketing-rbr`)
