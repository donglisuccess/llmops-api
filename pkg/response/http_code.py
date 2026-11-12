#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 16:18
# @Author  : LENOVO
# @File    : http_code.py
# @Software: PyCharm
# @Project : llmops-api

"""
HTTP状态码
"""
from enum import Enum

class HttpCode(str, Enum):
    """HTTP状态码"""
    SUCCESS = "success" # 成功
    FAIL = "fail"  # 失败
    NOT_FOUND = "not_found" # 没有发现
    UNAUTHORIZED = "unauthorized"  # 未授权，就是没有登录信息
    FORBIDDEN = "forbidden"  # 没有权限，登录之后，没有权限
    VALIDATION_ERROR = "validation_error"  # 数据校验错误