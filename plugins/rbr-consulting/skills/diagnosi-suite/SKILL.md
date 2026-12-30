---
name: diagnosi-suite
description: Troubleshooting della suite RBR (Resmio, Make, GHL, iPratico) organizzato per sintomo → causa probabile → fix. Usala quando il consulente dice "le conferme WhatsApp non arrivano", "Resmio dà 401/403", "il cliente ha prenotato ma il contatto non è in GHL", "il QR non è arrivato", "lo scenario Make è in errore / si è disattivato", "webhook che non arrivano", "il token è scaduto", "lo snapshot non ha portato le mail/i workflow", "iPratico non risponde", "non vedo il tavolo su Resmio", "il tracciamento dei codici è morto", "il sync ha saltato prenotazioni", "il foglio dice DA ASSEGNARE", "il salvataggio non ha preso", "il webhook GHL dà parametro mancante", "su Plateform il giorno risulta chiuso". Parti sempre dal sintomo e risali la pipeline Resmio → Make → GHL → iPratico.
---

# Diagnosi suite RBR (sintomo → causa → fix)

La pipeline standard è: **Resmio/sito/cassa → webhook universale Make → scenario `RBR-Clienti` (6054617) → GHL Smistamento Lead → mail/WhatsApp/QR → iPratico actor**. Ogni sintomo va localizzato lungo questa catena. Operazioni GHL sempre via MCP `ghl2-<cliente>` (search_operations → describe_operation → execute_operation), operazioni Make via tool `mcp__make__*`.

---

## 1. Resmio risponde 401/403

**Causa probabile: la chiave API è stata rigenerata o revocata.** Verità vitali (incident 2026-05-31):
- **UNA chiave per utente-account, account-wide**: la chiave MP copre tutte e 3 le facility MP. MP e Dirigì sono **account distinti** con chiavi distinte — non scambiarle
- Rigenerare la chiave OVUNQUE in UI invalida la precedente → tutto va a 401 finché non aggiorni `.env` + moduli Make + GitHub Secrets
- Resmio ha già revocato chiavi silenziosamente (release interna) — support: "non sappiamo perché". Se una chiave muore, qualcuno l'ha rigenerata o Resmio ha fatto pulizia
- ⚠️ **TRAPPOLA test**: `GET /v1/facility/<id>/` è PUBBLICO, risponde 200 per qualsiasi facility anche di account terzi. **NON usarlo per verificare una chiave.** Il test valido è `GET https://app.resmio.com/v1/facility/<id>/bookings/?limit=1` con header `Api-Key: <key>` → 200 = ok, 401 = chiave non copre quell'account
- **Throttle per-IP** dopo raffiche di 401: si sblocca da solo in ~30-40 min (metti in pausa lo scenario durante il fix)

**Fix (procedura rapida):**
1. app.resmio.com (account giusto!) → Settings → Integration → "resmio Api Details" → rigenera/copia la key
2. Verifica con il GET bookings sopra su una facility dell'account
3. Sostituisci la chiave nell'header `Api-Key` dei moduli GET Resmio degli scenari Make interessati (via `mcp__make__scenarios_get`/`scenarios_update`)
4. Aggiorna `RESMIO_*_KEY` in `.env` di `RBR AI/mister-pizza` + GitHub Secrets (`RESMIO_MP_KEY`, `RESMIO_DIRIGI_KEY`)
5. Riattiva lo scenario e verifica `isPaused=false` E `isinvalid=false` (skill `make-scenario-dod`)
6. Sintomo classico della chiave morta: mail d'errore `parseDate('')`, GHL Create Contact "no value was found for any of the mapped fields", WhatsApp SKIPPED — e lo scenario risulta "OK" perché il 401 non blocca il flow

Incident completo + storia chiavi: `suite/memory/incident_resmio_key_revoked_20260531.md`.

## 2. Webhook che non arrivano (prenotazione fatta, niente contatto/QR/WhatsApp)

