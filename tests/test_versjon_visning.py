"""Sjekker at hver Android-nedlastingsside viser versjon og byggnummer fra versjon.json (med versjon.txt som reserve).
Kjør: python3 tests/test_versjon_visning.py"""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
feil = []
def sjekk(c, m):
    if not c: feil.append(m)
for app, navn in (("kvirr", "Kvirr"), ("zonio", "Zonio")):
    for f, base in ((app + "/index.html", ""), (app + "/en/index.html", "../")):
        h = open(os.path.join(R, f), encoding="utf-8").read()
        sjekk('id="versjon"' in h, f + ": mangler plassen for versjon")
        sjekk(base + "versjon.json" in h, f + ": leser ikke versjon.json")
        sjekk(base + "versjon.txt" in h, f + ": mangler reserve versjon.txt")
    txt = open(os.path.join(R, app, "versjon.txt"), encoding="utf-8").read()
    sjekk(re.match(navn + r"-[\d.]+-build\d+(-[0-9a-f]+)?\s*$", txt) is not None, app + "/versjon.txt: ugyldig format")
    p = os.path.join(R, app, "versjon.json")
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8"))
        sjekk({"navn", "kode"} <= set(d), app + "/versjon.json: mangler navn eller kode")
        if "dato" in d: sjekk(re.fullmatch(r"\d{4}-\d\d-\d\dT[\d:]+Z?", d["dato"]) is not None, app + "/versjon.json: dato må være ISO")
print("\n".join(feil) or "OK"); sys.exit(1 if feil else 0)
