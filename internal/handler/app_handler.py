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
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_message_histories import FileChatMessageHistory

@inject
@dataclass
class AppHandler:
    app_service: AppService
    """应用控制器"""
    def ping(self):
        raise FailException(message="请求失败了")
    # 1、无历史记忆能力的接口
    # def debug(self, app_id: UUID):
    #     print("app_id:", app_id)
    #     # 1 获取请求参数query
    #     req = CompletionsReq()
    #     if not req.validate():
    #         return valid_json(req.errors)
    #     query = request.json.get("question")
    #
    #     parser = StrOutputParser()
    #     template = ChatPromptTemplate.from_messages([
    #         ("system", "你是一个有用的AI助手。"),
    #         ("human", "请问：{query}")
    #     ])
    #     llm = ChatOpenAI(
    #         model="deepseek-flash",
    #         openai_api_key=os.getenv("DEEPSEEK_API_KEY"),
    #         openai_api_base=os.getenv("DEEPSEEK_BASE_URL")
    #     )
    #     chain = template | llm | parser
    #     resp = chain.invoke({
    #         "query": query,
    #     })
    #     return success_json({"content": resp})

    # 2、有历史记忆能力的接口
    def debug(self, app_id: UUID):
        print("app_id:", app_id)
        # 1 获取请求参数query
        req = CompletionsReq()
        if not req.validate():
            return valid_json(req.errors)
        query = request.json.get("question")
        # 1、创建提示词模板
        template = ChatPromptTemplate.from_messages([
            ("system", "你是一个AI助手,可以准确无误的回答用户提出的问题。"),
            MessagesPlaceholder("history"),
            ("human", "{query}")
        ])

        # 2、创建llm
        llm = ChatOpenAI(
            model="deepseek-flash",
            openai_api_key=os.getenv("DEEPSEEK_API_KEY"),
            openai_api_base=os.getenv("DEEPSEEK_BASE_URL")
        )

        # 3、创建链
        chain = template | llm | StrOutputParser()

        # 4、缓存
        store = {}

        def get_session_history(session_id: str) -> BaseChatMessageHistory:
            if session_id not in store:
                store[session_id] = FileChatMessageHistory(f"../storage/session/{session_id}.txt")
            return store[session_id]

        # 5、引用RunnableWithMessageHistory
        chain_with_memory = RunnableWithMessageHistory(
            chain,
            get_session_history,
            input_messages_key="query",
            history_messages_key="history"
        )
        resp = chain_with_memory.invoke({"query": query}, config={"session_id": app_id})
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