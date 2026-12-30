# Controllo cassa su Tilby (ex Scloby, Zucchetti)

## Quale fonte vale per cosa
| Fonte | Vale per | Attenzione |
|---|---|---|
| **Tilby Analytics** | Riepilogo mensile, non scontrinato, righe di vendita | Scarica **un mese alla volta**: un periodo lungo blocca la pagina |
| **App cassa → Storico → Prodotti eliminati** | Righe tolte e chi le ha tolte | Restano **circa 2 mesi** |
| **API v2** | Tutte le vendite | Date in **UTC** |
| **Business Coach** | Lettura veloce | Legge gli stessi dati: **non è una fonte indipendente**. Storico solo da metà giugno 2026 |

## Stati della vendita
`open` · `closed` (con documento) · `stored` = **archiviata**, cioè uscita senza documento fiscale.
L'API mette fra le `stored` anche le comande madri dei conti divisi, Analytics le toglie: **per il non
scontrinato vale il numero di Analytics**.

## Righe eliminate
- Campi: `sale_item_deleted_at`, `quantity_difference` (segno sia negativo sia positivo),
  `operator_name`, `seller_name`.
- **Chi cancella è `operator_name`**; `seller_name` è chi aveva battuto. Scambiarli accusa la persona
  sbagliata.
- Lo stato della vendita è quello del momento in cui si legge.
- La scheda "Eliminati" di Analytics mostra solo le vendite cancellate **per intero**, non le righe.

## Conti divisi e menu fissi
- "Alla romana": le righe diventano quote **"Pasto unico"**, reparto DRINK, coperti 0. Falsano mix,
  reparti e il test "il piatto riappare altrove".
- Menu fissi: voce unica, con i piatti caricati a 0 € per mandare la comanda in cucina. Nel mix si
  contano i piatti, nell'incasso la voce del menu.

## Date e ritenzione
- L'API è in UTC; Analytics taglia la giornata alle **07:00**. Allinea prima di confrontare.
- Righe eliminate: ~2 mesi. Righe di vendita: almeno 12 mesi. `cash_movements`: fino a ~12 mesi.
- Salva **ogni mese** righe eliminate e vendite riga per riga. Alla prima riunione chiedi subito lo
  storico: ogni settimana persa è storico perso.

## Permessi
Dal 09/06/2026 (versione 5.1.24) le vendite chiuse si possono eliminare dallo Storico in modo
**irreversibile**. Archiviare ed eliminare dipendono dai permessi del singolo utente: fotografa la
schermata "Utenti e permessi".

## Accesso
Prima scelta: export dall'interfaccia, fatti dal consulente. L'API ufficiale richiede il Developer
Program a pagamento e un token generato dal titolare. La richiesta a Tilby parte dal **titolare** e non
nomina sospetti.

(contributo di Andrea Chirivì, 2026-10-12)
