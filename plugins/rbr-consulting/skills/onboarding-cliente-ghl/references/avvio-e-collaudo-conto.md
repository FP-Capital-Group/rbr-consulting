# Avvio e collaudo di un sotto-account: ordine, richieste, convenzioni

*(contributo di Luciano Purpi, 2026-10-18)* Va letto insieme a `modello-base-locale.md`, che descrive
la struttura (strati, nove flussi, campi, etichette) e il riordino di un conto ereditato. I passi tecnici di creazione
sono negli Step della SKILL.md.

## L'ordine: prima quello che dipende da altri

| | Passo | Chi | Tempi tipici |
|---|---|---|---|
| 1 | Verifica aziendale Meta, se ci sarà WhatsApp | il cliente, con la visura | giorni, a volte settimane |
| 2 | Ponte gestionale → CRM coi dati di visita | noi o il terzo che tiene il ponte | è il pezzo che blocca tutto |
| 3 | Informativa privacy con la finalità marketing | il cliente e il suo legale | |
| 4 | Campi e valori personalizzati | noi | mezz'ora |
| 5 | Flussi 01-03 (fondamenta) | noi | |
| 6 | Template Utility in approvazione | Meta | da pochi minuti a 1-3 giorni |
| 7 | Flussi 04-08 (servizio) | noi | |
| 8 | Riscatto: modulo, QR, flusso 09 | noi | |
| 9 | Tracciamento sul sito | noi e chi tiene il sito | |
| 10 | Catenaria (`funnel-email-crm`, variante a tre binari) | noi | |

I punti **1, 2 e 3 si chiedono il primo giorno**, scritti precisi, anche se servono dopo.

## Le richieste, una riga ciascuna

- **A chi tiene il ponte**: a ogni prenotazione quattro dati sul contatto (*data ultima visita, numero
  visite, media coperti, esito dell'ultima prenotazione*), cercandolo per telefono in formato
  internazionale. Se il ponte aggiorna già il campo di stato, si costruiscono dentro GHL (vedi flusso
  01 in `modello-base-locale.md`).
- **A chi tiene il sito**: un solo blocco di codice che legga `?utm=<etichetta>` e la passi al widget di
  prenotazione.
- **Al titolare**: la prima «novità del mese» e una foto recente di chi lavora lì **oggi**.

## Convenzioni di nome

| Cosa | Forma | Esempio |
|---|---|---|
| flusso | `<nn> · <nome> — <canale>` | `04 · Conferma prenotazione — WhatsApp` |
| etichetta | minuscolo con trattini | `benvenuto-riscattato` |
| campo | minuscolo con underscore | `data_ultima_presenza` |
| modello email | `<Cliente> · <Serie> <nn> — <oggetto>` | `Locale · Catenaria 07 — Tre generazioni` |
| campagna nel link | `?utm=<slug-della-landing>` | `?utm=tartare-in-omaggio` |

Eccezione: le etichette di stato prenotazione scritte dal ponte restano `status_<stato>`.

⚠️ **Più chat sullo stesso conto creano flussi con lo stesso numero** (successo: tre chat la stessa
sera). Prima di crearne uno leggi nell'elenco il numero più alto **in quel momento** e usa il
successivo; tieni una nota coi numeri occupati e avvisa la chat che ne aveva prenotato uno.

## Scelte di struttura da copiare

- **L'ingresso è separato dalla catenaria**: uno o più flussi START alimentano un solo flusso di
  racconto. Si cambia chi entra senza toccare cosa riceve.
- **Un'etichetta per passo** (`<n>-invio-<catenaria>`): si vede dove ognuno si è fermato.
- **Una categoria «non so» col suo nome** (`pv-unknown`): così si può contare.
- **Almeno tre valori personalizzati**: `novita_del_mese`, `orari_speciali`, `link_prenotazione`.
- **Le chiavi dei campi si scelgono una volta**: il tipo non si cambia dopo la creazione, si ricrea il
  campo e si perde lo storico.
- **Offerta in tre tempi**: consegna, promemoria, riscatto. Non un invio solo.
- **Il modulo del riscatto ricorda le compilazioni incomplete** sul dispositivo e mostra «Riprendi /
  Ricomincia»: in cassa, con un telefono per tutti i tavoli, va previsto.

## Collaudo di consegna

1. ☐ I dati di visita arrivano davvero: guarda **un contatto vero**
2. ☐ L'innesco è sul **campo di stato**, non sul tag del ponte: la seconda prenotazione riparte
3. ☐ Chi prenota due volte non si duplica
4. ☐ Conferma e promemoria ricevuti su un telefono vero, col nome giusto dentro
5. ☐ Variabili mappate: nessun «Ciao ,»
6. ☐ Ramo senza email dove serve, email finte taggate `email-non-valida`
7. ☐ STOP provato con una parola vera
8. ☐ QR di riscatto scansionato da un telefono, contatto riletto dopo
9. ☐ Tutti i link delle email rispondono 200
10. ☐ Etichette di errore in almeno un flusso, e qualcuno le guarda
11. ☐ Nessun flusso senza nome, nessuna bozza con iscritti attivi
12. ☐ La casella del consenso scrive davvero il campo (`whatsapp-ghl-locale`,
    `references/consenso-che-converte.md`)
13. ☐ Sai scrivere cosa succede a un contatto che entra oggi, giorno per giorno
