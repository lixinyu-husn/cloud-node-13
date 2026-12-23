import os, json, urllib.request, ssl, datetime, concurrent.futures
OUT = os.environ["CLOUD_RESULT_DIR"]
CTX = ssl._create_unverified_context()
UA = {"User-Agent": "OmniVirtualIntel/1.0 (cloud fleet)"}
def getj(u, t=18):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=t, context=CTX) as r:
        return json.loads(r.read(4*1024*1024).decode("utf-8", "replace"))
def gett(u, t=18):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=t, context=CTX) as r:
        return r.read(4*1024*1024).decode("utf-8", "replace")

try:
    d = getj("https://api.publicapis.org/entries", 20)
    out = {"platform": "Public APIs", "count": d.get("count"), "entries": d.get("entries")}
except Exception as e:
    out = {"platform": "Public APIs", "error": str(e)[:200]}
open(os.path.join(OUT, "_result.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))
print("public apis", out.get("count", out.get("error")))
