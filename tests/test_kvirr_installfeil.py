"""Sjekker at Kvirr-nedlastingssidene (nb og en) viser filstørrelsen fra versjon.json.
(Feilsøkingsavsnittet «Appen er ikke installert» ble fjernet fra siden 14. des. 2026.)
Kjør: python3 tests/test_kvirr_installfeil.py"""
import os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
feil = []
def sjekk(c, m):
    if not c: feil.append(m)
for f in ("kvirr/index.html", "kvirr/en/index.html"):
    h = open(os.path.join(R, f), encoding="utf-8").read()
    sjekk("d.bytes" in h and "1048576" in h, f + ": viser ikke filstørrelsen fra versjon.json")
print("\n".join(feil) or "OK"); sys.exit(1 if feil else 0)
