---
name: previsione-coperti-e-produzione
description: >-
  Previsione dei coperti a 14 giorni e piano di produzione cucina di un ristorante — combina andamento
  recente e anno precedente, usa le prenotazioni future come pavimento e il metro T−3 per giudicare una
  serata che deve ancora arrivare, traduce la previsione in quote di produzione per reparto/famiglia, impasti
  a giorni fissi e tetto di capacità delle postazioni cucina. Metodo IN PROVA, validato su un solo locale.
  Usala quando l'utente chiede "quanti coperti avremo le prossime due settimane", "quanto produco",
  "quanti impasti faccio", "piano acquisti dalla previsione", "dove si blocca la cucina", "quanti coperti
  regge il forno/la friggitrice" o per il giro operativo del lunedì mattina di un locale.
---

# Previsione coperti e piano di produzione

> ⚠️ **Metodo IN PROVA**, non ancora uno standard RBR collaudato. Validato su **un solo locale esterno**
> (non cliente RBR), su uno storico limitato. La forchetta di previsione (vedi
> `references/metodo-previsione.md`) va ancora tarata: nel backtest non ha centrato il dato reale tante
> volte quante dovrebbe. Prima di proporla a un cliente serve una verifica su un **secondo locale**, meglio
> se cliente RBR. Non è inclusa nessuno script: applica i passi a mano, o costruisci lo script su misura del
> cliente quando il metodo è confermato.
>
> (contributo di Andrea Chirivì, 2026-10-12; spunto concettuale dal software Olivia; approvato da Marco
> il 30/12/2026)

## Perché esiste
La mediana del giorno della settimana (es. "il giovedì fa sempre X coperti") ripete sempre lo stesso
numero e ignora la stagione: un consulente l'aveva già bocciata a favore di un confronto con l'anno
precedente. Questa skill è la casa unica per previsione coperti e produzione: prima erano spunti sparsi in
più punti (vedi "Confini con altre skill" sotto).

## Quando usarla, quando no
- Sì: quante persone arriveranno nei prossimi 14 giorni, quanto produrre/comprare di conseguenza, se un
  reparto di cucina rischia di non reggere, il giro settimanale di previsione+produzione.
- No: i turni del personale restano a `mappa-turni` e `personale-oggi-domani`; l'incastro dei tavoli di
  **stasera** resta a `ottimizzazione-tavoli-resmio`; il margine per piatto resta a `foodcost-cliente`.

## Prerequisiti
- Almeno 12-13 mesi di coperti giornalieri dalle chiusure di cassa (`estrai-dati-ipratico` o altra cassa).
- Calendario eventi/serate a tema del locale.
- Prenotazioni future con data di creazione (Resmio: campo `created`, vedi `ottimizzazione-tavoli-resmio/api-resmio.md`).
- Venduto per famiglia/reparto, ricette e semilavorati (File 02 `foodcost-cliente`), fatture d'acquisto.

## Passo 1 — Pulizia dello storico
Prima di usare lo storico per prevedere, ripulirlo:
- Giornate senza chiusura Z: non sono "coperti zero", vanno scartate o recuperate dal giorno dopo se la
  cassa le somma lì (vedi la trappola "giornata senza Z" in `estrai-dati-ipratico`).
- Giornate a zero vere (chiuso) si escludono dal calcolo, non si mediano a zero.
- Cerimonie/eventi fuori scala: si individuano come outlier (oltre ~1,5×IQR dalla mediana del giorno) e si
  tengono fuori dal modello base; si trattano a parte col calendario eventi.
- Ogni confronto va sempre fatto a parità di giorno della settimana, mai fra giorni diversi.

## Passo 2 — Previsione a 14 giorni
Metodo (dettagli e parametri in `references/metodo-previsione.md`): la previsione di un giorno è una
combinazione fra l'andamento recente dello stesso locale e il dato dello stesso giorno un anno prima,
corretto da un fattore anno-su-anno. Il fattore ha un limite minimo e massimo (clamp), per non amplificare
rumore quando lo storico recente è corto o anomalo. Il risultato è una **forchetta** (una fascia bassa-alta
su percentili), mai un singolo numero e mai un intervallo min-max. Eventi noti si aggiungono come scostamento
atteso; il meteo è solo un segnale in più, mai una ragione per tagliare la previsione.

