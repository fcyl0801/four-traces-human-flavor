# -*- coding: utf-8 -*-
"""SlopTotal 本地复测客户端：B6/B7（可加样本键）→ /api/analyze → 总分+分引擎票"""
import json, re, os, sys, time, urllib.request

API = "http://127.0.0.1:8000"
WS = os.path.dirname(os.path.abspath(__file__))
txt = open(os.path.join(WS, "antifp_ab_samples.md"), encoding="utf-8").read()
samples = dict(re.findall(r"===([ABCHTF]\d+[A-Z]?)===\n(.+?)(?=\n===|\Z)", txt, re.S))
keys = sys.argv[1:] or ["B6", "B7"]


def post(path, obj):
    req = urllib.request.Request(API + path, data=json.dumps(obj).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read())


def get(path):
    with urllib.request.urlopen(API + path, timeout=60) as r:
        return r.status, json.loads(r.read())


st, health = get("/health")
print("health:", st, json.dumps(health, ensure_ascii=False)[:200])

for k in keys:
    t = samples[k].strip()
    st, res = post("/api/analyze", {"text": t})
    if st == 202:
        ticket = res.get("ticket_id") or res.get("id")
        t0 = time.time()
        while time.time() - t0 < 300:
            time.sleep(3)
            st, res = get("/api/queue/ticket/" + ticket)
            if st == 200:
                break
    if st != 200:
        print(k, "FAIL", st, json.dumps(res, ensure_ascii=False)[:300])
        continue
    print("\n== %s  overall=%.1f verdict=%s flagged=%s/%s lang=%s(%s)" % (
        k, res.get("overall_score", -1), res.get("overall_verdict"),
        res.get("engines_flagged"), res.get("engines_total"),
        res.get("language"), res.get("language_support")))
    er = res.get("engine_results", [])
    if k == keys[0] and er:
        print("   [schema]", json.dumps(er[0], ensure_ascii=False)[:300])
    er.sort(key=lambda e: -(e.get("score") if e.get("score") is not None else -1))
    for e in (er if k.endswith("E") else er[:10]):
        name = e.get("engine_name") or e.get("engine") or e.get("name") or e.get("id") or "?"
        sc = e.get("score")
        print("   %-30s %s" % (name, ("%.3f" % sc) if isinstance(sc, (int, float)) else sc))
