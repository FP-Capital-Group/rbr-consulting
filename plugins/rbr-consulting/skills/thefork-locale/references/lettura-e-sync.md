# Leggere TheFork Manager e copiare nel gestionale

Serve la pagina `manager.thefork.com` già loggata dal consulente. Si legge dall'interno della pagina, con i cookie di sessione: nessuna credenziale da salvare. È un'interfaccia interna, non documentata: può cambiare.

## 1. Catturare le chiamate
Dalla pagina delle prenotazioni del giorno, in console:

```js
window.__TF = [];
const _f = window.fetch;
window.fetch = async (...a) => {
  const r = await _f(...a);
  try {
    const b = JSON.parse(a[1]?.body || '{}');
    if (b.operationName) window.__TF.push({ op: b.operationName, body: b, data: await r.clone().json() });
  } catch (e) {}
  return r;
};
```
Poi clic su «Next». Si filtra **per `operationName`, mai per posizione**: `window.__TF.filter(x => x.op === 'dayReservations')`.

| Operazione | A cosa serve |
|---|---|
| `dayReservations` | prenotazioni di un giorno; nelle sue variabili c'è il `restaurantUuid` |
| `getServiceDayReservationsGrouped` | prenotazioni per servizio; vuole il `serviceUuid` |
| `GetRevenueStats` | coperti e commissioni, da maggio 2025 |

⚠️ **Due uuid diversi**: quello nell'URL è il `serviceUuid`, il `restaurantUuid` si prende dalle variabili catturate. Per gli altri giorni si rilancia lo stesso corpo cambiando la data nelle variabili.

## 2. I campi
- `status`: `RECORDED`, `ARRIVED`, `CANCELED`
- `mealDate`: già in UTC, si passa così com'è al gestionale che vuole UTC
- `offerSnapshot.discountPercentage`: lo sconto della prenotazione
- email e telefono ci sono già, senza aprire il dettaglio
- note (allergie, intolleranze): si copiano nel commento, altrimenti la sala non le vede

L'output della console si tronca a circa 1.000 caratteri: si salva in `window.__X` e si legge a fette, oppure si scarica come Blob. I dati dei clienti restano nella cartella del cliente.

## 3. Copiare senza doppioni
1. Verifica del locale (SKILL.md §7).
2. Si leggono le prenotazioni del gestionale per lo stesso periodo.
3. Confronto per **id TheFork** (la stessa prenotazione può cambiare data), poi marcatore, telefono (ultime 9 cifre), cognome nello stesso giorno. ⚠️ Le sole prime 5 lettere del cognome danno falsi positivi.
4. Anteprima al consulente.
5. Rilettura del gestionale **subito prima** di ogni scrittura.
6. Marcatore nella nota: `THE FORK x%`.

**Verso Resmio**: `POST` autenticato con la chiave del locale, mai il POST pubblico del widget; `status` confirmed; il tavolo lo scegli tu (capienza, durata, eccezioni). Una sessione scaduta risponde 200 con `total_count` 0: non vuol dire «nessuna prenotazione». Dettagli in `ottimizzazione-tavoli-resmio/api-resmio.md`.
⚠️ **Da verificare**: se l'import fa partire conferme e promemoria Resmio al cliente. Le fonti si contraddicono: prima dell'import vero, una prenotazione di prova con i recapiti del consulente.

**Verso Plateform**: esiste un inserimento silenzioso (`createreserve` con `flagNotificaClienteCreazione=0` e `flagMarketing=0`, nota «x% the fork», orario locale). Provato una volta sola, a settembre 2026: da verificare con il consulente come cavia.

## 4. Propagare i cambi
- Disdetta su TheFork → «annullata» nel gestionale, **tranne** se lo stesso giorno c'è una prenotazione attiva con lo stesso telefono: è un cambio, non una disdetta.
- Si riportano anche data e numero di persone.
- Al contrario non torna niente: annulli fatti dal link del gestionale e coperti corretti in sala si sistemano a mano su TheFork.

## 5. Il giro programmato
- Attività programmata su un orologio che non dipende dal Mac acceso, mai un ciclo nel browser.
- Limite: la sessione TheFork scade spesso. Il giro deve **avvisare** quando non è loggato, non finire a zero.
- Controllo finale: N attive su TheFork = N col marcatore nel gestionale. Prima di fidarsi si guarda l'ora dell'ultimo giro riuscito.

(contributo di Andrea Chirivì, 12/10/2026; regola dell'attività programmata di Luciano Purpi)
