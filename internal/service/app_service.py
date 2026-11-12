#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/11/3 10:57
# @Author  : LENOVO
# @File    : app_service.py
# @Software: PyCharm
# @Project : llmops-api

"""
处理app与数据库的服务
"""
import uuid
from injector import inject
from dataclasses import dataclass
from pkg.sqlalchemy import SQLAlchemy
from uuid import uuid4, UUID

from internal.model import App

@inject
@dataclass
class AppService:
    db: SQLAlchemy
    def create_app(self):
        with self.db.auto_commit():
            app = App(name="llmpos应用", account_id=uuid4(), icon="", description="这是关于llmops应用的描述")
            self.db.session.add(app)
        return app

    def get_app(self, id: UUID) -> App:
        app = self.db.session.query(App).get(id)
        return app

    def update_app(self, id: UUID) -> App:
        with self.db.auto_commit():
            app = self.db.session.query(App).get(id)
            app.name = "lenovo agent platform"
        return app

    def delete_app(self, id: UUID) -> App:
        with self.db.auto_commit():
            app = self.db.session.query(App).get(id)
            self.db.session.delete(app)
        return app