Risali la catena in quest'ordine:
1. **Il webhook Resmio esiste per QUELLA facility?** Incident MP 2026-06-11: Duomo e Mestre non avevano NESSUN webhook configurato — non era un bug, mancava proprio. UI Resmio → `/<facility>/settings/integration#developers` → deve esserci `https://hook.eu1.make.com/8f726kbr6l5swrcf8mjf9q7hvr52go73` con eventi BOOKING_CREATED/UPDATED. Solo UI (API read-only sui webhook). ⚠️ **Resmio NON genera il webhook quando è l'OSPITE ad annullare** (link nella mail Resmio o pulsante "Modifica o annulla" del promemoria — attività `booking_cancelled` con `done_by_guest`): il sintomo è un promemoria "ti aspettiamo" a chi ha già disdetto, con la prenotazione annullata su Resmio ma ancora attiva nel CRM. Prima di accusare un ponte di terzi di "perdere gli UPDATE", controlla se erano annulli fatti dall'ospite. Fix: un giro di recupero fuori dal browser (ogni pochi minuti) che rilegge le prenotazioni modificate di recente, le confronta con l'ultimo stato visto e chiude appuntamento/flussi nel CRM senza scrivere al cliente. La quota esatta di annulli "persi" e se Resmio ritenta mai la consegna sono da verificare caso per caso. *(contributo di Andrea Chirivì, 2026-10-12)*
2. **Lo scenario `RBR-Clienti` è attivo e ha ricevuto l'esecuzione?** `mcp__make__scenarios_get` (6054617): `isActive`, `isPaused`, `isinvalid`, `dlqCount`. Poi `mcp__make__executions_list` / History. Se lo scenario è auto-disattivato → sezione 5
3. **Il cliente è nel Data Store?** `rbr_clients` (131658): record con key = `facility_id`/`client_source`, `active: true`, `webhook_smistamento_url` valorizzato. Se manca la riga, il filter "cliente trovato" scarta tutto in silenzio
4. **Payload standard corretto?** Almeno `client_source` + `action` + email O phone (`suite/memory/rbr_payload_standard.md`). Senza email e phone il flow scarta l'evento
5. **Workflow GHL attivi?** Via `ghl2-<cliente>`: Smistamento Lead e Funnel RBR devono essere Published + Active. Il QR richiede il workflow "QR Email" attivo e il coupon presente in `rbr_coupons` (131659) con key `{brand_key}:{code}`
6. Replay possibile: ri-POSTa `{action: "BOOKING_CREATED", id: <booking>, facility_id: <facility>}` al webhook universale
7. **Promemoria/automazioni sull'appuntamento che non partono o partono tardi** (ponte gestionale→CRM): se il ponte crea l'appuntamento con la notifica disattivata, nessuna automazione legata all'appuntamento scatta e **non ci sono errori**. Fix: riattivare la notifica nel ponte, riagganciare le prenotazioni future già create, e nel frattempo mandare a mano i promemoria della sera.
8. **Una prenotazione resta senza conferma**: il cliente ha due schede nel CRM (doppione sull'email) e il ponte si blocca su quella prenotazione. Fix nel ponte: fargli scegliere una scheda e procedere; doppioni di prenotazione e appuntamenti fantasma si chiudono **senza messaggi al cliente**.
9. **Audit dopo ogni correzione al ponte**: prenotazioni attive sul gestionale = appuntamenti confermati nel CRM (uno per prenotazione, zero fantasmi); webhook del gestionale solo quelli attesi; promemoria partiti/attesi per fascia oraria. Non sono guasti: chi prenota sotto la soglia minima d'anticipo non riceve il promemoria, e uno stato "inviato" senza conferma di consegna può essere solo il telefono che non rilascia la ricevuta. Un flusso che scatta a fine serata invece che all'arrivo può essere un ponte di terzi che scrive il campo "arrivato" in ritardo: **verifica confrontando gli orari prima di dichiararlo rotto**, non darlo per causa certa.
*(contributo di Andrea Chirivì, 2026-10-12)*
10. **Il webhook GHL risulta eseguito ma l'endpoint dice "parametro mancante" o "segreto non
    valido"**: i dati di personalizzazione stanno dentro `customData`, non al primo livello. Rimedio e
    diagnosi: `mail-funnel-ghl/references/builder-ghl.md`, nodo Webhook. *(contributo di Luciano
    Purpi, 2026-12-06)*
11. **I contatti arrivano ma il flusso che aspetta il consenso non parte**: la casella nativa «Termini e
    condizioni» del modulo GHL non scrive niente sul contatto →
    `whatsapp-ghl-locale/references/consenso-che-converte.md` §5. *(contributo di Luciano Purpi,
    2026-10-17)*
12. **Un WhatsApp non è arrivato e non c'è nessun avviso**: guarda i "Failed" nelle statistiche del
    nodo, non passano dal ramo Undelivered → `whatsapp-ghl-locale/SKILL.md` §5. *(contributo di
    Luciano Purpi, 2026-10-18)*

## 3. Token / connessioni scadute

- **Token GHL morti (PIT 403 "does not have access", OAuth 401 "Invalid refresh token"/"Invalid JWT")**: serve ri-autorizzazione — rigenerare il PIT nella location (Settings → Private Integrations) e/o reinstallare l'app OAuth + rilanciare `scripts/ghl_sync_all_locations.py`. È successo il 2026-06-11 (tutti i token giù insieme). Se non hai accesso agency → **chiedi a Marco**
- **401 su singoli tool MCP ghl2 in modalità OAuth**: non è un token scaduto — sono i limiti di scope dell'app SA (niente calendari, fatture, pagamenti, prodotti). Serve PIT o estensione scope: chiedi a Marco
- **403 `error code: 1010` su API GHL/Make da script**: CloudFlare WAF che blocca User-Agent di default Python — usa sempre un UA non-default (es. `curl/7.0`). Non è un problema di token
- **WhatsApp disconnesso** ("Action Required" in Settings → WhatsApp): la connessione cade se il cliente non apre l'app WhatsApp Business sul telefono del locale almeno 1 volta ogni 14 giorni. Fix: Disconnect → riconnetti con lo stesso flusso Meta (login Business Manager + scansione QR). ⚠️ GHL non espone lo stato connessione WhatsApp via API — si vede solo in UI. Per token/asset Meta Business scaduti oltre questo caso → **chiedi a Marco**
- **Un'integrazione GHL è viva se `isExpired` è `false`**; il campo `expire` non conta da solo perché avanza automaticamente (GHL rinnova i token). Un canale collegato ma vuoto (0 post pubblicati) è un buco diverso da un canale scollegato. Per chiamate dirette all'API (solo per operazioni assenti dal catalogo MCP): le conversazioni vogliono header `Version: 2021-04-15` + `User-Agent`, il Social Planner `Version: 2021-07-28`. Un PIT senza scope `workflows` risponde 401 sui workflow — lo stato di pubblicazione in quel caso si legge da UI. PIT diversi per script diversi: uno scaduto non vuol dire che lo siano tutti. *(contributo di Andrea Chirivì, 2026-10-12)*
- **Chiave Resmio** → sezione 1 · **apiKey iPratico** → sezione 6

## 4. Snapshot GHL non applicato (mail/workflow/campi mancanti)

Dopo "Apply Snapshot RBR Blueprint v1" l'applicazione richiede **2-5 minuti**. Poi verifica (via `ghl2-<cliente>` o UI) che ci sia tutto:
- **14 Custom Field** (3 RFM + 6 statistiche + 5 booking/QR) · **13 Custom Values** (con valori demo, da personalizzare) · **3 tag** `locale`/`turista`/`fidelity` · **15 email template** · **2 workflow** Smistamento Lead + Funnel RBR

Cose che lo snapshot **non porta MAI** (non sono anomalie): sending domain email, custom landing domain, WhatsApp, limite invio email, riga Make `rbr_clients`. E l'**Inbound Webhook URL** del workflow Smistamento è NUOVO per ogni cliente (va riletto dal canvas, non copiato dal demo).

Se dopo l'attesa mancano asset dello snapshot → lo snapshot agency lo gestisce solo Marco: **chiedi a Marco** (non ricreare i pezzi a mano, escono disallineati dai cloni futuri).

## 5. Errori Make (scenario in errore, disattivato, DLQ)

**Sistema errori standard (Sentinel V4)**: ogni modulo HTTP critico di RBR-Clienti ha onerror = log in Data Store `rbr_error_log` (131753) + Break retry 3 tentativi ogni 5 min → al 4° fallimento il bundle finisce in **DLQ** (intervento manuale). Dashboard: UI Make → Data Stores → `rbr_error_log` (filtra `classification=persistent` per quelli da fixare; `resolved: true` quando sistemato). Doc: `suite/memory/rbr_error_sentinel.md`.

| Sintomo | Causa probabile | Fix |
|---|---|---|
| Scenario **auto-disattivato** + webhook in coda | Un modulo HTTP con `handleErrors: true` ma SENZA onerror ha preso un 4xx → l'esecuzione fallisce → Make disattiva+invalida (incident 2026-07-12: 401 Resmio Red Mike, 99 webhook in coda 17h) | Aggiungi onerror al modulo (o `handleErrors: false` se il downstream è già guardato) → riattiva → verifica isPaused/isinvalid false. I webhook in coda vengono processati al riavvio — occhio al rate limit GHL 60/min (429 in DLQ; `maximum_runs_per_minute` del router è a 50 apposta) |
| DLQ che si accumulano con errori di **mapping** (`Invalid date`, `Bad control character`) | Payload senza booking → GET Resmio ritorna HTML → `3.data.campo` su una stringa restituisce l'intera stringa HTML (l'onerror NON cattura errori di mapping) | Guarda ogni uso di `3.data.X` sull'esistenza del record: `if(1.id; 3.data.X; "")` (fix 2026-07-01, già in produzione — se ricompare, un nuovo campo non è guardato) |
| `isinvalid: true` dopo un PATCH | Riferimenti mapper rotti, o `metadata.designer.messages` stale, o Break retry senza `dlq=true, dataloss=true` | Skill `make-scenario-dod`, sezione "Attivazione post-fix" |
| Esecuzione "OK" ma dati vuoti a valle | 401/4xx silenzioso su un GET (il modulo non valuta gli errori) | Sezione 1 (chiave Resmio) — controlla il body del GET nella History |
| Mail QR non parte ma tutto il resto ok | Coupon assente/`active:false` in `rbr_coupons`, o `webhook_qr_url` vuoto in `rbr_clients` | Aggiungi/attiva il record coupon (key `{brand_key}:{code}`) |

