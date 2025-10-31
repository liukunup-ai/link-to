# -*- coding: UTF-8 -*-
"""
客户端

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-11-01
最后修改: 2025-11-01
"""

from typing import Dict, Any
from abc import ABC, abstractmethod
from app.client.message import Message


class RobotClient(ABC):
    """机器人客户端基类"""

    def __init__(self, webhook_url: str, secret: str = None):
        self.webhook_url = webhook_url
        self.secret = secret

    @abstractmethod
    def send_message(self, message: Message) -> Dict[str, Any]:
        """发送消息"""
        pass
    
    @abstractmethod
    def _build_request_data(self, message: Message) -> Dict[str, Any]:
        """构建请求数据"""
        pass

    @abstractmethod
    def _sign_request(self, data: Dict[str, Any]) -> str:
        """签名请求"""
        pass


class SendMessageError(Exception):
    """发送消息异常"""
    
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
        super().__init__(f"Send message failed: {message}, code: {code}")
