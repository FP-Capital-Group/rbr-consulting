# Staffetta Meta per gli eventi

(contributo di Andrea Chirivì, 2026-10-12 — assorbe `adv-ristorante#18`, che rimanda qui)

## Struttura
Un gruppo di inserzioni per serata (non uno generico per tutti gli eventi):
- **Pubblico freddo**: acceso 7 giorni prima della serata.
- **Pubblico caldo** (chi ha interagito, lista contatti del locale): acceso da mercoledì a venerdì.
- **Un solo URL per inserzione**: se si usano più varianti di link sulla stessa serata, la lettura dei
  dati si spezza e non si capisce più quale creatività ha portato la prenotazione.

## Soglie indicative (da ritarare locale per locale, non è una regola fissa)
- Sotto **~8 € di costo per coperto**: si può alzare il budget, il canale rende.
- Sopra **~12–15 € di costo per coperto**: prima di spendere di più si rivede l'offerta o il targeting,
  non si alza solo il budget.
- KPI nord sempre il **costo per prenotazione/coperto**, mai CPM/CPC/CTR da soli (coerente con la regola
  generale di `strategia-marketing-rbr` e `adv-ristorante`).

## Trappole
- **`LANDING_PAGE_VIEWS` senza `promoted_object`**: l'obiettivo di ottimizzazione non si aggancia alla
  pagina giusta e Meta ottimizza su un segnale debole (click invece di visualizzazioni di pagina reali).
- **Due accensioni separate**: va acceso sia il gruppo di inserzioni sia la singola inserzione al suo
  interno — accendere solo il gruppo lascia l'inserzione ferma.
- **Advantage+ creative va spento** sulle inserzioni eventi: altrimenti Meta modifica automaticamente
  testo/immagine e può rompere la coerenza con la locandina dell'evento.
- **Identificare le creatività per nome, mai per ID**: negli screenshot, nei report e in qualsiasi
  materiale che può finire nel plugin pubblico, usare nomi leggibili (es. "Venerdì live — ottobre") e MAI
  l'ID numerico della campagna, del gruppo, della pagina o del profilo Meta — gli ID sono dati privati
  del cliente.

## Collegamenti
- Struttura generale ads locali: `adv-ristorante`.
- Framework KPI costo per prenotazione: `strategia-marketing-rbr`.
