#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/23 13:40
# @Author  : LENOVO
# @File    : app.py
# @Software: PyCharm
# @Project : llmops-api

"""
[在此填写文件描述]
"""
from injector import Injector, Module, Binder
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()
from internal.server.http import HTTP
from internal.router import Router
from internal.extension import db, migrate
from pkg.sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

class ExtensionModule(Module):
    def configure(self, binder: Binder):
        binder.bind(SQLAlchemy, to=db)
        binder.bind(Migrate, to=migrate)

injector = Injector([ExtensionModule])

app = HTTP( router=injector.get(Router),
            db=injector.get(SQLAlchemy),
            migrate=injector.get(Migrate))

if __name__ == '__main__':
    app.run(debug=True)
