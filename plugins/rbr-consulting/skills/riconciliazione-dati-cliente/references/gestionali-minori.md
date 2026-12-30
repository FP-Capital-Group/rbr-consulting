# Gestionali di cassa minori: schede corte (contributo di Andrea Chirivì, 2026-10-12)

Schede per casse meno diffuse (non iPratico, non Cassa in Cloud): dove stanno i dati, come si
esportano, quali trappole falsano i totali. Per iPratico vedi `estrai-dati-ipratico`; per Cassa
in Cloud vedi `memory/cassa_in_cloud.md` nel repo rbr-suite; per Lightspeed Restaurant L-Series
vedi `analisi-venduto-fasce/references/lightspeed-l-series.md`. Le trappole sulle cancellazioni
in cassa in generale restano nella skill `controllo-cassa`: qui si richiamano solo quelle
specifiche del gestionale.

**Come usarla**: alla prima riunione chiedi sempre nome e versione della cassa e del backoffice
(vale anche per il censimento casse della checklist). Se è iPratico → `estrai-dati-ipratico`;
se è Cassa in Cloud → `memory/cassa_in_cloud.md`; altrimenti apri la scheda qui sotto.

Schema fisso di ogni scheda: Dove stanno i dati · Chi può esportare e in che formato (accesso
remoto sì/no, utente amministratore richiesto) · Trappole che falsano i totali · Cosa chiedere
al cliente in un solo messaggio · Verificato su · Da verificare.

## POLDO RistoSoft (SimplyDevelop, a volte chiamato "Easy Evolver")
⚠️ **Da verificare**: questa scheda viene solo dal manuale del produttore, non da un export
reale arrivato dal cliente (sono arrivate solo foto dello schermo, nessun file).

- **Dove/come esportare**: niente accesso remoto né cloud, la teleassistenza del produttore è
  disponibile solo fuori dall'orario di servizio. Percorso: Stampe → Statistiche → scegli la
  statistica → anteprima → Stampa → salva in PDF/XLS/DOC, oppure invio diretto via eM@il.
- **Trappola**: i "preventivi" sono una famiglia di ricavo a parte e **non compaiono** nel
  report Venduto Prodotti — vanno chiesti a parte se servono al totale. Gli operatori delivery
  stanno dentro la cassa (non un sistema separato).
- **Cosa chiedere al cliente**: un export reale di Venduto Prodotti e uno dei "preventivi" dello
  stesso periodo, per verificare la scheda sul campo.
- **Verificato su**: non ancora verificato su un caso reale.

## Ditron XPOS-PC
- **Dove/come esportare**: nessun accesso al front end da remoto. Ogni sera la cassa manda da
  sola uno zip via mail (CSV/TXT): la strada più corta è farselo inoltrare dal cliente, non
  cercare un accesso diretto. Lo zip contiene articoli del giorno, affluenza oraria giornaliera,
  reparti, finanziario, IVA, cassieri, giacenza.
- **Trappole**: l'affluenza mensile può risultare vuota pur avendo i dati giornalieri; la
  giacenza negativa equivale al venduto cumulato (non è un errore di magazzino); i piatti dentro
  i menu fissi non escono come venduto singolo; se la cassa lavora tutta su "Operatore 0
  Supervisor" gli annullati non sono attribuibili a nessuno (stesso problema visto su altre
  casse, vedi `controllo-cassa`); gli archivi si perdono se lo zip giornaliero non viene
  conservato da qualcuno.
- **Cosa chiedere al cliente**: farsi inoltrare lo zip serale per email, e chiedere se qualcuno
  archivia già gli zip precedenti.
- **Verificato su**: verificato su un campione di export reali.

## Z Menu (Zucchetti, cloud)
- **Dove/come esportare**: login cloud. L'utente **admin** dà il dato pulito; l'utente
  **supervisor** mostra anche i conti cancellati e i conti di prova — occhio a quale login usa
  chi estrae.
- **Livelli di incasso, in ordine**: corrispettivi < cassa (voce Incassi e Pagamenti →
  Documenti) < totalissimi (che includono anche i conti provvisori). Stessa gerarchia già
  descritta per iPratico in `riconciliazione-dati-cliente/SKILL.md` §2: il dato ufficiale sono i
  corrispettivi.
