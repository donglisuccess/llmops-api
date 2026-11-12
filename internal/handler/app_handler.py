#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/10/22 18:41
# @Author  : LENOVO
# @File    : app_handler.py
# @Software: PyCharm
# @Project : llmops-api
# 导入内部包
import os
import uuid

# 导入第三方引用包
from flask import request
from dataclasses import dataclass
from injector import inject
from uuid import UUID


# 导入本地模块
from internal.schema import CompletionsReq
from pkg.response import valid_json, success_json, success_message
from internal.exception import FailException
from internal.service import AppService
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

@inject
@dataclass
class AppHandler:
    app_service: AppService
    """应用控制器"""
    def ping(self):
        raise FailException(message="请求失败了")

    def debug(self, app_id: UUID):
        print("app_id:", app_id)
        # 1 获取请求参数query
        req = CompletionsReq()
        if not req.validate():
            return valid_json(req.errors)
        query = request.json.get("question")

        parser = StrOutputParser()
        template = ChatPromptTemplate.from_messages([
            ("system", "你是一个有用的AI助手。"),
            ("human", "请问：{query}")
        ])
        llm = ChatOpenAI(
            model="GLM-5.3-flash",
            openai_api_key=os.getenv("ZHIPU_API_KEY"),
            openai_api_base=os.getenv("ZHIPU_API_BASE_URL")
        )
        chain = template | llm | parser
        resp = chain.invoke({
            "query": query,
        })
        return success_json({"content": resp})

    def create_app(self):
        app = self.app_service.create_app()
        print("走到这里了")
        return success_message(msg=f"应用创建成功，id为{app.id}")

    def get_app(self, id: uuid.UUID):
        app = self.app_service.get_app(id=id)
        return success_message(msg=f"应用创建查询成功，应用名称为{app.name}")

    def update_app(self, id: uuid.UUID):
        app = self.app_service.update_app(id=id)
        return success_message(msg=f"应用名称修改成功，应用名称为{app.name}")

    def delete_app(self, id: uuid.UUID):
        app = self.app_service.delete_app(id=id)
        return success_message(msg=f"应用删除成功，被删除的应用名称为{app.name}")