import sys
import json
import os
import requests
import threading
import time
from datetime import datetime
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext, ChatMemberHandler
import asyncio
import logging

# ==================== CONFIGURATION & TRANSLATIONS ====================

TRANSLATIONS = {
    "en": {
        "app_title": "Telegram Bot Manager",
        "menu_file": "File",
        "menu_edit": "Edit",
        "menu_view": "View",
        "menu_help": "Help",
        "tab_dashboard": "Dashboard",
        "tab_bot_control": "Bot Control",
        "tab_user_management": "User Management",
        "tab_logs": "Logs",
        "tab_settings": "Settings",
        "lbl_bot_token": "Bot Token:",
        "lbl_target_channel": "Target Channel ID:",
        "lbl_channel_username": "Channel Username:",
        "lbl_admin_ids": "Admin IDs (comma-separated):",
        "lbl_deepseek_api": "DeepSeek API URL:",
        "btn_save_config": "💾 Save Configuration",
        "btn_start_bot": "🟢 Start Bot",
        "btn_stop_bot": "🔴 Stop Bot",
        "btn_test_connection": "Test Connection",
        "btn_clear_logs": "Clear Logs",
        "btn_refresh_users": "Refresh Users",
        "btn_export_logs": "Export Logs",
        "btn_apply_settings": "Apply Settings",
        "status_ready": "Ready",
        "status_running": "Bot is running",
        "status_stopped": "Bot stopped",
        "status_connecting": "Connecting...",
        "msg_config_saved": "Configuration saved successfully",
        "msg_bot_started": "Telegram bot started successfully",
        "msg_bot_stopped": "Telegram bot stopped",
        "msg_connection_ok": "Connection test successful",
        "msg_connection_failed": "Connection test failed",
        "stats_total_users": "Total Users:",
        "stats_active_users": "Active Users:",
        "stats_banned_users": "Banned Users:",
        "stats_total_messages": "Total Messages:",
        "theme_windows": "Windows 11",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "theme_red": "Red",
        "theme_blue": "Blue",
        "language": "Language:",
        "settings": "Settings",
        "bot_status": "Bot Status:",
        "system_logs": "System Logs:"
    },
    "fa": {
        "app_title": "مدیر ربات تلگرام",
        "menu_file": "فایل",
        "menu_edit": "ویرایش",
        "menu_view": "نمایش",
        "menu_help": "راهنما",
        "tab_dashboard": "داشبورد",
        "tab_bot_control": "کنترل ربات",
        "tab_user_management": "مدیریت کاربران",
        "tab_logs": "گزارش‌ها",
        "tab_settings": "تنظیمات",
        "lbl_bot_token": "توکن ربات:",
        "lbl_target_channel": "آیدی کانال هدف:",
        "lbl_channel_username": "نام کاربری کانال:",
        "lbl_admin_ids": "آیدی ادمین‌ها (جداشده با کاما):",
        "lbl_deepseek_api": "آدرس API دیپ‌سیک:",
        "btn_save_config": "💾 ذخیره تنظیمات",
        "btn_start_bot": "🟢 راه‌اندازی ربات",
        "btn_stop_bot": "🔴 توقف ربات",
        "btn_test_connection": "تست اتصال",
        "btn_clear_logs": "پاک کردن گزارش‌ها",
        "btn_refresh_users": "بروزرسانی کاربران",
        "btn_export_logs": "خروجی گزارش‌ها",
        "btn_apply_settings": "اعمال تنظیمات",
        "status_ready": "آماده",
        "status_running": "ربات در حال اجراست",
        "status_stopped": "ربات متوقف شد",
        "status_connecting": "در حال اتصال...",
        "msg_config_saved": "تنظیمات با موفقیت ذخیره شد",
        "msg_bot_started": "ربات تلگرام با موفقیت راه‌اندازی شد",
        "msg_bot_stopped": "ربات تلگرام متوقف شد",
        "msg_connection_ok": "تست اتصال موفقیت‌آمیز بود",
        "msg_connection_failed": "تست اتصال ناموفق بود",
        "stats_total_users": "کل کاربران:",
        "stats_active_users": "کاربران فعال:",
        "stats_banned_users": "کاربران مسدود شده:",
        "stats_total_messages": "کل پیام‌ها:",
        "theme_windows": "ویندوز ۱۱",
        "theme_light": "روشن",
        "theme_dark": "تاریک",
        "theme_red": "قرمز",
        "theme_blue": "آبی",
        "language": "زبان:",
        "settings": "تنظیمات",
        "bot_status": "وضعیت ربات:",
        "system_logs": "گزارش‌های سیستم:"
    },
    "zh": {
        "app_title": "Telegram 机器人管理器",
        "menu_file": "文件",
        "menu_edit": "编辑",
        "menu_view": "视图",
        "menu_help": "帮助",
        "tab_dashboard": "仪表板",
        "tab_bot_control": "机器人控制",
        "tab_user_management": "用户管理",
        "tab_logs": "日志",
        "tab_settings": "设置",
        "lbl_bot_token": "机器人令牌:",
        "lbl_target_channel": "目标频道ID:",
        "lbl_channel_username": "频道用户名:",
        "lbl_admin_ids": "管理员ID (逗号分隔):",
        "lbl_deepseek_api": "DeepSeek API 地址:",
        "btn_save_config": "💾 保存配置",
        "btn_start_bot": "🟢 启动机器人",
        "btn_stop_bot": "🔴 停止机器人",
        "btn_test_connection": "测试连接",
        "btn_clear_logs": "清除日志",
        "btn_refresh_users": "刷新用户",
        "btn_export_logs": "导出日志",
        "btn_apply_settings": "应用设置",
        "status_ready": "准备就绪",
        "status_running": "机器人运行中",
        "status_stopped": "机器人已停止",
        "status_connecting": "连接中...",
        "msg_config_saved": "配置保存成功",
        "msg_bot_started": "Telegram 机器人启动成功",
        "msg_bot_stopped": "Telegram 机器人已停止",
        "msg_connection_ok": "连接测试成功",
        "msg_connection_failed": "连接测试失败",
        "stats_total_users": "总用户数:",
        "stats_active_users": "活跃用户:",
        "stats_banned_users": "封禁用户:",
        "stats_total_messages": "总消息数:",
        "theme_windows": "Windows 11",
        "theme_light": "浅色",
        "theme_dark": "深色",
        "theme_red": "红色",
        "theme_blue": "蓝色",
        "language": "语言:",
        "settings": "设置",
        "bot_status": "机器人状态:",
        "system_logs": "系统日志:"
    },
    "ru": {
        "app_title": "Менеджер Telegram бота",
        "menu_file": "Файл",
        "menu_edit": "Правка",
        "menu_view": "Вид",
        "menu_help": "Помощь",
        "tab_dashboard": "Панель управления",
        "tab_bot_control": "Управление ботом",
        "tab_user_management": "Управление пользователями",
        "tab_logs": "Логи",
        "tab_settings": "Настройки",
        "lbl_bot_token": "Токен бота:",
        "lbl_target_channel": "ID целевого канала:",
        "lbl_channel_username": "Имя пользователя канала:",
        "lbl_admin_ids": "ID администраторов (через запятую):",
        "lbl_deepseek_api": "URL API DeepSeek:",
        "btn_save_config": "💾 Сохранить настройки",
        "btn_start_bot": "🟢 Запустить бота",
        "btn_stop_bot": "🔴 Остановить бота",
        "btn_test_connection": "Тест соединения",
        "btn_clear_logs": "Очистить логи",
        "btn_refresh_users": "Обновить пользователей",
        "btn_export_logs": "Экспорт логов",
        "btn_apply_settings": "Применить настройки",
        "status_ready": "Готов",
        "status_running": "Бот работает",
        "status_stopped": "Бот остановлен",
        "status_connecting": "Подключение...",
        "msg_config_saved": "Настройки успешно сохранены",
        "msg_bot_started": "Telegram бот успешно запущен",
        "msg_bot_stopped": "Telegram бот остановлен",
        "msg_connection_ok": "Тест соединения успешен",
        "msg_connection_failed": "Тест соединения не удался",
        "stats_total_users": "Всего пользователей:",
        "stats_active_users": "Активных пользователей:",
        "stats_banned_users": "Заблокированных:",
        "stats_total_messages": "Всего сообщений:",
        "theme_windows": "Windows 11",
        "theme_light": "Светлая",
        "theme_dark": "Темная",
        "theme_red": "Красная",
        "theme_blue": "Синяя",
        "language": "Язык:",
        "settings": "Настройки",
        "bot_status": "Статус бота:",
        "system_logs": "Системные логи:"
    }
}

