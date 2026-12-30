#!/usr/bin/env python3
"""Copia nello Sheet "RBR - Contributi conoscenza" (tab Contributi) i contributi arrivati dal
webhook del plugin e parcheggiati nel Data Store Make "RBR contributi conoscenza" (id 178400).

Perché: i consulenti inviano i contributi senza chiavi (webhook Make); Make non ha ancora una
connessione Google Sheets, quindi il Data Store fa da buffer. Questo script (lato Marco: task
locale del lunedì o routine cloud) sposta le righe nel foglio e le CANCELLA dal Data Store
(limite 1 MB: il 12/10/2026 si è riempito perché i record restavano marcati su_sheet=true).

Token Make API: $MAKE_API_TOKEN → ~/.claude/rbr/config.json (make_api_token) → tools/rbr-chiavi.json (make_api_token).
Service account: ~/.claude/rbr/credentials.json (o $RBR_CREDENTIALS, o tools/rbr-chiavi.json → service_account).
Alla fine lancia sync_cartelle_drive.py: anche i file nelle cartelle Drive «Skill <Nome>» entrano nella
stessa coda. Solo libreria standard. Uso: sync_contributi_datastore.py [--dry-run]
"""
import os, re, sys, json, time, base64, hashlib, hmac, urllib.request, urllib.parse

DS_ID = os.environ.get("RBR_DATASTORE_ID", "178400")
MAKE = "https://eu1.make.com/api/v2"
SHEET_ID = "1uyeGR-epzvb7JDkomc_XrkaTvoW7gAZFHbGv7JtqdQU"
QUI = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.abspath(os.path.join(QUI, "..", "..", ".."))
SUITE_CHIAVI = os.path.abspath(os.path.join(PLUGIN, "..", "..", "tools", "rbr-chiavi.json"))


def _chiavi():
    try:
        return json.load(open(SUITE_CHIAVI))
    except Exception:
        return {}


def make_token():
    t = os.environ.get("MAKE_API_TOKEN")
    if t:
        return t
    for p in (os.path.expanduser("~/.claude/rbr/config.json"),):
        try:
            t = json.load(open(p)).get("make_api_token")
            if t:
                return t
        except Exception:
            pass
    return _chiavi().get("make_api_token") or sys.exit("❌ token Make API non trovato (MAKE_API_TOKEN / config.json / rbr-chiavi.json)")


def service_account():
    for p in (os.environ.get("RBR_CREDENTIALS"), os.path.expanduser("~/.claude/rbr/credentials.json")):
        if p and os.path.exists(p):
            return json.load(open(p))
    sa = _chiavi().get("service_account")
    return sa or sys.exit("❌ service account non trovato")


