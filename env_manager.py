import os
import sys
import logging

def load_env_vars():
    """加载环境变量"""
    # 检查必要的环境变量
    required_vars = [
        'SMTP_SERVER', 'SMTP_PORT', 
        'SENDER_EMAIL', 'SENDER_AUTH_CODE', 
        'RECEIVER_EMAIL'
    ]
    
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        logging.error(f"缺少必要的环境变量: {', '.join(missing_vars)}")
        logging.info("请在GitHub Secrets中设置所需的环境变量")
        return False
    
    return True

def get_email_config():
    """获取邮件配置"""
    if not load_env_vars():
        return None
        
    return {
        "smtp_server": os.getenv("SMTP_SERVER"),
        "smtp_port": int(os.getenv("SMTP_PORT")),
        "sender_email": os.getenv("SENDER_EMAIL"),
        "sender_auth_code": os.getenv("SENDER_AUTH_CODE"),
        "receiver_email": os.getenv("RECEIVER_EMAIL")
    }
