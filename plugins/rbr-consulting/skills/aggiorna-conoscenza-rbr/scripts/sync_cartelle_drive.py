#!/usr/bin/env python3
"""Porta nel tab Contributi i file che i consulenti mettono nelle cartelle Drive «Skill <Nome>».

Perché: il 15/10/2026 Nicola ha caricato una skill nella sua cartella e non è mai entrata, perché
il lunedì si leggeva solo lo Sheet. Così la coda è UNA: lo Sheet. Drive è solo un altro ingresso.

- Legge solo le sottocartelle «Skill <Nome>» (mai «Chiavi consulenti» né le versioni del plugin).
- Una cartella con SKILL.md, uno .zip o uno .skill = una skill: righe `skill-nuova:<nome>`, una per
  file, più la riga `_nota` (stesso formato di condividi_skill.py). Ogni altro file = una riga.
- Riconosce ciò che è già in coda dal segno `[drive:<id>@<modifica>]`: rilanciarlo non duplica; un
  file modificato rientra come aggiornamento.
- Solo file modificati da DAL in poi: quelli prima sono stati lavorati a mano a settembre-ottobre.

Solo libreria standard. Uso: sync_cartelle_drive.py [--dry-run]
"""
import io, os, re, sys, json, zipfile, datetime, urllib.request, urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sync_contributi_datastore as S

RADICE = os.environ.get("RBR_DRIVE_SKILL", "1uTmJkv4cZ2qeqeHLDfLYx-GKb3ItqKlv")
DAL = os.environ.get("RBR_DRIVE_DAL", "2026-10-13")
SCOPE = "https://www.googleapis.com/auth/drive.readonly https://www.googleapis.com/auth/spreadsheets"
PEZZO = 45000            # limite cella Sheets 50k
MAX_FILE = 400 * 1024    # come condividi_skill.py
# proprietari dei file che contano come «verificati»: email separate da virgola, solo sul server
SQUADRA = {e.strip().lower() for e in os.environ.get("RBR_SQUADRA", "").split(",") if e.strip()}
TESTO = {".md", ".txt", ".csv", ".py", ".js", ".ts", ".json", ".html", ".css", ".sh", ".yaml", ".yml", ".php", ".rtf"}
SALTA = re.compile(r"(^|/)(\.DS_Store|__pycache__|__MACOSX|\.git)(/|$)|\.pyc$|credentials.*\.json$|chiavi|passphrase|\.env|"
                   r"rbr-consulting-plugin.*\.zip$", re.I)
SEGRETI = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----|pit-[0-9a-f-]{20,}|pk_[A-Za-z0-9]{20,}|"
                     r"\b\d{9,10}:AA[A-Za-z0-9_-]{30,}|sk-ant-[A-Za-z0-9_-]{10,}|sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{20,}|"
                     r"xox[bap]-[A-Za-z0-9-]{10,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,}|"
                     r"mcp/u/[0-9a-f-]{30,}|(?<=Bearer )[A-Za-z0-9._-]{20,}", re.S)


