from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QStackedWidget, QFrame)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from ui.attendance_page import AttendancePage
from ui.dashboard_page import DashboardPage
from ui.users_page import UsersPage
from ui.courses_page import CoursesPage
from ui.sessions_page import SessionsPage
from ui.grades_page import GradesPage
from ui.reports_page import ReportsPage

class MainWindow(QMainWindow):
    def __init__(self, username, role='Super Admin'):
        super().__init__()
        self.username = username
        self.role = role
        self.current_page = 'attendance'
        self.menu_buttons = {}  # Store menu button references
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Hệ thống Quản lý Điểm danh')
        self.setGeometry(100, 100, 1200, 700)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #e8e0dd;
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Sidebar
        sidebar = self.create_sidebar()
        
        # Content area
        self.content_area = QStackedWidget()
        self.content_area.setStyleSheet("""
            QStackedWidget {
                background-color: #e8e0dd;
            }
        """)
        
        # Add pages
        self.dashboard_page = DashboardPage(self.username, self.role)
        self.users_page = UsersPage(self.username, self.role)
        self.attendance_page = AttendancePage(self.username, self.role)
        self.courses_page = CoursesPage(self.username, self.role)
        self.sessions_page = SessionsPage(self.username, self.role)
        self.grades_page = GradesPage(self.username, self.role)
        self.reports_page = ReportsPage(self.username, self.role)
        
        self.content_area.addWidget(self.dashboard_page)
        self.content_area.addWidget(self.users_page)
        self.content_area.addWidget(self.attendance_page)
        self.content_area.addWidget(self.courses_page)
        self.content_area.addWidget(self.sessions_page)
        self.content_area.addWidget(self.grades_page)
        self.content_area.addWidget(self.reports_page)
        
        # Add to main layout
        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.content_area)
        
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
        
    def create_sidebar(self):
        sidebar = QFrame()
        sidebar.setFixedWidth(250)
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #2c3e50;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Logo area
        logo_frame = QFrame()
        logo_frame.setStyleSheet("""
            QFrame {
                background-color: #34495e;
                padding: 20px;
            }
        """)
        logo_layout = QVBoxLayout()
        
        logo_label = QLabel('<b>Quản lý<br>Điểm danh</b>')
        logo_label.setFont(QFont('Times New Roman', 16))
        logo_label.setStyleSheet('color: white; padding: 10px;')
        logo_label.setAlignment(Qt.AlignLeft)
        
        logo_layout.addWidget(logo_label)
        logo_frame.setLayout(logo_layout)
        
        # Menu items
        menu_frame = QFrame()
        menu_layout = QVBoxLayout()
        menu_layout.setContentsMargins(0, 20, 0, 0)
        menu_layout.setSpacing(0)
        
        # Dashboard button
        self.menu_buttons['dashboard'] = self.create_menu_button('☰  Tổng quan', 'dashboard')
        menu_layout.addWidget(self.menu_buttons['dashboard'])
        
        # User Management button
        self.menu_buttons['users'] = self.create_menu_button('👥  Quản lý người dùng', 'users')
        menu_layout.addWidget(self.menu_buttons['users'])
        
        # Academic section label
        academic_label = QLabel('  HỌC VỤ')
        academic_label.setFont(QFont('Times New Roman', 9, QFont.Bold))
        academic_label.setStyleSheet('color: #7f8c8d; padding: 15px 20px 10px 20px;')
        menu_layout.addWidget(academic_label)
        
        # Attendance button (active)
        self.menu_buttons['attendance'] = self.create_menu_button('▶  Điểm danh', 'attendance', active=True)
        menu_layout.addWidget(self.menu_buttons['attendance'])
        
        # Other menu items
        self.menu_buttons['learning'] = self.create_menu_button('▶  Lớp học phần', 'learning')
        menu_layout.addWidget(self.menu_buttons['learning'])
        
        self.menu_buttons['session'] = self.create_menu_button('▶  Buổi học', 'session')
        menu_layout.addWidget(self.menu_buttons['session'])
        
        self.menu_buttons['grade'] = self.create_menu_button('▶  Điểm số', 'grade')
        menu_layout.addWidget(self.menu_buttons['grade'])
        
        self.menu_buttons['certificate'] = self.create_menu_button('▶  Báo cáo', 'certificate')
        menu_layout.addWidget(self.menu_buttons['certificate'])
        
        menu_layout.addStretch()
        
        # Settings button at bottom
        self.menu_buttons['settings'] = self.create_menu_button('⚙  Cài đặt', 'settings')
        menu_layout.addWidget(self.menu_buttons['settings'])
        
        menu_frame.setLayout(menu_layout)
        
        # User info at bottom
        user_frame = QFrame()
        user_frame.setStyleSheet("""
            QFrame {
                background-color: #34495e;
                padding: 15px;
            }
        """)
        user_layout = QVBoxLayout()
        
        user_label = QLabel(f'{self.username}')
        user_label.setFont(QFont('Arial', 11, QFont.Bold))
        user_label.setStyleSheet('color: white;')
        
        role_label = QLabel(self.role)
        role_label.setFont(QFont('Arial', 9))
        role_label.setStyleSheet('color: #bdc3c7;')
        
        user_layout.addWidget(user_label)
        user_layout.addWidget(role_label)
        user_frame.setLayout(user_layout)
        
        # Add all to sidebar
        layout.addWidget(logo_frame)
        layout.addWidget(menu_frame)
        layout.addWidget(user_frame)
        
        sidebar.setLayout(layout)
        return sidebar
        
    def create_menu_button(self, text, page_id, active=False):
        btn = QPushButton(text)
        btn.setFont(QFont('Times New Roman', 11))
        btn.setCursor(Qt.PointingHandCursor)
        
        if active:
            btn.setStyleSheet("""
                QPushButton {
                    text-align: left;
                    padding: 15px 20px;
                    border: none;
                    background-color: #4a6278;
                    color: white;
                    border-left: 4px solid #5dade2;
                }
            """)
        else:
            btn.setStyleSheet("""
                QPushButton {
                    text-align: left;
                    padding: 15px 20px;
                    border: none;
                    background-color: transparent;
                    color: #bdc3c7;
                }
                QPushButton:hover {
                    background-color: #34495e;
                    color: white;
                }
            """)
        
        btn.clicked.connect(lambda: self.switch_page(page_id))
        return btn
        
    def switch_page(self, page_id):
        # Update active menu button styling
        self.update_menu_buttons(page_id)
        
        # Switch to the selected page
        if page_id == 'dashboard':
            self.content_area.setCurrentWidget(self.dashboard_page)
        elif page_id == 'users':
            self.content_area.setCurrentWidget(self.users_page)
        elif page_id == 'attendance':
            self.content_area.setCurrentWidget(self.attendance_page)
        elif page_id == 'learning':
            self.content_area.setCurrentWidget(self.courses_page)
        elif page_id == 'session':
            self.content_area.setCurrentWidget(self.sessions_page)
        elif page_id == 'grade':
            self.content_area.setCurrentWidget(self.grades_page)
        elif page_id == 'certificate':
            self.content_area.setCurrentWidget(self.reports_page)
        # Add other pages as needed
    
    def update_menu_buttons(self, active_page):
        """Update the styling of menu buttons to highlight the active page"""
        # Store reference to buttons during creation
        for page_id, button in self.menu_buttons.items():
            if page_id == active_page:
                button.setStyleSheet("""
                    QPushButton {
                        text-align: left;
                        padding: 15px 20px;
                        border: none;
                        background-color: #4a6278;
                        color: white;
                        border-left: 4px solid #5dade2;
                    }
                """)
            else:
                button.setStyleSheet("""
                    QPushButton {
                        text-align: left;
                        padding: 15px 20px;
                        border: none;
                        background-color: transparent;
                        color: #bdc3c7;
                    }
                    QPushButton:hover {
                        background-color: #34495e;
                        color: white;
                    }
                """)
