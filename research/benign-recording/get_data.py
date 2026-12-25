"""Downloads the public data. Usage: python get_data.py <data folder>. About 40 MB of IoT-PRISM windows and 480 MB of CESNET-TimeSeries24."""
import sys, os, io, json, zipfile, urllib.request
import pandas as pd
C = sys.argv[1]; os.makedirs(C, exist_ok=True); H = {"User-Agent": "Mozilla/5.0"}
def req(u, **h): return urllib.request.urlopen(urllib.request.Request(u, headers={**H, **h}), timeout=300).read()
class Remote(io.RawIOBase):
    """Reads parts of a remote zip, so that only the small window files are fetched."""
    def __init__(s, u, n): s.u, s.n, s.p = u, n, 0
    def seekable(s): return True
    def readable(s): return True
    def seek(s, o, w=0): s.p = {0: o, 1: s.p + o, 2: s.n + o}[w]; return s.p
    def tell(s): return s.p
    def readinto(s, b):
        if s.p >= s.n: return 0
        d = req(s.u, Range=f"bytes={s.p}-{min(s.n, s.p + len(b)) - 1}"); b[:len(d)] = d; s.p += len(d); return len(d)
L = {f["key"]: (f["links"]["self"], f["size"]) for f in json.loads(req("https://zenodo.org/api/records/24382005"))["files"]}
for k, name in (("iiot2025_v13.zip", "iiot"), ("ciciomt2024_v13.zip", "iomt"), ("ciciot2023_v13.zip", "iot")):
    if os.path.exists(f"{C}/{name}_win.pkl"): continue
    z = zipfile.ZipFile(io.BufferedReader(Remote(*L[k]), 1 << 20)); fr = []
    for i in z.infolist():
        if "windows" in i.filename and i.filename.endswith(".csv.gz"):
            d = pd.read_csv(io.BytesIO(z.read(i)), compression="gzip", low_memory=False); d["src"] = i.filename.split("/")[-1]; fr.append(d)
    pd.concat(fr, ignore_index=True).to_pickle(f"{C}/{name}_win.pkl"); print(name, "ready", flush=True)
p = f"{C}/institutions.tar.gz"
if not os.path.exists(p):
    u = {f["key"]: f["links"]["self"] for f in json.loads(req("https://zenodo.org/api/records/13382427"))["files"]}["institutions.tar.gz"]
    with urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=600) as r, open(p, "wb") as f:
        while (x := r.read(1 << 20)): f.write(x)
print("data ready")
