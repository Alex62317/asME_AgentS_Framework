## memory/debugging.md存调试经验、memory/architecture.md存架构决策）。主文件MEMORY.md仅保留核心摘要（如近期关键教训、高频偏好），详细内容由Agent按需动态读取（而非一次性加载）

## memory/debugging.md存调试经验
## memory/architecture.md存架构决策

## 结合Harness的智能加载规则：现代Agent Harness（如Cursor、OpenClaw）支持基于文件路径Globs或任务类型的规则匹配——例如，当处理前端问题时，仅加载memory/frontend.md；当排查Bug时，加载memory/debugging.md。这种“按需供给”进一步减少了无效Token的占用，提升了效率。

项目基本架构信息：
controlWEB-main是项目的核心源码目录，包含项目的所有主要功能模块
memOAsuperman-main是项目的子项目目录，包含子项目的所有功能模块
officeWorkDoc-main是项目的子项目目录，包含子项目的所有功能模块
文件目录名称为sub-*的文件夹是子项目目录
文件目录名称为source-*的文件夹是参考项目目录
文件目录/tests/是项目自动化测试相关功能存储位置
文件目录/tools/是项目自建工具存储位置，/tools/scripts目录是项目自建工具型脚本存储位置

母项目路径：/Users/alex/*organization_name*/project/project_name
其他sub-开头的文件夹为平行的子项目

运行环境需要参考 ENVIRONMENT.md

用户体验为中心的UX设计理念！
