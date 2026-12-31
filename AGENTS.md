# Agent memory for this workspace

## 目标（先读这一节，再挑活）

**研究问题的完整表述**（SSOT 仍是下面第 1 条的目标节点，此处只为防窄化）：X 是三族完整因素空间——模型本身（架构 / 版本 / 规模 / 激活规模）、量化（provider / 风格 / 配置）、运行时参数（全部）；Y 是「真实的 agentic 基准（多种类型、多种难度）」的端到端最终跑分，不是单个 benchmark。**把整个项目说成量化研究是错的**——量化只是当前在测的轴之一。当前覆盖只到第一版报告的一部分：已测数据以短 / 代码类任务为主，Y 端尚未到 long-run agentic，部分 X 轴（架构净效应、版本/代、激活规模）未覆盖或不可识别；未测不是 0，缺口清单见第 1 条所指节点的末段。

1. **目标与覆盖各自只有一处，别处一律引用、不复述**：目标 = `docs/need/need.yaml::n1`（用户原话）；
   每个 X 的答案与面对目标的覆盖缺口 = `docs/subprojects/i02-测量基础设施/RESULT.md::res72` 末段。
2. 挑活前的第一问：**这件事会改变哪个 X 对哪个基准的答案？** 答不上来就先做答得上的；
   纯可复现性/记账工作排在后面，只因报告必须可复算才重要。
3. manager 的活是**朝目标推进并调整路线**，不是机械执行 roadmap；细节归 worker。

## Data trust and ingestion priority
1. Trust non-`_analysis` `json/jsonl` first.
2. Then use non-`_analysis` `txt` (mainly timing/aux logs).
3. Use `_analysis` content only as fallback/context.

## Database safety rules
1. Before any DB mutation, always create numbered backups:
   * `experiments.sqlite.bak1`, `.bak2`, ..., `.bakN`
2. After mutation, run integrity and cleanliness checks.
3. Keep DB clean (no null mandatory fields, valid boolean/range values).

## Research execution rules
1. No blind grid/random search.
2. Always run weakest-point-first targeted experiments.
3. Collection is closed. No automatic runs, GPU work or retries.
4. Recompute the public brief with python3 build_brief.py. Unidentified effects remain unknown.
5. Do not modify existing open source projects unless absolutely required.
6. Prefer passing sampling parameters directly to llama-server/runtime instead of patching project code.
7. Run evaluations in the background and check progress timely; avoid foreground waits that can stall indefinitely.

Documentation SSOT: `docs/` (data SSOT: `experiments.sqlite`; `report.html` is generated, never hand-edited).
