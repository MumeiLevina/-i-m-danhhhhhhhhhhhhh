from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QTableWidget, QTableWidgetItem,
                             QHeaderView, QComboBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from ui.session_detail_dialog import SessionDetailDialog

class SessionsPage(QWidget):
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
        
        header_label = QLabel('<b>Quản lý Buổi học</b>')
        header_label.setFont(QFont('Times New Roman', 24))
        header_label.setStyleSheet('color: #2c3e50;')
        
        # Only show add button for teachers and admins
        if self.role not in ['Student', 'Sinh viên']:
            add_btn = QPushButton('+ Thêm buổi học')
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
        else:
            header_layout.addWidget(header_label)
            header_layout.addStretch()
        
        # Filter section
        filter_layout = QHBoxLayout()
        
        course_filter = QComboBox()
        course_filter.addItems(['Tất cả khóa học', 'Toán cao cấp', 'Vật lý đại cương', 'Lập trình Python'])
        course_filter.setFont(QFont('Times New Roman', 10))
        course_filter.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
                min-width: 200px;
            }
        """)
        
        date_filter = QComboBox()
        date_filter.addItems(['Tuần này', 'Tháng này', 'Tháng trước', 'Tất cả'])
        date_filter.setFont(QFont('Times New Roman', 10))
        date_filter.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
                min-width: 150px;
            }
        """)
        
        filter_layout.addWidget(QLabel('Khóa học:'))
        filter_layout.addWidget(course_filter)
        filter_layout.addWidget(QLabel('Thời gian:'))
        filter_layout.addWidget(date_filter)
        filter_layout.addStretch()
        
        # Sessions table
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
        table.setColumnCount(7)
        table.setHorizontalHeaderLabels(['Ngày', 'Giờ', 'Khóa học', 'Phòng', 'Giảng viên', 'Trạng thái', 'Hành động'])
        table.setRowCount(8)
        
        # Sample data
        all_sessions = [
            ['15/11/2025', '08:00-10:00', 'Toán cao cấp A1', 'A101', 'TS. Nguyễn Văn A', 'Đã hoàn thành'],
            ['15/11/2025', '10:15-12:15', 'Vật lý đại cương', 'B205', 'PGS. Trần Thị B', 'Đang diễn ra'],
            ['15/11/2025', '13:30-15:30', 'Lập trình Python', 'C302', 'ThS. Lê Văn C', 'Sắp diễn ra'],
            ['16/11/2025', '08:00-10:00', 'Hóa học hữu cơ', 'D104', 'TS. Phạm Thị D', 'Đã lên lịch'],
            ['16/11/2025', '10:15-12:15', 'Kinh tế vi mô', 'A201', 'PGS. Hoàng Văn E', 'Đã lên lịch'],
            ['17/11/2025', '08:00-10:00', 'Tiếng Anh chuyên ngành', 'B101', 'ThS. Võ Thị F', 'Đã lên lịch'],
            ['17/11/2025', '13:30-15:30', 'Cơ sở dữ liệu', 'C401', 'TS. Đặng Văn G', 'Đã lên lịch'],
            ['18/11/2025', '08:00-10:00', 'Marketing căn bản', 'A301', 'ThS. Bùi Thị H', 'Đã lên lịch'],
            ['19/11/2025', '08:00-10:00', 'Toán cao cấp A1', 'A101', 'TS. Nguyễn Văn A', 'Đã lên lịch'],
            ['20/11/2025', '08:00-10:00', 'Toán cao cấp A1', 'A101', 'John Smith', 'Đã lên lịch'],
        ]
        
        # Filter sessions by teacher if role is Teacher
        if self.role in ['Teacher', 'Giảng viên']:
            sessions_data = [s for s in all_sessions if s[4] == self.username or s[4] == 'John Smith']
        else:
            sessions_data = all_sessions
        
        table.setRowCount(len(sessions_data))
        
        for i, session in enumerate(sessions_data):
            for j, value in enumerate(session):
                item = QTableWidgetItem(value)
                item.setFont(QFont('Times New Roman', 10))
                
                # Color code status
                if j == 5:  # Status column
                    if value == 'Đã hoàn thành':
                        item.setForeground(Qt.darkGreen)
                    elif value == 'Đang diễn ra':
                        item.setForeground(Qt.blue)
                    elif value == 'Sắp diễn ra':
                        item.setForeground(Qt.darkYellow)
                    else:
                        item.setForeground(Qt.gray)
                
                table.setItem(i, j, item)
            
            # Action buttons
            action_widget = QWidget()
            action_layout = QHBoxLayout()
            action_layout.setContentsMargins(5, 2, 5, 2)
            
            view_btn = QPushButton('Xem')
            view_btn.setCursor(Qt.PointingHandCursor)
            view_btn.setStyleSheet("""
                QPushButton {
                    background-color: #3498db;
                    color: white;
                    padding: 5px 10px;
                    border: none;
                    border-radius: 3px;
                }
                QPushButton:hover {
                    background-color: #2980b9;
                }
            """)
            # Connect view button to show session details
            session_data = {
                'date': session[0],
                'time': session[1],
                'course': session[2],
                'room': session[3],
                'teacher': session[4],
                'status': session[5]
            }
            view_btn.clicked.connect(lambda checked, data=session_data: self.show_session_detail(data))
            
            action_layout.addWidget(view_btn)
            
            # Only show edit button for teachers and admins
            if self.role not in ['Student', 'Sinh viên']:
                edit_btn = QPushButton('Sửa')
                edit_btn.setCursor(Qt.PointingHandCursor)
                edit_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #95a5a6;
                        color: white;
                        padding: 5px 10px;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #7f8c8d;
                    }
                """)
                action_layout.addWidget(edit_btn)
            
            action_widget.setLayout(action_layout)
            
            table.setCellWidget(i, 6, action_widget)
        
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
        main_layout.addLayout(filter_layout)
        main_layout.addWidget(table_frame)
        
        self.setLayout(main_layout)
    
    def show_session_detail(self, session_data):
        """Show dialog with session details and topics"""
        dialog = SessionDetailDialog(session_data, self)
        dialog.exec()
