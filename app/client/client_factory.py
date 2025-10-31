#!/usr/bin/python
# -*- coding: UTF-8 -*-
"""
金山协作-机器人客户端

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-10-29
最后修改: 2025-10-29
"""


class RobotClientFactory:
    """机器人客户端工厂"""

    @staticmethod
    def create_wps_robot(webhook_url: str, secret: str = None, timeout: int = 30) -> WPSRobotClient:
        """创建金山协作机器人客户端"""
        return WPSRobotClient(webhook_url, secret, timeout)


class MessageBuilder:
    """消息构建工具类"""
    
    @staticmethod
    def create_text_notice_card(title: str, description: str, url: str = None, 
                               btn_text: str = None) -> TemplateCardMessage:
        """创建文本通知型模板卡片"""
        main_title = {
            "title": title,
            "desc": description
        }
        
        card_action = {"url": url} if url else None
        
        card = TemplateCardMessage(
            card_type=TemplateCardType.TEXT_NOTICE,
            main_title=main_title,
            card_action=card_action
        )
        
        return card
    
    @staticmethod
    def create_button_card(title: str, description: str, buttons: List[MessageButton]) -> TemplateCardMessage:
        """创建按钮交互型模板卡片"""
        main_title = {
            "title": title,
            "desc": description
        }
        
        # 将按钮转换为card格式
        card_buttons = []
        for btn in buttons:
            card_btn = {
                "text": btn.title,
                "style": btn.style.value
            }
            if btn.url:
                card_btn["url"] = btn.url
            card_buttons.append(card_btn)
        
        card = TemplateCardMessage(
            card_type=TemplateCardType.BUTTON_INTERACTION,
            main_title=main_title
        )
        
        # 添加按钮到horizontal_content_list（WPS API的特殊要求）
        card.horizontal_content_list = card_buttons
        
        return card
