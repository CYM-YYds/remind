import smtplib
import logging
from email.mime.text import MIMEText
from datetime import datetime, timedelta
import os
import sys
try:
    from config import READING_CONFIG
    from env_manager import get_email_config
    
    # 获取邮件配置
    EMAIL_CONFIG = get_email_config()
    if EMAIL_CONFIG is None:
        print("邮件配置加载失败，请检查环境变量")
        sys.exit(1)
except ImportError:
    print("配置文件不存在，请先创建config.py文件和设置环境变量")
    sys.exit(1)

# 配置日志 - 移除文件处理器，避免GitHub Actions环境中的权限问题
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()  # 只使用控制台输出
    ]
)

def send_email(subject, content):
    """
    发送邮件
    
    Args:
        subject: 邮件主题
        content: 邮件内容
    
    Returns:
        bool: 是否发送成功
    """
    msg = MIMEText(content, 'plain', 'utf-8')
    msg['Subject'] = subject
    msg['From'] = EMAIL_CONFIG["sender_email"]
    msg['To'] = EMAIL_CONFIG["receiver_email"]
    
    try:
        logging.info(f"尝试连接到 {EMAIL_CONFIG['smtp_server']}:{EMAIL_CONFIG['smtp_port']}")
        server = smtplib.SMTP_SSL(EMAIL_CONFIG["smtp_server"], EMAIL_CONFIG["smtp_port"])
        logging.info(f"连接成功，尝试登录: {EMAIL_CONFIG['sender_email']}")
        server.login(EMAIL_CONFIG["sender_email"], EMAIL_CONFIG["sender_auth_code"])
        logging.info("登录成功，发送邮件...")
        server.sendmail(EMAIL_CONFIG["sender_email"], 
                      [EMAIL_CONFIG["receiver_email"]], 
                      msg.as_string())
        server.quit()
        logging.info("邮件发送成功！")
        return True
    except Exception as e:
        logging.error(f"邮件发送失败: {e}")
        import traceback
        logging.error(traceback.format_exc())
        return False

def calculate_today_page():
    """
    计算当天应该读到的页数
    
    Returns:
        int: 当天目标页数，如果计划未开始或已结束则返回None
    """
    try:
        # 获取计划日期和当前日期
        plan_start = datetime.strptime(READING_CONFIG["start_date"], "%Y-%m-%d").date()
        plan_end = datetime.strptime(READING_CONFIG["end_date"], "%Y-%m-%d").date()
        today = datetime.now().date()
        
        logging.info(f"计划时间: {plan_start} 到 {plan_end}, 今天: {today}")
        
        # 检查计划状态
        if today < plan_start:
            logging.info("计划尚未开始")
            return None
        if today > plan_end:
            logging.info("计划已经结束")
            return READING_CONFIG["end_page"]
        
        # 计算已过去的天数
        days_passed = (today - plan_start).days
        total_days = (plan_end - plan_start).days + 1
        
        logging.info(f"已过天数: {days_passed}, 总天数: {total_days}")
        
        # 计算总页数和每日应读页数
        total_pages = READING_CONFIG["end_page"] - READING_CONFIG["start_page"]
        daily_pages = (total_pages // total_days) + (1 if total_pages % total_days else 0)
        
        logging.info(f"总页数: {total_pages}, 每日页数: {daily_pages}")
        
        # 计算当天目标页数
        target_page = READING_CONFIG["start_page"] + days_passed * daily_pages
        if target_page > READING_CONFIG["end_page"]:
            target_page = READING_CONFIG["end_page"]
        
        logging.info(f"计算出今日目标页数: {target_page}")
        return target_page
        
    except Exception as e:
        logging.error(f"计算目标页数时出错: {e}")
        import traceback
        logging.error(traceback.format_exc())
        return None

def get_progress_info(target_page):
    """
    生成进度信息
    
    Args:
        target_page: 当天目标页数
        
    Returns:
        str: 格式化的进度信息
    """
    total_pages = READING_CONFIG["end_page"] - READING_CONFIG["start_page"]
    completed_pages = target_page - READING_CONFIG["start_page"]
    percentage = (completed_pages / total_pages) * 100 if total_pages > 0 else 0
    
    remaining_pages = READING_CONFIG["end_page"] - target_page
    
    return (
        f"今日计划读到第 {target_page} 页，剩余 {remaining_pages} 页！\n"
        f"总进度：{percentage:.1f}% ({completed_pages}/{total_pages})"
    )

def main():
    """主程序入口"""
    logging.info("开始执行读书提醒程序")
    target_page = calculate_today_page()
    
    if target_page is not None and target_page >= READING_CONFIG["start_page"]:
        subject = f"【今日读书提醒】{datetime.now().date()}"
        content = get_progress_info(target_page)
        logging.info(f"准备发送邮件：{subject}")
        send_email(subject, content)
    else:
        logging.info("今日无需发送提醒")

if __name__ == "__main__":
    main()