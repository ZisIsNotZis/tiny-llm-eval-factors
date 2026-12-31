# 部署简报 1.0.0 · 交付记录

[下载离线简报和逐题分数](https://github.com/ZisIsNotZis/tiny-llm-eval-factors/releases/tag/brief-v1.0.0) · [对应源码](https://github.com/ZisIsNotZis/tiny-llm-eval-factors/tree/ca83430b8daf0990ea98eb9dbff1281bec21ea0b)

先打开 `deployment-brief.html`，再按自己的工具预算和评分规则判断能否采用其中的结论。两件下载物均与上述版本中的文件逐字节一致。需要核算时，在该版本仓库根目录运行 `python3 build_brief.py`，使用已保存的分数，无需模型。

- 同一批 200 个多轮任务中，开缓存时 Q4 和 Q2 分别通过 58 题和 20 题，差 19 个百分点。将相同轨迹截断到全题四批工具调用，分别通过 12 题和 9 题，差距缩至 1.5 个百分点。两档都接近全败，不能据此推断两档等效。
- 同一批 2,251 个 Live 任务中，Granite 两份工件在旧判分规则下相差 −132 题，改用官方判分后相差 +308 题。判分和业务构成可能改变排序。

简报只覆盖这两个选型例子。结果依赖指定工件、题集、预算和评分，不能单独归因于架构或推广到其他部署。此次归档没有新增采集或评测。
