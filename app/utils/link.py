# -*- coding: UTF-8 -*-
"""
链接处理

作者: 我的代码温柔如风
版本: v1.0.0
创建时间: 2025-10-29
最后修改: 2025-10-29
"""

import re
from typing import Dict


def extract_param_from_url(url: str) -> Dict[str, str]:
    """
    从URL中提取参数键值对

    Args:
        url: 待解析的URL字符串

    Returns:
        包含参数键值对的字典，值为字符串或整数。

    Examples:
        >>> extract_param_from_url("https://example.com/path?name=john&age=30")
        {'name': 'john', 'age': '30'}
    """

    param_dict = {}
    match = re.search(r'\?(.+)', url)
    if match:
        param_string = match.group(1)
        param_pairs = param_string.split('&')
        for pair in param_pairs:
            if '=' in pair:
                key, value = pair.split('=', 1)
                param_dict[key] = value

    return param_dict
