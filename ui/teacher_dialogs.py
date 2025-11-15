from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QLineEdit, QMessageBox, QComboBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from ui.attendance_dialog import AttendanceVerification
import random
import string

class CreateAttendanceCodeDialog(QDialog):
    """Dialog for teachers to create attendance code"""
    
    def __init__(self, teacher_name, date, parent=None):
        super().__init__(parent)
        self.teacher_name = teacher_name
        self.date = date
        self.generated_code = None
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Tạo mã điểm danh')
        self.setFixedSize(500, 400)
        self.setModal(True)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        # Title
        title = QLabel('<b>Tạo mã điểm danh mới</b>')
        title.setFont(QFont('Times New Roman', 18))
        title.setStyleSheet('color: #2c3e50;')
        title.setAlignment(Qt.AlignCenter)
        
        # Date info
        date_label = QLabel(f'📅 Ngày: {self.date}')
        date_label.setFont(QFont('Times New Roman', 12))
        date_label.setStyleSheet('color: #7f8c8d;')
        date_label.setAlignment(Qt.AlignCenter)
        
        # Course selection
        course_label = QLabel('<b>Chọn môn học:</b>')
        course_label.setFont(QFont('Times New Roman', 11))
        course_label.setStyleSheet('color: #2c3e50;')
        
        self.course_combo = QComboBox()
        self.course_combo.addItems([
            'Toán cao cấp A1',
            'Vật lý đại cương', 
            'Lập trình Python',
            'Hóa học hữu cơ'
        ])
        self.course_combo.setFont(QFont('Times New Roman', 11))
        self.course_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #ddd;
                border-radius: 8px;
                background-color: white;
            }
            QComboBox:focus {
                border: 2px solid #5dade2;
            }
        """)
        
        # Session selection
        session_label = QLabel('<b>Học kỳ:</b>')
        session_label.setFont(QFont('Times New Roman', 11))
        session_label.setStyleSheet('color: #2c3e50;')
        
        self.session_combo = QComboBox()
        self.session_combo.addItems(['2025', '2024', '2023'])
        self.session_combo.setFont(QFont('Times New Roman', 11))
        self.session_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #ddd;
                border-radius: 8px;
                background-color: white;
            }
        """)
        
        # Generated code display
        self.code_display = QLineEdit()
        self.code_display.setReadOnly(True)
        self.code_display.setPlaceholderText('Mã sẽ được tạo tự động')
        self.code_display.setFont(QFont('Arial', 16, QFont.Bold))
        self.code_display.setAlignment(Qt.AlignCenter)
        self.code_display.setStyleSheet("""
            QLineEdit {
                padding: 15px;
                border: 3px solid #2ecc71;
                border-radius: 10px;
                background-color: #ecf9f2;
                color: #27ae60;
                letter-spacing: 4px;
            }
        """)
        
        # Buttons
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)
        
        generate_btn = QPushButton('🎲 Tạo mã')
        generate_btn.setFont(QFont('Times New Roman', 11))
        generate_btn.setCursor(Qt.PointingHandCursor)
        generate_btn.setFixedHeight(45)
        generate_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        generate_btn.clicked.connect(self.generate_code)
        
        save_btn = QPushButton('💾 Lưu mã')
        save_btn.setFont(QFont('Times New Roman', 11))
        save_btn.setCursor(Qt.PointingHandCursor)
        save_btn.setFixedHeight(45)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #2ecc71;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #27ae60;
            }
        """)
        save_btn.clicked.connect(self.save_code)
        
        cancel_btn = QPushButton('Hủy')
        cancel_btn.setFont(QFont('Times New Roman', 11))
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setFixedHeight(45)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        cancel_btn.clicked.connect(self.reject)
        
        buttons_layout.addWidget(generate_btn)
        buttons_layout.addWidget(save_btn)
        buttons_layout.addWidget(cancel_btn)
        
        # Add widgets to layout
        layout.addWidget(title)
        layout.addWidget(date_label)
        layout.addWidget(course_label)
        layout.addWidget(self.course_combo)
        layout.addWidget(session_label)
        layout.addWidget(self.session_combo)
        layout.addWidget(QLabel('<b>Mã điểm danh:</b>'))
        layout.addWidget(self.code_display)
        layout.addLayout(buttons_layout)
        
        self.setLayout(layout)
        
        # Set style for dialog
        self.setStyleSheet("""
            QDialog {
                background-color: white;
            }
        """)
        
    def generate_code(self):
        """Generate a random attendance code"""
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        self.generated_code = code
        self.code_display.setText(code)
        
    def save_code(self):
        """Save the generated code"""
        if not self.generated_code:
            QMessageBox.warning(self, 'Lỗi', 'Vui lòng tạo mã trước khi lưu!')
            return
        
        # Save to verification system
        course = self.course_combo.currentText()
        session = self.session_combo.currentText()
        
        AttendanceVerification.generate_code(
            course=course,
            session=session,
            date=self.date,
            teacher=self.teacher_name
        )
        
        # Actually set the generated code
        AttendanceVerification.active_codes[self.generated_code] = {
            'course': course,
            'session': session,
            'date': self.date,
            'teacher': self.teacher_name,
            'valid': True
        }
        
        QMessageBox.information(
            self, 
            'Thành công', 
            f'Mã điểm danh "{self.generated_code}" đã được tạo!\n\n'
            f'Môn: {course}\n'
            f'Học kỳ: {session}\n'
            f'Ngày: {self.date}\n\n'
            f'Sinh viên có thể sử dụng mã này để điểm danh.'
        )
        self.accept()
    
    def get_code(self):
        return self.generated_code


class AttendanceReportDialog(QDialog):
    """Dialog to show attendance report"""
    
    def __init__(self, teacher_name, parent=None):
        super().__init__(parent)
        self.teacher_name = teacher_name
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Báo cáo điểm danh')
        self.setMinimumSize(700, 500)
        self.setModal(True)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        # Title
        title = QLabel('<b>Báo cáo điểm danh</b>')
        title.setFont(QFont('Times New Roman', 20))
        title.setStyleSheet('color: #2c3e50;')
        title.setAlignment(Qt.AlignCenter)
        
        # Filter section
        filter_frame = QFrame()
        filter_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        filter_layout = QHBoxLayout()
        
        course_filter = QComboBox()
        course_filter.addItems(['Tất cả môn học', 'Toán cao cấp A1', 'Vật lý đại cương'])
        course_filter.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
        """)
        
        date_filter = QComboBox()
        date_filter.addItems(['Hôm nay', 'Tuần này', 'Tháng này', 'Tất cả'])
        date_filter.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
        """)
        
        filter_layout.addWidget(QLabel('Môn học:'))
        filter_layout.addWidget(course_filter)
        filter_layout.addWidget(QLabel('Thời gian:'))
        filter_layout.addWidget(date_filter)
        filter_layout.addStretch()
        filter_frame.setLayout(filter_layout)
        
        # Statistics
        stats_frame = QFrame()
        stats_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 2px solid #5dade2;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        stats_layout = QHBoxLayout()
        
        total_label = QLabel('<b>Tổng sinh viên:</b> 45')
        total_label.setFont(QFont('Times New Roman', 12))
        
        present_label = QLabel('<b>Đã điểm danh:</b> <span style="color: #2ecc71;">38</span>')
        present_label.setFont(QFont('Times New Roman', 12))
        
        absent_label = QLabel('<b>Vắng:</b> <span style="color: #e74c3c;">7</span>')
        absent_label.setFont(QFont('Times New Roman', 12))
        
        rate_label = QLabel('<b>Tỉ lệ:</b> <span style="color: #3498db;">84.4%</span>')
        rate_label.setFont(QFont('Times New Roman', 12))
        
        stats_layout.addWidget(total_label)
        stats_layout.addWidget(present_label)
        stats_layout.addWidget(absent_label)
        stats_layout.addWidget(rate_label)
        stats_layout.addStretch()
        stats_frame.setLayout(stats_layout)
        
        # Student list
        from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView
        
        table = QTableWidget()
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(['Mã SV', 'Họ tên', 'Lớp', 'Thời gian', 'Trạng thái'])
        table.setRowCount(10)
        
        # Sample data
        students = [
            ['SV001', 'Nguyễn Văn A', 'CNTT01', '08:15', 'Có mặt'],
            ['SV002', 'Trần Thị B', 'CNTT01', '08:18', 'Có mặt'],
            ['SV003', 'Lê Văn C', 'CNTT01', '08:20', 'Có mặt'],
            ['SV004', 'Phạm Thị D', 'CNTT01', '-', 'Vắng'],
            ['SV005', 'Hoàng Văn E', 'CNTT01', '08:25', 'Có mặt'],
            ['SV006', 'Võ Thị F', 'CNTT01', '08:30', 'Muộn'],
            ['SV007', 'Đặng Văn G', 'CNTT01', '08:16', 'Có mặt'],
            ['SV008', 'Bùi Thị H', 'CNTT01', '-', 'Vắng'],
            ['SV009', 'Trịnh Văn I', 'CNTT01', '08:19', 'Có mặt'],
            ['SV010', 'Ngô Thị K', 'CNTT01', '08:22', 'Có mặt'],
        ]
        
        for i, student in enumerate(students):
            for j, value in enumerate(student):
                item = QTableWidgetItem(value)
                item.setFont(QFont('Times New Roman', 10))
                
                # Color code status
                if j == 4:
                    if value == 'Có mặt':
                        item.setForeground(Qt.darkGreen)
                    elif value == 'Vắng':
                        item.setForeground(Qt.red)
                    else:
                        item.setForeground(Qt.darkYellow)
                
                table.setItem(i, j, item)
        
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #ddd;
                border-radius: 5px;
                gridline-color: #e0e0e0;
            }
            QHeaderView::section {
                background-color: #f8f9fa;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
        """)
        
        # Export button
        export_btn = QPushButton('📊 Xuất báo cáo Excel')
        export_btn.setFont(QFont('Times New Roman', 11))
        export_btn.setCursor(Qt.PointingHandCursor)
        export_btn.setFixedHeight(40)
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #2ecc71;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #27ae60;
            }
        """)
        
        close_btn = QPushButton('Đóng')
        close_btn.setFont(QFont('Times New Roman', 11))
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setFixedHeight(40)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        close_btn.clicked.connect(self.accept)
        
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(export_btn)
        btn_layout.addWidget(close_btn)
        btn_layout.addStretch()
        
        # Add widgets to layout
        layout.addWidget(title)
        layout.addWidget(filter_frame)
        layout.addWidget(stats_frame)
        layout.addWidget(QLabel('<b>Danh sách sinh viên:</b>'))
        layout.addWidget(table)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
        
        self.setStyleSheet("""
            QDialog {
                background-color: #f5f5f5;
            }
        """)
