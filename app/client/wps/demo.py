#!/usr/bin/python
# -*- coding: UTF-8 -*-
"""
金山协作(WOA) 群机器人使用示例

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-11-01
最后修改: 2025-11-01
"""

from app.client.factory import RobotClientFactory
from app.client.wps.message import TextMessage, MarkdownMessage, LinkMessage, CardMessage


def demo():
    """使用示例"""

    # 1. 创建机器人并获取 webhook 地址 和 签名校验的密钥
    webhook_url = "https://365.kdocs.cn/woa/api/v1/webhook/send?key=a3f9a662ae33d8af13e52b2a003d78c3"
    secret = "8hht7Ca43O8qti5V1HEYOTJ2PYrPNElFSf6gDYirzy"  # 如果没有设置签名校验，可以设置为 None 或 空字符串

    bot = RobotClientFactory.create_robot_client(webhook_url, secret)

    # 2. 测试连接
    if bot.test_connection():
        print("Connection test passed")
    else:
        print("Connection test failed")
        return

    try:
        # 3. 发送文本消息并附带@某人
        bot.send_text("Hello, World!", mentioned_list=[{"id": "10000", "name": "ZhangSan"}])
        # 或者
        text_msg = TextMessage("Hello, WOA!", mentioned_list=[{"id": "10001", "name": "LiSi"}])
        bot.send_message(text_msg)

        # 4. 发送Markdown消息
        markdown_content = """
## 项目状态报告
**时间**: 2025-01-01
**状态**: ✅ 正常
**详情**: 所有系统运行正常
        """
        markdown_msg = MarkdownMessage(markdown_content)
        bot.send_message(markdown_msg)

        # 5. 发送Link消息
        link_msg = LinkMessage(
            title="查看项目文档",
            text="点击链接查看最新的项目文档和资源",
            message_url="https://example.com/project-docs",
            pic_url="https://example.com/image.png"
        )
        bot.send_message(link_msg)
        
        # 6. 发送Card消息
        card_msg = CardMessage(title="标题", subtitle="副标题", markdown="**这是卡片消息的内容**")
        bot.send_message(card_msg)

        print("All messages sent successfully!")

    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    demo()
