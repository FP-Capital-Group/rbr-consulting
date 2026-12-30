# Modelli standard dei sondaggi, costruiti su GHL

(contributo di Roberto Falcon — Mastermind e guida v1.0 — e Andrea Chirivì — piattaforma GHL, 12/10/2026)

Richiamato da `checklist-master.md` sez. 2 e sez. 3.5. Quando si fanno: mosse 12 e 13 di
`piano-marketing-clienti-rbr` (guida v2.1).

## Piattaforma
Sondaggio nativo GHL, trigger «Sondaggio inviato», foglio Google scritto dal workflow. Si
riportano **parola per parola** i modelli RBR sotto (titolo, blocchi, scala, domanda finale) e
si cambiano solo colori e nome del locale, così i numeri restano confrontabili fra locali.
Un'altra piattaforma (es. Cooperto) si propone prima di costruire, mai da soli.

## Profilazione (mossa 13, quando la lista arriva a 1.000 contatti, una volta sola)
Le 8 domande standard (sostituiscono vecchie versioni a 6 domande, superate):
1. Con chi vieni?
2. Quante volte al mese vieni in un ristorante come questo?
3. Cosa apprezzi di più? (aperta)
4. Cosa ti farebbe tornare più spesso? (aperta)
5. Quanto ti aspetti di spendere a persona?
6. Vuoi ricevere offerte? Su quale canale?
7. Come ci hai conosciuto?
8. In quale locale sei stato? (solo se multi-sede)

Si manda a tutta la lista con un regalo sulla prossima visita, con un richiamo dopo 4-5 giorni.

## Soddisfazione (mossa 12)
9 voci votate da 1 a 10, **una alla volta, mai a gruppi**: gentilezza, attenzione e cura,
velocità, comfort, qualità del piatto, presentazione, porzione, varietà, rapporto
qualità-prezzo. In coda, non votate: come possiamo migliorare, come ci hai conosciuto, CAP, mese
di nascita. Nome, email e WhatsApp obbligatori. Buono di 5 € con codice sulla visita dopo; QR
consegnato col conto, su tavolo, menu e scontrino.

⚠️ **Nessun link a Google in questo sondaggio, nemmeno nella pagina finale.** Buono e richiesta di
recensione nello stesso flusso sono un incentivo, vietato dalle regole Google (aprile 2026). La
recensione si chiede in un messaggio separato, a tutti e senza alcun premio.
*(contributo di Nicola, 27/11/2026)*

## Lettura
Si contano le parole che si ripetono nelle risposte aperte, mai un riassunto a sensazione. Sotto
le 80 risposte si fa un secondo invio prima di trarre conclusioni. Il rapporto qualità-prezzo
percepito predice il ritorno del cliente.

## Blocco promo (misura se l'OFFERTA funziona, non solo la cena)
Il sondaggio base dice come si è trovato il cliente, non se la pubblicità/promo ha mantenuto la
promessa. Aggiungi in fondo un blocco condizionato (vale su GHL e su altre piattaforme, es. Plateform):
1. Filtro (scelta singola, obbligatoria): «Hai scelto uno dei nostri menù speciali?» → «No, ho
   ordinato dalla carta» + una voce per ogni promo attiva.
2. Solo se ha scelto una promo:
   - «Da 1 a 10, il menù è stato all'altezza di quello che ti aspettavi?» (1-10, obbligatoria) → distanza tra promessa ads e cena.
   - «Per quello che hai pagato, ti è sembrato…» Poco / Giusto / Più di quanto mi aspettavo (obbligatoria) → valore percepito (Hormozi).
   - «Cosa ti aveva convinto a prenotarlo? E cosa avresti voluto in più, o di diverso?» (aperta, facoltativa) → coerenza con la pubblicità + parole del cliente per le prossime creatività.

Lettura: voto alto + «Poco» = aggiungere valore percepito (rito al tavolo, calice), non abbassare
il prezzo. Voto basso + «non era come nella pubblicità» = correggere copy o servizio subito. «Più
di quanto mi aspettavo» ricorrente = spingere budget e rivedere il prezzo. Frasi ricorrenti nella
domanda aperta = titoli delle prossime ads. Controllo incrociato: chi dice «Menù X» deve avere il
tag della promo in sala, altrimenti il tag non viene messo.

**Trappole su Plateform** (editor sondaggi SurveyJS, verificato dic 2026, caso Va' Pensiero): la
Logica si basa SOLO sulle risposte del sondaggio, non su tag o prenotazione — da qui la domanda
filtro, obbligatoria. Le automazioni v2 accettano come condizione solo "Numero visite" e non hanno
bivi: non si può mandare un sondaggio diverso a chi ha il tag promo. Regola della condizione: se
[filtro] **"Qualsiasi"** [le voci promo] → mostra le domande a/b/c — usare "Qualsiasi" e non "non è
uguale a No", altrimenti le domande compaiono prima che il cliente risponda al filtro. L'editor
salva in automatico ogni modifica sul sondaggio live. Enter sull'ultima opzione crea un "Item N"
vuoto da cancellare; Escape annulla il testo appena scritto. Ad ogni nuova promo: aggiungi la voce
al filtro e spuntala nelle due regole. *(contributo di Nicola, 2026-12-08)*
