# -*- coding: UTF-8 -*-
"""
客户端

作者: [您的姓名]
版本: v1.0.0
创建时间: 2024-01-01
最后修改: 2024-01-01
"""

from abc import ABC, abstractmethod

from typing import Dict, List, Any, Optional, Union
import json
import requests
from datetime import datetime
import hmac
import hashlib
import base64
from urllib.parse import urlparse


class RobotClient(ABC):
    """机器人基类"""
    
    def __init__(self, webhook_url: str, secret: str = None):
        self.webhook_url = webhook_url
        self.secret = secret

    @abstractmethod
    def send_message(self, message: Message) -> Dict[str, Any]:
        """发送消息"""
        pass
    
    def send_text(self, content: str, mentioned_list: List[str] = None) -> Dict[str, Any]:
        """发送文本消息"""
        message = TextMessage(content, mentioned_list)
        return self.send_message(message)
    
    def send_markdown(self, content: str) -> Dict[str, Any]:
        """发送Markdown消息"""
        message = MarkdownMessage(content)
        return self.send_message(message)
    
    def send_image(self, image_key: str) -> Dict[str, Any]:
        """发送图片消息"""
        message = ImageMessage(image_key)
        return self.send_message(message)
    
    def send_news(self, articles: List[NewsArticle]) -> Dict[str, Any]:
        """发送图文消息"""
        message = NewsMessage(articles)
        return self.send_message(message)
    
    @abstractmethod
    def _build_request_data(self, message: Message) -> Dict[str, Any]:
        """构建请求数据"""
        pass
    
    @abstractmethod
    def _sign_request(self, timestamp: int) -> str:
        """签名请求"""
        pass


class SendMessageError(Exception):
    """发送消息异常"""
    
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
        super().__init__(f"Send message failed: [{code}] {message}")
