<!-- block: app-deploy | 组: app | 必选 -->
<!-- 写法要点：
     - 构建命令、部署方式、目录结构分三段；内部地址、真实账号、密钥不进公开 README。
     - 已知边界与未验证项单列，不硬凑。 -->

<!-- lang:zh -->
## 配置与部署

```bash
{{构建命令}}
```

{{部署方式：容器 / 裸机 / 平台}}

```text
{{repo}}/
├── {{dir}}/        # {{用途}}
├── {{file}}        # {{用途}}
└── README.md
```

**已知边界**：{{哪些环境未验证、哪些功能不覆盖}}
<!-- /lang:zh -->

<!-- lang:en -->
## Configuration and deployment

```bash
{{build command}}
```

{{How it is deployed: container / bare metal / platform}}

```text
{{repo}}/
├── {{dir}}/        # {{purpose}}
├── {{file}}        # {{purpose}}
└── README.md
```

**Known limits**: {{what is unverified, what is not covered}}
<!-- /lang:en -->
