# -*- coding: UTF-8 -*-
"""
消息类

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-11-01
最后修改: 2025-11-01
"""

from enum import Enum
from abc import ABC, abstractmethod
from typing import Dict, Any


class MessageType(Enum):
    """消息类型"""
    TEXT = "text"


class Message(ABC):
    """消息基类"""

    def __init__(self, message_type: MessageType):
        self.message_type = message_type

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        pass
