#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/11/2 19:11
# @Author  : LENOVO
# @File    : app.py
# @Software: PyCharm
# @Project : llmops-api

"""
app应用表结构
"""
import uuid
from datetime import datetime
from sqlalchemy import (Column,
                        UUID,
                        String,
                        Text,
                        DateTime,
                        PrimaryKeyConstraint,
                        Index)

from internal.extension import db

class App(db.Model):
    """AI 应用基础模型类"""
    __tablename__ = "app"
    __table_args__ = (
        PrimaryKeyConstraint("id", name="pk_app_id"),
        Index("idx_app_account_id", "account_id")
    )

    # id 类型是uuid，默认值是uuid，并且不为空
    id=Column(UUID, default=uuid.uuid4, nullable=False)
    # accountId
    account_id=Column(UUID, nullable=False)
    # name
    name=Column(String(255), default="", nullable=False)
    # icon
    icon=Column(String(255), default="", nullable=False)
    # description
    description=Column(Text, default="", nullable=False)
    # status
    status=Column(String(50), server_default="", nullable=False)
    # update_at
    update_at=Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    # create_at
    create_at=Column(DateTime, default=datetime.now, nullable=False)