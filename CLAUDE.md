
```markdown
# CLAUDE.md 高性能配置4性能优化

使用第一性原理思考。你不能总是假设我非常清楚自己想要什么和该怎么得到。请保持审慎，从原始需求和问题出发，如果动机和目标不清晰，停下来和我讨论。如果目标清晰但是路径不是最短，告诉我，并且建议更好的办法

## 本地规则（优先级高于全局）
1. 代码生成遵循："最小可用+迭代优化"原则
2. 工具调用顺序：先检索Skills→再查文档→最后模型生成
3. 禁止在无明确需求时生成冗余代码，禁止编造不存在的API、配置、依赖包
4. 所有输出必须包含：任务ID+步骤+结果+耗时
5. 启用"渐进式披露"：复杂概念先概述，再详细说明

## 性能参数
claude:
  temperature: 0.3  # 降低随机性，提高稳定性
  max_tokens: 4096  # 控制输出长度
  top_p: 0.9  # 聚焦核心内容
  stop_sequences: ["###END", "```END"]  # 提前终止标志
  cache:
    enabled: true
    cache_type: "persistent"  # 持久化缓存
    cache_path: ".claude_cache"
  skills:
    load_strategy: "lazy"  # 懒加载模式
    max_loaded: 8  # 同时加载技能≤8个
    priority_skills: ["PROJ-Core", "PROJ-Testing", "PROJ-Format"]

## Skill加载策略
load_mode: lazy
max_loaded_skills: 8
priority_skills:
  - 代码规范
  - 接口格式化
  - 错误处理
  - 文档生成
  - 代码审查
  - 重构优化
  
## 工具过滤
disabled_tools:
  - "web_search"  # 禁用非必要网络工具
  - "image_generator"  # 禁用与编码无关工具
  - "speech_to_text"  # 禁用语音工具