from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QGridLayout)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class DashboardPage(QWidget):
    def __init__(self, username='User', role='Admin'):
        super().__init__()
        self.username = username
        self.role = role
        self.init_ui()
        
    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Header
        header_label = QLabel('<b>Tổng quan</b>')
        header_label.setFont(QFont('Times New Roman', 24))
        header_label.setStyleSheet('color: #2c3e50;')
        
        subtitle = QLabel('Thống kê tổng quan hệ thống')
        subtitle.setFont(QFont('Times New Roman', 11))
        subtitle.setStyleSheet('color: #7f8c8d;')
        
        # Statistics cards
        stats_layout = QGridLayout()
        stats_layout.setSpacing(20)
        
        # Card 1: Total Students
        students_card = self.create_stat_card('👥 Tổng số sinh viên', '1,234', '#3498db')
        stats_layout.addWidget(students_card, 0, 0)
        
        # Card 2: Total Courses
        courses_card = self.create_stat_card('📚 Tổng số khóa học', '45', '#2ecc71')
        stats_layout.addWidget(courses_card, 0, 1)
        
        # Card 3: Active Classes
        classes_card = self.create_stat_card('🏫 Lớp đang hoạt động', '28', '#f39c12')
        stats_layout.addWidget(classes_card, 0, 2)
        
        # Card 4: Attendance Rate
        attendance_card = self.create_stat_card('✓ Tỉ lệ điểm danh', '92%', '#e74c3c')
        stats_layout.addWidget(attendance_card, 0, 3)
        
        # Recent Activity
        activity_frame = QFrame()
        activity_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        
        activity_layout = QVBoxLayout()
        
        activity_title = QLabel('<b>Hoạt động gần đây</b>')
        activity_title.setFont(QFont('Times New Roman', 16))
        activity_title.setStyleSheet('color: #2c3e50;')
        
        activity_list = QLabel(
            '• Điểm danh lớp Toán học - 10:30 AM<br>'
            '• Thêm sinh viên mới - 09:15 AM<br>'
            '• Cập nhật điểm số - 08:45 AM<br>'
            '• Tạo khóa học mới - Hôm qua'
        )
        activity_list.setFont(QFont('Times New Roman', 11))
        activity_list.setStyleSheet('color: #555; line-height: 1.6;')
        
        activity_layout.addWidget(activity_title)
        activity_layout.addWidget(activity_list)
        activity_layout.addStretch()
        
        activity_frame.setLayout(activity_layout)
        
        # Add to main layout
        main_layout.addWidget(header_label)
        main_layout.addWidget(subtitle)
        main_layout.addLayout(stats_layout)
        main_layout.addWidget(activity_frame)
        main_layout.addStretch()
        
        self.setLayout(main_layout)
        
    def create_stat_card(self, title, value, color):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 10px;
                border-left: 4px solid {color};
                padding: 20px;
            }}
        """)
        
        layout = QVBoxLayout()
        
        title_label = QLabel(title)
        title_label.setFont(QFont('Times New Roman', 11))
        title_label.setStyleSheet('color: #7f8c8d;')
        
        value_label = QLabel(value)
        value_label.setFont(QFont('Arial', 28, QFont.Bold))
        value_label.setStyleSheet(f'color: {color};')
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        
        card.setLayout(layout)
        return card
