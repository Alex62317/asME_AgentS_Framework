#!/usr/bin/env python3
"""
将 _项目资料/_1项目资源/ 目录导入知识库
创建时间: {{create_time}}
"""

import sys
import hashlib
import json
import sqlite3
from datetime import datetime
from pathlib import Path

# 添加 backend 路径
sys.path.insert(0, str(Path(__file__).parent / "project_name" / "backend"))

from app.services.knowledge_importer import KnowledgeImporter, KnowledgeSource

# 源文档目录
SOURCE_DIR = Path("/Users/alex/*organization_name*/project/project_name/_项目资料/_1项目资源/")
KB_PATH = Path(__file__).parent / "data" / "knowledge" / "knowledge.sqlite3"

def get_file_checksum(filepath: Path) -> str:
    """计算文件SHA256"""
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def get_mime_type(ext: str) -> str:
    """根据扩展名获取MIME类型"""
    mime_map = {
        ".md": "text/markdown",
        ".txt": "text/plain",
        ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        ".xls": "application/vnd.ms-excel",
        ".pdf": "application/pdf",
        ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        ".doc": "application/msword",
    }
    return mime_map.get(ext.lower(), "application/octet-stream")

def import_organization_docs():
    """导入组织信息文档到知识库"""
    print(f"=== 导入组织信息文档 ===")
    print(f"源目录: {SOURCE_DIR}")
    print(f"知识库: {KB_PATH}")

    if not SOURCE_DIR.exists():
        print(f"错误: 源目录不存在!")
        return

    # 创建 KnowledgeImporter 实例
    importer = KnowledgeImporter(db_path=KB_PATH)

    # 定义组织信息库的 KnowledgeSource
    org_source = KnowledgeSource(
        name="",
        path=SOURCE_DIR,
        default_layer=2,  # public_policies_and_standards 层级
        access_scope="public_internal",
        source_kind="regulation",
        owner_user=None,
        is_temporary=False,
    )

    print(f"\n添加知识源: {org_source.name}")
    print(f"  类型: {org_source.source_kind}")
    print(f"  层级: Layer {org_source.default_layer}")
    print(f"  访问范围: {org_source.access_scope}")

    # 执行导入
    summary = importer.import_sources([org_source], notes="")

    print(f"\n=== 导入完成 ===")
    print(f"文档扫描: {summary.get('documents_seen', 0)}")
    print(f"文档入库: {summary.get('documents_upserted', 0)}")
    print(f"Chunks: {summary.get('chunks_upserted', 0)}")

    if summary.get('parse_status_counts'):
        print(f"\n解析状态统计:")
        for status, count in summary['parse_status_counts'].items():
            print(f"  {status}: {count}")

    if summary.get('layer_counts'):
        print(f"\n层级分布:")
        for layer, count in summary['layer_counts'].items():
            print(f"  {layer}: {count}")

    return summary

if __name__ == "__main__":
    import sys
    # 确保在正确的工作目录
    import os
    os.chdir(Path(__file__).parent)
    import_organization_docs()
