# Metodo di previsione a 14 giorni — formule e parametri

(contributo di Andrea Chirivì, 2026-10-12 — metodo IN PROVA, vedi avviso in `../SKILL.md`)

## Combinazione recente + anno precedente
Per ogni giorno da prevedere:
1. **Base recente**: andamento degli ultimi giorni/settimane dello stesso locale, a parità di giorno della
   settimana (dopo la pulizia del Passo 1).
2. **Base anno precedente**: il valore dello stesso giorno un anno prima, corretto da un **fattore
   anno-su-anno** calcolato sull'andamento recente delle settimane comparabili.
3. **Combinazione**: le due basi si pesano, dando più peso alla base anno precedente corretta che alla
   sola base recente (peso recente indicativo: 0,35; resto alla base anno-su-anno). Il peso esatto va
   tarato locale per locale, non è un valore universale.
4. **Clamp del fattore anno-su-anno**: il fattore è limitato a un intervallo (indicativo 0,6-1,4) per
   evitare che uno storico recente corto o un singolo evento anomalo amplifichi troppo la correzione.
5. Le finestre di calcolo sono **ancorate all'ultimo dato disponibile**, non a un calendario fisso, così
   la previsione si aggiorna automaticamente quando arrivano nuovi dati di cassa.

## Forchetta, non singolo numero
Il risultato si esprime come fascia **25°-75° percentile** sulla distribuzione delle previsioni/errori
passati, mai come intervallo min-max (troppo largo per essere utile) e mai come singolo numero puntuale
(dà un falso senso di precisione).

## Eventi e meteo
- Eventi noti (serate a tema, ricorrenze, chiusure concorrenti) si aggiungono come scostamento atteso sopra
  la base, non sostituiscono il calcolo.
- Il meteo è solo un segnale aggiuntivo per aggiustare la sensazione sul giorno, mai un motivo da solo per
  tagliare o alzare la previsione.

## Verifica del metodo (stato attuale)
- Backtest fatto su uno storico di alcune decine di giornate di un locale esterno (non cliente RBR).
- La forchetta 25°-75° non ha ancora centrato il dato reale nella quota di volte attesa: **va ricalibrata**
  prima di usarla come garanzia verso un cliente. Non citare percentuali di affidabilità finché la verifica
  non è rifatta fuori campione (dati diversi da quelli usati per costruire il modello) su un secondo locale.
- Manca ancora: la verifica fuori campione formale, e un secondo locale di prova (il locale di backtest non
  è cliente RBR).

## Trappola collegata
Prima di dire che per un giorno "manca il dato", controlla `estrai-dati-ipratico` per la trappola della
"giornata senza Z": spesso il dato è stato sommato al giorno dopo dalla cassa, non è davvero mancante.
