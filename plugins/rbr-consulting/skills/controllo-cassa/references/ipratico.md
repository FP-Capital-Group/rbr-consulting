# Controllo cassa su iPratico

Endpoint, date, ritenzioni e significato degli eventi stanno in `estrai-dati-ipratico` (`SKILL.md` e
`references/ordini-preconto-magazzino.md`): qui solo **come si leggono** per il controllo.

| Cosa vedi | Cosa può essere | Come si scioglie |
|---|---|---|
| Nessuna sessione, preconto stampato | **Blu preconto**: incassato per altra via | Non è un ammanco, non allertare |
| `table-emptied` | Conto pagato alla romana e poi svuotato | Cerca le sessioni con lo stesso `orderId` |
| Tavolo sparito | **Ribattuto**: prende un `orderId` nuovo | Incrocia anche per nome tavolo e sala; se i giri sono più d'uno guarda ora e contenuto |
| Molti "storni" | `loadCpsIntoCheckoutArea`, `switchedTabWhenOrderWasPopulated` = divisioni e spostamenti | Contali a parte |
| Ordini da 0-1 minuto senza tavolo | Copie della divisione, pasti del personale, asporti annullati, **delivery battuto per la comanda e non scontrinato** | Incrocia col portale per **numero d'ordine** (occhio a zeri iniziali e cifre invertite), mai per ora o importo |
| Ordine creato da `api-public` | App esterna, anche ordini di prova | `source.app` e `log.createdBy` |
| `ignoredTableOpenedInTakeOrder` | **Due ordini aperti sullo stesso tavolo**: un conto può sparire dal master | `diagnosi-suite` §6 |
| `changeServiceCharge` "da N a 0" | Coperti azzerati | "Coperto → Coperto Live" è solo un cambio di voce |
| Registro stampe vuoto | Lettura del preconto non attiva in quel locale | Non prova niente, né pro né contro |
| Nessun evento trovato | Filtro `eventTypes` troppo stretto | Rileggi qualche giorno senza filtro |

**Merce già in cucina**: `dateSend` valorizzato su una riga tolta = piatto prodotto e poi tolto dal conto.

**Ricostruire il passato**: oltre i 3-7 giorni gli ordini non ci sono più. Incrociando eventi e sessioni
si sa solo "scontrinato sì/no": il blu preconto non si distingue più. Scrivilo nel report.

(contributo di Andrea Chirivì, 2026-10-12)
