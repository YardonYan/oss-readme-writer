# 外部范式案例与致谢

本文件收录形态明确、由企业或专业组织维护、或社区长期沉淀的开源项目，作为 README 与 About 的写法参照。**案例按项目类型分组**：写哪一类仓库，就只看对应那一组，不要把框架库的头部套到技能包上。只借鉴其结构、组织方式与视觉手法，不复制其文案、截图或素材。表内不记录 star 数，避免把易变的热度当成写法依据。

## 一、Agent Skill 技能包 / 合集

写技能包时对照这一组：重点看 README 怎么写触发场景、内含规则、安装路径、兼容工具对照表，以及 About 怎么用「一类任务 + 内含规则/模板 + 兼容标准」收口。

| 项目 | 维护方 | 可借鉴的写法 | 仓库外链 |
| --- | --- | --- | --- |
| claude-plugins-official | Anthropic 官方 | 官方目录形态：技能/插件分类索引，每条标注能力与兼容工具，安装入口与使用边界清晰 | https://github.com/anthropics/claude-plugins-official |
| agents | 社区（wshobson） | Markdown 一次写成、由生成器适配多 Agent；README 分 agents / skills / commands 目录，附兼容工具对照表 | https://github.com/wshobson/agents |
| hve-core | 微软 | 企业维护的指令/技能/代理合集：适用场景、安装路径与不适用边界交代完整 | https://github.com/microsoft/hve-core |
| awesome-agent-skills | 社区（VoltAgent） | 技能索引形态：条目按分类陈列，每条一句话说明并标注兼容工具 | https://github.com/VoltAgent/awesome-agent-skills |
| skills | Unity 官方 | 官方组织按工作流归类的技能目录，条目围绕具体开发流程组织，而非罗列功能 | https://github.com/Unity-Technologies/skills |

## 二、CLI / 命令行工具

写命令行工具时对照这一组：重点看 Quick Start 怎么给可复制命令与预期输出、参数怎么表格化、安装途径怎么按包管理器并列。

| 项目 | 维护方 | 可借鉴的写法 | 仓库外链 |
| --- | --- | --- | --- |
| jq | jqlang 社区 | 安装分二进制 / Docker；命令 + 预期输出先行，示例贴近真实数据 | https://github.com/jqlang/jq |
| Homebrew | Homebrew 团队 | 一条命令安装；平台支持表；贡献流程与许可证写清 | https://github.com/Homebrew/brew |

## 三、应用 / 系统 / 框架库

写后台、全栈项目或成熟框架库时对照这一组：重点看技术栈与架构怎么交代、本地启动分步怎么写、特性怎么表格化、截图等视觉证明怎么前置。

| 项目 | 维护方 | 可借鉴的写法 | 仓库外链 |
| --- | --- | --- | --- |
| Grafana | Grafana Labs | 仪表盘截图作视觉证明；插件生态；构建与贡献指南 | https://github.com/grafana/grafana |
| LibreChat | 社区（LibreChat-AI） | 自托管多用户平台：功能清单、环境依赖、本地启动步骤与权限区分 | https://github.com/LibreChat-AI/LibreChat |
| Django | Django Software Foundation | 成熟项目章节分层；安装、教程、文档、贡献各归其位；许可证规范 | https://github.com/django/django |
| FastAPI | 开源社区（tiangolo） | 特性条目配图标；技术栈清单；交互式文档入口 | https://github.com/tiangolo/fastapi |
| React | Meta | 一句话讲清定位；多种安装方式并列；可交互示例；文档与社区链接汇聚 | https://github.com/facebook/react |
| Next.js | Vercel | 框架收益对比；一条命令 Quick Start；部署方式与平台集成说明 | https://github.com/vercel/next.js |
| Tailwind CSS | Tailwind Labs | 品牌头部标识；能力分类；配置与演示截图组织 | https://github.com/tailwindlabs/tailwindcss |
| Prisma | Prisma | 特性表格化；数据库/客户端示例；生态与社区链接 | https://github.com/prisma/prisma |
| LangChain | LangChain AI | 模块化导航；生态链接；示例与版本说明分层 | https://github.com/langchain-ai/langchain |
| scikit-learn | scikit-learn 社区 | 科学计算项目的能力矩阵；安装与文档；引用规范 | https://github.com/scikit-learn/scikit-learn |
| Helm | CNCF | 概念与图表导航；安装命令；架构与社区规范 | https://github.com/helm/helm |
| Flask | Pallets | 轻量框架极简头部；示例先行；版本与文档导航清晰 | https://github.com/pallets/flask |

## 四、文档 / 模板 / 合集

写规范清单、模板库、awesome 索引时对照这一组：重点看分类索引表怎么组织、条目卡片怎么写图 + 一句话 + 标签、贡献规则怎么交代。

| 项目 | 维护方 | 可借鉴的写法 | 仓库外链 |
| --- | --- | --- | --- |
| create-t3-app | t3-oss | 脚手架/模板范式：一条命令多包管理器并列，选型问题与后续文档入口清晰 | https://github.com/t3-oss/create-t3-app |
| awesome-claude-code | 社区（hesreallyhim） | awesome 索引范式：分类条目 + 一句话说明，取用路径与收录规则清晰 | https://github.com/hesreallyhim/awesome-claude-code |

## 五、30 个高星仓库的板块频次

