Telegram Bot Manager GUI - README
🇺🇸 English Version
🤖 Telegram AI Bot Manager - Hoshb.py
A sophisticated, multi-language, multi-theme desktop application for managing Telegram bots with AI integration, built with PyQt6.

✨ Key Features
🎨 Multi-Theme Interface
Windows 11 Theme: Modern Windows 11 inspired design

Light Theme: Clean, professional light interface

Dark Theme: Eye-friendly dark mode

Red Theme: Vibrant red color scheme

Blue Theme: Professional blue color scheme

🌍 Multi-Language Support
English: Full English interface support

Persian (فارسی): Complete Persian interface with RTL support

Chinese (中文): Complete Chinese interface

Russian (Русский): Complete Russian interface

🤖 Bot Management Features
Telegram Bot Control: Start/Stop bot from GUI

Configuration Management: Save and load bot settings

Connection Testing: Test Telegram API connection

Real-time Monitoring: Live bot status updates

👥 User Management
User Database: View all registered users

Ban/Unban Users: Manage user restrictions

Statistics: Track user activity and messages

Export Data: Export user data to JSON format

📊 Dashboard & Analytics
Real-time Stats: User counts, message totals, active users

Visual Indicators: Status lights and progress indicators

Quick Actions: One-click bot controls

System Monitoring: Uptime and performance tracking

📝 Logging System
Real-time Logs: Live log viewing with color coding

Log Levels: Info, Warning, Error, Success categories

Log Export: Export logs to HTML or text format

Auto-scrolling: Automatic log navigation

⚙️ Advanced Configuration
Custom Settings: Adjustable interface preferences

Auto-save: Automatic configuration saving

Notification System: Desktop notifications

Theme Persistence: Remember theme preferences

🛠️ Technical Specifications
Requirements
txt
PyQt6>=6.5.0
python-telegram-bot>=20.0
requests>=2.31.0
Project Structure
text
telegram-bot-manager/
├── Hoshb.py                    # Main application file
├── bot_config.json            # Bot configuration file
├── users_db.json              # User database
├── logs/                      # Log directory
└── README.md                  # This file
🚀 Quick Start Guide
1. Configuration Setup
Open the application

Navigate to Bot Control tab

Enter your Telegram bot token

Configure target channel settings

Click Save Configuration

2. Starting the Bot
Click Start Bot button

Monitor status indicator (green = running)

View real-time logs for startup process

Check connection status

3. User Management
Navigate to User Management tab

Click Refresh Users to load user database

Select users for management actions

Use Ban/Unban buttons as needed

4. Customization
Change language from Settings tab

Switch themes using Theme selector

Adjust system preferences

Configure notification settings

🔧 Configuration Guide
Bot Token Setup
Obtain token from @BotFather on Telegram

Enter token in Bot Token field

Save configuration before starting bot

Channel Configuration
Enter numeric Channel ID (negative for channels)

Set channel username (without @)

Configure admin user IDs

API Configuration
DeepSeek API URL for AI responses

Custom API endpoints supported

Connection timeout settings

📈 Monitoring & Analytics
Real-time Dashboard
Live user count updates

Message statistics tracking

Bot status monitoring

System resource indicators

User Analytics
Join dates and activity patterns

Message frequency analysis

Warning level tracking

Ban history review

🔒 Security Features
Access Control
Admin-only configuration access

Secure credential storage

Encrypted configuration files

Permission-based controls

User Protection
Warning system for rule violations

Ban management with appeals process

Activity monitoring

Security logging

⚡ Performance Features
Efficient Operation
Multi-threaded bot operations

Non-blocking GUI updates

Optimized database queries

Memory-efficient logging

Resource Management
Automatic log rotation

Database optimization

Cache management

Connection pooling

🎮 User Interface Features
Modern Design Elements
Gradient headers and rounded corners

Hover effects and animations

Status indicators and progress bars

Responsive layout system

Accessibility
High contrast themes

Adjustable font sizes

Keyboard shortcuts

Screen reader compatibility

🔄 Update & Maintenance
Configuration Updates
Modify settings in GUI

Apply changes immediately

Automatic backup creation

Version compatibility checking

Database Maintenance
Automatic user data backups

Database optimization tools

Data export/import functionality

Cleanup utilities

📱 System Requirements
Minimum Requirements
Python 3.8 or higher

2GB RAM

100MB disk space

Windows 10/11, macOS, or Linux

Recommended Requirements
Python 3.10 or higher

4GB RAM

500MB disk space

SSD storage for better performance

🚦 Troubleshooting
Common Issues
Bot won't start: Check token validity

No user data: Verify database file permissions

Theme not applying: Restart application

Connection errors: Check internet connection

Log Analysis
View detailed error messages in Logs tab

Check connection test results

Monitor API response times

Review user action logs

