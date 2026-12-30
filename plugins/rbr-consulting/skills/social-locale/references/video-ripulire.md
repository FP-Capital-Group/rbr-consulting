# Togliere il cartello di una vecchia promo da un reel (ffmpeg)

*(contributo di Luciano Purpi, 2026-10-18; comandi riprovati su un video finto il 2026-12-30)*

I video delle campagne Meta finiscono spesso col cartello di una promo scaduta. Si lavora sempre su
una copia, mai sull'originale. Un video già nella libreria GHL ha un indirizzo pubblico
(`https://assets.cdn.filesafe.space/<locationId>/media/<uuid>.mp4`): lo dà il tag `<video>`
dell'anteprima.

**1. Trova dove comincia il cartello** (ultimi 5 secondi):
```bash
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 in.mp4)
S=$(python3 -c "print(max(0, $D-5))")
ffmpeg -nostdin -loglevel error -ss "$S" -i in.mp4 \
  -vf "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -an -f null -
```
Il cartello comincia dove `YAVG` **fa un salto netto**. Su fondo nero scende sotto 20; con un fondo
grigio scuro o colorato resta più alto (nella prova 23 e 57), quindi guarda il salto, non solo la
soglia. ⚠️ `pts_time` riparte da zero dopo `-ss`: tempo vero = `S + pts_time`.

**2. Taglia un fotogramma prima e chiudi in dissolvenza** (`TAGLIO` = tempo vero):
```bash
T=$(python3 -c "print($TAGLIO-0.034)"); F=$(python3 -c "print($T-0.5)")
ffmpeg -nostdin -loglevel error -i in.mp4 -t "$T" \
  -vf "fade=t=out:st=$F:d=0.5" -af "afade=t=out:st=$F:d=0.5" \
  -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart out.mp4
```
`-crf 22` tiene il peso vicino all'originale, 19 lo raddoppia. Se il video non ha audio togli `-af`.

**3. Controlla tutto il video**, non solo la fine: la promo può comparire anche a metà.
```bash
ffmpeg -nostdin -loglevel error -i out.mp4 -vf "fps=1/2.5,scale=110:196,tile=11x2" -frames:v 1 foglio.png
```
Il foglio copre circa 55 secondi: per video più lunghi aumenta le righe di `tile`.

⚠️ `-nostdin` è obbligatorio dentro un ciclo `while read`: senza, ffmpeg si mangia l'elenco dei file.
