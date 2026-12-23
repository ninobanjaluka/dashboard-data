import json, pathlib, sys, urllib.request
from datetime import datetime, timezone

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (personal-dashboard)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def get_json(url):
    return json.loads(fetch(url))

def save(name, items, ok=True):
    if not items:  # keep the last good file
        sys.exit(f"{name}: nothing fetched")
    path = pathlib.Path(__file__).parent.parent / "data" / f"{name}.json"
    out = {"updated": datetime.now(timezone.utc).isoformat(), "ok": ok, "items": items}
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{name}: {len(items)} items")
