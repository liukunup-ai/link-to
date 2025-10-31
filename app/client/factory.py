# -*- coding: UTF-8 -*-
"""
客户端工厂

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-11-01
最后修改: 2025-11-01
"""

from app.client.client import RobotClient


class RobotClientFactory:
    """机器人客户端简单工厂"""

    @staticmethod
    def create_robot_client(webhook_url: str, secret: str = None, timeout: int = 15) -> RobotClient:
        """创建机器人客户端"""
        # 检查 webhook URL 是否为空
        if not webhook_url:
            raise ValueError("webhook URL 不能为空!")

        # 根据 webhook URL 判断机器人类型
        if webhook_url.startswith("https://365.kdocs.cn/woa/api/v1/webhook/send"):
            # 金山协作
            from app.client.wps.client import WPSRobotClient
            return WPSRobotClient(webhook_url, secret, timeout)
        else:
            raise ValueError("不支持的机器人类型 或 无效的 webhook URL")
