"""Rebuild public, byte-verified template assets. Only fetches the public source URLs from manifest.json."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse
from PIL import Image
import hashlib, io, json, time, zipfile
ROOT = Path(__file__).resolve().parent
DEST = ROOT / "assets"
DEST.mkdir(exist_ok=True)
items=json.loads((ROOT/"manifest.json").read_text())
allowed={"raw.githubusercontent.com","wondercv-com.github.io","hicv-cn.github.io"}
def get(url):
    if urlparse(url).scheme!="https" or urlparse(url).hostname not in allowed:
        raise ValueError("unexpected source")
    for attempt in range(4):
        try:
            with urlopen(Request(url,headers={"User-Agent":"ResumeLibrary-free-static-gallery"}),timeout=45) as r:
                return r.read()
        except Exception:
            if attempt==3: raise
            time.sleep(2**attempt)
def build(r):
    assert r["id"].isdigit()
    path=DEST/(r["id"]+".docx")
    raw=get(r["doc"])
    if len(raw)!=r["bytes"] or hashlib.sha256(raw).hexdigest()!=r["sha256"]:
        raise ValueError("source file changed: "+r["id"])
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert "word/document.xml" in z.namelist() and "word/vbaProject.bin" not in z.namelist()
    path.write_bytes(raw)
    im=Image.open(io.BytesIO(get(r["img"]))).convert("RGB")
    im.thumbnail((1000,1400)); im.save(DEST/(r["id"]+".webp"),"WEBP",quality=82)
    im.thumbnail((380,530));im.save(DEST/(r["id"]+"-thumb.webp"),"WEBP",quality=72)
    print("verified",r["id"],flush=True)
with ThreadPoolExecutor(max_workers=12) as pool:
    list(pool.map(build,items))
assert len(list(DEST.glob("*.docx")))==len(items)
assert len(list(DEST.glob("*.webp")))==2*len(items)
print("Materialized",len(items),"verified templates and",len(items)*2,"previews")
