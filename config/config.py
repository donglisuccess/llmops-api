#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 14:28
# @Author  : LENOVO
# @File    : config.py
# @Software: PyCharm
# @Project : llmops-api

"""
项目的配置
"""
import os
from .default_config import DEFAULT_CONFIG

# 获取环境变量的方法封装
def _get_env(key: str):
    return os.getenv(key, DEFAULT_CONFIG.get(key))

def _get_env_bool(key: str):
    value = _get_env(key)
    return value.lower() == "true" if value is not None else False

class Config():
    def __init__(self):
        # 关闭wtf的csrf保护
        self.WTF_CSRF_ENABLED = False

        # 数据库配置
        print("test", _get_env("SQLALCHEMY_DATABASE_URI"))
        self.SQLALCHEMY_DATABASE_URI = _get_env("SQLALCHEMY_DATABASE_URI")
        self.SQLALCHEMY_ECHO = _get_env("SQLALCHEMY_ECHO")
        self.SQLALCHEMY_ENGINE_OPTIONS = {
            "pool_size": int(_get_env("SQLALCHEMY_POOL_SIZE")),
            "pool_recycle": int(_get_env("SQLALCHEMY_POOL_RECYCLE"))
        }