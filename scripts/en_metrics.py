# -*- coding: utf-8 -*-
"""英文样本指标：词数/句长CV(词)/子句CV/段长CV/TTR"""
import re, os, statistics as st

WS = os.path.dirname(os.path.abspath(__file__))
txt = open(os.path.join(WS, "antifp_ab_samples.md"), encoding="utf-8").read()
samples = dict(re.findall(r"===([ABCHTF]\d+[A-Z]?)===\n(.+?)(?=\n===|\Z)", txt, re.S))

print("%-5s %6s %8s %8s %8s %7s" % ("样本", "词数", "句长CV", "子句CV", "段长CV", "TTR"))
for k in sorted(samples):
    if not k.endswith("E"):
        continue
    t = samples[k].strip()
    words = re.findall(r"[A-Za-z0-9']+", t)
    sents = [s for s in re.split(r"[.!?]", t) if s.strip()]
    lens = [len(re.findall(r"[A-Za-z0-9']+", s)) for s in sents]
    paras = [p for p in t.split("\n") if p.strip()]
    plens = [len(re.findall(r"[A-Za-z0-9']+", p)) for p in paras]
    clauses = [c for c in re.split(r"[,;.!?]", t) if c.strip()]
    clens = [len(re.findall(r"[A-Za-z0-9']+", c)) for c in clauses]
    cv = st.pstdev(lens)/st.mean(lens) if len(lens) > 1 else 0
    ccv = st.pstdev(clens)/st.mean(clens) if len(clens) > 1 else 0
    pcv = st.pstdev(plens)/st.mean(plens) if len(plens) > 1 else 0
    ttr = len(set(w.lower() for w in words))/len(words) if words else 0
    print("%-5s %6d %8.2f %8.2f %8.2f %7.3f" % (k, len(words), cv, ccv, pcv, ttr))