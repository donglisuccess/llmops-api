#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/22 18:42
# @Author  : LENOVO
# @File    : router.py
# @Software: PyCharm
# @Project : llmops-api

from flask import Flask, Blueprint
from internal.handler import AppHandler
from injector import inject
"""
路由注册
"""
@inject
class Router:
    def __init__(self, app_handler: AppHandler):
        self.app_handler = app_handler
    """路由"""
    def register_router(self, app: Flask):
        """注册路由"""
        # 1、创建一个蓝图
        bp = Blueprint("llmops", __name__, url_prefix="")
        # 2、将url与对应的控制器方法做绑定
        # bp.add_url_rule("/ping", view_func=self.app_handler.ping, methods=["GET"])
        bp.add_url_rule("/apps/<uuid:app_id>/debug", view_func=self.app_handler.debug, methods=["POST"])
        # bp.add_url_rule("/application/add", view_func=self.app_handler.create_app, methods=["GET"])
        # bp.add_url_rule("/application/<uuid:id>", view_func=self.app_handler.get_app, methods=["GET"])
        # bp.add_url_rule("/application/update/<uuid:id>", view_func=self.app_handler.update_app, methods=["POST"])
        # bp.add_url_rule("/application/delete/<uuid:id>", view_func=self.app_handler.delete_app, methods=["POST"])
        # 3、在应用上去注册蓝图
        app.register_blueprint(bp)

