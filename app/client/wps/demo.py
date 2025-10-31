#!/usr/bin/python
# -*- coding: UTF-8 -*-
"""
金山协作-机器人客户端-使用示例

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-10-29
最后修改: 2025-10-29
"""


def demo():
    """使用示例"""
    
    # 1. 创建机器人客户端
    webhook_url = "https://bot-platform.woa.com/v1/openapi/webhook/your-webhook-token"
    secret = "your-secret"
    
    robot = RobotClientFactory.create_wps_robot(webhook_url, secret)
    
    # 2. 测试连接
    if robot.test_connection():
        print("Connection test passed")
    else:
        print("Connection test failed")
        return
    
    try:
        # 3. 发送文本消息
        robot.send_text("Hello, World!", mentioned_list=["@all"])
        
        # 4. 发送Markdown消息
        markdown_content = """
## 项目状态报告
**时间**: 2024-01-01  
**状态**: ✅ 正常  
**详情**: 所有系统运行正常
        """
        robot.send_markdown(markdown_content)
        
        # 5. 发送带按钮的文本消息
        text_msg = TextMessage("请确认操作:")
        text_msg.add_button(MessageButton("同意", "https://example.com/agree", ButtonStyle.PRIMARY))
        text_msg.add_button(MessageButton("拒绝", "https://example.com/reject", ButtonStyle.DANGER))
        robot.send_message(text_msg)
        
        # 6. 发送图文消息
        articles = [
            NewsArticle("最新公告", "https://example.com/news/1", "这是一个重要公告", "https://example.com/image.jpg"),
            NewsArticle("技术分享", "https://example.com/news/2", "技术文章分享", "https://example.com/image2.jpg")
        ]
        robot.send_news(articles)
        
        # 7. 发送模板卡片消息
        card = MessageBuilder.create_text_notice_card(
            title="任务完成通知",
            description="您的数据处理任务已完成",
            url="https://example.com/task/123",
            btn_text="查看详情"
        )
        robot.send_message(card)
        
        print("All messages sent successfully!")
        
    except SendMessageError as e:
        print(f"Send message failed: {e}")
    
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    demo()
