# Capacità cucina per il piano di produzione

(contributo di Andrea Chirivì, 2026-10-12 — metodo IN PROVA, vedi avviso in `../SKILL.md`)

Il metodo generale per calcolare la capacità di un reparto (pezzi per coperto, record di produzione in 60
minuti, tetto per quarto d'ora dal reparto più lento, resa al posto-ora per taglia/orario di tavolata) è già
documentato in `../../ottimizzazione-tavoli-resmio/capacita-e-fasce.md` — non ripeterlo qui. La differenza
è nell'uso: lì serve a fissare un tetto di prenotazioni su Resmio, qui serve a capire se la previsione di
coperti dei prossimi 14 giorni è **producibile** con le postazioni e il personale attuali (dove si rompe
prima: friggitrice, piastra, planetaria/impastatrice, un'altra postazione).

## ⚠️ Da verificare — caso osservato, non ancora metodo confermato
In un locale è stato osservato un approccio per reparti con vincoli specifici: cestelli di friggitrice
limitati dal tempo di cottura (non dal numero di cestelli disponibili), piastra come reparto a parte dalla
friggitrice, uso di un cutter/planetaria tipo Bimby come collo di bottiglia su alcune preparazioni, un
ordine di uscita piatti "a ritroso" rispetto all'arrivo delle comande (pass all'indietro) per gestire i
tavoli grandi, e una soglia oraria (indicativamente verso le 18) oltre la quale cambia il modo di gestire
la brigata. Questi punti **non sono ancora verificati su altri locali**: non presentarli a un cliente come
metodo collaudato, usarli solo come ipotesi da testare quando si fa capacità cucina per un locale nuovo.

## Limite da ricordare
Il venduto in cassa dice quanto si è prodotto, non quanto si potrebbe produrre: un record di produzione
basso non prova da solo che un reparto sia lento, può essere che non sia mai stato messo sotto pressione.
