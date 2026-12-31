# Piano di produzione dalla previsione coperti

(contributo di Andrea Chirivì, 2026-10-12 — metodo IN PROVA, vedi avviso in `../SKILL.md`)

## Dalla previsione alle quote
Si parte dal mix storico di venduto per famiglia/reparto (quante volte ogni famiglia di prodotto compare
per coperto, sullo storico ripulito del Passo 1 in `../SKILL.md`) e si moltiplica per la previsione di
coperti del giorno. Il risultato sono le quote di produzione per famiglia.

## Semilavorati a lotti o sacchi, con margine
Le quote si traducono in lotti/sacchi di semilavorato, con un margine di sicurezza sopra la quota calcolata.
Il margine non è un valore fisso RBR: va tarato sul singolo locale e sulla deperibilità del prodotto — un
margine troppo alto genera sprechi, troppo basso genera rotture di stock — e concordato col locale guardando
food cost e sprechi reali.

## Impasti a giorni fissi
Gli impasti (pane, pizza, pasta fresca...) si pianificano su giorni fissi della settimana, non a
previsione mobile giorno per giorno: serve prevedibilità per chi lavora in laboratorio. La produzione del
weekend va **chiusa entro un giorno fisso prima** (indicativo: giovedì), per lasciare margine a eventuali
correzioni dell'ultimo momento sulla sola componente fresca/last-minute.

## Conferme da chiedere sempre al banco/laboratorio (non inventare)
Prima di fissare un piano di produzione, farsi confermare dal locale, non calcolarli a tavolino:
- peso del panetto/porzione base,
- se il semilavorato è fatto in casa o comprato già pronto,
- condizioni e tempi di conservazione,
- resa reale (quanto output utile da quanto input), che quasi sempre è diversa dalla resa teorica di
  ricetta.

## Controllo sugli acquisti
Il piano di produzione va sempre confrontato con le fatture d'acquisto recenti (vedi
`analisi-acquisti-fornitore`): se il consumo previsto è molto diverso da quanto arriva dai fornitori, il
problema può essere nel piano, nella ricetta usata per calcolare le rese, o in un furto/spreco — non si
scarta nessuna delle tre ipotesi a priori.

## Trappola
Un piano di produzione non è un ordine cieco da eseguire: va sempre presentato al locale come proposta da
verificare con chi sta in laboratorio, specie nelle prime settimane in cui il metodo è ancora in prova.
