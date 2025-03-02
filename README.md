# 阅读计划邮件提醒工具

这是一个基于GitHub Actions的自动阅读计划邮件提醒工具，可以根据设定的阅读计划，计算每天应该阅读到的页数，并通过邮件发送提醒。

## 项目文件结构与功能

### 核心文件说明

- **email_sender.py**: 主程序文件，负责计算当天阅读进度并发送邮件提醒
- **config.py**: 包含阅读计划配置和基本邮件设置信息
- **env_manager.py**: 管理环境变量，主要用于安全获取邮箱授权码
- **.github/workflows/daily-reminder.yml**: GitHub Actions工作流配置文件，设置自动执行任务


## 代码逻辑说明

1. **配置信息管理**：
   - `config.py` 存储静态配置信息（阅读计划、邮箱地址等）
   - 敏感信息（邮箱授权码）通过 GitHub Secrets 安全存储

2. **环境变量处理**：
   - `env_manager.py` 负责从环境变量获取邮箱授权码
   - 将授权码与其他配置信息合并，提供完整的邮件配置

3. **阅读进度计算**：
   - 根据开始日期、结束日期、起始页和结束页
   - 计算总阅读天数和每日应读页数
   - 根据当前日期计算今日目标页数

4. **邮件提醒功能**：
   - 生成包含当前进度的提醒内容
   - 使用SMTP协议发送邮件

5. **自动执行机制**：
   - 通过GitHub Actions按计划自动运行
   - 支持手动触发执行

## 配置方法

1. **修改阅读计划**：
   编辑 `config.py` 文件中的 `READING_CONFIG` 部分：
   ```python
   READING_CONFIG = {
       "start_date": "2025-03-02",  # 开始日期
       "end_date": "2025-12-31",    # 结束日期
       "start_page": 917,           # 起始页码
       "end_page": 1850             # 结束页码
   }
   ```

2. **设置邮箱信息**：
   编辑 `config.py` 文件中的 `EMAIL_CONFIG` 部分：
   ```python
   EMAIL_CONFIG = {
       "smtp_server": "smtp.whut.edu.cn",       # SMTP服务器
       "smtp_port": 465,                        # SMTP端口
       "sender_email": "your_email@whut.edu.cn",    # 发件邮箱
       "receiver_email": "your_email@whut.edu.cn",  # 收件邮箱
   }
   ```

3. **设置邮箱授权码**：
   - 在GitHub仓库设置中添加Secret
   - 名称为 `SENDER_AUTH_CODE`
   - 值为邮箱的SMTP授权码（不是登录密码）

## 本地运行方法

1. 设置环境变量：
   ```bash
   # Linux/macOS
   export SENDER_AUTH_CODE="你的邮箱授权码"
   
   # Windows
   set SENDER_AUTH_CODE=你的邮箱授权码
   ```

2. 运行程序：
   ```bash
   python email_sender.py
   ```

## GitHub Actions部署方法

1. 将代码推送到GitHub仓库
2. 在仓库的"Settings" > "Secrets and variables" > "Actions"中设置Secret:
   - 添加名为 `SENDER_AUTH_CODE` 的secret，值为您的邮箱授权码
3. GitHub Actions会根据 `.github/workflows/daily-reminder.yml` 中的时间设置自动运行
4. 也可以在Actions选项卡中手动触发工作流执行

## 常见问题解答

1. **邮件发送失败?**
   - 确认邮箱授权码是否正确
   - 检查邮箱服务器是否允许第三方客户端访问
   - 查看GitHub Actions日志了解详细错误信息

2. **如何调整提醒时间?**
   - 修改 `.github/workflows/daily-reminder.yml` 文件中的cron表达式
   - 当前设置为每天UTC 14:00 (北京时间晚上10点)

3. **如何使用其他邮箱服务?**
   - 修改 `config.py` 中的SMTP服务器和端口
   - 确保获取了正确的邮箱授权码

## 安全提示

- 不要在代码中直接硬编码邮箱授权码
- 不要将包含敏感信息的配置文件提交到公共代码仓库
- 定期更新邮箱授权码以增强安全性
