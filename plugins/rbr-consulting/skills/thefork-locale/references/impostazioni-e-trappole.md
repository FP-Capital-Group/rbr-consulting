# Impostazioni del servizio, casi di sala e trappole

## Impostazioni
- **Chiudere una fascia per un giorno**: Edit service → Pacing by timeslot → Apply for this day.
- **Fermare l'online per una serata o chiudere giorni interi**: si fa sul singolo giorno. ⚠️ L'interruttore «This service can accept online reservations» nella configurazione del servizio chiude le prenotazioni **ovunque e sempre** (portale, app, widget): non si tocca.
- **Fasce a mezz'ora**: un'impostazione «intervallo» non esiste. Si spengono :15 e :45 nel wizard del servizio, lavorando su `/it/` e non su `/en/`.
- **Tetto per fascia**: TheFork non conosce quello del gestionale. La fascia si chiude quando restano meno di 2 posti.
- **Sala bloccata su Resmio**: su TheFork resta in vendita. Va chiusa anche lì.
- TheFork **non registra chi** ha fermato l'online, né quando: si annota da noi.

## «Lo sconto non gliel'hanno fatto»
1. La prenotazione aveva lo sconto? (`offerSnapshot.discountPercentage`)
2. In cassa lo sconto risulta?
3. Solo se c'era e non è stato applicato si rimborsa.

## Trappole
| Sintomo | Causa | Correzione |
|---|---|---|
| Totali giusti ma mancano metà dei nomi | scheda Chrome collassata: la lista si disegna a metà | scheda nuova in primo piano; la somma letta deve tornare col totale |
| `location.href` non naviga | bloccato dalla pagina | usare la navigazione del browser |
| Clic che non arrivano | popup «Share Your Feedback» davanti | chiuderlo |
| Orari spostati di un'ora | ora legale/solare nei report | fuso Europe/Rome, mai scarto fisso |
| Doppione segnalato che non lo è | confronto su 5 lettere del cognome | id, poi telefono |

(contributo di Andrea Chirivì, 12/10/2026)
