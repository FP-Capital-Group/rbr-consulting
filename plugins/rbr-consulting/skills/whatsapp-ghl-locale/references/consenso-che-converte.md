# Chiedere il consenso marketing: come scriverlo, come montarlo, come collaudarlo

*(contributi di Luciano Purpi, 2026-10-17 e 2026-10-18)* Vale per ogni punto di raccolta: Wi-Fi,
landing coupon, riscatti, sondaggi, popup, prenotazione. I testi non sono un parere legale:
l'informativa e i casi dubbi li valida il consulente privacy del locale.

## 1. Le regole ferme

Il consenso marketing è **libero, specifico, mai preselezionato e separato** da privacy e termini.
- **Mai obbligatorio**: Wi-Fi, coupon e prenotazione funzionano anche senza.
- **Due caselle distinte**: presa visione dell'informativa (può essere obbligatoria) e marketing
  (mai). Se si usano più canali, un consenso per canale (`gdpr_email`, `gdpr_whatsapp`).
- **Dice cosa riceverà e come uscirne**. «Tenetemi aggiornato» non dice cosa, quindi non regge.
- Un consenso raccolto male vale meno di nessun contatto: ti illude di avere una lista.

## 2. Come si scrive la casella

> ☐ **Sì, mandatemi le offerte e le novità di [Locale].**
> *Pochi messaggi, esci quando vuoi.*

- **Prima persona**: è una scelta, non un modulo da firmare.
- **Cosa arriva, in parole semplici**: non «finalità di marketing».
- **La via d'uscita**: dice che arriveranno altri messaggi, ed è ciò che lo rende informato.

**Le condizioni del premio non stanno nel modulo** (quando vale, quale spesa, quali giorni): vanno
nella pagina di ringraziamento, nel messaggio col premio e in una pagina di termini linkata sotto il
modulo. Nella pagina di grazie il condizionale evita di distinguere nuovi e vecchi: «Se è la prima
volta che ti colleghi, domani mattina ricevi…».

## 3. Il consenso legato al premio (metodo RBR, deciso da Marco il 30/12/2026)

Quasi sempre stiamo già regalando qualcosa: la richiesta si lega a quel regalo, così più persone accettano.

1. **La casella nomina il premio e il marketing insieme, in chiaro**: «Sì, voglio la Gift Card e le offerte
   di [Locale]». Chi legge deve capire che riceverà anche altri messaggi.
2. **Il premio va a chi accetta**; Wi-Fi, prenotazione e servizio funzionano comunque anche per chi non accetta.
3. **Finestra di recupero** per chi prosegue senza spuntare: «Ti stai perdendo la Gift Card», con
   [Spunta e continua] e [Vai avanti senza]. Una volta sola per sessione, uscita in chiaro, mai un muro.
4. **«Sì» a un regalo su WhatsApp**: vale come consenso solo se il messaggio dice anche che arriveranno offerte.

⚠️ Restano ferme le regole della sezione 1: mai preselezionata, separata dall'informativa, disiscrizione facile,
data e origine salvate. Il titolare dei dati è il **locale**: legare consenso e premio è un punto discusso nel GDPR,
quindi il testo si fa vedere al suo consulente privacy prima di accendere.

## 4. Dove non regaliamo niente (newsletter, sondaggi, prenotazione)

In ordine: trova qualcosa di utile da dare; sposta la richiesta a un momento più adatto; oppure **non
chiederlo**. Lo decide il consulente, non l'assistente.

## 5. In GoHighLevel: la casella che non scrive niente

⚠️ L'elemento nativo **«Termini e condizioni»** del form builder **non è un campo del contatto**: mostra
una spunta e basta. Il valore non finisce né sul contatto né nell'invio (verificato leggendo gli invii
via API), non è obbligatorio di default e due caselle nello stesso modulo hanno lo stesso nome.
**Sintomo**: contatti che arrivano, campo consenso vuoto, flusso che aspetta il tag e non parte mai. In
un caso è costato mesi di contatti senza consenso.

**Come si monta**: un campo personalizzato **Checkbox** per il marketing; il tag `consenso-marketing`
applicato quando è spuntata (è quello che i flussi filtrano); i campi `consenso_data` e
`consenso_origine` (vedi `consenso-e-liste.md`); un campo distinto per la privacy.

⚠️ I moduli GHL nascono coi **link legali che puntano a `https://www.example.com`**. «Ho letto
l'informativa» che apre example.com è una dichiarazione su un documento che non esiste: metti le pagine
vere.

## 6. Collaudo prima di accendere

- [ ] La casella marketing non è preselezionata e il servizio funziona anche senza
- [ ] Un invio di prova **con** la spunta scrive il campo sul contatto e mette il tag
- [ ] Un invio di prova **senza** la spunta non mette il tag, non manda il premio e il servizio parte lo stesso
- [ ] Il flusso che aspetta il tag parte davvero
- [ ] Informativa e termini rispondono 200, non `example.com`
- [ ] Le condizioni del premio sono nella pagina di grazie e nel messaggio
- [ ] La casella dice sia il premio sia le offerte, e il testo è stato mostrato al consulente privacy del locale