## Passo 3 — Prenotazioni come pavimento
Le prenotazioni già confermate per una data futura sono un **minimo garantito**, non la previsione intera:
molti coperti arrivano come walk-in o prenotazione telefonica dell'ultimo momento. Si contano solo gli
stati attivi (non annullate/no-show), con cutoff a inizio giornata (es. 06:00) e conversione da UTC a ora
locale. Una validità/aggiornamento dati di 2-3 giorni è ragionevole; se il conteggio totale risulta a zero
su un giorno che prima aveva prenotazioni, è più probabile una sessione/token scaduto della fonte dati che
un vero crollo degli ingressi — controllare prima di allarmarsi.

## Passo 4 — Giudicare una serata futura col metro T−3
Per dire se una serata che deve ancora arrivare va bene o male, non si guarda il numero assoluto di
prenotazioni oggi: si guarda quante erano arrivate **tre giorni prima** (T−3) nelle serate passate dello
stesso tipo, e si confronta con quante sono arrivate oggi a T−3 per quella in arrivo. Metodo e limiti già
documentati in `eventi-serate-locale/references/finestra-e-metro-T3.md` (stesso calcolo, qui applicato
anche alle serate "normali", non solo alle serate a tema).

## Passo 5 — Piano di produzione
Vedi `references/piano-produzione.md` per il dettaglio. In sintesi: dalla previsione di coperti si
derivano le quote per famiglia/reparto (in base al mix di venduto storico), si traducono in semilavorati a
lotti o sacchi con un margine di sicurezza, e si fissano i giorni di impasto in modo che la produzione sia
chiusa entro un giorno fisso prima del weekend (es. giovedì). Il piano va sempre controllato contro le
fatture d'acquisto: se il consumo previsto non torna con quanto arriva dai fornitori, prima si verifica il
dato, poi si cambia il piano.

## Passo 6 — Capacità dei reparti: dove si blocca la cucina
Il metodo generale (pezzi per coperto, record di produzione in 60 minuti, tetto per quarto d'ora dal
reparto più lento) è già documentato in `ottimizzazione-tavoli-resmio/capacita-e-fasce.md` — lì serve a
fissare il tetto di prenotazioni per fascia su Resmio, qui lo stesso calcolo serve a capire se la
previsione di coperti dei prossimi 14 giorni è **producibile** con le postazioni attuali (friggitrice,
piastra, impastatrice/planetaria...). Vedi `references/capacita-cucina.md` per le note aggiuntive
specifiche alla produzione (resa al posto-ora per taglia/orario di tavolata, un caso osservato di
procedure di brigata ancora da verificare).
Limite da ricordare sempre: il venduto dice quanto si è prodotto, non quanto si potrebbe produrre.

## Passo 7 — Giro del lunedì
Ordine consigliato: (1) aggiorna la previsione a 14 giorni, (2) deriva piano di produzione e schede
acquisto, (3) confronta la previsione della settimana appena chiusa con il consuntivo reale (errore medio,
quota di giorni dentro la forchetta, e confronto anche con la sola base "andamento recente" per capire se
il fattore anno-su-anno sta aiutando o no).

## Confini con altre skill (per non duplicare)
- Tetto di prenotazioni per fascia su Resmio e metodo di calcolo capacità → `ottimizzazione-tavoli-resmio/capacita-e-fasce.md`.
- Metro T−3 e finestra di prenotazione → `eventi-serate-locale/references/finestra-e-metro-T3.md`.
- Turni del personale → `mappa-turni`, `personale-oggi-domani`.
- Margine e food cost per piatto → `foodcost-cliente`.

## Trappole
- Non confondere la forchetta di previsione con una promessa: è una fascia di probabilità, non un impegno
  verso il cliente.
- Una previsione non valida non è un motivo per fermarsi: se mancano dati (es. storico troppo corto), dillo
  chiaramente invece di far finta che il modello funzioni comunque.
- Il meteo non taglia mai la previsione da solo: è un campanello, non un dato duro.
- Non riusare i parametri di un locale su un altro senza ricalibrarli: pezzi per coperto, record di
  produzione e soglie di fascia sono specifici del locale.

## Definition of Done
- La forchetta di previsione è stata confrontata col consuntivo di almeno una settimana prima di essere
  usata per decisioni di acquisto importanti.
- Il piano di produzione è stato verificato contro le fatture d'acquisto recenti.
- Al cliente si presenta sempre come metodo **in prova**, mai come dato certo, finché non è confermato su
  un secondo locale.
