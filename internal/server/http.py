#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/22 19:04
# @Author  : LENOVO
# @File    : http.py
# @Software: PyCharm
# @Project : llmops-api

"""
HTTP服务
"""
import os
from flask import Flask
from pkg.sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

from internal.router import Router
from config.config import Config
from internal.exception import CustomException
from pkg.response import json, Response, HttpCode
from internal.model import App


conf = Config()
class HTTP(Flask):
    def __init__(self, *args,router: Router, db: SQLAlchemy, migrate: Migrate ,**kwargs):
        print("__name__", __name__)
        super().__init__(__name__,*args, **kwargs)
        router.register_router(self)
        self.config.from_object(conf)
        db.init_app(self)
        migrate.init_app(self, db, directory="./internal/migration")
        # with self.app_context():
        #     _ = App()
        #     db.create_all()
        # 处理报错消息
        self.register_error_handler(Exception, self._register_error_handler)

    # 具体的处理报错的方法，方法名以_开头表示内部方法
    def _register_error_handler(self, error: Exception):
        # 1、如果是我们返回的报错，则直接返回
        if isinstance(error, CustomException):
            return json(
                Response(
                    code=error.code,
                    data=error.data if error.data is not None else {},
                    message=error.message
                ))
        else:
            if os.getenv("FLASK_ENV") == "development" or self.debug:
                raise error
            else:
                return json(Response(
                    code=HttpCode.FAIL,
                    data={},
                    message=str(error)
                ))
