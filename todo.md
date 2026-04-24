---
task_id: "LOGIN-001"
goal: "实现用户登录接口（含手机号+验证码方式）"
owner: "AI-Agent-Claude-3.5"
priority: "P0"
deadline: "2026-04-20T18:00:00Z"
branch: "feature/login-api"
pr_link: ""
status: "executing"
related_docs:
  - path: "docs/api/login.md"
    summary: "登录接口需支持手机号+验证码，返回JWT令牌"
  - path: "tests/mock/user_db.py"
    summary: "模拟用户数据库的用户表结构（含phone/code字段）"
dependencies: ["USER-002"]
---

## 任务清单（Task List）
1. [x] **主任务1：分析需求与依赖**  
   - [x] 1.1 读取[[docs/api/login.md]]，提取核心参数  
   - [x] 1.2 检查[[tests/mock/user_db.py]]的用户表结构  
   - [x] 1.3 确认依赖任务USER-002已完成（PR：xxx）  

2. [🔄] **主任务2：编写登录接口代码**  
   - [ ] 2.1 基于FastAPI创建`/api/login`路由（POST）  
   - [ ] 2.2 添加Pydantic参数校验（手机号11位、验证码6位）  
   - [ ] 2.3 调用user_db验证手机号+验证码  

3. [ ] **主任务3：编写单元测试**  
   - [ ] 3.1 测试“正确验证码”场景  
   - [ ] 3.2 测试“错误验证码”场景  
   - [ ] 3.3 测试“手机号未注册”场景  

4. [ ] **主任务4：验证与部署**  
   - [ ] 4.1 运行pytest确保覆盖率≥90%  
   - [ ] 4.2 提交代码到feature/login-api分支  
   - [ ] 4.3 手动测试Postman用例（[[postman/login-collection.json]]）  

## 验证规则（Validation Rules）
> [!NOTE] 主任务2验收条件：  
> - 返回JSON含`token`（字符串）和`expire`（整数，秒）；  
> - 用Pydantic校验参数，不存明文验证码；  
> - Pylint得分≥9.0。  

> [!NOTE] 主任务3验收条件：  
> - 覆盖3种场景，用parametrize数据驱动；  
> - 失败输出明确错误信息（如“验证码错误”）。  

## 更新日志（Change Log）
- [2026-04-13T14:00:00Z] 初始化：创建任务清单，标记主任务1为完成  
- [2026-04-13T15:10:00Z] 执行：开始主任务2.1（创建FastAPI路由）  
- [2026-04-13T15:25:00Z] 阻塞：主任务2.2遇Pydantic版本问题，等待升级  
- [2026-04-13T16:00:00Z] 恢复：依赖升级完成，继续执行2.2（添加参数校验）  
- [2026-04-13T17:00:00Z] 完成：主任务2.2（添加参数校验）  