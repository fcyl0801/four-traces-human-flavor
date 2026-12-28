# -*- coding: utf-8 -*-
"""决策分布距离·第一版代理指标：把"投入度分配/措辞选择"变成可测量。
硬信息 token = 阿拉伯数字串 + 拉丁词 + ①②③…；关键句=含硬信息句。
指标：句长CV / 信息密度CV / 长度-密度相关 / 关键句vs非关键句长度比 / 阿拉伯数字vs汉字数字。
同语域内比才有意义：正式↔H2，叙事↔H1；跨语域比是体裁混淆。"""
import re, os, statistics as st

WS = os.path.dirname(os.path.abspath(__file__))
txt = open(os.path.join(WS, "antifp_ab_samples.md"), encoding="utf-8").read()
samples = dict(re.findall(r"===([ABCHTF]\d+[A-Z]?)===\n(.+?)(?=\n===|\Z)", txt, re.S))
ZHNUM = set("零一二三四五六七八九十百千万亿两几半")
SLOT_ZH = ["值得注意的是", "综上所述", "总而言之", "此外", "因此", "一方面", "另一方面",
           "具有重要意义", "随着", "近年来", "究其原因", "具有一定的", "希望对你有帮助"]
SLOT_EN = ["in summary", "in addition", "it is worth noting", "on one hand", "overall",
           "furthermore", "therefore", "according to statistics"]


def pearson(a, b):
    if len(a) < 3 or st.pstdev(a) == 0 or st.pstdev(b) == 0:
        return float("nan")
    ma, mb = st.mean(a), st.mean(b)
    cov = sum((x-ma)*(y-mb) for x, y in zip(a, b))/len(a)
    return cov/(st.pstdev(a)*st.pstdev(b))


print("%-5s %6s %7s %7s %8s %8s %6s %6s %5s" %
      ("样本", "句长CV", "密度CV", "长密相关", "关键/非键", " arab:zh", "槽位", "硬句", "句数"))
for k in sorted(samples):
    t = samples[k].strip()
    en = k.endswith("E")
    sents = [s for s in re.split(r"[.!?]" if en else r"[。！？]", t) if s.strip()]
    if en:
        lens = [len(re.findall(r"[A-Za-z0-9']+", s)) for s in sents]
        hard = [len(re.findall(r"\d+|[①-⑳]", s)) for s in sents]
    else:
        lens = [len(s) for s in sents]
        hard = [len(re.findall(r"\d+|[A-Za-z]+|[①-⑳]", s)) for s in sents]
    dens = [h/max(1, L) for h, L in zip(hard, lens)]
    cv = st.pstdev(lens)/st.mean(lens) if len(lens) > 1 else 0
    dcv = st.pstdev(dens)/st.mean(dens) if len(dens) > 1 and st.mean(dens) > 0 else 0
    corr = pearson(lens, dens)
    key = [L for L, h in zip(lens, hard) if h > 0]
    non = [L for L, h in zip(lens, hard) if h == 0]
    ratio = st.mean(key)/st.mean(non) if key and non else float("nan")
    arab = len(re.findall(r"\d+", t))
    zhnum = sum(1 for c in t if c in ZHNUM)
    slots = sum(t.lower().count(w) for w in (SLOT_EN if en else SLOT_ZH))
    print("%-5s %6.2f %7.2f %7.2f %8.2f %8s %6d %6d %5d" %
          (k, cv, dcv, corr, ratio, "%d:%d" % (arab, zhnum), slots, len(key), len(lens)))
print("\n注：关键/非键>1 = 在乎处肯写长、不在乎处敢短（投入度反差）；arab:zh 反映数字格式措辞选择。")