Endpoint DLQ (non nel catalogo MCP → curl ammesso): lista `GET /dlqs?scenarioId=:id`, cancella `DELETE /dlqs/:id`.

**Nota monitoring**: i 3 healthcheck GitHub (`make-healthcheck`, `resmio-healthcheck`, `ipratico-healthcheck`) sono **disattivati dal 2026-07-15** (gestione errori passata a una nuova persona). Per riattivarli: aggiornare il secret `TELEGRAM_CHAT_ID` nel repo `rbr-ai` + `gh workflow enable` — coordinati con Marco. Finché sono spenti, nessun alert automatico: il controllo di `dlqCount`/`isinvalid` è manuale.

## 6. iPratico non risponde / actor non creati

- **Host giusto**: `apicb.ipraticocloud.com` (l'host `api.ipratico.com` NON esiste). Auth: header `x-api-key` formato `shopId:secret`
- **Chiavi**: env var / GitHub Secrets `IPRATICO_API_KEY_<LOCALE>` (Duomo/Mestre/Pietra/Dirigì, in chiaro per il team in `suite/memory/ipratico_api.md`). Nel router la key arriva dal campo `ipratico_api_key` del record `rbr_clients`
- **Actor non creato**: serve l'email nel payload (il branch iPratico filtra "ha email + api_key"). I 3 locali MP condividono lo stesso pool business-actors
- **Actor duplicati**: l'API non ha check unicità su email/phone — il flow fa sempre search-by-email prima del create; se trovi duplicati, un create è passato senza search
- **429 / rate limit**: ~60 req/min empirico, retry con backoff
- **Numeri che non tornano col portale** (chiusure Z manuali invisibili, referenceDate vs closureDate, Z duplicate): è il dominio dell'API portale privata — vedi `suite/memory/ipratico_portal_api.md`; token portale rigenerato ad ogni cron via login auto (`scripts/refresh_ipratico_portal_token.py`). Il token MP dà **403 su Dirigì** (previsto, saltato dallo script)

## 7. Resmio: comportamenti non documentati (sintomo → causa → fix)
(contributo di Luciano Purpi, 2026-09-03 — dettagli API in `suite/memory/resmio.md`)

| Sintomo | Causa | Fix |
|---|---|---|
| "Non vedo il tavolo X e non posso prenotarlo" | Un'**eccezione** (resource override) che dura giorni: il chip "Bloccato 10:00 - 16:00" mostra solo le ore, NON le date (caso reale: 2 tavoli fuori vendita 11 serate) | `GET /v1/facility/<slug>/resource_overrides` → leggi `begins`/`ends`; sospette le istanze senza `series` con fine spostata avanti |
| Tavolo "sparito" dal piano sala | Le sale sono **schede separate** (si apre la prima) | Controlla `resource_groups` prima di cercare blocchi |
| Prenotazioni inserite via API senza mail all'ospite e senza tavolo | `POST /bookings` non manda mail (`last_reply_sent` null) e non auto-assegna: l'auto-assegnazione vale solo per il widget | Assegna con `PATCH /bookings/{id}` su `facility_resources`. Opposto: la UI "Nuova prenotazione" riattiva da sola "Invia notifica email" quando compili l'email. ⚠️ **Per import e bot NON usare il POST pubblico del widget**: crea la prenotazione `unconfirmed`, non prende i tag e manda al locale una mail di notifica per ogni import. Usa il `POST` con Api-Key passando direttamente `facility_resources`, `status` e i `tags` come URI completi (dettagli in `ottimizzazione-tavoli-resmio/api-resmio.md`) *(contributo di Andrea Chirivì, 2026-10-12; corregge una versione precedente del 24/09)* |
| Export prenotazioni "completo" ma di mesi sbagliati | Filtri `start`/`end` **ignorati** in silenzio | Solo `date__gte`/`date__lt`; controlla sempre data min/max del set |
| Incastri/sovrapposizioni sbagliati | Durata occupazione presunta 90' fissa | `GET /booking_timespans` a gradini per coperti, diversa per locale: rileggerla per ogni cliente |
| "Il tracciamento dei codici è morto" | Cercato `code:` in `notes` (nota STAFF) invece che in `comment` (nota OSPITE) — caso reale: 400+ prenotazioni con codice "invisibili" | Cerca in `comment`, con regex tollerante: arriva concatenato ai campi custom del widget |
| "Non vedo le conversioni delle prenotazioni" | `gtm_conversion_tracking_enabled=false`: il GTM nativo è SOLO nel piano Ultimate (l'add-on Marketing 19,90 € NON lo contiene) | Strada gratuita e migliore: `gclid`/`utm` in `booking_request_parameters` + conversioni offline → skill `adv-ristorante` punto 4 |

Branding mail/widget, logo, testi mail, redirect recensioni Google e audit flag multi-locale
(contributi di Luciano Purpi, 2026-09-08) → `suite/memory/resmio.md`, sezioni dedicate.

**Plateform**: giorno speciale (Natale, Capodanno) chiuso nel widget anche se l'esperienza esiste →
`references/plateform-giorno-chiuso.md` *(contributo di Nicola Marra, 2026-11-23)*.

## 8. Processo "automatico" che salta giri (sync in una scheda del browser)
(contributo di Luciano Purpi, 2026-09-03) Caso reale: sync prenotazioni in un loop dentro
una sessione browser; primo controllo "solo latenza" (22 su 22), tuning in sessione
(ciclo a 10', chiave con orario al minuto, reload preventivo). Due giorni dopo l'orologio
ha mostrato la causa vera: **loop fermo 41 ore** perché il Mac era in sospensione — 5
prenotazioni su 10 mai arrivate in sala, clienti presentati come walk-in.
- Il problema non è il ciclo, è **dove vive**: nessun tuning in sessione lo risolve.
- Diagnosi: guarda l'**orologio dell'ultimo giro**, non l'esito dell'ultimo giro.
- Fix: portarlo fuori sessione (task schedulato o cloud/Make) → regola in `make-scenario-dod`.

## 9. Dato sbagliato senza errore (strumenti e metodo)
Accenti rotti da `pbcopy`, gviz che restituisce la scheda sbagliata, CodeMirror che non
salva, "Aggiorna" di iPratico che butta le modifiche, Sheets/GHL non pilotabili, PATCH
202 che non ha salvato, dump dal browser troncati → `references/trappole-strumenti.md`
(incluse le regole **backup prima di sovrascrivere + rilettura dopo** ed **estrazione massiva
via download di un Blob** dentro la pagina).

**Prima di modificare qualcosa di vivo su un cliente**: guarda chi altro la usa, e dopo verifica
anche che il vecchio funzioni ancora → stesso file, sezioni B.6 e B.7.

## 10. Un'integrazione di terzi smette di scrivere

**Regola di metodo**: se un ponte di terzi si ferma nella stessa finestra in cui abbiamo
lavorato sul conto (anche "solo dati"), parti dall'ipotesi che la causa sia nostra e cercane il
meccanismo, prima di accusare il fornitore terzo.

**Strumento**: Settings → Audit Logs di GHL — dalla pagina via chiamata JS a
`…/audit/search/v2` con `startAt`, `endAt`, `page`, `pageSize`, `locationId` e gli header della
pagina. Le integrazioni scrivono come `INTEGRATION:<id>` (PUT contatto, TAG_ADDED) e
`PUBLIC_API:<id>` (appuntamenti): così si vede l'ultima scrittura del ponte e le nostre righe
nella finestra del guasto (la Private Integration mostra anche "Last used"). L'endpoint degli
Audit Logs **non è nel catalogo MCP**: va trattato come eccezione ammessa alla regola "GHL
sempre via MCP".

**Caso osservato** (da trattare come ipotesi forte, non ancora provata dai log del fornitore):
dopo un numero molto alto di aggiornamenti di contatti in poco tempo (pulizia ciclo di vita +
travaso), un ponte di terzi che ascoltava gli eventi contatto ha smesso di scrivere e non è
ripartito da solo. **Regola di prudenza, questa confermata**: mai aggiornamenti di massa sui
contatti senza avvisare chi ha integrazioni sul conto e senza lotti lenti; dopo ogni scrittura
massiva verifica che le prenotazioni nuove arrivino con tag e campi.
*(contributo di Andrea Chirivì, 2026-10-12)*

## Prima di dare una chiave a terzi

**Inventario webhook Resmio**: `GET /v1/facility/<slug>/webhooks` elenca tutti i webhook (id,
URL, eventi, utente); il proprietario si riconosce dal dominio dell'URL. Prima di cancellarne
uno (solo in UI, l'API è read-only) salva la lista, che contiene l'URL per ricrearlo. Un
webhook sconosciuto ricomparso si segnala al consulente e **non si cancella da soli**.

Prima di consegnare una chiave a un integratore esterno, fotografa tutto: webhook Resmio,
facility, campi GHL con proprietario, workflow con id, tag, custom values, calendari, scenari
Make, commit del repo e impronte dei file sul server, con un riepilogo di chi possiede cosa.
Poi uno script in sola lettura confronta periodicamente lo stato con la fotografia, così se
qualcosa si rompe si sa dove e chi l'ha toccato.
*(contributo di Andrea Chirivì, 2026-10-12)*

## Giro dei ponti (ogni giorno, prima del servizio — clienti con ponti propri)

Controlla: il ponte di cassa non ha errori; il giro di recupero ha preso gli annulli
dell'ospite (sezione 2); i webhook Resmio sono solo quelli attesi; gli scenari Make sono attivi
(`isPaused`/`isinvalid` false); non è ricomparso il webhook di un fornitore a cui è stato tolto
l'accesso. Un controllo saltato (es. timeout di rete) si scrive **SALTATO**, mai "a posto".
*(contributo di Andrea Chirivì, 2026-10-12)*

## Se il sintomo non rientra in nessuna casella
Documenta cosa hai osservato (scenario, execution id, payload, risposta) e **chiedi a Marco** prima di toccare workflow GHL condivisi, snapshot o scenari core.

## Riferimenti
- `suite/memory/rbr_error_sentinel.md` · `make_scenarios.md` (storia incident) · `resmio.md` · `incident_resmio_key_revoked_20260531.md` · `dirigi_resmio_to_ghl.md` · `gohighlevel.md` · `ipratico_api.md` · `ipratico_portal_api.md`
- Standard scenari e attivazione post-fix → skill `make-scenario-dod`
- Setup cliente da zero → skill `onboarding-cliente-ghl`
