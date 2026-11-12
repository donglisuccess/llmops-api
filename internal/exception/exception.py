#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/28 14:05
# @Author  : LENOVO
# @File    : exception.py
# @Software: PyCharm
# @Project : llmops-api

"""
错误类
"""
from pkg.response import HttpCode
from typing import Any

# 基础报错消息体
class CustomException(Exception):
    code:HttpCode = HttpCode.FAIL
    data: Any = None
    message: str = None

    def __init__(self, data: Any = None, message: str = None):
        super().__init__()
        self.data = data
        self.message = message

# fail消息体
class FailException(CustomException):
    pass

# not-found消息体
class NotFoundException(CustomException):
    code = HttpCode.NOT_FOUND
    pass

# 没有授权消息体
class UnauthorizedException(CustomException):
    code = HttpCode.UNAUTHORIZED
    pass

# 没有权限消息体
class ForbiddenException(CustomException):
    code = HttpCode.FORBIDDEN
    pass