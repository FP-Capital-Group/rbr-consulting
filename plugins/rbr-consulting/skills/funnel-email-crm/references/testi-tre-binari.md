# Testi modello per la catenaria a tre binari

*(contributo di Luciano Purpi, 2026-10-18: testi approvati da un cliente, qui resi generici)*

Si adattano nome, luogo e mestiere, **non il ritmo**. `[Titolare]`, `[Locale]` e l'elenco dei prodotti
vanno sostituiti prima dell'uso.

## Regole

1. **Firma una persona**, non un locale: «Sono [Titolare]», non «Il team di…».
2. **Di' perché scrivi** nella prima riga.
3. **Una sola cosa per messaggio**: due inviti sono zero inviti.
4. **Niente scadenze finte**: se non è un'offerta, «non c'è una scadenza» è più forte.
5. **Solo cose sempre vere** (regola della verità in `tre-binari.md`).
6. **Chiudi con un gesto**, non con una richiesta: «chiedi di me» batte «prenota ora».

## Riaggancio, primo tempo (giorno 91, nessuno sconto)

Oggetto: **Il banco è pieno**

> Ciao {{contact.first_name}},
>
> sono [Titolare].
>
> Ho riassortito il banco per il fine settimana. [Prodotto 1], [prodotto 2], [prodotto 3], [prodotto
> 4]: è il momento della settimana in cui c'è più scelta.
>
> {{custom_values.novita_del_mese}}
>
> Non c'è un buono, non c'è una scadenza. Se passi, chiedi di me: il taglio te lo scelgo io e ti
> faccio stare bene.
>
> [Titolare]

In fondo un **link discreto**, non un pulsante («Se vuoi il tavolo, prenotalo qui»): un pulsante grande
fa sembrare il messaggio una campagna. In alto resta la **foto**, come in ogni mail di catenaria.
I prodotti sono un **repertorio**, non lo stock del giorno. Parte giovedì alle 11:30.

## Premio al cliente affezionato (WhatsApp, categoria Marketing, solo con consenso)

> Ciao {{1}}, sono [Titolare] di [Locale]. Ti scrivo perché al banco ti conosciamo.
>
> La prossima volta che vieni, dimmelo prima: il taglio te lo scelgo e te lo metto da parte io. Non
> devi fare niente, basta che me lo dici.
>
> Non è un'offerta e non scade: vale quando vuoi tu.
>
> Ti aspetto presto

Pulsanti: **Prenoto e te lo dico →** + opt-out nativo. `{{1}}` = `{{contact.first_name}}`.
Il regalo è il riconoscimento: niente percentuale, scadenza o codice, quindi non è confrontabile e non
insegna ad aspettare.

## Condizioni, quando c'è davvero un'offerta

In piccolo sotto il pulsante, mai omesse:

> [Omaggio] per ogni persona che ordina [piatto], per prenotazioni entro 7 giorni da questa mail. Non
> cumulabile con altre promozioni, non valida per asporto o domicilio, un'offerta per tavolo, solo con
> prenotazione da questa pagina (la nota arriva in sala automaticamente).

⚠️ Scegli **una** misura, a persona o a tavolo, e scrivila in modo che la sala non debba discuterne.
L'ultima parentesi vale solo se il tracciamento sul sito è montato (`mail-funnel-ghl`,
`references/collaudo-catenaria.md`).

## Cosa non scrivere

- «È arrivato [prodotto]» in automatico: un giorno non c'è.
- «Ti ho messo da parte un pezzo» in automatico: non è vero finché non lo fai.
- «Non ti scrivo per venderti niente»: non dichiararlo, dimostralo.
- «Ci manchi!», «Dove sei finito?»: il senso di colpa non fa prenotare.
- Uno sconto a chi è venuto la settimana scorsa.