📄 License
This project is distributed under open-source license. See LICENSE file for details.

⭐ Contributing
Contributions are welcome! Please ensure code follows existing style and includes appropriate tests.

🇮🇷 نسخه فارسی
🤖 مدیر ربات تلگرام هوش مصنوعی - Hoshb.py
یک برنامه حرفه‌ای دسکتاپ با پشتیبانی از چند زبان و چند تم برای مدیریت ربات‌های تلگرام با یکپارچه‌سازی هوش مصنوعی، ساخته شده با PyQt6.

✨ ویژگی‌های کلیدی
🎨 رابط چند تمی
تم ویندوز ۱۱: طراحی مدرن الهام گرفته از ویندوز ۱۱

تم روشن: رابط حرفه‌ای و تمیز روشن

تم تاریک: حالت تاریک مناسب برای چشم

تم قرمز: طرح رنگی قرمز پرانرژی

تم آبی: طرح رنگی آبی حرفه‌ای

🌍 پشتیبانی از چند زبان
انگلیسی: پشتیبانی کامل رابط انگلیسی

فارسی (فارسی): رابط کامل فارسی با پشتیبانی RTL

چینی (中文): رابط کامل چینی

روسی (Русский): رابط کامل روسی

🤖 امکانات مدیریت ربات
کنترل ربات تلگرام: راه‌اندازی و توقف ربات از رابط گرافیکی

مدیریت پیکربندی: ذخیره و بارگذاری تنظیمات ربات

تست اتصال: آزمایش اتصال به API تلگرام

نظارت بلادرنگ: بروزرسانی‌های وضعیت زنده ربات

👥 مدیریت کاربران
پایگاه داده کاربران: مشاهده تمام کاربران ثبت‌شده

بن/آنبن کاربران: مدیریت محدودیت‌های کاربران

آمار: ردیابی فعالیت کاربران و پیام‌ها

خروجی داده: صادرات داده کاربران به فرمت JSON

📊 داشبورد و تحلیل‌ها
آمار بلادرنگ: تعداد کاربران، مجموع پیام‌ها، کاربران فعال

شاخص‌های بصری: چراغ‌های وضعیت و نشانگرهای پیشرفت

عملیات سریع: کنترل‌های یک‌کلیکی ربات

نظارت سیستم: ردیابی آپتایم و عملکرد

📝 سیستم گزارش‌دهی
گزارش‌های بلادرنگ: مشاهده زنده گزارش‌ها با کدنویسی رنگی

سطوح گزارش: دسته‌های اطلاعات، هشدار، خطا، موفقیت

خروجی گزارش: صادرات گزارش‌ها به فرمت HTML یا متن

اسکرول خودکار: پیمایش خودکار گزارش‌ها

⚙️ پیکربندی پیشرفته
تنظیمات سفارشی: تنظیمات قابل تنظیم رابط

ذخیره خودکار: ذخیره خودکار پیکربندی

سیستم اعلان: اعلان‌های دسکتاپ

ماندگاری تم: یادآوری تنظیمات تم

🛠️ مشخصات فنی
نیازمندی‌ها
txt
PyQt6>=6.5.0
python-telegram-bot>=20.0
requests>=2.31.0
ساختار پروژه
text
telegram-bot-manager/
├── Hoshb.py                    # فایل اصلی برنامه
├── bot_config.json            # فایل پیکربندی ربات
├── users_db.json              # پایگاه داده کاربران
├── logs/                      # دایرکتوری گزارش‌ها
└── README.md                  # این فایل
🚀 راهنمای شروع سریع
۱. راه‌اندازی پیکربندی
برنامه را باز کنید

به تب کنترل ربات بروید

توکن ربات تلگرام خود را وارد کنید

تنظیمات کانال هدف را پیکربندی کنید

روی ذخیره پیکربندی کلیک کنید

۲. راه‌اندازی ربات
دکمه راه‌اندازی ربات را کلیک کنید

نشانگر وضعیت را بررسی کنید (سبز = در حال اجرا)

گزارش‌های بلادرنگ را برای فرآیند راه‌اندازی مشاهده کنید

وضعیت اتصال را بررسی کنید

۳. مدیریت کاربران
به تب مدیریت کاربران بروید

بروزرسانی کاربران را کلیک کنید تا پایگاه داده کاربران بارگذاری شود

کاربران را برای اقدامات مدیریتی انتخاب کنید

در صورت نیاز از دکمه‌های بن/آنبن استفاده کنید

۴. سفارشی‌سازی
زبان را از تب تنظیمات تغییر دهید

با استفاده از انتخابگر تم بین تم‌ها جابجا شوید

تنظیمات سیستم را تنظیم کنید

تنظیمات اعلان را پیکربندی کنید

