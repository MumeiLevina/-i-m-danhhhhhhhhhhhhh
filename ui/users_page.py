from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QTableWidget, QTableWidgetItem,
                             QHeaderView, QLineEdit)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class UsersPage(QWidget):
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
        header_layout = QHBoxLayout()
        
        header_label = QLabel('<b>Quản lý Người dùng</b>')
        header_label.setFont(QFont('Times New Roman', 24))
        header_label.setStyleSheet('color: #2c3e50;')
        
        add_btn = QPushButton('+ Thêm người dùng')
        add_btn.setFont(QFont('Times New Roman', 10))
        add_btn.setCursor(Qt.PointingHandCursor)
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #5dade2;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #3498db;
            }
        """)
        
        header_layout.addWidget(header_label)
        header_layout.addStretch()
        header_layout.addWidget(add_btn)
        
        # Search bar
        search_layout = QHBoxLayout()
        
        search_input = QLineEdit()
        search_input.setPlaceholderText('Tìm kiếm người dùng...')
        search_input.setFont(QFont('Times New Roman', 11))
        search_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
        """)
        
        search_layout.addWidget(search_input)
        
        # Users table
        table_frame = QFrame()
        table_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        
        table_layout = QVBoxLayout()
        
        table = QTableWidget()
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(['Họ tên', 'Email', 'Vai trò', 'Trạng thái', 'Hành động'])
        table.setRowCount(5)
        
        # Sample data
        users_data = [
            ['Nguyễn Văn A', 'nguyenvana@email.com', 'Sinh viên', 'Hoạt động'],
            ['Trần Thị B', 'tranthib@email.com', 'Giảng viên', 'Hoạt động'],
            ['Lê Văn C', 'levanc@email.com', 'Sinh viên', 'Hoạt động'],
            ['Phạm Thị D', 'phamthid@email.com', 'Quản lý', 'Hoạt động'],
            ['Hoàng Văn E', 'hoangvane@email.com', 'Sinh viên', 'Tạm khóa']
        ]
        
        for i, user in enumerate(users_data):
            for j, value in enumerate(user):
                item = QTableWidgetItem(value)
                item.setFont(QFont('Times New Roman', 10))
                table.setItem(i, j, item)
            
            # Action button
            action_btn = QPushButton('Sửa')
            action_btn.setCursor(Qt.PointingHandCursor)
            action_btn.setStyleSheet("""
                QPushButton {
                    background-color: #3498db;
                    color: white;
                    padding: 5px 15px;
                    border: none;
                    border-radius: 3px;
                }
                QPushButton:hover {
                    background-color: #2980b9;
                }
            """)
            table.setCellWidget(i, 4, action_btn)
        
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setStyleSheet("""
            QTableWidget {
                border: none;
                gridline-color: #e0e0e0;
            }
            QHeaderView::section {
                background-color: #f8f9fa;
                padding: 10px;
                border: none;
                font-weight: bold;
                color: #2c3e50;
            }
        """)
        
        table_layout.addWidget(table)
        table_frame.setLayout(table_layout)
        
        # Add to main layout
        main_layout.addLayout(header_layout)
        main_layout.addLayout(search_layout)
        main_layout.addWidget(table_frame)
        
        self.setLayout(main_layout)
