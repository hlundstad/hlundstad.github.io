"""Sjekker at Zonio-sidene har SEO-taggene og lenken til App Store. Kjør: python3 tests/test_zonio_seo.py"""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = "https://apps.apple.com/app/id6817897919"
feil = []
def sjekk(c, m):
    if not c: feil.append(m)
for f in ("zonio/index.html", "zonio/en/index.html"):
    h = open(os.path.join(R, f), encoding="utf-8").read()
    sjekk(APP in h, f + ": lenke til App Store mangler")
    sjekk('name="apple-itunes-app" content="app-id=6817897919"' in h, f + ": smart app banner mangler")
    for t in ('name="description"', 'rel="canonical"', 'hreflang="no"', 'hreflang="en"', 'property="og:image"', 'name="twitter:card"'):
        sjekk(t in h, f + ": mangler " + t)
    sjekk('hreflang="x-default"' in h, f + ": mangler hreflang x-default")
    sjekk(h.count("<h1>") == 1, f + ": skal ha nøyaktig én h1")
    h1 = re.search(r"<h1>(.*?)</h1>", h).group(1)
    sjekk("geofence" in h1.lower(), f + ": overskriften skal nevne geofence")
    tittel = re.search(r"<title>(.*?)</title>", h).group(1)
    sjekk("geofence" in tittel.lower(), f + ": tittelen skal nevne geofence")
    sjekk("geofence" in json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))["description"].lower(), f + ": JSON-LD-beskrivelsen skal nevne geofence")
    sjekk("Zonio.apk" in h, f + ": Android-knappen er borte")
    sjekk("mailto:" in h, f + ": kontaktinfo (støtteside) er borte")
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    sjekk(bool(m) and json.loads(m.group(1))["@type"] == "MobileApplication", f + ": JSON-LD mangler/ugyldig")
    for src in re.findall(r'<img src="([^"]+)"', h):
        sjekk(os.path.exists(os.path.normpath(os.path.join(R, os.path.dirname(f), src))), f + ": bilde mangler " + src)
    sjekk(not re.search(r'<img(?![^>]*alt="[^"]+")[^>]*>', h), f + ": bilde uten alt-tekst")
    sprak = "en" if "/en/" in f else "no"
    skjerm = re.findall(r'<img src="[^"]*skjermbilder/([^"]+)"', h)
    sjekk(len(skjerm) == 9, f + ": skal ha 9 skjermbilder, fant %d" % len(skjerm))
    sjekk(all(s.endswith("-" + sprak + ".jpg") for s in skjerm), f + ": skjermbilde på feil språk")
for f in ("zonio/personvern.html", "zonio/en/personvern.html"):
    h = open(os.path.join(R, f), encoding="utf-8").read()
    for t in ('name="description"', 'rel="canonical"', 'hreflang="no"', 'hreflang="en"', 'hreflang="x-default"', "– Zonio</title>"):
        sjekk(t in h, f + ": mangler " + t)
    sjekk('class="topp"' in h and "--mint:" in h, f + ": har ikke samme tema som hovedsiden")
for b in os.listdir(os.path.join(R, "zonio/skjermbilder")):
    sjekk(os.path.getsize(os.path.join(R, "zonio/skjermbilder", b)) < 150_000, "zonio/skjermbilder/" + b + " er for stor for nett")
for f in ("zonio/og.png", "zonio/og-en.png"):
    sjekk(os.path.exists(os.path.join(R, f)), f + " mangler")
print("\n".join(feil) or "OK"); sys.exit(1 if feil else 0)