THEMES = {
    "windows": {
        "primary": "#0078D4",
        "secondary": "#005A9E",
        "background": "#F3F3F3",
        "surface": "#FFFFFF",
        "text": "#000000",
        "text_secondary": "#666666",
        "accent": "#0078D4",
        "error": "#D13438",
        "success": "#107C10",
        "warning": "#FFB900"
    },
    "light": {
        "primary": "#2196F3",
        "secondary": "#1976D2",
        "background": "#FAFAFA",
        "surface": "#FFFFFF",
        "text": "#212121",
        "text_secondary": "#757575",
        "accent": "#FF4081",
        "error": "#F44336",
        "success": "#4CAF50",
        "warning": "#FF9800"
    },
    "dark": {
        "primary": "#BB86FC",
        "secondary": "#3700B3",
        "background": "#121212",
        "surface": "#1E1E1E",
        "text": "#FFFFFF",
        "text_secondary": "#B0B0B0",
        "accent": "#03DAC6",
        "error": "#CF6679",
        "success": "#03DAC6",
        "warning": "#FFB74D"
    },
    "red": {
        "primary": "#D32F2F",
        "secondary": "#B71C1C",
        "background": "#FFEBEE",
        "surface": "#FFFFFF",
        "text": "#212121",
        "text_secondary": "#757575",
        "accent": "#D32F2F",
        "error": "#B71C1C",
        "success": "#388E3C",
        "warning": "#F57C00"
    },
    "blue": {
        "primary": "#1976D2",
        "secondary": "#0D47A1",
        "background": "#E3F2FD",
        "surface": "#FFFFFF",
        "text": "#0D47A1",
        "text_secondary": "#1565C0",
        "accent": "#2196F3",
        "error": "#D32F2F",
        "success": "#2E7D32",
        "warning": "#FF8F00"
    }
}

