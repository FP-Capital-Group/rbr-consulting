# Rimandare a Google e Meta la visita vera (non il clic)

Serve quando la prenotazione avviene su un dominio di terzi (Resmio, TheFork, Plateform, Zenchef). Il widget sta in un iframe che non avvisa la pagina: l'unico aggancio è il `blur` della finestra, quindi la conversione del sito scatta al **clic**, anche se la persona non prenota o non si presenta. Le piattaforme ottimizzano su chi clicca.

**Controllo in cinque minuti su qualunque cliente:** apri l'evento di conversione e guarda a cosa è agganciato. Se è `blur`, focus, clic su un contenitore o un timer, stai misurando clic. Poi confronta le conversioni del mese con le prenotazioni vere del gestionale: 10 a 1 o peggio è la conferma.

## 1. Portare il codice del clic fino al gestionale: il gettone opaco
Verificato su Resmio: se nel campo `source` metti un codice pubblicitario riconoscibile (`google-ads-g-<GCLID>`), il gestionale lo **normalizza** in `google-ads` e il gclid sparisce. I valori che non riconosce passano intatti, anche lunghi 32 caratteri.

1. Sul sito del locale, al clic da un annuncio, si genera un codice casuale di 10 caratteri.
2. Il gclid o fbclid vero si deposita **sul server** dietro quel codice, con scadenza 30 giorni e **solo col consenso marketing**.
3. Nel gestionale va solo il gettone: `gads-rb<CODICE>`.
4. A visita conclusa si riapre il deposito e si usa il codice vero per l'import offline.

Se il gclid arriva già in `booking_request_parameters` (widget in iframe sul dominio del locale, vedi `google-ads-conversione-controllo`), il gettone non serve. È la strada per quando quel passaggio non c'è.

## 2. Consenso: prima di dichiarare GRANTED leggi il codice del sito
Le colonne Ad User Data e Ad Personalization sono una **dichiarazione** che la persona ha acconsentito all'uso pubblicitario dei suoi dati. Falsa, espone il titolare e viola la EU User Consent Policy.
- Se lo snippet che deposita il gettone parte solo dentro un controllo come `cmplz_has_consent('marketing')`, il dato esiste solo per chi ha acconsentito e GRANTED è vero.
- In quel caso **un gclid che manca non è un guasto**: è il consenso che ha funzionato. Mai recuperarlo da un'altra fonte (gestionale, CRM): sarebbe caricare la conversione di chi ha detto no.

## 3. L'ora vera dell'evento
Non `time()`: quello è il momento in cui l'operatore tocca lo stato, anche giorni dopo. Si prende la data vera dal gestionale. Le finestre sono diverse:

| Piattaforma | Eventi accettati | Cosa mandare |
|---|---|---|
| Google | fino a 90 giorni | sempre la data vera |
| Meta | fino a 7 giorni | la data vera se è entro 7 giorni, altrimenti adesso: più vecchia viene rifiutata |

Guardie sulla data ricevuta: non oltre 90 giorni nel passato, non oltre un'ora nel futuro; se manca si ricade su adesso. La risposta del ponte dichiara quale ha usato (`cena_da: data vera / adesso`), così si legge dal registro del CRM.

```php
$ora = time();
$vera = isset($cena_ts) ? (int)$cena_ts : 0;                       // data dal gestionale
$ok = $vera > $ora - 90*86400 && $vera < $ora + 3600;
$ts_google = $ok ? $vera : $ora;
$ts_meta   = ($ok && $vera > $ora - 7*86400) ? $vera : $ora;
```

## 4. Il codice di test di Meta scade da solo
Se dopo il collaudo resta acceso il `test_event_code`, tutti gli eventi veri vengono trattati come prova e scartati, in silenzio. Non basta un promemoria: si mette la scadenza nel codice, a tre ore dal collaudo.

```php
$in_prova = TEST_CODE;
if ($in_prova !== '' && time() > TEST_FINO_A) { $in_prova = ''; }
```
La risposta dell'endpoint dichiara sempre `in_prova`.

**Token del dataset**: alla generazione Meta propone la variante con Dataset Quality API; se non è attiva sull'account la generazione fallisce. Si sceglie «Configura senza», e la scelta è **irreversibile**. Il token sta nel CRM come valore personalizzato, mai scritto nel flusso.

## 5. L'import verso Google
Percorso del pannello e trappole del file: `google-ads-conversione-controllo`, sezione «Import offline delle onorate».

(contributo di Luciano Purpi, 06/12/2026)
