#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 14:09
# @Author  : LENOVO
# @File    : app_schema.py
# @Software: PyCharm
# @Project : llmops-api

"""
请求体数据格式
"""
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired, Length

class CompletionsReq(FlaskForm):
    question = StringField("question",
            validators=[
                DataRequired(message="用户问题是必填的"),
                # Length(min=2, max=10, message="请输入字符长度在2到10之间")
            ]
    )
