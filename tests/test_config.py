#!/usr/bin/env python3
"""
项目框架 -- 配置一致性检查
验证各子项目的 .env 文件是否包含必需的配置项
用法: python tests/test_config.py
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.resolve()

# 各子项目的必需配置项（根据实际结构定义）
ENV_REQUIREMENTS = {
}

ENV_FILES = {
}


def parse_env(path: Path) -> dict:
    result = {}
    if not path.exists():
        return result
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, value = line.split("=", 1)
            result[key.strip()] = value.strip()
    return result


def main():
    print("=" * 60)
    print("项目框架 -- 配置一致性检查")
    print("=" * 60)

    all_ok = True
    for name, path in ENV_FILES.items():
        env = parse_env(path)
        if not env:
            print(f"  [WARN] {name}: .env 文件不存在")
            all_ok = False
            continue

        reqs = ENV_REQUIREMENTS.get(name, {"required": [], "warn_if_true": []})
        missing = [k for k in reqs["required"] if k not in env]
        if missing:
            print(f"  [WARN] {name}: 缺少必需配置 {missing}")
            all_ok = False
        else:
            warns = []
            for k in reqs["warn_if_true"]:
                val = env.get(k, "")
                if val.lower() in ("true", "1", "yes"):
                    warns.append(f"{k}={val}")
            if warns:
                print(f"  [WARN] {name}: {' '.join(warns)} (生产环境应关闭)")
                all_ok = False
            else:
                print(f"  [OK] {name}: 基础配置正常")

    print("=" * 60)
    if all_ok:
        print("所有子项目配置检查通过")
        return 0
    else:
        print("部分子项目配置存在问题，请检查 .env 文件")
        return 1


if __name__ == "__main__":
    sys.exit(main())
