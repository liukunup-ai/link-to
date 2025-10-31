# -*- coding: UTF-8 -*-
"""
金山协作(WOA) 群机器人

接口文档: https://365.kdocs.cn/woa/woa-open/pages/client/robot/custom-robot/

Webhook URL 样例
- https://365.kdocs.cn/woa/api/v1/webhook/send?key=xxx

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-11-01
最后修改: 2025-11-01
"""

import json
import time
import hashlib
import requests
from typing import Dict, Any
from app.client.client import RobotClient, SendMessageError
from app.client.wps.message import Message, TextMessage
from app.utils.link import extract_param_from_url


class WOARobotClient(RobotClient):
    """金山协作"""

    def __init__(self, webhook_url: str, secret: str = None, timeout: int = 60):
        super().__init__(webhook_url, secret)
        # 请求 - 超时时间
        self.timeout = timeout
        # 请求 - 会话
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "LinkTo/1.0.0",
        })

    def send_message(self, message: Message) -> Dict[str, Any]:
        """发送消息"""
        try:
            # 构建请求数据
            data = self._build_request_data(message)

            # 处理请求签名
            self._sign_request(data)

            # 发送`POST`请求
            response = self.session.post(
                url=self.webhook_url,
                json=data,
                timeout=self.timeout,
            )

            # 解析响应
            result = response.json()

            if response.status_code != 200:
                raise SendMessageError(
                    result.get("errcode", response.status_code),
                    result.get("errmsg", "http request failed")
                )

            if result.get("errcode") != 0:
                raise SendMessageError(
                    result.get("errcode"),
                    result.get("errmsg", "Unknown error")
                )

            return result

        except requests.exceptions.RequestException as e:
            raise SendMessageError(-1, f"Request failed: {str(e)}")
        except json.JSONDecodeError as e:
            raise SendMessageError(-1, f"Parse response failed: {str(e)}")

    def _build_request_data(self, message: Message) -> Dict[str, Any]:
        """构建请求数据"""
        # 直接由消息对象进行构建并返回字典
        return message.to_dict()

    def _sign_request(self, data: Dict[str, Any]) -> str:
        """生成签名"""
        # 检查密钥是否已设置
        if not self.secret:
            return ""

        # Content-Md5
        content_md5 = ""
        if data:
            content = json.dumps(data).encode("utf-8")
            content_md5 = hashlib.md5(content).hexdigest()

        # Content-Type
        content_type = "application/json"

        # DATE
        date_string = time.strftime("%a, %d %b %Y %H:%M:%S GMT", time.gmtime())

        # signature
        string_to_sign = f"{self.secret}{content_md5}{content_type}{date_string}"
        signature = hashlib.sha1(string_to_sign.encode("utf-8")).hexdigest()

        # 提取 key
        key = ""
        if self.webhook_url:
            param_dict = extract_param_from_url(self.webhook_url)
            key = param_dict.get("key")

        # Update
        self.session.headers.update({
            "Content-Md5": content_md5,
            "Content-Type": content_type,
            "DATE": date_string,
            "Authorization": f"{key}:{signature}"
        })

    def send_text(self, content: str, mentioned_list: list = None) -> Dict[str, Any]:
        """发送文本消息"""
        msg = TextMessage(content, mentioned_list=mentioned_list)
        return self.send_message(msg)

    def test_connection(self) -> bool:
        """测试连接"""
        try:
            # 发送一个简单的测试消息
            result = self.send_text("OK")
            return result.get("errcode") == 0
        except SendMessageError:
            return False
