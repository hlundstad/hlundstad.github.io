"""Sjekker at Kvirr-sidene har SEO-taggene og lenken til App Store. Kjør: python3 tests/test_kvirr_seo.py"""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = {"kvirr/index.html": "https://apps.apple.com/no/app/kvirr-fugler-i-norge/id6829239720?l=nb", "kvirr/en/index.html": "https://apps.apple.com/gb/app/id6829239720?l=en-GB"}
feil = []
def sjekk(c, m):
    if not c: feil.append(m)
for f in ("kvirr/index.html", "kvirr/en/index.html"):
    h = open(os.path.join(R, f), encoding="utf-8").read()
    sjekk(h.count(APP[f]) >= 2 and 'apps.apple.com/app/' not in h, f + ": lenke til App Store mangler")
    sjekk('name="apple-itunes-app" content="app-id=6829239720"' in h, f + ": smart app banner mangler")
    for t in ('name="description"', 'rel="canonical"', 'hreflang="nb"', 'hreflang="en"', 'property="og:image"', 'name="twitter:card"'):
        sjekk(t in h, f + ": mangler " + t)
    sjekk(h.count("<h1>") == 1, f + ": skal ha nøyaktig én h1")
    sjekk("Kvirr.apk" in h, f + ": Android-knappen er borte")
    sjekk("mailto:" in h, f + ": kontaktinfo (støtteside) er borte")
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    sjekk(bool(m) and json.loads(m.group(1))["@type"] == "MobileApplication", f + ": JSON-LD mangler/ugyldig")
    for src in re.findall(r'<img src="([^"]+)"', h):
        sjekk(os.path.exists(os.path.normpath(os.path.join(R, os.path.dirname(f), src))), f + ": bilde mangler " + src)
    sjekk(not re.search(r'<img(?![^>]*alt="[^"]+")[^>]*>', h), f + ": bilde uten alt-tekst")
for f in ("kvirr/personvern.html", "kvirr/en/personvern.html"):
    h = open(os.path.join(R, f), encoding="utf-8").read()
    for t in ('name="description"', 'rel="canonical"', 'hreflang="nb"', 'hreflang="en"', 'hreflang="x-default"'):
        sjekk(t in h, f + ": mangler " + t)
    sjekk("--papir:#F5F0E4" in h and 'class="topp"' in h, f + ": har ikke samme tema som hovedsiden")
    sjekk(h.count('name="description"') == 1, f + ": dobbel description")
for f in ("robots.txt", "sitemap.xml", "kvirr/og.png", "kvirr/og-en.png"):
    sjekk(os.path.exists(os.path.join(R, f)), f + " mangler")
print("\n".join(feil) or "OK"); sys.exit(1 if feil else 0)
