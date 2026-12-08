# -*- coding: utf-8 -*-
import json
import subprocess
import time
import build_page

PAGE = build_page.PAGE
blocks = build_page.build()


def count(b):
    n = 1
    t = b.get("type")
    if t == "table":
        n += len(b["table"].get("children", []))
    elif t == "column_list":
        for col in b["column_list"].get("children", []):
            n += 1
            for c in col["column"].get("children", []):
                n += count(c)
    elif "children" in b.get(t, {}):
        for c in b[t]["children"]:
            n += count(c)
    return n


total = sum(count(b) for b in blocks)
print("top-level blocks:", len(blocks), "| total blocks:", total)

batches, cur, cur_n = [], [], 0
for b in blocks:
    n = count(b)
    if cur and cur_n + n > 90:
        batches.append(cur)
        cur, cur_n = [], 0
    cur.append(b)
    cur_n += n
if cur:
    batches.append(cur)

for i, batch in enumerate(batches, 1):
    payload = json.dumps({"children": batch}, ensure_ascii=False)
    for attempt in range(1, 4):
        r = subprocess.run(
            ["ntn", "api", f"v1/blocks/{PAGE}/children", "-X", "PATCH", "--data", payload],
            capture_output=True, text=True,
        )
        if r.returncode == 0:
            try:
                d = json.loads(r.stdout)
                if "results" in d:
                    print(f"batch {i}/{len(batches)}: ok ({len(d['results'])} blocks)")
                    break
            except Exception:
                pass
        print(f"batch {i} attempt {attempt} failed: {r.stderr[:300]} {r.stdout[:200]}")
        time.sleep(2)
    else:
        raise SystemExit("stopped at batch " + str(i))
    time.sleep(0.5)

# page cover + icon
cover = {
    "cover": {"type": "file_upload", "file_upload": {"id": build_page.IMGS["hero"]}},
    "icon": {"type": "emoji", "emoji": "⚡"},
}
r = subprocess.run(
    ["ntn", "api", f"v1/pages/{PAGE}", "-X", "PATCH", "--data", json.dumps(cover)],
    capture_output=True, text=True,
)
print("cover:", "ok" if r.returncode == 0 else r.stderr[:300])
