# asMe_AgentS 项目管理 Skills 索引

> 版本: 0.0.1 | 创建日期: 20260408 | 来源: asMe_AgentS项目框架目录结构梳理

## 概述

本索引汇总了从 asMe_AgentS 项目框架目录结构中梳理出的全部项目管理 Skills。每个 Skill 遵循统一的四部分结构（流程/规则/强制/禁止），并定义了三属性（名称/标识符/触发条件）。

## Skills 清单

| # | 标识符 | 名称 | 触发条件 | 来源文件 |
|---|--------|------|---------|---------|
| 1 | PROJ-ArchMgmt | 项目架构管理师 | 规划项目目录结构、拆分功能模块、定义系统架构 | _readme.md |
| 2 | PROJ-AgentCollab | 智能体协作协调师 | 定义智能体角色、分配智能体任务、协调多智能体协作 | AGENTS.md |
| 3 | PROJ-EnvConfig | 环境配置管理师 | 创建/配置开发环境、管理依赖、排查环境问题 | ENVIRONMENT.md |
| 4 | PROJ-PromptEng | 提示词工程师 | 编写/优化提示词、管理AGENTS.md/CLAUDE.md/rules/skills | CLAUDE.md, promptsEngine.md |
| 5 | PROJ-TechSelect | 技术选型决策师 | 评估开源方案、选择技术栈、对比框架优劣 | agentS软件开发资源说明书.md |
| 6 | PROJ-DevStandard | 开发规范执行师 | 编写代码、审查代码质量、执行编码规范 | 通用规则.md, AGENTS.md |
| 7 | PROJ-ResourceSvc | 资源服务管理师 | 接入在线API服务、管理API密钥、配置外部服务 | onlineScrviceSource.md |
| 8 | PROJ-IterMgmt | 迭代版本管理师 | 记录项目变更、管理版本迭代、追踪功能演进 | _迭代概要.txt, promptsEngine.md |
| 9 | PROJ-MultiAgentDesign | 多智能体系统设计师 | 设计多智能体协作系统、定义智能体规则、构建业务流 | 补充说明.md |
| 10 | PROJ-CICDOps | CI/CD运维工程师 | 构建CI/CD流水线、管理大模型下载、自动化部署 | AGENTS.md, _readme.md |
| 11 | PROJ-KnowledgeMgmt | 知识库管理师 | 设计知识库架构、管理知识层级、处理文档解析入库 | promptsEngine.md, onlineScrviceSource.md |

## Skills 分类

### 核心开发类
- PROJ-架构管理: 项目结构与模块划分
- PROJ-开发规范: 编码质量与标准执行
- PROJ-技术选型: 技术方案评估与决策

### 智能体类
- PROJ-智能体协作: 角色定义与任务协调
- PROJ-多智能体设计: 系统设计与业务流构建

### 运维部署类
- PROJ-环境配置: 开发环境与依赖管理
- PROJ-CICD运维: 持续集成与自动化部署

### 知识管理类
- PROJ-知识库管理: 知识分层与文档入库
- PROJ-资源服务: 在线API与密钥管理

### 工程管理类
- PROJ-提示词工程: 提示词与规则配置
- PROJ-迭代管理: 版本追踪与经验沉淀

## 使用方式

1. 根据当前任务类型，查找对应的 Skill 标识符
2. 阅读该 Skill 的流程、规则、强制、禁止四部分
3. 按照流程执行，遵循规则和强制约束，避免禁止操作
4. 执行完成后，将新经验沉淀回对应 Skill 文件

## Skill 结构说明

每个 Skill 文件遵循以下统一结构：

```markdown
# PROJ-[标识符]

> 版本: 0.0.x | 创建日期: YYYYMMDD | 来源: [原始文件]

## 智能体属性
- 智能体名称: [中文名称]
- 智能体标识符: PROJ-[标识符]
- 触发条件: [何时使用]

## 流程    -- 执行步骤和顺序
## 规则    -- 必须遵循的规范
## 强制    -- 不可违反的约束
## 禁止    -- 绝对不允许的操作
## 参考来源 -- 原始文档引用
```

## 更新记录

| 日期 | 版本 | 更新内容 |
|------|------|----------|
| 20260408 | 0.0.1 | 初始版本，从项目目录结构梳理生成11个Skills |
