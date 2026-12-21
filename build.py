"""Kontrollerer saker.json og bygger docs/index.html fra mal.html.
Bruk: python3 build.py"""
import json, re, sys, pathlib
HER = pathlib.Path(__file__).parent
TEMA = {"truck", "service", "robot", "flate", "kurs", "lager", "ma", "sikkerhet"}
FELT = ("tittel", "tekst", "poeng", "laer")
d = json.loads((HER / "saker.json").read_text(encoding="utf-8"))
feil, sett = [], set()
for s in d["saker"]:
    i = s.get("id", "?")
    if i in sett: feil.append(f"{i}: ID er brukt før")
    sett.add(i)
    if s.get("tema") not in TEMA: feil.append(f"{i}: ukjent tema {s.get('tema')!r}")
    if s.get("dato") and not re.fullmatch(r"\d{4}-\d\d-\d\d", s["dato"]): feil.append(f"{i}: dato må være ÅÅÅÅ-MM-DD")
    for k in ("kilde", "url", "sprak"):
        if not s.get(k): feil.append(f"{i}: mangler {k}")
    if not str(s.get("url", "")).startswith("https://"): feil.append(f"{i}: url må starte med https://")
    for x in s.get("ekstra", []):
        if not (x.get("kilde") and str(x.get("url", "")).startswith("https://")): feil.append(f"{i}: ekstra kilde mangler navn eller https-url")
    for l in ("no", "en"):
        for f in FELT:
            if not s.get(l, {}).get(f): feil.append(f"{i}: mangler {l}.{f}")
if d.get("hovedsak") not in sett: feil.append("hovedsak finnes ikke blant sakene")
elif not next(s for s in d["saker"] if s["id"] == d["hovedsak"])["dato"]: feil.append("hovedsak må ha dato")
if not re.fullmatch(r"\d{4}-\d\d-\d\d", d.get("oppdatert", "")): feil.append("oppdatert må være ÅÅÅÅ-MM-DD")
for t in d.get("tall", []):
    if t.get("sak") not in sett: feil.append(f"tall viser til ukjent sak {t.get('sak')!r}")
if feil:
    print("Stopper:\n- " + "\n- ".join(feil)); sys.exit(1)
data = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
mal = (HER / "mal.html").read_text(encoding="utf-8")
assert "/*DATA*/null" in mal, "fant ikke /*DATA*/null i mal.html"
(HER / "docs").mkdir(exist_ok=True)
(HER / "docs" / "index.html").write_text(mal.replace("/*DATA*/null", data), encoding="utf-8")
print(f"OK: {len(d['saker'])} saker, bygget docs/index.html")
