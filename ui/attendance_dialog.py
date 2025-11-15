from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont

class AttendanceCodeDialog(QDialog):
    """Dialog for students to enter attendance code"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.attendance_code = None
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Nhập mã điểm danh')
        self.setFixedSize(400, 200)
        self.setModal(True)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        # Title
        title = QLabel('<b>Nhập mã điểm danh</b>')
        title.setFont(QFont('Times New Roman', 16))
        title.setStyleSheet('color: #2c3e50;')
        title.setAlignment(Qt.AlignCenter)
        
        # Description
        description = QLabel('Vui lòng nhập mã điểm danh do giảng viên cung cấp')
        description.setFont(QFont('Times New Roman', 10))
        description.setStyleSheet('color: #7f8c8d;')
        description.setAlignment(Qt.AlignCenter)
        description.setWordWrap(True)
        
        # Code input
        self.code_input = QLineEdit()
        self.code_input.setPlaceholderText('Nhập mã điểm danh (VD: ABC123)')
        self.code_input.setFont(QFont('Times New Roman', 12))
        self.code_input.setAlignment(Qt.AlignCenter)
        self.code_input.setStyleSheet("""
            QLineEdit {
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 8px;
                background-color: #f8f9fa;
                color: #2c3e50;
                font-weight: bold;
                letter-spacing: 2px;
            }
            QLineEdit:focus {
                border: 2px solid #5dade2;
                background-color: white;
            }
        """)
        self.code_input.textChanged.connect(lambda: self.code_input.setText(self.code_input.text().upper()))
        
        # Buttons
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)
        
        cancel_btn = QPushButton('Hủy')
        cancel_btn.setFont(QFont('Times New Roman', 10))
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setFixedHeight(40)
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
        
        submit_btn = QPushButton('Xác nhận')
        submit_btn.setFont(QFont('Times New Roman', 10))
        submit_btn.setCursor(Qt.PointingHandCursor)
        submit_btn.setFixedHeight(40)
        submit_btn.setStyleSheet("""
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
        submit_btn.clicked.connect(self.submit_code)
        
        buttons_layout.addWidget(cancel_btn)
        buttons_layout.addWidget(submit_btn)
        
        # Add widgets to layout
        layout.addWidget(title)
        layout.addWidget(description)
        layout.addWidget(self.code_input)
        layout.addLayout(buttons_layout)
        
        self.setLayout(layout)
        
        # Set style for dialog
        self.setStyleSheet("""
            QDialog {
                background-color: white;
            }
        """)
        
    def submit_code(self):
        code = self.code_input.text().strip()
        if not code:
            QMessageBox.warning(self, 'Lỗi', 'Vui lòng nhập mã điểm danh!')
            return
        
        self.attendance_code = code
        self.accept()
        
    def get_code(self):
        return self.attendance_code


class AttendanceVerification:
    """Class to handle attendance code verification"""
    
    # Simulated database of active attendance codes
    # In real application, this would be fetched from database
    active_codes = {
        'ABC123': {
            'course': 'Toán học',
            'session': '2025',
            'date': '15/11/2025',
            'teacher': 'TS. Nguyễn Văn A',
            'valid': True
        },
        'XYZ789': {
            'course': 'Vật lý',
            'session': '2025',
            'date': '15/11/2025',
            'teacher': 'PGS. Trần Thị B',
            'valid': True
        },
        'DEF456': {
            'course': 'Lập trình Python',
            'session': '2025',
            'date': '15/11/2025',
            'teacher': 'ThS. Lê Văn C',
            'valid': True
        }
    }
    
    @staticmethod
    def verify_code(code):
        """
        Verify if the attendance code is valid
        Returns: (success: bool, message: str, details: dict)
        """
        code = code.strip().upper()
        
        if code in AttendanceVerification.active_codes:
            code_info = AttendanceVerification.active_codes[code]
            if code_info['valid']:
                return True, 'Điểm danh thành công!', code_info
            else:
                return False, 'Mã điểm danh đã hết hạn!', None
        else:
            return False, 'Mã điểm danh không đúng!', None
    
    @staticmethod
    def generate_code(course, session, date, teacher):
        """
        Generate a new attendance code (for teacher use)
        In real application, this would generate unique codes
        """
        import random
        import string
        
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        AttendanceVerification.active_codes[code] = {
            'course': course,
            'session': session,
            'date': date,
            'teacher': teacher,
            'valid': True
        }
        return code
    
    @staticmethod
    def deactivate_code(code):
        """Deactivate an attendance code"""
        if code in AttendanceVerification.active_codes:
            AttendanceVerification.active_codes[code]['valid'] = False
            return True
        return False