def api(tok, url, raw=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Authorization": f"Bearer {tok}"}), timeout=60) as r:
        return r.read() if raw else json.load(r)


def elenco(tok, cartella):
    out, pag = [], ""
    while True:
        q = urllib.parse.urlencode({"q": f"'{cartella}' in parents and trashed=false", "pageSize": 200, "pageToken": pag,
                                    "fields": "nextPageToken,files(id,name,mimeType,modifiedTime,size,webViewLink,owners(emailAddress),lastModifyingUser(emailAddress))",
                                    "supportsAllDrives": "true", "includeItemsFromAllDrives": "true"})
        r = api(tok, f"https://www.googleapis.com/drive/v3/files?{q}")
        out += r.get("files", [])
        pag = r.get("nextPageToken", "")
        if not pag:
            return out


def scarica(tok, f):
    if f["mimeType"] == "application/vnd.google-apps.document":
        return api(tok, f"https://www.googleapis.com/drive/v3/files/{f['id']}/export?mimeType=text/plain", raw=True)
    return api(tok, f"https://www.googleapis.com/drive/v3/files/{f['id']}?alt=media&supportsAllDrives=true", raw=True)


def testo(nome, dati):
    """Testo del file, o None se non è leggibile come testo."""
    est = os.path.splitext(nome)[1].lower()
    if est == ".docx":
        import html
        x = zipfile.ZipFile(io.BytesIO(dati)).read("word/document.xml").decode("utf-8", "replace")
        x = re.sub(r"</w:p>|<w:br[^>]*/>", "\n", x)
        return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
    if est in TESTO:
        return dati.decode("utf-8", "replace")
    return None


def mittente(files):
    """Verificato solo se OGNI file è di una persona della squadra e l'ha modificato una persona della squadra."""
    def ok(f):
        chi = [o.get("emailAddress", "") for o in f.get("owners", [])] + [(f.get("lastModifyingUser") or {}).get("emailAddress", "")]
        return bool(SQUADRA) and all(c.lower() in SQUADRA for c in chi)
    return "verificato" if files and all(ok(f) for f in files) else "non verificato"


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def pulisci(s):
    return SEGRETI.sub("<SEGRETO RIMOSSO>", s)


def righe_file(autore, area, titolo, contenuto):
    parti = [contenuto[i:i + PEZZO] for i in range(0, len(contenuto), PEZZO)] or [""]
    oggi = datetime.date.today().isoformat()
    return [[oggi, autore, area, titolo + (f" (parte {n}/{len(parti)})" if len(parti) > 1 else ""), p, "nuovo"]
            for n, p in enumerate(parti, 1)]


def righe_skill(autore, nome, segno, link, files):
    """files = [(percorso relativo, bytes o None se troppo grande)]"""
    area, righe, fuori = f"skill-nuova:{slug(nome)}", [], []
    for rel, dati in files:
        t = testo(rel, dati) if dati is not None else None
        if t is None:
            fuori.append(rel)
        else:
            righe += righe_file(autore, area, rel, pulisci(t))
    nota = f"{segno} Arrivata dalla cartella Drive «Skill {autore}»: {link}"
    if fuori:
        nota += "\nFile non testuali, da aprire su Drive: " + ", ".join(fuori)
    return righe_file(autore, area, "_nota", nota) + righe


def visita(tok, cartella, autore, gia, out):
    """Raccoglie i contributi di una cartella; una cartella con SKILL.md è una skill sola."""
    voci = [f for f in elenco(tok, cartella["id"]) if not SALTA.search(f["name"])]
    dirs = [f for f in voci if f["mimeType"] == "application/vnd.google-apps.folder"]
    files = [f for f in voci if f not in dirs]
    if any(f["name"] == "SKILL.md" for f in files) and not cartella.get("radice"):
        tutti = []

        def giu(cid, pre):
            for f in elenco(tok, cid):
                if SALTA.search(f["name"]):
                    continue
                if f["mimeType"] == "application/vnd.google-apps.folder":
                    giu(f["id"], pre + f["name"] + "/")
                else:
                    tutti.append((pre + f["name"], f))
        giu(cartella["id"], "")
        mod = max(f["modifiedTime"] for _, f in tutti)
        segno = f"[drive:{cartella['id']}@{mod}]"
        if mod[:10] >= DAL and segno not in gia:
            out.append([r + [mittente([f for _, f in tutti])] for r in
                        righe_skill(autore, cartella["name"], segno, f"https://drive.google.com/drive/folders/{cartella['id']}",
                                    [(r, scarica(tok, f) if int(f.get("size") or 0) <= MAX_FILE else None) for r, f in tutti])])
        return
    for f in files:
        segno = f"[drive:{f['id']}@{f['modifiedTime']}]"
        if f["modifiedTime"][:10] < DAL or segno in gia:
            continue
        nome, link = f["name"], f.get("webViewLink", "")
        est = os.path.splitext(nome)[1].lower()
        leggibile = int(f.get("size") or 0) <= MAX_FILE * 5
        if est in (".zip", ".skill") and leggibile:
            z = zipfile.ZipFile(io.BytesIO(scarica(tok, f)))
            info = [i for i in z.infolist() if not i.is_dir() and not SALTA.search(i.filename)]
            capo = next((os.path.dirname(i.filename) for i in info if os.path.basename(i.filename) == "SKILL.md"), "")
            rel = lambda n: n[len(capo) + 1:] if capo and n.startswith(capo + "/") else n
            out.append([r + [mittente([f])] for r in
                        righe_skill(autore, os.path.basename(capo) or os.path.splitext(nome)[0], segno, link,
                                    [(rel(i.filename), z.read(i) if i.file_size <= MAX_FILE else None) for i in info])])
            continue
        t = None
        if f["mimeType"] == "application/vnd.google-apps.document":
            t = scarica(tok, f).decode("utf-8", "replace")
        elif leggibile and (est in TESTO or est == ".docx"):
            t = testo(nome, scarica(tok, f))
        corpo = f"{segno} Arrivato dalla cartella Drive «Skill {autore}»: {link}\n\n" + (pulisci(t) if t else "File non testuale: aprirlo su Drive.")
        out.append([r + [mittente([f])] for r in righe_file(autore, "drive", nome, corpo)])
    for d in dirs:
        visita(tok, d, autore, gia, out)


def main():
    tok = S.google_token(S.service_account(), SCOPE)
    base = f"https://sheets.googleapis.com/v4/spreadsheets/{S.SHEET_ID}/values/"
    col = S.contenuti_in_coda(tok)
    gia = set(re.findall(r"\[drive:[^\]]+\]", "\n".join(col)))
    viste = {S.impronta(c) for c in col}
    gruppi, errori = [], []
    for c in elenco(tok, RADICE):
        m = re.match(r"Skill (\w+)$", c["name"])
        if not m or c["mimeType"] != "application/vnd.google-apps.folder":
            continue
        try:
            visita(tok, dict(c, radice=True), m.group(1), gia, gruppi)
        except Exception as e:  # una cartella rotta non ferma le altre
            errori.append(f"{c['name']}: {type(e).__name__} {e}")
    # stesso testo già mandato da Claude: non serve rimetterlo in coda da Drive
    gruppi = [g for g in gruppi if len(g) > 1 or S.impronta(g[0][4]) not in viste]
    for e in errori:
        print("⚠️ cartella Drive non letta —", e)
    print(f"da Drive: {len(gruppi)} contributi nuovi")
    for g in gruppi:
        print(f"  {g[0][1]} → {g[0][2]} · {', '.join(r[3] for r in g)}")
    if "--dry-run" in sys.argv or not gruppi:
        return
    for g in gruppi:  # un invio per contributo: se uno fallisce gli altri restano validi e non si duplicano
        req = urllib.request.Request(base + urllib.parse.quote("'Contributi'!A:G", safe="") + ":append?valueInputOption=RAW",
                                     json.dumps({"values": g}).encode(),
                                     {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=60).read()
    print(f"✅ messi in coda nello Sheet: {len(gruppi)}")


if __name__ == "__main__":
    main()
