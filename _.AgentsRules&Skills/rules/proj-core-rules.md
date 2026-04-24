---
alwaysApply: false
description: 分析问题寻找根因时使用
---
# 项目核心规则
本项目采用[多层级*多维度]的多Agent架构，sub-Agent负责不同的功能模块。
按层级：这个架构下的trae属于总调度Agent，负责协调和管理其他sub-Agent的工作。
按维度：按照专业领域给sub-Agent分类，划分需求、功能、数据、基础设施等维度。
按功能模块：每个功能模块的sub-Agent负责处理该模块的业务逻辑。

Orchestrator=trae=总调度Agent
fun-Agent=每个功能模块的担当Agent，主要负责功能模块的记忆体和状态管理。
sub-Agent=不同角色的Agent：需求Agent=处理需求的Agent、功能Agent=处理功能的Agent、数据Agent=处理数据的Agent、基础设施Agent=处理基础设施的Agent，重视技能和专业领域。
