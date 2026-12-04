import json
from pathlib import Path
from datetime import date
from urllib.parse import urlparse

records = json.loads(Path("resources.json").read_text())
assert isinstance(records, list)
ids = set()
urls = set()
for r in records:
    for key in ("id", "title", "category", "summary", "eligibility", "url"):
        assert isinstance(r.get(key), str) and r[key].strip(), key
    assert r["id"] not in ids, r["id"]
    ids.add(r["id"])
    assert isinstance(r.get("geography"), list) and r["geography"]
    u = urlparse(r["url"])
    assert u.scheme == "https" and u.netloc
    assert r["url"] not in urls, r["url"]
    urls.add(r["url"])
    for key in ("verifiedAt", "deadline", "reviewBy"):
        if r.get(key):
            date.fromisoformat(r[key])
    if r.get("priority"):
        assert r.get("verifiedAt") and r.get("action")
        assert r.get("deadline") or r.get("reviewBy")
print(f"Validated {len(records)} records.")