def google_token(sa, scope="https://www.googleapis.com/auth/spreadsheets"):
    sys.path.insert(0, os.path.join(PLUGIN, "hooks"))
    from rsa_sign import sign
    b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()
    now = int(time.time())
    h = b64(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    c = b64(json.dumps({"iss": sa["client_email"], "scope": scope,
                        "aud": "https://oauth2.googleapis.com/token", "iat": now, "exp": now + 600}).encode())
    jwt = f"{h}.{c}.{b64(sign(sa['private_key'], f'{h}.{c}'.encode()))}"
    d = urllib.parse.urlencode({"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer", "assertion": jwt}).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", d, timeout=20))["access_token"]


def make_req(path, method="GET", body=None):
    h = {"Authorization": f"Token {make_token()}", "User-Agent": "rbr-plugin/sync-contributi"}  # UA esplicito: Cloudflare blocca urllib
    if body is not None:
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(f"{MAKE}{path}", json.dumps(body).encode() if body is not None else None, h, method=method)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw.strip() else {}


def tutti_i_record():
    recs, off = [], 0
    while True:  # pg[limit] max 100: senza paginazione oltre il 100° record non si vedeva nulla
        pag = make_req(f"/data-stores/{DS_ID}/data?pg%5Blimit%5D=100&pg%5Boffset%5D={off}").get("records", [])
        recs += pag
        if len(pag) < 100:
            return recs
        off += 100


def cancella(keys):
    for i in range(0, len(keys), 50):
        make_req(f"/data-stores/{DS_ID}/data", "DELETE", {"keys": keys[i:i + 50]})


def impronta(testo):
    """Riconosce lo stesso contributo anche se rispedito o arrivato da due strade (Claude e Drive)."""
    testo = re.sub(r"^\[drive:[^\]]+\][^\n]*\n+", "", testo or "")
    testo = re.sub(r"\s*\[firma:[0-9a-f]{64}\]\s*$", "", testo)
    return re.sub(r"\W", "", testo).lower()[:400]


def passphrase():
    """Serve a riconoscere i mittenti. Vuota = nessuna firma accettata: i contributi inviati da Claude passano da
    Marco. Si accende con `tools/server-contributi/installa.sh --firma`, dopo un cambio di passphrase."""
    return os.environ.get("RBR_PASSPHRASE_SERVER", "").strip()


def togli_firma(autore, area, titolo, contenuto):
    """(contenuto senza firma, mittente). L'indirizzo d'invio è pubblico: solo la firma dice che è del team."""
    m = re.search(r"\s*\[firma:([0-9a-f]{64})\]\s*$", contenuto)
    pulito = contenuto[:m.start()] if m else contenuto
    pw = passphrase()
    giusta = hmac.new(pw.encode(), "\n".join([autore, area, titolo, pulito.strip()]).encode(), hashlib.sha256).hexdigest() if pw else ""
    return pulito, "verificato" if m and giusta and hmac.compare_digest(giusta, m[1]) else "non verificato"


def contenuti_in_coda(tok):
    url = f"https://sheets.googleapis.com/v4/spreadsheets/{SHEET_ID}/values/" + urllib.parse.quote("'Contributi'!E2:E", safe="")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Authorization": f"Bearer {tok}"}), timeout=60) as r:
        return [x[0] for x in json.load(r).get("values", []) if x]


def travasa():
    dry = "--dry-run" in sys.argv
    recs = tutti_i_record()
    vecchi = [r["key"] for r in recs if (r.get("data") or {}).get("su_sheet")]  # già nello Sheet: liberano spazio
    nuovi = [r for r in recs if not (r.get("data") or {}).get("su_sheet")]
    tok = google_token(service_account())
    viste, buoni, scarti = {impronta(c) for c in contenuti_in_coda(tok)}, [], []
    for r in nuovi:  # righe vuote, di prova o già in coda non entrano due volte
        i = impronta(r["data"].get("contenuto"))
        (scarti if not i or i in viste else buoni).append(r)
        viste.add(i)
    print(f"record nel Data Store: {len(recs)}, da copiare: {len(buoni)}, vuoti o doppi: {len(scarti)}, già copiati: {len(vecchi)}")
    nuovi = buoni
    righe = []
    for r in nuovi:  # lo stato lo decidiamo noi: chi invia non può scriversi da solo «approvato»
        d = r["data"]
        au, ar, ti = d.get("autore") or "", d.get("area") or "", d.get("titolo") or ""
        testo, mittente = togli_firma(au, ar, ti, d.get("contenuto") or "")
        righe.append([d.get("data") or "", au, ar, ti, testo[:49000], "nuovo", mittente])
    if dry:
        for x in righe: print("  [dry-run]", x[:4])
        return
    if vecchi or scarti:
        cancella(vecchi + [r["key"] for r in scarti])
    if not nuovi:
        return
    rng = urllib.parse.quote("'Contributi'!A:G", safe="")
    req = urllib.request.Request(f"https://sheets.googleapis.com/v4/spreadsheets/{SHEET_ID}/values/{rng}:append?valueInputOption=RAW",
                                 json.dumps({"values": righe}).encode(), {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=60).read()
    cancella([r["key"] for r in nuovi])  # solo dopo l'append riuscito
    print(f"✅ copiati nello Sheet {len(righe)} contributi: " + "; ".join(f"{x[1]} → {x[3][:40]}" for x in righe))


def main():
    esito = 0
    try:
        travasa()
    except Exception as e:
        esito = 1
        print(f"❌ travaso dal Data Store: {type(e).__name__} {e}")
    import sync_cartelle_drive  # un ingresso guasto non deve fermare l'altro
    try:
        sync_cartelle_drive.main()
    except Exception as e:
        esito = 1
        print(f"❌ cartelle Drive: {type(e).__name__} {e}")
    sys.exit(esito)


if __name__ == "__main__":
    main()
