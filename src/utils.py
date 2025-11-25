"""
工具函数模块

Author: Developer
Date: 2024-01-15
Description: 提供通用的工具函数
"""

from typing import Any, Optional


def format_output(data: dict) -> str:
    """
    格式化输出数据
    
    Args:
        data: 要格式化的数据字典
        
    Returns:
        str: 格式化后的字符串
    """
    return f"Result: {data}"


def validate_input(value: Optional[str]) -> bool:
    """
    验证输入值是否有效
    
    Args:
        value: 待验证的字符串
        
    Returns:
        bool: 有效返回True，否则返回False
    """
    if value is None or len(value) == 0:
        return False
    return True


def calculate_score(items: list) -> float:
    """计算评分"""
    if not items:
        return 0.0
    return sum(items) / len(items)
