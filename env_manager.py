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

def load_auth_code():
    """加载邮箱授权码环境变量"""
    auth_code = os.getenv('SENDER_AUTH_CODE')
    
    if not auth_code:
        logging.error("缺少必要的环境变量: SENDER_AUTH_CODE")
        raise EnvironmentError("未找到SENDER_AUTH_CODE环境变量，请在GitHub Secrets中设置邮箱授权码")
    
    return auth_code

def get_email_config():
    """获取包含授权码的邮件配置"""
    try:
        from config import EMAIL_CONFIG
        
        auth_code = load_auth_code()
        
        # 复制配置并添加授权码
        complete_config = EMAIL_CONFIG.copy()
        complete_config["sender_auth_code"] = auth_code
        
        return complete_config
    except Exception as e:
        logging.error(f"获取邮件配置失败: {e}")
        raise
