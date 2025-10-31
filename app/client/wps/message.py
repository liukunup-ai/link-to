# -*- coding: UTF-8 -*-
"""
金山协作(WOA) 消息类

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-11-01
最后修改: 2025-11-01
"""

from typing import Dict, List, Tuple, Union, Any
from app.client.message import MessageType as BaseMessageType
from app.client.message import Message as BaseMessage


class MessageType(BaseMessageType):
    """消息类型"""
    TEXT = "text"
    MARKDOWN = "markdown"
    LINK = "link"
    CARD = "card"


class Message(BaseMessage):
    """消息基类"""

    def __init__(self, message_type: MessageType):
        super().__init__(message_type)


class TextMessage(Message):
    """文本消息"""

    def __init__(self, content: str, mentioned_list: List[Union[Dict[str, str], Tuple[str, ...]]] = None):
        super().__init__(MessageType.TEXT)
        self.content = content
        self.mentioned_list = mentioned_list or []

    def to_dict(self) -> Dict[str, Any]:
        data = {
            "msgtype": self.message_type.value,
            "text": {
                "content": self.content,
            }
        }

        # 将@人列表添加到末尾
        if self.mentioned_list:
            for user in self.mentioned_list:
                if isinstance(user, dict):
                    data["text"]["content"] += f" <at user_id=\"{user.get('id')}\">{user.get('name')}</at>"
                if isinstance(user, tuple):
                    data["text"]["content"] += f" <at user_id=\"{user[0]}\">{user[1]}</at>"

        return data


class MarkdownMessage(Message):
    """Markdown消息"""

    def __init__(self, content: str):
        super().__init__(MessageType.MARKDOWN)
        self.content = content

    def to_dict(self) -> Dict[str, Any]:
        data = {
            "msgtype": self.message_type.value,
            "markdown": {
                "text": self.content,
            }
        }

        return data


class LinkMessage(Message):
    """链接消息"""

    def __init__(self, title: str, content: str, message_url: str, btn_title: str):
        super().__init__(MessageType.LINK)
        self.title = title
        self.text = content
        self.message_url = message_url
        self.btn_title = btn_title

    def to_dict(self) -> Dict[str, Any]:
        return {
            "msgtype": self.message_type.value,
            "link": {
                "title": self.title,
                "text": self.text,
                "messageUrl": self.message_url,
                "btnTitle": self.btn_title,
            }
        }


class CardMessage(Message):
    """卡片消息"""
    
    def __init__(self, title: str, subtitle: str, markdown: str, i18n: Dict[str, Tuple[str, str, str]] = None):
        super().__init__(MessageType.CARD)
        self.title = title
        self.subtitle = subtitle
        self.markdown = markdown
        self.i18n = i18n or {}

    def to_dict(self) -> Dict[str, Any]:
        # 基础数据
        data = {
            "msgtype": self.message_type.value,
            "card": {
                "header": {
                    "title": {
                        "tag": "text",
                        "content": {
                            "type": "plainText",
                            "text": self.title,
                        }
                    },
                    "subtitle": {
                        "tag": "text",
                        "content": {
                            "type": "plainText",
                            "text": self.subtitle,
                        }
                    }
                },
                "elements": [
                    {
                        "tag": "text",
                        "content": {
                            "type": "markdown",
                            "text": self.markdown,
                        }
                    }
                ]
            }
        }
        # 多语言支持
        if not self.i18n:
            # zh-TW
            zhTW = self.i18n.get("zh-TW")
            if zhTW:
                data["card"]["i18n"]["zh-TW"]["header"]["title"]["content"]["text"] = zhTW[0]
                data["card"]["i18n"]["zh-TW"]["header"]["subtitle"]["content"]["text"] = zhTW[1]
                data["card"]["i18n"]["zh-TW"]["elements"][0]["content"]["text"] = zhTW[2]
            #  en-US
            enUS = self.i18n.get("en-US")
            if enUS:
                data["card"]["i18n"]["en-US"]["header"]["title"]["content"]["text"] = enUS[0]
                data["card"]["i18n"]["en-US"]["header"]["subtitle"]["content"]["text"] = enUS[1]
                data["card"]["i18n"]["en-US"]["elements"][0]["content"]["text"] = enUS[2]

        return data