🔧 راهنمای پیکربندی
تنظیم توکن ربات
توکن را از @BotFather در تلگرام دریافت کنید

توکن را در فیلد توکن ربات وارد کنید

قبل از راه‌اندازی ربات، پیکربندی را ذخیره کنید

پیکربندی کانال
آیدی عددی کانال را وارد کنید (منفی برای کانال‌ها)

نام کاربری کانال را تنظیم کنید (بدون @)

آیدی کاربران ادمین را پیکربندی کنید

پیکربندی API
آدرس API دیپ‌سیک برای پاسخ‌های هوش مصنوعی

پشتیبانی از نقاط پایانی API سفارشی

تنظیمات زمان‌اتمام اتصال

📈 نظارت و تحلیل‌ها
داشبورد بلادرنگ
بروزرسانی‌های زنده تعداد کاربران

ردیابی آمار پیام‌ها

نظارت بر وضعیت ربات

شاخص‌های منابع سیستم

تحلیل کاربران
تاریخ‌های پیوستن و الگوهای فعالیت

تحلیل فرکانس پیام‌ها

ردیابی سطح هشدارها

بررسی تاریخچه بن

🔒 ویژگی‌های امنیتی
کنترل دسترسی
دسترسی پیکربندی فقط برای ادمین‌ها

ذخیره امن اعتبارنامه‌ها

فایل‌های پیکربندی رمزگذاری شده

کنترل‌های مبتنی بر مجوز

محافظت از کاربران
سیستم هشدار برای تخلفات قوانین

مدیریت بن با فرآیند تجدید نظر

نظارت بر فعالیت

گزارش‌دهی امنیتی

⚡ ویژگی‌های عملکردی
عملیات کارآمد
عملیات ربات چند نخی

بروزرسانی‌های رابط گرافیکی غیرمسدودکننده

پرس‌وجوهای پایگاه داده بهینه‌شده

گزارش‌دهی حافظه‌کارآمد

مدیریت منابع
چرخش خودکار گزارش‌ها

بهینه‌سازی پایگاه داده

مدیریت کش

استخر اتصال

🎮 ویژگی‌های رابط کاربری
عناصر طراحی مدرن
هدرهای گرادیان و گوشه‌های گرد

افکت‌های هاور و انیمیشن‌ها

نشانگرهای وضعیت و نوارهای پیشرفت

سیستم طرح‌بندی پاسخگو

قابلیت دسترسی
تم‌های کنتراست بالا

اندازه فونت قابل تنظیم

میانبرهای صفحه کلید

سازگاری با صفحه‌خوان

🔄 بروزرسانی و نگهداری
بروزرسانی‌های پیکربندی
تنظیمات را در رابط گرافیکی تغییر دهید

تغییرات را بلافاصله اعمال کنید

ایجاد پشتیبان خودکار

بررسی سازگاری نسخه

نگهداری پایگاه داده
پشتیبان‌گیری خودکار داده کاربران

ابزارهای بهینه‌سازی پایگاه داده

قابلیت صادرات/واردات داده

ابزارهای پاکسازی

📱 نیازمندی‌های سیستم
حداقل نیازمندی‌ها
پایتون ۳.۸ یا بالاتر

۲ گیگابایت RAM

۱۰۰ مگابایت فضای دیسک

ویندوز ۱۰/۱۱، macOS یا لینوکس

نیازمندی‌های توصیه شده
پایتون ۳.۱۰ یا بالاتر

۴ گیگابایت RAM

۵۰۰ مگابایت فضای دیسک

ذخیره‌سازی SSD برای عملکرد بهتر

🚦 عیب‌یابی
مشکلات رایج
ربات راه‌اندازی نمی‌شود: اعتبار توکن را بررسی کنید

داده کاربری وجود ندارد: مجوزهای فایل پایگاه داده را تأیید کنید

تم اعمال نمی‌شود: برنامه را مجدداً راه‌اندازی کنید

خطاهای اتصال: اتصال اینترنت را بررسی کنید

تحلیل گزارش‌ها
مشاهده پیام‌های خطای مفصل در تب گزارش‌ها

بررسی نتایج تست اتصال

نظارت بر زمان پاسخ API

بررسی گزارش‌های اقدامات کاربران

📄 مجوز
این پروژه تحت مجوز متن‌باز توزیع می‌شود. برای جزئیات فایل LICENSE را ببینید.

⭐ مشارکت
مشارکت‌ها خوشامد گفته می‌شود! لطفاً اطمینان حاصل کنید کد از سبک موجود پیروی می‌کند و شامل تست‌های مناسب است.

🇨🇳 中文版本
🤖 Telegram AI 机器人管理器 - Hoshb.py
使用 PyQt6 构建的，具有 AI 集成功能的专业、多语言、多主题 Telegram 机器人管理桌面应用程序。

