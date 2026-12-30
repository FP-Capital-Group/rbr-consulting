# Chat, vocali e call del cliente

I ristoratori mandano vocali e foto, non file. In un giro su 5 clienti, per 4 i dati "mancanti" erano
già arrivati in chat.

**Regola d'oro**: prima di sollecitare, chiedere o scrivere "manca", cerca in cartella cliente,
memoria, chat, vocali trascritti e call. Si chiede solo ciò che non c'è in nessuna fonte, e lo si dice
al consulente.

## 1. Archiviare l'export WhatsApp
- Scompatta tutto lo zip (anche i video) nella cartella del cliente: `chat/`, `audio/`, `allegati/`,
  `cassa/screenshot/`.
- Ripulisci il testo dai caratteri invisibili: `iconv -f utf-8 -t utf-8 -c`.
- Riesportazioni datate (`WhatsApp_<persona>_al_GG-MM-AAAA.txt`); si lavora solo sui file nuovi.

## 2. Trascrivere i vocali in locale
- `mlx-whisper` con `mlx-community/whisper-large-v3-turbo`, `language="it"`,
  `condition_on_previous_text=False` (Mac Apple Silicon). Windows/Cowork: **da verificare**.
- Decodifica degli `.opus`: `soundfile`, oppure l'ffmpeg di `imageio_ffmpeg` (16 kHz mono float32).
- Un JSON per cliente `{file, durata_s, testo}`: salva a ogni file, `try/except` sui corrotti (vanno
  elencati), salta i già trascritti.
- Tempi visti su un M3 Pro: 2,5 h di audio ≈ 10 minuti, 6 h 20' ≈ 20 minuti.
- Il plugin non contiene uno script pronto: si scrive al momento seguendo questi punti.

## 3. Leggere anche le foto
Totali di cassa, venduto per prodotto e turni arrivano come schermate: vanno lette una per una.

## 4. Verificare prima di usare
- **Nomi propri**: whisper li storpia, controlla la grafia su un'altra fonte.
- **Chi l'ha detto**: whisper non separa i parlanti. Una frase si attribuisce solo dal contesto.
- Nei silenzi inventa frasi ("Grazie. Grazie."): scartale.

## 5. Ritrovare le call
- **Fathom**: le call nella sala personale non hanno il cliente nel titolo → cerca per **data**, non
  per testo. Le date nei "prossimi passi" si contano dal giorno della call.
- **Plaud** (incontri dal vivo, MCP `@plaud-ai/mcp`): sincronizza solo quando si apre l'app; un titolo
  con solo data e ora = non ancora trascritta (serve "Genera"). A credito mensile finito si scarica
  l'audio (link valido poche ore) e si trascrive in locale come i vocali.

## 6. Riservatezza
- Accessi trovati in chat: in un file protetto (`chmod 600`), mai in PDF o documenti di consegna.
- Temi personali nei vocali: restano fuori da ogni documento. Mai mescolare materiali di due clienti.
- WhatsApp collegato a Claude: configurazione e stato **da verificare** con Marco. Nessun invio
  automatico, i messaggi li rilegge e li manda il consulente.

## Fatto quando
Vocali trascritti o segnati come corrotti, foto lette, accessi al sicuro, nomi e attribuzioni
verificati, checklist aggiornata, nessuna domanda al cliente su un dato già presente.

(contributo di Andrea Chirivì, 2026-10-12)
