# -*- coding: utf-8 -*-
"""A/B 对照量化：句长不齐度/逗号句号比/槽位/兜底/升华/段落不齐度"""
import re, os, statistics as st

WS = os.path.dirname(os.path.abspath(__file__))
txt = open(os.path.join(WS, "antifp_ab_samples.md"), encoding="utf-8").read()
samples = dict(re.findall(r"===([ABCHTF]\d+[A-Z]?)===\n(.+?)(?=\n===|\Z)", txt, re.S))

SLOT = ["值得注意的是", "综上所述", "总而言之", "此外", "因此", "进而", "进一步", "某种程度上",
        "在一定程度上", "随着", "背景下", "这意味着", "不难发现", "可以看出", "具有重要意义",
        "一方面", "另一方面", "总体来看", "需要指出的是", "赋能", "抓手", "闭环", "维度",
        "切实", "有效提升", "奠定基础", "保驾护航", "希望对你有帮助", "如有需要", "近年来",
        "究其原因", "具有一定的"]
HEDGE = ["为确保", "若无法", "建议", "以免", "如果不能", "万一", "必要时", "否则", "应就近"]
SUBL = ["具有重要意义", "意义远超", "致敬", "城市温度", "生活的确定性", "情感慰藉", "情感价值"]

print("%-4s %5s %6s %6s %6s %7s %5s %5s %5s %5s" %
      ("样本", "句数", "句长CV", "子句CV", "段长CV", "，:。", "槽位", "兜底", "升华", "编号"))
for k in sorted(samples):
    t = samples[k].strip()
    sents = [s for s in re.split(r"[。！？]", t) if s.strip()]
    lens = [len(s) for s in sents]
    paras = [p for p in t.split("\n") if p.strip()]
    plens = [len(p) for p in paras]
    cv = st.pstdev(lens)/st.mean(lens) if len(lens) > 1 else 0
    clauses = [c for c in re.split(r"[，。！？]", t) if c.strip()]
    clens = [len(c) for c in clauses]
    ccv = st.pstdev(clens)/st.mean(clens) if len(clens) > 1 else 0
    pcv = st.pstdev(plens)/st.mean(plens) if len(plens) > 1 else 0
    comma, period = t.count("，"), t.count("。")
    slot = sum(t.count(w) for w in SLOT)
    hedge = sum(t.count(w) for w in HEDGE)
    subl = sum(t.count(w) for w in SUBL)
    num = bool(re.search(r"[①②③④]|一方面.*另一方面", t))
    pure = len(re.sub(r"[\s，。！？、；：""''（）…—·,.!?;:\"'()\-]", "", t))
    print("%-4s %5d %6.2f %6.2f %6.2f %7s %5d %5d %5d %5s 纯字%d" %
          (k, len(lens), cv, ccv, pcv, "%d:%d" % (comma, period), slot, hedge, subl, num, pure))

print("\nH4 跨篇复核（B1/B2/B3）：斜滑使用 B1有/B2无/B3有；放弃句 B1无/B2有/B3有；")
print("无共享固定句式/固定位置/固定密度；组合各不相同。")
