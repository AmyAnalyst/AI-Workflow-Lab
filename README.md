# AI 应用作品导航与工作流框架

同一套问答流程怎样适配不同业务？这个示例把查询资料、形成草稿、核对出处分开。读者可以先用一条虚构的预约规则走通流程，再逐步替换三个函数。

## 作品导航

| 方向 | 项目 | 适合参考的部分 |
| --- | --- | --- |
| 内容创作 | [AI 短剧分镜](https://github.com/AmyAnalyst/Short-Drama-Studio) | 把镜头卡排成逐帧时间线 |
| 内容创作 | [AI 小说写作](https://github.com/AmyAnalyst/Novel-Workbench) | 在章节间传递线索，设置审稿节点 |
| 模型接入 | [本地模型检查](https://github.com/AmyAnalyst/Local-LLM-Kit) | 请求前验证服务状态、模型名和上下文 |
| 医疗 IP | [CaseBoard](https://github.com/AmyAnalyst/CaseBoard) | 核对初查与复查资料，生成分镜审稿单 |
| 采购对账 | [ServiceFlow Review](https://github.com/AmyAnalyst/ServiceFlow-Review) | 回放分批收货和冲销重录，定位复核凭据 |
| 跨境电商 | [Amazon 宠物用品选品](https://github.com/AmyAnalyst/amazon-pet-bsr-analysis) | 从榜单数据分析选品机会 |

## 一分钟试用

用 Python 3.11 或更高版本，在项目目录执行以下命令。示例使用虚构输入和标准库，离线运行。

```sh
python demo.py
python -m unittest -v
```

示例输出

```text
如何改期？ · 草稿就绪 · 预约指南 · 请在预约详情里选择新时段。
能否开票？ · 转人工
```

## 改造成自己的工作流

1. `lookup` 负责查资料，返回来源名称和摘录。可以换成已有知识库的检索接口。没有有效来源时直接转人工。
2. `compose` 接收问题和资料。示例直接引用原文，可以改成模型生成的候选答复。
3. `review` 判断草稿是否通过。示例要求逐字引用，改成摘要任务时可接入人工审稿。未通过的内容保留来源，并标记为待复核。

尝试让 `compose` 额外写一句“改期免费”。再次运行时，程序会阻止这份没有出处的承诺进入可用草稿。示例只返回草稿，不向用户发送消息。

## 文件入口

[workflow.py](workflow.py) 定义可复用接口。[demo.py](demo.py) 组合示例。[test_demo.py](test_demo.py) 检查正常路径和边界情况。
