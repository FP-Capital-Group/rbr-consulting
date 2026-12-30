# Conto del coperto, pareggio e incrocio con la cassa

## 1. Formule
Tutto netto IVA e a persona.

- **Margine pieno** = cibo + bevande e coperto − food cost
- **Margine TheFork** = cibo × (1 − sconto) + bevande e coperto − food cost − commissione
- **Pareggio** = 1 − margine TheFork ÷ margine pieno

Il food cost non scende con lo sconto: il piatto è lo stesso. Il pareggio dice quanti coperti TheFork su cento devono essere persone che **non sarebbero venute**: ogni nuovo lascia il margine TheFork, ogni cliente già vostro costa la differenza fra i due margini.

Se la commissione è una percentuale sul **prezzo medio dichiarato**, si calcola su quello e non sullo scontrino.

```
python3 scripts/conto_coperto.py --cibo 25 --altro 8 --food-cost 30 --commissione 2
```
I numeri del comando sono inventati, per provare. `--food-cost` è la percentuale sul cibo. Lo script mette in fila 50, 30 e 20% e, per ognuno, margine, pareggio e tabella a food cost 30/40/45/50%.

## 2. Quando si legge
Solo a **mese chiuso**: a mese aperto le medie degli sconti e le quote dei clienti sono false. Il report commissioni (`GetRevenueStats`) parte da maggio 2025.

## 3. Incrociare prenotazioni e scontrini
| Cassa | Come |
|---|---|
| iPratico | dall'export con la permanenza: ora di seduta = chiusura − permanenza (la colonna Data è l'ora di **chiusura** del tavolo). Si abbina se la seduta cade fra −15 e +45 minuti dalla prenotazione, prendendo ogni volta la coppia più vicina; uno scontrino si usa una volta sola |
| Cassa in Cloud | `/bills` giorno per giorno, solo RECEIPT e INVOICE, raggruppati per `idOrderSummary` |
| Z Menu | solo venduto per gruppo: niente abbinamento tavolo per tavolo |

Controllo: si ricostruisce a listino anche un gruppo di tavoli **non** TheFork. Se lì esce uno sconto, l'abbinamento o il listino sono sbagliati.

⚠️ Il `mealDate` è in UTC e la cassa in ora locale: si converte col fuso Europe/Rome, non con uno scarto fisso (il 25 ottobre cambia l'ora). Cooperto non distingue le prenotazioni TheFork: serve la nota della sala.

## 4. La prova più forte è la saturazione
Se in quella fascia la sala era già piena, TheFork ha sostituito clienti. Se c'erano tavoli vuoti, li ha riempiti. Si guarda fascia per fascia prima di discutere di percentuali.

(contributo di Andrea Chirivì, 12/10/2026; script e formule scritti in fase di integrazione dal metodo descritto)
