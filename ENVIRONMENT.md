# 项目环境使用规范文档

## 一、环境概述

本项目使用 **Python 3.12+** 作为开发环境，采用虚拟环境隔离依赖，确保开发和生产环境的一致性。

若遇到不同服务或组件存在依赖冲突时可使用.venv-*的方式创建辅助用的虚拟环境

### 标准虚拟环境位置

- **主虚拟环境**: `.venv/` （标准命名）

---

## 二、环境初始化流程

### 1. 创建虚拟环境（首次使用）

```bash
# 确保使用 Python 3.12+
python3.12 --version

# 创建虚拟环境
python3.12 -m .venv
```

### 2. 激活虚拟环境

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 3. 安装依赖

```bash
# 激活虚拟环境后
pip install --upgrade pip

# 安装项目依赖 使用国内镜像加速
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 或使用 uv 加速安装（推荐）
uv pip install -r requirements.txt
```

### 4. 验证安装

```bash
# 检查 Python 版本
python --version  # 应显示 3.12.x
```

---

## 三、依赖管理规范

### 添加新依赖

1. **编辑 requirements.txt**

   - 在对应分类下添加依赖
   - 尽量指定版本号，格式：`package>=version`
2. **安装新依赖**

   ```bash
   pip install <新包名>
   ```
3. **更新依赖文件**

   ```bash
   pip freeze > requirements.txt
   # 注意: 建议手动编辑，只保留项目需要的依赖
   ```

### 依赖分类说明

```
requirements.txt 结构:
├── Web 框架 (fastapi, uvicorn)
├── 大模型与AI框架 (crewai, langchain, openai)
├── 向量数据库与检索 (chromadb, lancedb, sentence-transformers)
├── 文档处理 (python-docx, pypdf, pdfplumber)
├── 数据处理与科学计算 (numpy, pandas, scipy)
├── 网络请求 (requests, httpx)
├── 工具库 (python-dotenv, pydantic, typer)
├── 异步与数据库 (aiohttp, aiosqlite)
├── 测试 (pytest, coverage)
└── 其他 (beautifulsoup4, pillow, torch)
```

---

## 四、环境变量配置

### 配置文件

- **模板文件**: `.env.example` （提交到版本控制）
- **本地配置**: `.env` （不提交到版本控制，已加入 .gitignore）

### 常用环境变量

```bash
# API 密钥
OPENAI_API_KEY=your_openai_key
DEEPSEEK_API_KEY=your_deepseek_key
ZHIPU_API_KEY=your_zhipu_key

# 服务端点
PADDLEOCR_API_URL=https://your-paddleocr-endpoint
QANYTHING_API_URL=https://your-qanything-endpoint

# 数据库
DATABASE_URL=sqlite:///data/office_work.db

# 日志级别
LOG_LEVEL=INFO
```

---

## 五、注意事项

1. **永远不要提交虚拟环境目录到版本控制**（已在 .gitignore 中配置）
2. **所有开发必须在虚拟环境中进行**，避免污染系统 Python
3. **添加新依赖后必须更新 requirements.txt**
4. **定期更新依赖**以获取安全补丁和新功能
5. **不同服务使用统一虚拟环境**，确保依赖一致性