上面四组是按类型挑的「该怎么写」，这一组回答另一个问题：**哪些板块值得做成可拼装的块**。

采样方法：用 GitHub API 取 30 个公开仓库的 README 原文，抓一级与二级标题，按关键词统计出现在几个仓库里。样本 star 从 2.5 万到 36 万，中位约 8 万（截至 2026-12-11），覆盖应用平台、CLI、框架库、合集四类。

### 5.1 应用 / 系统 / AI 平台

| 项目 | Star | README 里值得吸收的板块 |
| --- | --- | --- |
| n8n | 213,808 | `Key Capabilities` 能力清单、`Support` 支持渠道、`Join the Team` 招聘 |
| Ollama | 189,904 | `Download` 分平台下载、`REST API` 接口段、`Supported backends` 兼容矩阵、`Community Integrations` 社区集成 |
| Dify | 162,831 | `Security disclosure` 漏洞披露、`Star History`、`Staying ahead` 版本对比 |
| Open WebUI | 160,778 | 首屏一句定位 + 多安装路径并列 |
| ComfyUI | 150,847 | `Products` 产品矩阵、`Troubleshooting` 排错、`Community` 社区入口 |
| LangChain | 150,635 | `Why use LangChain?` 选型说明、`ecosystem` 生态导航 |
| Browser Use | 123,221 | `Which Browser Use do I need?` 三路径分流、`Benchmark v2` 性能、`Citation` 引用 |
| Immich | 121,266 | `Demo` 在线演示、`Translations` 翻译入口、`Repository activity` 活跃度 |
| Supabase | 115,965 | `How it works` 架构说明、`Community & Support`、`Translations` |
| Redis | 77,998 | `Why choose Redis?`、`Cloud hosted` 托管版、`Trademarks` 商标声明 |
| 1Panel | 37,627 | `Why 1Panel?`、`Screenshot` 截图墙、`Pro Edition` 版本差异、`Security` |

### 5.2 CLI / 终端工具

| 项目 | Star | README 里值得吸收的板块 |
| --- | --- | --- |
| uv | 93,180 | `Highlights` 三条能力、`Installation` 多包管理器、`FAQ` |
| ripgrep | 71,054 | 极简首屏 + 用法示例，正文几乎不解释背景 |
| Starship | 61,287 | `Sponsors`、`Code Signing Policy` 签名策略、`Inspired By` |
| Rich | 58,117 | `Compatibility` 兼容矩阵 |
| Bubble Tea | 46,122 | `Tutorial` 教程入口、`In the Wild` 使用方清单、`Debugging` |
| HTTPie | 38,832 | 用「我们丢了 54k star」讲一段项目史，叙事代替功能罗列 |
| pnpm | 37,242 | `Sponsors` 三档分级、`Benchmark` |
| Zellij | 36,696 | `Roadmap`、`Origin of the Name`、issue 处理政策 |
| Fastfetch | 25,617 | `Star History`、`Donate`、`Code signing` |

### 5.3 文档 / 合集

| 项目 | Star | README 里值得吸收的板块 |
| --- | --- | --- |
| coding-interview-university | 365,628 | `What is it?` / `Why use it?` / `How to use it` 三连问，`What you won't see` 明确不覆盖 |
| awesome-selfhosted | 345,148 | `Anti-features` 明确不收录什么、`List of Licenses`、`External Links` |
| shadcn/ui | 130,457 | 文档优先：README 只留定位、文档入口、贡献、许可 |
| Vite | 84,597 | `Packages` 多包索引、`Sponsors` |

### 5.4 频次与取舍

| 板块 | 出现仓库数 / 30 | 处理 |
| --- | --- | --- |
| 支持 / 社区渠道 | 27 | 收成 `community` 块 |
| 安全、签名、披露 | 11 | 收成 `security` 块 |
| 演示 / 截图 / 在线试用 | 10 | 收成 `live-demo` 块 |
| 翻译入口 | 9 | 并入 `community` 的第四行，不单独立块 |
| FAQ / 排错 | 9 | 已有 `faq`、`cli-troubleshoot` |
| 为什么选它 | 8 | 收成 `why` 块 |
| 赞助 / 商业支持 | 8 | 收成 `sponsors` 块 |
| 性能 / 基准 | 7 | 收成 `benchmark` 块 |
| 集成 / 生态 | 7 | 收成 `ecosystem` 块 |
| 贡献者与活跃度 | 7 | 多为自动图，并入 `acknowledgements`，不单独立块 |
| 路线图 / issue 政策 | 5 | 收成 `roadmap` 块 |
| 迁移指南 | 3 | 不立块：只在破坏性升级时出现，用 `changelog` 块加一行升级提示覆盖 |
| 引用 / BibTeX | 2 | 收成 `citation` 块（频次低但缺了就丢学术读者） |
| 明确不做 | 1 | 收成 `anti-features` 块：只出现一次，但它是挡误用最有效的板块 |

判断口径：**频次 ≥ 5 且能改变读者决策的，做成附加块；频次低但一旦缺了就出错的（引用、明确不做），也保留，写清触发条件；只是装饰的（自动贡献者图、多档赞助 logo 墙）不立块，并入已有块。**

## 致谢

以上项目公开的 README 与文档，是本技能总结通行范式的参照样本。写作时仅参考其组织思路与专业表达；各项目名称、商标与代码版权归各自维护方所有，本技能生成的 README 不直接搬运上述项目的任何原文、截图或素材。
