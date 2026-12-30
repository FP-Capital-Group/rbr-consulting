# Cruscotto a semafori e controllo continuo

⚠️ Tutte le soglie sono **di partenza, da tarare** sul locale: personale, sconti e storni non sono mai
state ritarate su più clienti. Dichiaralo nel report.

## Cinque semafori, sull'ultimo giorno chiuso
Confronto con **D−364** (stesso giorno della settimana, anno prima), sempre **Z contro Z**.

| Semaforo | Come si legge | Soglia di partenza |
|---|---|---|
| Incasso | Z del giorno contro Z di D−364 | da tarare |
| Coperti | come sopra | da tarare |
| Personale % | costo dai turni reali ÷ incasso netto | giallo 35%, rosso 42% |
| Sconti + storni | sul venduto del giorno | giallo 3% o 50 €, rosso 6% o 150 € |
| Food cost del mix | costo teorico del venduto del giorno | da tarare sul File 02 |

Base storica: chiusure Z pulite come in `estrai-dati-ipratico` (taglio alle 06:00, dedup per numero Z).
Una giornata senza Z non è una giornata a zero.

## Seconda fascia
- **Margine sulla merce** del giorno.
- **Pareggio giornaliero**: formula in `kpi-sheet-cliente` ("Distanza dal pareggio").
- **Conto della giornata**: incasso contro pareggio, in euro.
- Food cost in due verità: teorico dal mix e consuntivo dagli inventari. Non si mescolano
  (`foodcost-cliente`).

## Per operatore
Storico a 14 giorni di storni e sconti, più i prodotti più stornati. Solo con PIN personali.

## Ritmo
- **Ogni giorno**: giro del mattino e storni del giorno.
- **Ogni settimana**: riepilogo lunedì-domenica.
- **Ogni mese**: cancellazioni del mese contro la serie storica; avviso solo se superano la soglia
  decisa col titolare.

(contributo di Andrea Chirivì, 2026-10-12; avviso mensile oltre soglia: Leo Franco)
