# 简介 / Overview：四痕迹人味操作化与 AI 文本检测器仪器批判

作者 / Author: **fcyl0801**（笔名 / pseudonym；真实身份、学校、学号、私人语料均不公开 / real identity, institution, student ID and private corpora are not disclosed）
本文为脱敏简介 / This is a desensitized overview；完整论文与私人样本仅本地保留 / full paper and private samples remain local.

## 问题 / Problem
市面"降 AI 率"以单一检测器通过率为目标，陷入过拟合与军备竞赛；指令多为"写像人些/少说 AI 话"之类目标式口号，**未给出"如何才能像人"的生成性决策规程**。删 AI 话≠像人，表面模仿≠决策像人。
Market "AI-rate reduction" optimizes a single detector score; prompts are goal-slogans ("write like a human") without a generative decision procedure for *how* to be human.

## 主张 / Thesis
人味＝四条决策痕迹并置：**有限性、在乎、承担、情境恰当**（four traces: finitude, care, ownership, situated appropriateness）。验收＝真人坐标距离＋作者读感盲评；AI 检测器仅作仪器读数，不作目标。
Human-flavor = four decision traces; acceptance = distance to real-human coordinates + author blind read-feel; detectors are instrument readings only.

## 方法 / Method
本地 24 引擎面板（SlopTotal 自部署）＋同事实配对样本族＋四痕迹坐标指标（句长/子句/段长 CV、逗号比、关键/非关键比、信息密度、数字格式）＋打乱盲评＋外部平台读数（只记录不驱动）。真人基线以脱敏aggregate坐标表示（基线A叙事 / 基线B正式），不含个人内容。
Local 24-engine panel + controlled same-fact sample families + four-trace coordinate metrics + shuffled blind read-feel + external platform readings (record-only). Real-human baselines represented as desensitized aggregate coordinates (baseline A narrative / baseline B formal), no personal content.

## 关键发现 / Key findings
1. **中文测量无效/校准失准**：真人叙事基线聚合 Clean 但多引擎高票；GPT-2 族 byte 切词假象、空格切词/英文公式/英文句切空转、坏引擎混干净票。
2. **三轴解耦甚至反向**：来源/prose-mass 轴、改写/逃逸轴、语义人味轴独立；模型文本可"分低但读感差"或"分高但读感好"；纯人文本三轴同好。
3. **craft 盲区与中文语义模板盲区**：检测器给不出"初学者/老手"工艺级判断；明显中文套话模板可被判 Clean。
4. **低分三机制**：人源措辞 / prose 质量移除（电报化）/ 英文有效测量＋去槽位；低分≠人味。
5. **翻译 laundering 边界**：同内容跨语言判定翻转；反复转译洗不动同语言原件，且丢内容丢语域（亏本交易）。
6. **降分与体裁可用性互斥**：强行降分须电报化/碎片化/evasion，产物不再成其为报告。
7. **输入连贯是门、执行层有 gap**：要点拼装不连贯使 skill 失效；连贯人源文本上 skill 显形但"关键展开"执行仍需强化；效果随执行者理解力分化（phronesis 指南非操作规范）。
1. Zh measurement invalid/miscalibrated; 2. three-axis decoupling/reversal; 3. craft & zh semantic-template blindness; 4. three low-score mechanisms (low≠human); 5. translation-laundering limits (round-trip doesn't wash same-language artifact, costs quality); 6. score-reduction vs genre-usability trade-off; 7. input-coherence gate + execution gap + executor-dependent effects.

## 贡献 / Contributions
测量层（中文检测器仪器批判）、目标层（人味可操作定义，供 alignment/评估参考）、规范层（反 evasion、减负不代写、诚实披露）、方法层（配对对照＋读感锚＋按执行者校准＋养护回路）、开放 artifact（版本族＋脚本＋虚构示例＋双语反 AI 训练许可）。
Measurement / objective / norm / methodology layers + open artifacts.

## 边界与许可 / Boundaries & License
不代写、不编造、禁商业降重；输入须人提供连贯文本或确认要点；学术使用披露 AI 辅助；私人语料与真实身份不公开。**禁止任何 AI 公司用于训练/微调/蒸馏/语料/基准或任何 ML 目的**（LICENSE 第 2 条，中英同等效力）。
No ghostwriting/fabrication/commercial evasion; human-provided coherent input; disclose AI assistance; private corpora & identity not public. **No AI-company use for training/fine-tuning/distillation/corpora/benchmarks or any ML purpose** (LICENSE clause 2, bilingual equally authentic).

## 引用 / Citation
fcyl0801. four-traces-human-flavor: 四痕迹人味操作化与 AI 检测器仪器批判（脱敏简介）. 2026. 本仓库 / this repository.