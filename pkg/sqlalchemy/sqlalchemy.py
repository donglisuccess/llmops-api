#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/11/3 14:14
# @Author  : LENOVO
# @File    : sqlalchemy.py
# @Software: PyCharm
# @Project : llmops-api

"""
重写sqlalchemy自动提交方法
"""
from contextlib import contextmanager
from flask_sqlalchemy import SQLAlchemy as _SQLAlchemy

class SQLAlchemy(_SQLAlchemy):
    """重写SQlAlchemy类"""
    @contextmanager
    def auto_commit(self):
        try:
            yield
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            return e
