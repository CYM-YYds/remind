import smtplib
import os
import sys
from email.mime.text import MIMEText
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# 测试配置
config = {
    "smtp_server": "smtp.whut.edu.cn",
    "smtp_port": 465,
    "sender_email": "322422@whut.edu.cn",
    "receiver_email": "322422@whut.edu.cn",
    "sender_auth_code": os.getenv('SENDER_AUTH_CODE')
}

def test_email():
    """测试邮件发送"""
    if not config["sender_auth_code"]:
        logging.error("未找到SENDER_AUTH_CODE环境变量")
        sys.exit(1)
        
    msg = MIMEText("这是一封测试邮件", 'plain', 'utf-8')
    msg['Subject'] = "GitHub Actions测试"
    msg['From'] = config["sender_email"]
    msg['To'] = config["receiver_email"]
    
    try:
        logging.info(f"连接到 {config['smtp_server']}:{config['smtp_port']}")
        server = smtplib.SMTP_SSL(config["smtp_server"], config["smtp_port"])
        logging.info("连接成功")
        
        logging.info(f"尝试登录: {config['sender_email']}")
        server.login(config["sender_email"], config["sender_auth_code"])
        logging.info("登录成功")
        
        logging.info("发送邮件...")
        server.sendmail(config["sender_email"], [config["receiver_email"]], msg.as_string())
        server.quit()
        logging.info("邮件发送成功！")
    except Exception as e:
        logging.error(f"错误: {str(e)}")
        import traceback
        logging.error(traceback.format_exc())
        sys.exit(1)

if __name__ == "__main__":
    test_email()
