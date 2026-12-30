# Lightspeed Restaurant L-Series (ex Posios): venduto senza export

Molto diffuso in Belgio. Back office: `https://euc1-web.posios.com/management/en-US/#/dashboard`
(il login lo fa il cliente o il consulente nel browser, mai Claude).

## 1. Leggere i report
I report sono iframe. Naviga **direttamente** su
`https://euc1-web.posios.com/old-management/<pagina>.html` e leggi il testo della pagina.
Pagine: `report_product`, `report_category`, `report_hour`, `day`, `week`, `month`.
Il periodo scelto nel selettore date resta memorizzato fra una pagina e l'altra.

`report_product` dà quantità, prezzo **SALA / TAKEAWAY / DELIVERY** separati, incasso e costo.
⚠️ Il costo è spesso 0 (food cost non caricato): non usarlo per i margini.

## 2. Mesi e fasce orarie con `rpc()`
Nelle pagine `old-management` c'è la funzione globale `rpc()`:

```js
// per mese: total, numberOfCustomers, totalPrices per aliquota IVA
rpc({method:'getReports', prefix:'manager', applyElement:$('<div>'),
     params:['month', 3600*1000*24*30, fromMs, toMs], success: fn})
// 24 fasce orarie: totalRevenue, receiptsCreatedCount (pranzo/cena)
rpc({method:'getHourReports', prefix:'manager', applyElement:$('<div>'),
     params:[fromMs, toMs], success: fn})
```
⚠️ `getReports`: **massimo 3 mesi per chiamata** (oltre risponde errore `'200'`). Per 24 mesi di
stagionalità cicla a blocchi trimestrali.

## 3. In Belgio l'aliquota IVA dice il canale
12% cibo in sala · 21% bevande · 6% cibo asporto/delivery: quota bevande e quota asporto si ricavano
da `totalPrices` senza altri report. Per gli scorpori usa queste aliquote, non il ÷1,1 italiano.

## 4. Trappole
- Gli `src` degli iframe contengono token: non stamparli e non salvarli (il tool del browser blocca l'output).
- Il `fetch` verso un ricevitore su localhost dal Chrome dell'utente è bloccato (Private Network
  Access): elabora i dati in pagina con JS e leggi solo il risultato.
- **Doppio listino**: la stessa pizza in sala molto più cara dell'asporto pubblicato online genera
  recensioni "troppo cara". Controllalo sempre.

Poi si torna al metodo della skill: quadratura mese per mese e JSON normalizzato.

(contributo di Leo Franco, 2026-12-10)
