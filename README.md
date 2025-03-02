# 阅读计划邮件提醒工具

这是一个简单的阅读计划邮件提醒工具，可以根据设定的起始页数和结束页数，计算每天应该阅读到的页数，并通过邮件发送提醒。

## 功能特点

- 根据开始日期和结束日期自动计算每日阅读进度
- 通过邮件发送每日阅读目标提醒
- 显示阅读进度百分比和剩余页数
- 完整的日志记录

## 使用方法

1. 首先配置 `config.py` 文件，设置阅读计划和邮件信息：
   ```python
   # 阅读计划配置
   READING_CONFIG = {
       "start_page": 917,             # 起始页
       "end_page": 1953,              # 结束页
       "start_date": "2025-03-02",    # 计划开始日期
       "end_date": "2025-12-31"       # 计划结束日期
   }

   # 邮件配置
   EMAIL_CONFIG = {
       "sender_email": "your_email@example.com",  # 发件邮箱
       "sender_auth_code": "your_auth_code",      # 邮箱SMTP授权码
       "receiver_email": "your_email@example.com", # 收件邮箱
       "smtp_server": "smtp.example.com",         # SMTP服务器
       "smtp_port": 465                           # SMTP端口
   }
   ```

2. 运行程序：
   ```
   python 邮件发送.py
   ```

## 安全提示

请注意保护您的邮箱SMTP授权码，避免将其硬编码在代码中或上传至公共代码仓库。