- **Trappole**: le righe cancellate restano dentro le "correzioni" — se non si escludono,
  gonfiano il venduto. Il venduto per articolo sta in fondo ai report pranzo/cena e **non si
  divide per mese**: va ricostruito a mano periodo per periodo. Il campo "Quantità" conta i
  **documenti** (scontrini), non i coperti. Le fatture emesse sono **fuori** dai corrispettivi e
  vanno sommate a parte (stessa regola generale di `riconciliazione-dati-cliente/SKILL.md` §2,
  "Fatture emesse su scontrini già nelle chiusure").
- **Cosa chiedere al cliente**: le credenziali admin (non supervisor) per l'estrazione, e il
  periodo esatto su cui serve il venduto per articolo (va ricostruito a mano).
- **Verificato su**: verificato su casi reali clienti RBR.

## GC5 Gestione e Comande (Software Solution, rivenditore locale)
- **Dove/come esportare**: si entra da **GC Cloud** (Reports → Statistiche), non dalla cassa
  fisica con un utente non amministratore.
- **Trappole**: nel gestionale c'è **un solo reparto fiscale** — i reparti "veri" per l'analisi
  sono le categorie, non il reparto fiscale. Il report venduto ha l'**intestazione sbagliata** e
  **non conta gli articoli senza categoria**: il venduto per reparto va ricostruito dal dettaglio
  scontrini, non preso dal report aggregato. Il "Pasto Completo" (menu fisso) ha la riga a 0 €.
  **"Cancella" invece di "Archivia" fa perdere le vendite dalle statistiche** — regola di Leo
  Franco: le cancellazioni sono costanti come un costo fisso e, oltre una soglia mensile,
  vanno segnalate al titolare (vedi anche `analisi-venduto-fasce/SKILL.md`, nota sulla stessa
  cassa).
- **Cosa chiedere al cliente**: l'accesso a GC Cloud con utente che veda Reports → Statistiche,
  e di usare sempre "Archivia" invece di "Cancella" per le comande sbagliate.
- **Verificato su**: scheda da Leo Franco (sessione del 06/10, con link di GC Cloud) e da casi
  reali clienti RBR per le trappole sulle cancellazioni.

## StatManager (ricette, magazzino, BI)
- **Dove/come esportare**: accesso via API con login a cookie (niente TenantId), rotte REST, con
  catalogo su `/api/types/metadata` e paginazione `Skip`/`Take`.
- **Trappole**: il BI "Kasavana" **ignora i parametri From/To** — serve `GiornoRefBetween`. I
  costi di riga aggiornati arrivano solo da `/api/articoli/view`: il "Costo" in testata del
  documento è vecchio e il confronto per testata non vede le righe cambiate (quindi il confronto
  va sempre fatto a livello di riga, non di testata). Documenti: inventari in `documentimov INV`,
  bolle `BO1`, fatture `FTA`. **La giacenza teorica non è affidabile**, e ci sono errori di
  unità di misura nei costi — stesso avviso di `foodcost-cliente` sul ricalcolo dei costi di
  ricetta, vedi quella skill per come trattare costi a zero ed errori di unità.
- **Cosa chiedere al cliente**: nessuna credenziale da mettere in questo file — l'accesso API
  si imposta col consulente, non si chiede al cliente in chat.
- **Verificato su**: da verificare caso per caso; la giacenza teorica non va usata come dato
  finale senza controllo a vista.

## Trappole trasversali dei gestionali minori
- Righe cancellate o annullate che restano dentro i totali (Z Menu, GC5).
- Utente operatore e utente amministratore che vedono dati diversi (Z Menu, GC5).
- Statistiche che escludono una famiglia di documenti interi (POLDO "preventivi", GC5 articoli
  senza categoria).
- Intestazioni dei report sbagliate rispetto al contenuto vero (GC5).
- Fatture emesse che restano fuori dai corrispettivi (Z Menu, e in generale ogni cassa: vedi
  `riconciliazione-dati-cliente/SKILL.md` §2).
- Archivi a ritenzione corta: se nessuno li conserva, lo storico sparisce (Ditron).
- **Regola di Leo**: le cancellazioni/comande annullate sono costanti come un costo fisso — oltre
  una soglia mensile si avvisa il titolare invece di liquidarle come rumore.

## Come aggiungere una scheda nuova
Stesso schema di questo file, mandata col canale `contribuisci-conoscenza`, **senza credenziali**
né nomi di clienti.
