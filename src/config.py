"""
配置模块

Author: Developer
Date: 2024-01-15
Description: 应用程序配置类定义
"""

import os
from typing import Optional
from dataclasses import dataclass


@dataclass
class AppConfig:
    """
    应用程序配置类
    
    Attributes:
        app_name: 应用名称
        debug: 是否开启调试模式
        log_level: 日志级别
    """
    app_name: str = "DocAnalysisSample"
    debug: bool = False
    log_level: str = "INFO"
    
    def __post_init__(self) -> None:
        """初始化后处理，从环境变量加载配置"""
        self.debug = os.getenv("DEBUG", "false").lower() == "true"
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