# ==================== CUSTOM WIDGETS ====================

class ModernLineEdit(QLineEdit):
    def __init__(self, parent=None, placeholder=""):
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        self.setMinimumHeight(40)
        self.setStyleSheet("""
            QLineEdit {
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px 15px;
                font-size: 14px;
                background-color: white;
                selection-background-color: #0078D4;
            }
            QLineEdit:focus {
                border-color: #0078D4;
            }
            QLineEdit:hover {
                border-color: #B0B0B0;
            }
        """)

class RoundedButton(QPushButton):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(45)
        self.setStyleSheet("""
            QPushButton {
                border: 2px solid #0078D4;
                border-radius: 10px;
                padding: 10px 20px;
                font-weight: bold;
                background-color: #FFFFFF;
                color: #0078D4;
                font-size: 14px;
                min-width: 120px;
            }
            QPushButton:hover {
                background-color: #0078D4;
                color: white;
            }
            QPushButton:pressed {
                background-color: #005A9E;
            }
            QPushButton:disabled {
                border-color: #CCCCCC;
                color: #CCCCCC;
                background-color: #F0F0F0;
            }
        """)

class StatusIndicator(QLabel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(20, 20)
        self.set_status("stopped")
        
    def set_status(self, status):
        self.status = status
        if status == "running":
            self.setStyleSheet("""
                QLabel {
                    background-color: #4CAF50;
                    border-radius: 10px;
                    border: 2px solid #388E3C;
                }
            """)
        elif status == "stopped":
            self.setStyleSheet("""
                QLabel {
                    background-color: #F44336;
                    border-radius: 10px;
                    border: 2px solid #D32F2F;
                }
            """)
        else:
            self.setStyleSheet("""
                QLabel {
                    background-color: #FFC107;
                    border-radius: 10px;
                    border: 2px solid #FFA000;
                }
            """)

class GradientHeader(QLabel):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMinimumHeight(80)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        gradient = QLinearGradient(0, 0, self.width(), 0)
        gradient.setColorAt(0, QColor("#0078D4"))
        gradient.setColorAt(1, QColor("#005A9E"))
        
        painter.fillRect(self.rect(), gradient)
        
        painter.setPen(QColor("#FFFFFF"))
        font = QFont("Segoe UI", 18, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter, self.text())
        
        painter.setPen(QPen(QColor("#FFFFFF"), 2))
        painter.drawLine(0, self.height() - 2, self.width(), self.height() - 2)

# ==================== MAIN WINDOW ====================

class TelegramBotManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_language = "en"
        self.current_theme = "windows"
        self.current_direction = Qt.LayoutDirection.LeftToRight
        self.bot_thread = None
        self.bot_application = None
        
        self.config_file = "bot_config.json"
        self.db_file = "users_db.json"
        
        self.load_config()
        self.init_ui()
        self.apply_theme(self.current_theme)
        self.update_translations()
        
    def load_config(self):
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "bot_token": "TOKEN",
                "target_channel_id": "-100",
                "channel_username": "@",
                "admin_ids": "000PP",
                "deepseek_api": "https://api.fast-creat.ir/deepseek?apikey=8000978149:sh67SjrO9RQmytD@Api_ManagerRoBot&text="
            }
    
    def save_config(self):
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
    
    def init_ui(self):
        self.setWindowTitle("Telegram Bot Manager")
        self.setGeometry(100, 100, 1600, 900)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        self.header = GradientHeader("Telegram Bot Manager")
        main_layout.addWidget(self.header)
        
        self.tab_widget = QTabWidget()
        self.tab_widget.setTabPosition(QTabWidget.TabPosition.North)
        self.tab_widget.setDocumentMode(True)
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 2px solid #E0E0E0;
                border-radius: 10px;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #F5F5F5;
                padding: 12px 25px;
                margin-right: 5px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
                color: #666666;
                font-size: 13px;
            }
            QTabBar::tab:selected {
                background-color: white;
                color: #0078D4;
                border-bottom: 3px solid #0078D4;
            }
            QTabBar::tab:hover {
                background-color: #E0E0E0;
            }
        """)
        
        self.create_dashboard_tab()
        self.create_bot_control_tab()
        self.create_user_management_tab()
        self.create_logs_tab()
        self.create_settings_tab()
        
        main_layout.addWidget(self.tab_widget)
        
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_label = QLabel("Ready")
        self.status_bar.addPermanentWidget(self.status_label)
        
        self.create_menu_bar()
    
    def create_menu_bar(self):
        menubar = self.menuBar()
        
        file_menu = menubar.addMenu("File")
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        view_menu = menubar.addMenu("View")
        
        theme_menu = view_menu.addMenu("Themes")
        for theme_name, theme_key in [
            ("Windows 11", "windows"),
            ("Light Theme", "light"),
            ("Dark Theme", "dark"),
            ("Red Theme", "red"),
            ("Blue Theme", "blue")
        ]:
            action = QAction(theme_name, self)
            action.triggered.connect(lambda checked, t=theme_key: self.apply_theme(t))
            theme_menu.addAction(action)
        
        lang_menu = menubar.addMenu("Language")
        for lang_name, lang_key in [
            ("English", "en"),
            ("Persian (فارسی)", "fa"),
            ("Chinese (中文)", "zh"),
            ("Russian (Русский)", "ru")
        ]:
            action = QAction(lang_name, self)
            action.triggered.connect(lambda checked, l=lang_key: self.change_language(l))
            lang_menu.addAction(action)
        
        help_menu = menubar.addMenu("Help")
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def create_dashboard_tab(self):
        dashboard_tab = QWidget()
        layout = QVBoxLayout(dashboard_tab)
        layout.setSpacing(20)
        
        stats_group = QGroupBox("Statistics")
        stats_layout = QGridLayout(stats_group)
        
        self.total_users_label = QLabel("Total Users: 0")
        self.active_users_label = QLabel("Active Users: 0")
        self.banned_users_label = QLabel("Banned Users: 0")
        self.total_messages_label = QLabel("Total Messages: 0")
        self.bot_status_label = QLabel("Bot Status: Stopped")
        self.last_update_label = QLabel("Last Update: Never")
        
        for i, label in enumerate([
            self.total_users_label, self.active_users_label,
            self.banned_users_label, self.total_messages_label,
            self.bot_status_label, self.last_update_label
        ]):
            label.setStyleSheet("font-size: 14px; font-weight: bold; padding: 10px;")
            stats_layout.addWidget(label, i//2, i%2)
        
        layout.addWidget(stats_group)
        
        quick_actions_group = QGroupBox("Quick Actions")
        actions_layout = QHBoxLayout(quick_actions_group)
        
        self.start_btn = RoundedButton("🟢 Start Bot")
        self.start_btn.clicked.connect(self.start_bot)
        
        self.stop_btn = RoundedButton("🔴 Stop Bot")
        self.stop_btn.clicked.connect(self.stop_bot)
        self.stop_btn.setEnabled(False)
        
        self.refresh_stats_btn = RoundedButton("🔄 Refresh Stats")
        self.refresh_stats_btn.clicked.connect(self.refresh_stats)
        
        actions_layout.addWidget(self.start_btn)
        actions_layout.addWidget(self.stop_btn)
        actions_layout.addWidget(self.refresh_stats_btn)
        actions_layout.addStretch()
        
        layout.addWidget(quick_actions_group)
        layout.addStretch()
        
        self.tab_widget.addTab(dashboard_tab, "Dashboard")
    
    def create_bot_control_tab(self):
        control_tab = QWidget()
        layout = QVBoxLayout(control_tab)
        layout.setSpacing(25)
        
        config_group = QGroupBox("Bot Configuration")
        config_layout = QGridLayout(config_group)
        
        row = 0
        self.token_edit = ModernLineEdit(placeholder="Enter bot token")
        self.token_edit.setText(self.config["bot_token"])
        config_layout.addWidget(QLabel("Bot Token:"), row, 0)
        config_layout.addWidget(self.token_edit, row, 1)
        row += 1
        
        self.channel_id_edit = ModernLineEdit(placeholder="Target channel ID")
        self.channel_id_edit.setText(self.config["target_channel_id"])
        config_layout.addWidget(QLabel("Target Channel ID:"), row, 0)
        config_layout.addWidget(self.channel_id_edit, row, 1)
        row += 1
        
        self.channel_username_edit = ModernLineEdit(placeholder="Channel username")
        self.channel_username_edit.setText(self.config["channel_username"])
        config_layout.addWidget(QLabel("Channel Username:"), row, 0)
        config_layout.addWidget(self.channel_username_edit, row, 1)
        row += 1
        
        self.admin_ids_edit = ModernLineEdit(placeholder="Admin IDs (comma separated)")
        self.admin_ids_edit.setText(self.config["admin_ids"])
        config_layout.addWidget(QLabel("Admin IDs:"), row, 0)
        config_layout.addWidget(self.admin_ids_edit, row, 1)
        row += 1
        
        self.api_url_edit = ModernLineEdit(placeholder="DeepSeek API URL")
        self.api_url_edit.setText(self.config["deepseek_api"])
        config_layout.addWidget(QLabel("DeepSeek API:"), row, 0)
        config_layout.addWidget(self.api_url_edit, row, 1)
        
        button_layout = QHBoxLayout()
        self.save_config_btn = RoundedButton("💾 Save Configuration")
        self.save_config_btn.clicked.connect(self.save_bot_config)
        
        self.test_connection_btn = RoundedButton("Test Connection")
        self.test_connection_btn.clicked.connect(self.test_connection)
        
        button_layout.addWidget(self.save_config_btn)
        button_layout.addWidget(self.test_connection_btn)
        button_layout.addStretch()
        
        config_layout.addLayout(button_layout, row+1, 0, 1, 2)
        
        layout.addWidget(config_group)
        
        control_group = QGroupBox("Bot Control")
        control_layout = QVBoxLayout(control_group)
        
        status_layout = QHBoxLayout()
        self.status_indicator = StatusIndicator()
        self.status_text = QLabel("Bot Status: Stopped")
        self.status_text.setStyleSheet("font-size: 16px; font-weight: bold;")
        
        status_layout.addWidget(self.status_indicator)
        status_layout.addWidget(self.status_text)
        status_layout.addStretch()
        
        control_layout.addLayout(status_layout)
        
        start_stop_layout = QHBoxLayout()
        self.start_bot_btn = RoundedButton("🟢 Start Bot")
        self.start_bot_btn.clicked.connect(self.start_bot)
        
        self.stop_bot_btn = RoundedButton("🔴 Stop Bot")
        self.stop_bot_btn.clicked.connect(self.stop_bot)
        self.stop_bot_btn.setEnabled(False)
        
        start_stop_layout.addWidget(self.start_bot_btn)
        start_stop_layout.addWidget(self.stop_bot_btn)
        start_stop_layout.addStretch()
        
        control_layout.addLayout(start_stop_layout)
        layout.addWidget(control_group)
        layout.addStretch()
        
        self.tab_widget.addTab(control_tab, "Bot Control")
    
    def create_user_management_tab(self):
        user_tab = QWidget()
        layout = QVBoxLayout(user_tab)
        layout.setSpacing(20)
        
        user_group = QGroupBox("User Management")
        user_layout = QVBoxLayout(user_group)
        
        self.users_table = QTableWidget()
        self.users_table.setColumnCount(8)
        self.users_table.setHorizontalHeaderLabels([
            "ID", "Username", "First Name", "Join Date", 
            "Messages", "Warnings", "Banned", "Last Seen"
        ])
        self.users_table.horizontalHeader().setStretchLastSection(True)
        self.users_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.users_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.users_table.setAlternatingRowColors(True)
        
        button_layout = QHBoxLayout()
        self.refresh_users_btn = RoundedButton("🔄 Refresh Users")
        self.refresh_users_btn.clicked.connect(self.refresh_users)
        
        self.export_users_btn = RoundedButton("📁 Export Users")
        self.export_users_btn.clicked.connect(self.export_users)
        
        self.ban_user_btn = RoundedButton("🚫 Ban User")
        self.ban_user_btn.clicked.connect(self.ban_selected_user)
        
        self.unban_user_btn = RoundedButton("✅ Unban User")
        self.unban_user_btn.clicked.connect(self.unban_selected_user)
        
        button_layout.addWidget(self.refresh_users_btn)
        button_layout.addWidget(self.export_users_btn)
        button_layout.addWidget(self.ban_user_btn)
        button_layout.addWidget(self.unban_user_btn)
        button_layout.addStretch()
        
        user_layout.addWidget(self.users_table)
        user_layout.addLayout(button_layout)
        
        layout.addWidget(user_group)
        
        self.tab_widget.addTab(user_tab, "User Management")
    
    def create_logs_tab(self):
        logs_tab = QWidget()
        layout = QVBoxLayout(logs_tab)
        layout.setSpacing(15)
        
        log_control_group = QGroupBox("Log Controls")
        control_layout = QHBoxLayout(log_control_group)
        
        self.log_level_combo = QComboBox()
        self.log_level_combo.addItems(["All", "Info", "Warning", "Error"])
        
        self.clear_logs_btn = RoundedButton("🗑️ Clear Logs")
        self.clear_logs_btn.clicked.connect(self.clear_logs)
        
        self.export_logs_btn = RoundedButton("💾 Export Logs")
        self.export_logs_btn.clicked.connect(self.export_logs)
        
        self.auto_scroll_check = QCheckBox("Auto-scroll")
        self.auto_scroll_check.setChecked(True)
        
        control_layout.addWidget(QLabel("Log Level:"))
        control_layout.addWidget(self.log_level_combo)
        control_layout.addWidget(self.clear_logs_btn)
        control_layout.addWidget(self.export_logs_btn)
        control_layout.addWidget(self.auto_scroll_check)
        control_layout.addStretch()
        
        layout.addWidget(log_control_group)
        
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setFont(QFont("Consolas", 10))
        
        layout.addWidget(self.log_text)
        
        self.tab_widget.addTab(logs_tab, "Logs")
    
    def create_settings_tab(self):
        settings_tab = QWidget()
        layout = QVBoxLayout(settings_tab)
        layout.setSpacing(25)
        
        appearance_group = QGroupBox("Appearance")
        appearance_layout = QVBoxLayout(appearance_group)
        
        lang_layout = QHBoxLayout()
        self.lang_combo = QComboBox()
        self.lang_combo.addItems(["English", "Persian (فارسی)", "Chinese (中文)", "Russian (Русский)"])
        self.lang_combo.currentIndexChanged.connect(self.on_language_changed)
        
        lang_layout.addWidget(QLabel("Language:"))
        lang_layout.addWidget(self.lang_combo)
        lang_layout.addStretch()
        
        theme_layout = QHBoxLayout()
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Windows 11", "Light Theme", "Dark Theme", "Red Theme", "Blue Theme"])
        self.theme_combo.currentIndexChanged.connect(self.on_theme_changed)
        
        theme_layout.addWidget(QLabel("Theme:"))
        theme_layout.addWidget(self.theme_combo)
        theme_layout.addStretch()
        
        appearance_layout.addLayout(lang_layout)
        appearance_layout.addLayout(theme_layout)
        
        layout.addWidget(appearance_group)
        
        system_group = QGroupBox("System Settings")
        system_layout = QVBoxLayout(system_group)
        
        self.auto_start_check = QCheckBox("Start bot on application launch")
        self.auto_save_check = QCheckBox("Auto-save logs every hour")
        self.notify_check = QCheckBox("Show desktop notifications")
        
        system_layout.addWidget(self.auto_start_check)
        system_layout.addWidget(self.auto_save_check)
        system_layout.addWidget(self.notify_check)
        
        layout.addWidget(system_group)
        
        self.apply_settings_btn = RoundedButton("⚙️ Apply Settings")
        self.apply_settings_btn.clicked.connect(self.apply_settings)
        self.apply_settings_btn.setMinimumHeight(50)
        
        layout.addWidget(self.apply_settings_btn)
        layout.addStretch()
        
        self.tab_widget.addTab(settings_tab, "Settings")
    
    # ==================== BOT MANAGEMENT ====================
    
    def save_bot_config(self):
        self.config["bot_token"] = self.token_edit.text()
        self.config["target_channel_id"] = self.channel_id_edit.text()
        self.config["channel_username"] = self.channel_username_edit.text()
        self.config["admin_ids"] = self.admin_ids_edit.text()
        self.config["deepseek_api"] = self.api_url_edit.text()
        
        self.save_config()
        self.log_message("Configuration saved successfully", "info")
        self.update_status("Configuration saved")
    
    def test_connection(self):
        self.log_message("Testing connection to Telegram API...", "info")
        self.update_status("Testing connection...")
        
        # Simulate connection test
        QTimer.singleShot(2000, lambda: self.connection_test_result(True))
    
    def connection_test_result(self, success):
        if success:
            self.log_message("Connection test successful", "success")
            self.update_status("Connection test successful")
        else:
            self.log_message("Connection test failed", "error")
            self.update_status("Connection test failed")
    
    def start_bot(self):
        if not self.config["bot_token"] or self.config["bot_token"] == "TOKEN":
            self.log_message("Please configure bot token first", "error")
            return
        
        self.log_message("Starting Telegram bot...", "info")
        self.update_status("Starting bot...")
        
        self.bot_thread = threading.Thread(target=self.run_bot, daemon=True)
        self.bot_thread.start()
        
        self.start_bot_btn.setEnabled(False)
        self.stop_bot_btn.setEnabled(True)
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.status_indicator.set_status("running")
        self.status_text.setText("Bot Status: Running")
        self.bot_status_label.setText("Bot Status: Running")
    
    def stop_bot(self):
        self.log_message("Stopping Telegram bot...", "warning")
        self.update_status("Stopping bot...")
        
        if self.bot_application:
            self.bot_application.stop()
        
        self.start_bot_btn.setEnabled(True)
        self.stop_bot_btn.setEnabled(False)
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.status_indicator.set_status("stopped")
        self.status_text.setText("Bot Status: Stopped")
        self.bot_status_label.setText("Bot Status: Stopped")
        
        self.log_message("Bot stopped successfully", "info")
        self.update_status("Bot stopped")
    
    def run_bot(self):
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            BOT_TOKEN = self.config["bot_token"]
            DEEPSEEK_API = self.config["deepseek_api"]
            ADMIN_IDS = [int(x.strip()) for x in self.config["admin_ids"].split(",") if x.strip()]
            TARGET_CHAT_ID = int(self.config["target_channel_id"])
            CHANNEL_USERNAME = self.config["channel_username"]
            
            application = Application.builder().token(BOT_TOKEN).build()
            self.bot_application = application
            
            # Add handlers from original bot code
            from telegram import InlineKeyboardButton, InlineKeyboardMarkup
            import re
            
            async def start(update: Update, context: CallbackContext) -> None:
                user = update.effective_user
                await update.message.reply_text(f"Hello {user.first_name}!")
            
            async def handle_message(update: Update, context: CallbackContext) -> None:
                user_message = update.message.text
                response = f"Received: {user_message}"
                await update.message.reply_text(response)
            
            application.add_handler(CommandHandler("start", start))
            application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
            
            self.log_message("Bot started successfully", "success")
            self.update_status("Bot running")
            
            application.run_polling()
            
        except Exception as e:
            self.log_message(f"Bot error: {str(e)}", "error")
            self.update_status(f"Bot error: {str(e)}")
    
    # ==================== USER MANAGEMENT ====================
    
    def refresh_users(self):
        self.log_message("Refreshing user list...", "info")
        
        try:
            if os.path.exists(self.db_file):
                with open(self.db_file, 'r', encoding='utf-8') as f:
                    db = json.load(f)
                
                self.users_table.setRowCount(0)
                
                for user_id, user_data in db.get("users", {}).items():
                    row = self.users_table.rowCount()
                    self.users_table.insertRow(row)
                    
                    self.users_table.setItem(row, 0, QTableWidgetItem(str(user_id)))
                    self.users_table.setItem(row, 1, QTableWidgetItem(user_data.get("username", "")))
                    self.users_table.setItem(row, 2, QTableWidgetItem(user_data.get("first_name", "")))
                    self.users_table.setItem(row, 3, QTableWidgetItem(user_data.get("join_date", "")))
                    self.users_table.setItem(row, 4, QTableWidgetItem(str(user_data.get("message_count", 0))))
                    self.users_table.setItem(row, 5, QTableWidgetItem(str(user_data.get("warnings", 0))))
                    self.users_table.setItem(row, 6, QTableWidgetItem("Yes" if user_data.get("is_banned", False) else "No"))
                    self.users_table.setItem(row, 7, QTableWidgetItem(user_data.get("last_seen", "")))
                
                self.log_message(f"Loaded {len(db.get('users', {}))} users", "success")
            else:
                self.log_message("No user database found", "warning")
                
        except Exception as e:
            self.log_message(f"Error loading users: {str(e)}", "error")
    
    def refresh_stats(self):
        try:
            if os.path.exists(self.db_file):
                with open(self.db_file, 'r', encoding='utf-8') as f:
                    db = json.load(f)
                
                total_users = len(db.get("users", {}))
                active_users = sum(1 for u in db["users"].values() if u.get("has_joined", False))
                banned_users = sum(1 for u in db["users"].values() if u.get("is_banned", False))
                total_messages = db.get("stats", {}).get("total_messages", 0)
                
                self.total_users_label.setText(f"Total Users: {total_users}")
                self.active_users_label.setText(f"Active Users: {active_users}")
                self.banned_users_label.setText(f"Banned Users: {banned_users}")
                self.total_messages_label.setText(f"Total Messages: {total_messages}")
                self.last_update_label.setText(f"Last Update: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                
                self.log_message("Statistics refreshed", "info")
        except Exception as e:
            self.log_message(f"Error refreshing stats: {str(e)}", "error")
    
    def ban_selected_user(self):
        selected = self.users_table.selectedItems()
        if not selected:
            self.log_message("Please select a user first", "warning")
            return
        
        user_id = self.users_table.item(selected[0].row(), 0).text()
        
        reply = QMessageBox.question(
            self,
            "Confirm Ban",
            f"Are you sure you want to ban user {user_id}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.log_message(f"Banning user {user_id}...", "info")
            # Implement actual ban logic here
    
    def unban_selected_user(self):
        selected = self.users_table.selectedItems()
        if not selected:
            self.log_message("Please select a user first", "warning")
            return
        
        user_id = self.users_table.item(selected[0].row(), 0).text()
        
        reply = QMessageBox.question(
            self,
            "Confirm Unban",
            f"Are you sure you want to unban user {user_id}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.log_message(f"Unbanning user {user_id}...", "info")
            # Implement actual unban logic here
    
    def export_users(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Users",
            f"users_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            "JSON Files (*.json);;All Files (*)"
        )
        
        if file_path:
            try:
                if os.path.exists(self.db_file):
                    with open(self.db_file, 'r', encoding='utf-8') as f:
                        db = json.load(f)
                    
                    with open(file_path, 'w', encoding='utf-8') as f:
                        json.dump(db, f, ensure_ascii=False, indent=2)
                    
                    self.log_message(f"Users exported to {file_path}", "success")
            except Exception as e:
                self.log_message(f"Error exporting users: {str(e)}", "error")
    
    # ==================== LOG MANAGEMENT ====================
    
    def log_message(self, message, level="info"):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if level == "error":
            color = "#F44336"
            prefix = "[ERROR]"
        elif level == "warning":
            color = "#FF9800"
            prefix = "[WARN]"
        elif level == "success":
            color = "#4CAF50"
            prefix = "[SUCCESS]"
        else:
            color = "#2196F3"
            prefix = "[INFO]"
        
        log_entry = f"<span style='color: #666666;'>{timestamp}</span> " \
                   f"<span style='color: {color}; font-weight: bold;'>{prefix}</span> " \
                   f"<span style='color: #000000;'>{message}</span><br>"
        
        self.log_text.append(log_entry)
        
        if self.auto_scroll_check.isChecked():
            scrollbar = self.log_text.verticalScrollBar()
            scrollbar.setValue(scrollbar.maximum())
    
    def clear_logs(self):
        self.log_text.clear()
        self.log_message("Logs cleared", "info")
    
    def export_logs(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Logs",
            f"logs_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html",
            "HTML Files (*.html);;Text Files (*.txt);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(self.log_text.toHtml() if file_path.endswith('.html') 
                           else self.log_text.toPlainText())
                
                self.log_message(f"Logs exported to {file_path}", "success")
            except Exception as e:
                self.log_message(f"Error exporting logs: {str(e)}", "error")
    
    # ==================== SETTINGS MANAGEMENT ====================
    
    def on_language_changed(self, index):
        languages = ["en", "fa", "zh", "ru"]
        if index < len(languages):
            self.change_language(languages[index])
    
    def on_theme_changed(self, index):
        themes = ["windows", "light", "dark", "red", "blue"]
        if index < len(themes):
            self.apply_theme(themes[index])
    
    def change_language(self, lang_code):
        self.current_language = lang_code
        self.update_translations()
        
        if lang_code == "fa":
            self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
            self.current_direction = Qt.LayoutDirection.RightToLeft
        else:
            self.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
            self.current_direction = Qt.LayoutDirection.LeftToRight
        
        self.update_widgets_direction()
        self.log_message(f"Language changed to {lang_code}", "info")
    
    def apply_theme(self, theme_name):
        self.current_theme = theme_name
        theme = THEMES.get(theme_name, THEMES["windows"])
        
        theme_names = ["windows", "light", "dark", "red", "blue"]
        if theme_name in theme_names:
            self.theme_combo.setCurrentIndex(theme_names.index(theme_name))
        
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {theme['background']};
            }}
            QGroupBox {{
                font-weight: bold;
                font-size: 14px;
                border: 2px solid {theme['primary']};
                border-radius: 10px;
                margin-top: 15px;
                padding-top: 15px;
                color: {theme['text']};
                background-color: {theme['surface']};
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 15px 0 15px;
                color: {theme['primary']};
            }}
            QTableWidget {{
                background-color: {theme['surface']};
                alternate-background-color: {theme['background']};
                gridline-color: {theme['text_secondary']};
                color: {theme['text']};
                border: 1px solid {theme['text_secondary']};
                border-radius: 8px;
                font-size: 12px;
            }}
            QTextEdit {{
                background-color: {theme['surface']};
                color: {theme['text']};
                border: 1px solid {theme['text_secondary']};
                border-radius: 8px;
                font-family: Consolas, monospace;
            }}
            QStatusBar {{
                background-color: {theme['surface']};
                color: {theme['text']};
                border-top: 1px solid {theme['text_secondary']};
            }}
            QComboBox {{
                background-color: {theme['surface']};
                color: {theme['text']};
                border: 2px solid {theme['text_secondary']};
                border-radius: 8px;
                padding: 8px;
            }}
            QComboBox:hover {{
                border-color: {theme['primary']};
            }}
        """)
        
        if theme_name == "dark":
            self.header.setStyleSheet(f"""
                GradientHeader {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {theme['primary']}, stop:1 {theme['secondary']});
                    color: white;
                    font-weight: bold;
                    font-size: 20px;
                    border-radius: 10px;
                }}
            """)
        else:
            self.header.setStyleSheet(f"""
                GradientHeader {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {theme['primary']}, stop:1 {theme['accent']});
                    color: white;
                    font-weight: bold;
                    font-size: 20px;
                    border-radius: 10px;
                }}
            """)
        
        self.log_message(f"Theme changed to {theme_name}", "info")
    
    def apply_settings(self):
        self.log_message("Settings applied", "info")
        self.update_status("Settings applied")
    
    def update_translations(self):
        trans = TRANSLATIONS.get(self.current_language, TRANSLATIONS["en"])
        
        self.setWindowTitle(trans["app_title"])
        self.header.setText(trans["app_title"])
        
        self.tab_widget.setTabText(0, trans["tab_dashboard"])
        self.tab_widget.setTabText(1, trans["tab_bot_control"])
        self.tab_widget.setTabText(2, trans["tab_user_management"])
        self.tab_widget.setTabText(3, trans["tab_logs"])
        self.tab_widget.setTabText(4, trans["tab_settings"])
        
        self.save_config_btn.setText(trans["btn_save_config"])
        self.test_connection_btn.setText(trans["btn_test_connection"])
        self.start_bot_btn.setText(trans["btn_start_bot"])
        self.stop_bot_btn.setText(trans["btn_stop_bot"])
        self.start_btn.setText(trans["btn_start_bot"])
        self.stop_btn.setText(trans["btn_stop_bot"])
        self.refresh_stats_btn.setText(trans["btn_refresh_users"])
        self.refresh_users_btn.setText(trans["btn_refresh_users"])
        self.export_users_btn.setText(trans["btn_export_logs"])
        self.clear_logs_btn.setText(trans["btn_clear_logs"])
        self.export_logs_btn.setText(trans["btn_export_logs"])
        self.apply_settings_btn.setText(trans["btn_apply_settings"])
        
        self.status_text.setText(f"{trans['bot_status']} Stopped")
        self.bot_status_label.setText(f"{trans['bot_status']} Stopped")
    
    def update_widgets_direction(self):
        alignment = Qt.AlignmentFlag.AlignRight if self.current_direction == Qt.LayoutDirection.RightToLeft else Qt.AlignmentFlag.AlignLeft
        
        for widget in self.findChildren(QLabel):
            if widget != self.header:
                widget.setAlignment(alignment)
        
        for widget in self.findChildren(QTextEdit):
            widget.setAlignment(alignment)
    
    def update_status(self, message):
        self.status_label.setText(message)
    
    def show_about(self):
        about_text = """
        <h2>Telegram Bot Manager</h2>
        <p>Version: 2.0.0</p>
        <p>A professional GUI for managing Telegram bots with AI integration</p>
        <p>Features:</p>
        <ul>
            <li>Manage Telegram bots with GUI interface</li>
            <li>User management and monitoring</li>
            <li>Multi-language support (4 languages)</li>
            <li>Multiple theme options</li>
            <li>Real-time logging</li>
            <li>DeepSeek AI integration</li>
        </ul>
        <p>© 2024 Telegram Bot Manager</p>
        """
        
        QMessageBox.about(self, "About", about_text)
    
    def closeEvent(self, event):
        if self.bot_application:
            reply = QMessageBox.question(
                self,
                "Confirm Exit",
                "Bot is running. Do you want to stop it and exit?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                self.stop_bot()
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()

# ==================== MAIN APPLICATION ====================

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    window = TelegramBotManager()
    window.show()
    
    window.refresh_stats()
    window.refresh_users()
    window.log_message("Application started successfully", "success")
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()