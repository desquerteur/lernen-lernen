"""Check that every DOI in refs/*.bib resolves on Crossref and the title roughly matches."""
import json, pathlib, re, sys, urllib.request, urllib.parse, difflib

root = pathlib.Path(__file__).resolve().parent.parent
bad = 0
for bib in sorted((root / "refs").glob("*.bib")):
    text = bib.read_text(encoding="utf-8")
    for entry in re.split(r"\n(?=@)", text):
        key = re.search(r"@\w+\{([^,]+),", entry)
        doi = re.search(r"doi\s*=\s*[{\"]([^}\"]+)", entry, re.I)
        title = re.search(r"\btitle\s*=\s*[{\"](.+?)[}\"],?\s*\n", entry, re.I | re.S)
        if not key or not doi:
            continue
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi.group(1).strip())
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "lernen-lernen-doi-check (mailto:none)"})
            msg = json.load(urllib.request.urlopen(req, timeout=20))["message"]
            ct = (msg.get("title") or [""])[0]
            bt = re.sub(r"[{}]", "", title.group(1)) if title else ""
            r = difflib.SequenceMatcher(None, ct.lower()[:80], bt.lower()[:80]).ratio()
            flag = "" if r > 0.6 else f"  TITLE? crossref='{ct[:70]}'"
            if flag: bad += 1
            print(f"ok   {key.group(1):35} {doi.group(1)}{flag}")
        except Exception as e:
            bad += 1
            print(f"FAIL {key.group(1):35} {doi.group(1)} {e}")
print("problems:", bad)
