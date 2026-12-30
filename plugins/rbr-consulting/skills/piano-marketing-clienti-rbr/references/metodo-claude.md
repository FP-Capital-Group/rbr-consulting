# Come si lavora con Claude (da spiegare al consulente)

## La convinzione
Claude può fare al computer tutto quello che fa una persona: apre le pagine, legge, clicca, compila, scrive, calcola, imposta campagne e CRM, verifica. Con il cervello RBR installato lo fa con il metodo RBR. La domanda giusta non è «come si fa?», ma: **«Claude, fai questa cosa con me: dimmi cosa ti serve».** Se il consulente sta cliccando da solo da più di dieci minuti, deve fermarsi e far lavorare Claude.

## I quattro passi
1. **Apri la pagina e fai tu il login** (browser dell'app Claude o Chrome con l'estensione). Claude non inserisce mai password.
2. **Scrivi a Claude il messaggio della scheda**, completando le [parentesi quadre].
3. **Claude ti guida e lavora**: chiede quello che manca, fa un passo alla volta, mostra l'anteprima prima di pubblicare, inviare, scrivere sui sistemi del cliente o spendere.
4. **Approvi e controlli** il criterio «È fatta quando», poi passi alla mossa successiva.

## Le tre cose che restano al consulente
- Login e password (gli accessi sono del cliente).
- Le decisioni: promessa, offerta, prezzo, budget.
- Il sì finale prima di pubblicare, inviare o spendere.

## Lo schema del buon messaggio (sei parti)
1. **Chi e dove** — cliente, città, mossa della guida.
2. **Obiettivo** — il risultato, non i passaggi.
3. **Materiale** — file, cartelle, pagine aperte, numeri.
4. **Skill** — quale usare (se non la sai, la sceglie Claude).
5. **Limiti** — dove fermarsi a chiedere.
6. **Risultato** — come vuoi il resoconto finale.

**Messaggio di partenza (vale per qualsiasi mossa):**
> Sono [nome], consulente RBR. Lavoro sul cliente [locale, città]. Siamo alla mossa [numero e nome] della Guida Marketing RBR. Obiettivo: [cosa voglio ottenere]. Materiale: [file, cartelle, pagine aperte]. Usa la skill [nome] e il tono di strategia-marketing-rbr. Guidami tu: prima dimmi cosa ti serve da me (accessi, file, decisioni), poi fai il lavoro un passo alla volta. Prima di pubblicare, inviare messaggi ai clienti, scrivere sui sistemi del cliente o spendere soldi, fermati e mostrami l'anteprima. Alla fine dimmi cosa hai fatto, cosa manca e come verifico che è fatto.

**Messaggi jolly:**
- *Non so come si fa:* «Non so come si fa [cosa]. Spiegamelo in cinque righe come a chi non l'ha mai fatto, poi facciamolo insieme.»
- *Qualcosa non funziona:* «Sul cliente [nome] c'è un problema: [cosa, da quando]. Usa diagnosi-suite, trova la causa e proponimi la soluzione. Non toccare niente finché non ti dico ok.»
- *Non so a che punto sono:* «Usa checklist-marketing-rbr sul cliente [nome]: a quale mossa della Guida Marketing RBR siamo, cosa è fatto, cosa manca, le prossime tre azioni.»

## Installare il cervello RBR (una volta sola, ~20 minuti)
1. Apri l'app Claude sul computer, sezione Code (o Cowork).
2. Scrivi in chat, uno alla volta:
   `/plugin marketplace add FP-Capital-Group/rbr-consulting`
   `/plugin install rbr-consulting@rbr-consulting`
   poi chiudi e riapri l'app.
3. Scarica `rbr-chiavi-skill.zip` dalla cartella Drive «RBR - Chiavi consulenti» (se non hai accesso chiedilo a Marco) e caricalo in **Personalizza → Competenze → Aggiungi**.
4. Chat nuova: scrivi `/rbr-setup`. Claude controlla tutto e dà una lista ✅/❌; se c'è del rosso, scrivigli «sistemalo tu».
5. Da lì il plugin si aggiorna da solo. «Cosa c'è di nuovo nel plugin?» per le novità. Quando impari qualcosa di utile: «Condividi quello che abbiamo imparato con il team» (contribuisci-conoscenza).

## Le skill per area
- **Strategia:** piano-marketing-clienti-rbr, strategia-marketing-rbr, consiglio-di-amministrazione, checklist-marketing-rbr, market-discovery-ristorante, analisi-reputazione-locale.
- **Numeri e ottimizzazione:** riconciliazione-dati-cliente, crea-cdg-cliente, cdg-fatture, cdg-gruppo-bilanci-commercialista, analisi-buste-paga, mappa-turni, personale-oggi-domani, analisi-modello-business, analisi-venduto-fasce, estrai-dati-ipratico, analisi-acquisti-fornitore, foodcost-cliente, menu-engineering, menu-grafica-rbr, kpi-sheet-cliente.
- **Presenza online e sito:** google-business-ristorante, risposte-recensioni-ai-ghl, seo-local-ristorante, sito-wordpress-cliente-mcp, sito-wordpress-ristorante, sito-landing-ristorante, analytics-ristorante.
- **Pubblicità:** adv-ristorante, google-ads-conversione-controllo, campagna-locale, sistema-tracciamento-locale.
- **CRM, mail, WhatsApp:** funnel-email-crm, mail-funnel-ghl, catenaria-pienissimo, whatsapp-ghl-locale, segmentazione-rfm, bot-risposte-ghl, onboarding-cliente-ghl, make-scenario-dod, diagnosi-suite.
- **Sala, prenotazioni, delivery:** thefork-locale, ottimizzazione-tavoli-resmio, agenti-vocali-deepagent, dati-delivery-portali.
- **Documenti e sistema:** relazione-rbr, traduci-pdf, contribuisci-conoscenza, scansione-skill, aggiorna-conoscenza-rbr, nuovo-agente-rbr.

(contributo di Roberto Falcon, 30/12/2026 — guida v2.1, ottobre 2026)
