# -*- coding: UTF-8 -*-
"""
消息类

作者: [您的姓名]
版本: v1.0.0
创建时间: 2024-01-01
最后修改: 2024-01-01
"""

from enum import Enum


class MessageType(Enum):
    """消息类型"""
    TEXT = "text"
    MARKDOWN = "markdown"
    IMAGE = "image"
    NEWS = "news"
    FILE = "file"
    TEMPLATE_CARD = "template_card"


class ButtonStyle(Enum):
    """按钮样式"""
    PRIMARY = "primary"
    DEFAULT = "default"
    DANGER = "danger"


class TemplateCardType(Enum):
    """模板卡片类型"""
    TEXT_NOTICE = "text_notice"
    NEWS_NOTICE = "news_notice"
    BUTTON_INTERACTION = "button_interaction"
    VOTE_INTERACTION = "vote_interaction"
    COLLECT_INTERACTION = "collect_interaction"


class MessageButton:
    """消息按钮"""
    
    def __init__(self, title: str, url: str = None, style: ButtonStyle = ButtonStyle.DEFAULT):
        self.title = title
        self.url = url
        self.style = style
    
    def to_dict(self) -> Dict[str, Any]:
        result = {
            "text": self.title,
            "style": self.style.value
        }
        if self.url:
            result["url"] = self.url
        return result


class Message:
    """消息基类"""

    def __init__(self, msg_type: MessageType):
        self.msg_type = msg_type
        self.buttons: List[MessageButton] = []

    def add_button(self, button: MessageButton) -> 'Message':
        """添加按钮"""
        self.buttons.append(button)
        return self

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        pass


class TextMessage(Message):
    """文本消息"""
    
    def __init__(self, content: str, mentioned_list: List[str] = None):
        super().__init__(MessageType.TEXT)
        self.content = content
        self.mentioned_list = mentioned_list or []
    
    def to_dict(self) -> Dict[str, Any]:
        data = {
            "msgtype": self.msg_type.value,
            "text": {
                "content": self.content
            }
        }
        
        if self.mentioned_list:
            data["content"]["mentioned_list"] = self.mentioned_list
        
        if self.buttons:
            data["content"]["buttons"] = [btn.to_dict() for btn in self.buttons]
        
        return data


class MarkdownMessage(Message):
    """Markdown消息"""
    
    def __init__(self, content: str):
        super().__init__(MessageType.MARKDOWN)
        self.content = content
    
    def to_dict(self) -> Dict[str, Any]:
        data = {
            "msg_type": self.msg_type.value,
            "content": {
                "text": self.content
            }
        }
        
        if self.buttons:
            data["content"]["buttons"] = [btn.to_dict() for btn in self.buttons]
        
        return data


class ImageMessage(Message):
    """图片消息"""
    
    def __init__(self, image_key: str):
        super().__init__(MessageType.IMAGE)
        self.image_key = image_key
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "msg_type": self.msg_type.value,
            "content": {
                "image_key": self.image_key
            }
        }


class NewsArticle:
    """图文消息文章"""
    
    def __init__(self, title: str, url: str, description: str = None, picurl: str = None):
        self.title = title
        self.url = url
        self.description = description
        self.picurl = picurl
    
    def to_dict(self) -> Dict[str, Any]:
        data = {
            "title": self.title,
            "url": self.url
        }
        
        if self.description:
            data["description"] = self.description
        if self.picurl:
            data["picurl"] = self.picurl
        
        return data


class NewsMessage(Message):
    """图文消息"""
    
    def __init__(self, articles: List[NewsArticle]):
        super().__init__(MessageType.NEWS)
        self.articles = articles
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "msg_type": self.msg_type.value,
            "content": {
                "articles": [article.to_dict() for article in self.articles]
            }
        }


class TemplateCardMessage(Message):
    """模板卡片消息"""
    
    def __init__(self, card_type: TemplateCardType, source: Dict[str, Any] = None,
                 main_title: Dict[str, Any] = None, quote_area: Dict[str, Any] = None,
                 sub_title_text: str = None, horizontal_content_list: List[Dict] = None,
                 jump_list: List[Dict] = None, card_action: Dict[str, Any] = None):
        super().__init__(MessageType.TEMPLATE_CARD)
        self.card_type = card_type
        self.source = source
        self.main_title = main_title
        self.quote_area = quote_area
        self.sub_title_text = sub_title_text
        self.horizontal_content_list = horizontal_content_list or []
        self.jump_list = jump_list or []
        self.card_action = card_action
    
    def to_dict(self) -> Dict[str, Any]:
        data = {
            "msg_type": self.msg_type.value,
            "content": {
                "template_card": {
                    "card_type": self.card_type.value
                }
            }
        }
        
        card_data = data["content"]["template_card"]
        
        if self.source:
            card_data["source"] = self.source
        if self.main_title:
            card_data["main_title"] = self.main_title
        if self.quote_area:
            card_data["quote_area"] = self.quote_area
        if self.sub_title_text:
            card_data["sub_title_text"] = self.sub_title_text
        if self.horizontal_content_list:
            card_data["horizontal_content_list"] = self.horizontal_content_list
        if self.jump_list:
            card_data["jump_list"] = self.jump_list
        if self.card_action:
            card_data["card_action"] = self.card_action
        
        return data
