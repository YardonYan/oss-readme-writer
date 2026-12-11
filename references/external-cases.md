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

## 致谢

以上项目公开的 README 与文档，是本技能总结通行范式的参照样本。写作时仅参考其组织思路与专业表达；各项目名称、商标与代码版权归各自维护方所有，本技能生成的 README 不直接搬运上述项目的任何原文、截图或素材。
