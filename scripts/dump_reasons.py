# -*- coding: utf-8 -*-
"""看 SlopTotal 到底给没给"原因"：顶层字段 + 每引擎 details/description/其余键 全量dump"""
import json, re, os, sys, time, urllib.request

API = "http://127.0.0.1:8000"
WS = os.path.dirname(os.path.abspath(__file__))
txt = open(os.path.join(WS, "antifp_ab_samples.md"), encoding="utf-8").read()
samples = dict(re.findall(r"===([ABCHTF]\d+[A-Z]?)===\n(.+?)(?=\n===|\Z)", txt, re.S))
keys = sys.argv[1:] or ["H1", "H2"]


def post(path, obj):
    req = urllib.request.Request(API + path, data=json.dumps(obj).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read())


def get(path):
    with urllib.request.urlopen(API + path, timeout=60) as r:
        return r.status, json.loads(r.read())


for k in keys:
    st, res = post("/api/analyze", {"text": samples[k].strip()})
    if st == 202:
        ticket = res.get("ticket_id") or res.get("id")
        t0 = time.time()
        while time.time() - t0 < 300:
            time.sleep(3)
            st, res = get("/api/queue/ticket/" + ticket)
            if st == 200:
                break
    print("\n########", k, "status", st)
    print("顶层键:", sorted(res.keys()))
    for f in sorted(res.keys()):
        if f != "engine_results":
            v = res[f]
            s = json.dumps(v, ensure_ascii=False)
            print("  [%s] %s" % (f, s[:400]))
    er = res.get("engine_results", [])
    print("引擎数:", len(er), " 单引擎键:", sorted(er[0].keys()) if er else None)
    for e in sorted(er, key=lambda e: -(e.get("score") if e.get("score") is not None else -1)):
        extra = {kk: vv for kk, vv in e.items()
                 if kk not in ("engine_name", "score", "verdict", "details", "description", "elapsed_ms")}
        print("  -- %s score=%s verdict=%s" % (e.get("engine_name"), e.get("score"), e.get("verdict")))
        print("     details: %s" % str(e.get("details"))[:300])
        print("     desc   : %s" % str(e.get("description"))[:200])
        if extra:
            print("     extra  : %s" % json.dumps(extra, ensure_ascii=False)[:400])