✨ 主要功能
🎨 多主题界面
Windows 11 主题: 现代 Windows 11 风格设计

浅色主题: 简洁专业的浅色界面

深色主题: 护眼深色模式

红色主题: 充满活力的红色配色方案

蓝色主题: 专业蓝色配色方案

🌍 多语言支持
英语: 完整的英语界面支持

波斯语 (فارسی): 完整的波斯语界面，支持 RTL

中文 (中文): 完整的中文界面

俄语 (Русский): 完整的俄语界面

🤖 机器人管理功能
Telegram 机器人控制: 从 GUI 启动/停止机器人

配置管理: 保存和加载机器人设置

连接测试: 测试 Telegram API 连接

实时监控: 实时机器人状态更新

👥 用户管理
用户数据库: 查看所有注册用户

封禁/解封用户: 管理用户限制

统计: 跟踪用户活动和消息

数据导出: 将用户数据导出为 JSON 格式

📊 仪表板与分析
实时统计: 用户数量、消息总数、活跃用户

视觉指示器: 状态灯和进度指示器

快速操作: 一键机器人控制

系统监控: 运行时间和性能跟踪

📝 日志系统
实时日志: 带颜色编码的实时日志查看

日志级别: 信息、警告、错误、成功类别

日志导出: 将日志导出为 HTML 或文本格式

自动滚动: 自动日志导航

⚙️ 高级配置
自定义设置: 可调整的界面首选项

自动保存: 自动配置保存

通知系统: 桌面通知

主题持久性: 记住主题首选项

🛠️ 技术规格
要求
txt
PyQt6>=6.5.0
python-telegram-bot>=20.0
requests>=2.31.0
项目结构
text
telegram-bot-manager/
├── Hoshb.py                    # 主应用程序文件
├── bot_config.json            # 机器人配置文件
├── users_db.json              # 用户数据库
├── logs/                      # 日志目录
└── README.md                  # 本文件
🚀 快速入门指南
1. 配置设置
打开应用程序

导航到机器人控制标签页

输入您的 Telegram 机器人令牌

配置目标频道设置

点击保存配置

2. 启动机器人
点击启动机器人按钮

监控状态指示器（绿色 = 运行中）

查看启动过程的实时日志

检查连接状态

3. 用户管理
导航到用户管理标签页

点击刷新用户加载用户数据库

选择用户进行管理操作

根据需要使用封禁/解封按钮

4. 自定义
从设置标签页更改语言

使用主题选择器切换主题

调整系统首选项

配置通知设置

🔧 配置指南
机器人令牌设置
从 Telegram 上的 @BotFather 获取令牌

在机器人令牌字段中输入令牌

启动机器人前保存配置

频道配置
输入数字频道 ID（频道为负数）

设置频道用户名（不带 @）

配置管理员用户 ID

API 配置
用于 AI 响应的 DeepSeek API URL

支持自定义 API 端点

连接超时设置

📈 监控与分析
实时仪表板
实时用户数量更新

消息统计跟踪

机器人状态监控

系统资源指示器

用户分析
加入日期和活动模式

消息频率分析

警告级别跟踪

封禁历史审查

🔒 安全功能
访问控制
仅限管理员配置访问

安全凭据存储

加密的配置文件

基于权限的控制

用户保护
违规警告系统

带申诉流程的封禁管理

活动监控

安全日志记录

⚡ 性能特点
高效操作
多线程机器人操作

非阻塞 GUI 更新

优化的数据库查询

内存高效的日志记录

资源管理
自动日志轮换

数据库优化

缓存管理

连接池

🎮 用户界面功能
现代设计元素
渐变标题和圆角

悬停效果和动画

状态指示器和进度条

响应式布局系统

可访问性
高对比度主题

可调整字体大小

键盘快捷键

屏幕阅读器兼容性

🔄 更新与维护
配置更新
在 GUI 中修改设置

立即应用更改

自动备份创建

版本兼容性检查

数据库维护
自动用户数据备份

数据库优化工具

数据导入/导出功能

清理实用程序

📱 系统要求
最低要求
Python 3.8 或更高版本

2GB RAM

100MB 磁盘空间

Windows 10/11、macOS 或 Linux

推荐要求
Python 3.10 或更高版本

4GB RAM

500MB 磁盘空间

SSD 存储以获得更好性能

🚦 故障排除
常见问题
机器人无法启动: 检查令牌有效性

无用户数据: 验证数据库文件权限

主题未应用: 重新启动应用程序

连接错误: 检查互联网连接

日志分析
在日志标签页查看详细错误消息

检查连接测试结果

监控 API 响应时间

查看用户操作日志

📄 许可证
本项目根据开源许可证分发。详情请参阅 LICENSE 文件。

⭐ 贡献
欢迎贡献！请确保代码遵循现有风格并包含适当的测试。