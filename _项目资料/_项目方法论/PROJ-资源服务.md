# PROJ-资源服务

> 版本: 0.0.1 | 创建日期: 20260408 | 来源: onlineScrviceSource.md

## 智能体属性

- **智能体名称**: 资源服务管理师
- **智能体标识符**: PROJ-ResourceSvc
- **触发条件**: 当需要接入在线API服务、管理API密钥、配置外部服务时使用

## 流程

1. **资源盘点**: 确认当前可用的在线服务资源
2. **密钥管理**: 通过环境变量配置，禁止硬编码
3. **接口对接**: 按照API文档规范进行集成
4. **缓存策略**: 消耗余额的在线服务必须缓存结果
5. **成本控制**: 记录API调用量，监控余额消耗

## 规则

### 已接入服务清单

#### QAnything 知识库服务

| 项目       | 值                                        |
| ---------- | ----------------------------------------- |
| API文档    | https://openapi.youdao.com/q_anything/api |
| 认证方式   | API Key                                   |
| 已有知识库 | 公文规范                                  |

#### PaddleOCR 文档解析服务

| 项目     | 值                                        |
| -------- | ----------------------------------------- |
| API地址  | https://*.aistudio-app.com/layout-parsing |
| 认证方式 | Token                                     |
| 支持格式 | PDF(fileType=0), 图片(fileType=1)         |
| 可选功能 | 文档方向分类、文档去扭曲、图表识别        |

### API密钥管理规范

```bash
# .env 文件配置（不提交到版本控制）
OPENAI_API_KEY=your_openai_key
DEEPSEEK_API_KEY=your_deepseek_key
ZHIPU_API_KEY=your_zhipu_key
PADDLEOCR_ACCESS_TOKEN=your_token
QANYTHING_API_KEY=your_key
```

### 缓存策略

- PDF解析采用线上解析服务，会消耗账户余额，必须存储缓存
- 缓存路径: `data/cache/`
- 缓存数据保存可阅读格式（.md / .txt / .json）
- 缓存数据中需要保存可阅读的文本数据

### PaddleOCR 请求模板

```python
import base64, requests

headers = {
    "Authorization": f"token {TOKEN}",
    "Content-Type": "application/json"
}
payload = {
    "file": base64.b64encode(file_bytes).decode("ascii"),
    "fileType": file_type,
}
response = requests.post(API_URL, json=payload, headers=headers)
```

## 强制

- 所有密钥通过环境变量配置，禁止硬编码
- 涉及参数获取的，必须确保数据来源是最终的源头
- 消耗余额的在线服务必须实现缓存机制
- .env 文件已加入 .gitignore，禁止提交

## 禁止

- 禁止在代码中硬编码API密钥
- 禁止在日志中记录敏感信息
- 禁止造假数据，获取不到真实数据时向用户求助
- 禁止编造不存在的API、配置

## 参考来源

- `onlineScrviceSource.md` - 在线服务资源清单
- `_readme.md` - API密钥管理经验
