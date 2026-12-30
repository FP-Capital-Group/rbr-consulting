# Locale con più sedi e prenotazione esterna

(contributo di Leo Franco, 14/10/2026 — metodo nato su una pizzeria con tre sedi)

## Ordine della home
1. Copertina con H1 (formula in `seo-local-ristorante` §2).
2. **Riconoscimenti** subito sotto, solo se verificati: cercali online e chiedi **anno e livello**. I loghi sul sito vecchio
   possono essere di premi scaduti.
3. **Una scheda per sede**: foto, 2-3 etichette (terrazza, pranzo, parcheggio), orari, telefono, «Prenota» +
   «Indicazioni». Con prenotazione esterna le schede fanno da sezione `#prenota` in alto.
4. Perché siamo diversi → menu scritto → storia del titolare → recensioni vere con fonte.
5. **Prenota**: una card (o il widget a schede di `prenotatore.md`) per sede.
6. FAQ: chi è aperto a pranzo, il lunedì, la domenica; quale sede per i gruppi.
7. Footer con tutte le sedi.

Barra fissa su mobile: **Sedi | Prenota | Menu** (nelle pagine di una sede resta «Chiama | Prenota» di quella sede).
La pagina per sede `/locali/<nome>/` si fa lo stesso: è quella che si posiziona su Google.

## Prenotazioni
- Ogni «Prenota» porta al prenotatore della SUA sede (Resmio, TheFork, Plateform). Widget in pagina se il
  gestionale lo permette; altrimenti link in una nuova scheda.
- Link non ancora arrivati: pubblica con il telefono della sede (`tel:`), mai con `#` o pulsanti morti. Quando
  arrivano aggiorna anche `acceptsReservations` / `potentialAction` nei dati strutturati.

## Offerte di una sola sede
Il menu pranzo o la promo che vale in una sede sta solo nella scheda di quella sede. Guarda **chi firma il listino** e
confronta con gli orari prima di attribuirlo a tutte: è già capitato un listino di una sede che smentiva il sito.

## Dati strutturati
Un `Organization` (logo, `sameAs`, `foundingDate`) più un `Restaurant` per sede con `parentOrganization`, indirizzo,
telefono, `geo` e `openingHoursSpecification` propri. Coordinate da Nominatim
(`nominatim.openstreetmap.org/search?format=json&q=<indirizzo>`, con User-Agent generico) e ricontrollate sulla mappa.
`FAQPage` con le stesse domande visibili in pagina.
