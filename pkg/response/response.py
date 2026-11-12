#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 16:25
# @Author  : LENOVO
# @File    : response.py
# @Software: PyCharm
# @Project : llmops-api

"""
响应接口封装
"""
from email import message

# 第三方库
from pkg.response import HttpCode
from typing import Any
from dataclasses import dataclass
from flask import jsonify


@dataclass
class Response:
    """响应数据格式"""
    code: HttpCode = HttpCode.SUCCESS
    data: Any = None
    message: str = ""


def json(data: Response = None):
    """json化数据"""
    return jsonify(data), 200

def success_json(data: Any = None):
    """成功的响应"""
    return json({"code":HttpCode.SUCCESS, "data":data, "message":""})

def fail_json(data: Any = None):
    """失败的响应"""
    return json({"code":HttpCode.FAIL, "data":data, "message":""})

def valid_json(data: Any = None):
    first_key = next(iter(data))
    if first_key:
        msg = data.get(first_key)[0]
    else:
        msg = ""
    print("first_key:", first_key)
    """数据校验响应"""
    return json({"code":HttpCode.VALIDATION_ERROR, "data":data, "message":msg})

def message(code: HttpCode, message: str = ""):
    """只返回消息，不返回数据"""
    return json({"code":code, "data":{}, "message":message})

def success_message(msg: str):
    """只返回成功消息"""
    return message(code=HttpCode.SUCCESS, message=msg)

def fail_message(msg: str):
    """只返回失败消息"""
    return message(code=HttpCode.FAIL, message=msg)

def not_found_message(msg: str):
    """不存在资源的消息"""
    return message(code=HttpCode.NOT_FOUND, message=msg)

def unauthorized_message(msg: str):
    """没有登录的消息"""
    return message(code=HttpCode.UNAUTHORIZED, message=msg)

def forbidden_message(msg: str):
    """未授权消息"""
    return message(code=HttpCode.FORBIDDEN, message=msg)

