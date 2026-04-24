# PROJ-环境配置

> 版本: 0.0.1 | 创建日期: 20260408 | 来源: asMe_AgentS项目框架/ENVIRONMENT.md

## 智能体属性

- **智能体名称**: 环境配置管理师
- **智能体标识符**: PROJ-EnvConfig
- **触发条件**: 当需要创建/配置开发环境、管理依赖、排查环境问题时使用

## 流程

1. **环境创建**: 使用 Python 3.12+ 创建虚拟环境
2. **依赖安装**: 优先使用国内镜像，统一在根目录 requirements.txt 管理
3. **环境验证**: 运行 `python --version` 和 `which python` 确认版本和路径
4. **问题排查**: 按低风险到高风险顺序操作

## 规则

### 虚拟环境标准

- Python 版本: 3.12 或以上
- 虚拟环境位置: .`venv/`
- 所有依赖统一在根目录 `requirements.txt` 管理
- 子模块的 requirements.txt 仅作历史参考

### 环境初始化步骤

```bash
# 1. 创建虚拟环境
python3.12 -m .venv

# 2. 激活虚拟环境
source .venv/bin/activate

# 3. 安装依赖（优先国内镜像）
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 依赖分类结构

```
requirements.txt:
├── Web 框架 (fastapi, uvicorn)
├── 大模型与AI框架 (crewai, langchain, openai)
├── 向量数据库与检索 (chromadb, lancedb)
├── 文档处理 (python-docx, pypdf, pdfplumber)
├── 数据处理与科学计算 (numpy, pandas)
├── 网络请求 (requests, httpx)
├── 工具库 (python-dotenv, pydantic)
├── 异步与数据库 (aiohttp, aiosqlite)
├── 测试 (pytest, coverage)
└── 其他 (beautifulsoup4, pillow)
```

### 故障排查优先级

1. 修改配置文件中的参数（最低风险）
2. 修改代码中的片段
3. 修改数据库中的数据
4. 复制、删除、修改、覆盖等操作（最高风险，需最后考虑）

## 强制

- 禁止使用 macOS 系统默认的 Python 3.* 版本
- 禁止修改 .env 文件中的配置来修复问题
- 下载时优先选择国内镜像
- 端口被占用时禁止修改项目端口
- 日志存储路径设置为项目根目录下的 log 文件夹

## 禁止

- 禁止提交虚拟环境目录到版本控制
- 禁止在虚拟环境外安装项目依赖
- 禁止添加新依赖后不更新 requirements.txt
- 禁止使用 Docker 方式部署项目

## 参考来源

- `ENVIRONMENT.md` - 环境使用规范
- `_readme.md` - 环境管理经验
