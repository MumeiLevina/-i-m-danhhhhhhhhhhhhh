from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QScrollArea, QTableWidget,
                             QTableWidgetItem, QHeaderView, QDialog, QTextEdit,
                             QComboBox, QCheckBox, QMessageBox, QLineEdit)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from datetime import datetime

class ReportsPage(QWidget):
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
        
        header_label = QLabel('<b>Báo cáo</b>')
        header_label.setFont(QFont('Times New Roman', 24))
        header_label.setStyleSheet('color: #2c3e50;')
        
        # Only teachers and admins can create reports
        if self.role in ['Teacher', 'Admin', 'Super Admin']:
            create_btn = QPushButton('+ Tạo báo cáo mới')
            create_btn.setFont(QFont('Times New Roman', 10))
            create_btn.setCursor(Qt.PointingHandCursor)
            create_btn.setStyleSheet("""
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
            create_btn.clicked.connect(self.create_report)
            
            header_layout.addWidget(header_label)
            header_layout.addStretch()
            header_layout.addWidget(create_btn)
        else:
            header_layout.addWidget(header_label)
            header_layout.addStretch()
        
        # Reports table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(['Tiêu đề', 'Loại', 'Người gửi', 'Đối tượng', 'Ngày gửi', 'Thao tác'])
        
        # Set table style
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 5px;
                gridline-color: #e0e0e0;
            }
            QTableWidget::item {
                padding: 10px;
                border-bottom: 1px solid #e0e0e0;
            }
            QHeaderView::section {
                background-color: #f8f9fa;
                padding: 12px;
                border: none;
                border-bottom: 2px solid #5dade2;
                font-weight: bold;
                color: #2c3e50;
                font-family: 'Times New Roman';
                font-size: 11pt;
            }
        """)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        
        # Populate table with sample reports
        self.populate_reports()
        
        # Add to main layout
        main_layout.addLayout(header_layout)
        main_layout.addWidget(self.table)
        
        self.setLayout(main_layout)
        
    def populate_reports(self):
        # Sample reports data
        reports_data = self.get_reports_data()
        
        self.table.setRowCount(len(reports_data))
        
        for row, report in enumerate(reports_data):
            # Title
            title_item = QTableWidgetItem(report['title'])
            title_item.setFont(QFont('Times New Roman', 10))
            self.table.setItem(row, 0, title_item)
            
            # Type with color
            type_item = QTableWidgetItem(report['type'])
            type_item.setFont(QFont('Times New Roman', 10))
            if report['type'] == 'Nhắc nhở':
                type_item.setForeground(Qt.red)
            elif report['type'] == 'Thông báo':
                type_item.setForeground(Qt.blue)
            else:
                type_item.setForeground(Qt.darkGreen)
            self.table.setItem(row, 1, type_item)
            
            # Sender
            sender_item = QTableWidgetItem(report['sender'])
            sender_item.setFont(QFont('Times New Roman', 10))
            self.table.setItem(row, 2, sender_item)
            
            # Recipients
            recipients_item = QTableWidgetItem(report['recipients'])
            recipients_item.setFont(QFont('Times New Roman', 10))
            self.table.setItem(row, 3, recipients_item)
            
            # Date
            date_item = QTableWidgetItem(report['date'])
            date_item.setFont(QFont('Times New Roman', 10))
            self.table.setItem(row, 4, date_item)
            
            # Actions
            actions_widget = QWidget()
            actions_layout = QHBoxLayout()
            actions_layout.setContentsMargins(5, 2, 5, 2)
            actions_layout.setSpacing(5)
            
            view_btn = QPushButton('Xem')
            view_btn.setFont(QFont('Times New Roman', 9))
            view_btn.setCursor(Qt.PointingHandCursor)
            view_btn.setStyleSheet("""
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
            view_btn.clicked.connect(lambda checked, r=report: self.view_report(r))
            
            # Only show delete button for own reports or admins
            if self.role in ['Admin', 'Super Admin'] or report['sender'] == self.username:
                delete_btn = QPushButton('🗑️')
                delete_btn.setFont(QFont('Times New Roman', 9))
                delete_btn.setCursor(Qt.PointingHandCursor)
                delete_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #e74c3c;
                        color: white;
                        padding: 5px 10px;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #c0392b;
                    }
                """)
                delete_btn.clicked.connect(lambda checked, r=row: self.delete_report(r))
                actions_layout.addWidget(delete_btn)
            
            actions_layout.addWidget(view_btn)
            actions_widget.setLayout(actions_layout)
            self.table.setCellWidget(row, 5, actions_widget)
            
    def get_reports_data(self):
        # Sample reports - in real application, fetch from database
        all_reports = [
            {
                'title': 'Nhắc nhở điểm danh - Toán cao cấp A1',
                'type': 'Nhắc nhở',
                'sender': 'John Smith',
                'recipients': 'Lớp MATH101',
                'date': '15/11/2025',
                'content': 'Kính gửi các sinh viên lớp Toán cao cấp A1,\n\nThầy nhận thấy một số bạn đã vắng mặt nhiều buổi học. Xin nhắc nhở các bạn về quy định điểm danh:\n\n- Vắng quá 20% số buổi học sẽ không được dự thi\n- Mỗi buổi vắng không phép sẽ bị trừ 0.5 điểm chuyên cần\n\nCác bạn cần có lý do chính đáng và xin phép trước khi vắng.\n\nTrân trọng,\nGV. John Smith'
            },
            {
                'title': 'Thông báo nộp bài tập - Toán rời rạc',
                'type': 'Thông báo',
                'sender': 'John Smith',
                'recipients': 'Lớp MATH205',
                'date': '14/11/2025',
                'content': 'Các sinh viên lưu ý:\n\nHạn nộp bài tập chương 3 là 20/11/2025.\n\nNộp qua email: john.smith@university.edu\n\nThân ái.'
            },
            {
                'title': 'Nhắc nhở nộp bài tập trễ',
                'type': 'Nhắc nhở',
                'sender': 'Nguyễn Văn A',
                'recipients': 'Sinh viên: SV001, SV005, SV012',
                'date': '13/11/2025',
                'content': 'Các bạn sinh viên đã nộp bài tập trễ nhiều lần. Xin lưu ý về việc tuân thủ thời gian nộp bài.'
            },
            {
                'title': 'Khen ngợi - Điểm cao giữa kỳ',
                'type': 'Khen ngợi',
                'sender': 'John Smith',
                'recipients': 'Sinh viên: SV003, SV007, SV010',
                'date': '12/11/2025',
                'content': 'Chúc mừng các bạn đã đạt điểm cao trong kỳ thi giữa kỳ! Tiếp tục phát huy nhé!'
            },
            {
                'title': 'Nhắc nhở về điểm danh buổi thực hành',
                'type': 'Nhắc nhở',
                'sender': 'John Smith',
                'recipients': 'Lớp MATH101',
                'date': '10/11/2025',
                'content': 'Các bạn lưu ý điểm danh đúng giờ cho buổi thực hành. Đến trễ quá 15 phút sẽ tính vắng.'
            }
        ]
        
        # Filter by teacher if role is Teacher
        if self.role == 'Teacher':
            return [r for r in all_reports if r['sender'] == self.username]
        
        return all_reports
    
    def create_report(self):
        """Open dialog to create new report"""
        dialog = CreateReportDialog(self.username, self)
        if dialog.exec() == QDialog.Accepted:
            # Refresh the table
            self.populate_reports()
            QMessageBox.information(self, 'Thành công', 'Báo cáo đã được tạo và gửi thành công!')
    
    def view_report(self, report):
        """View report details"""
        dialog = ViewReportDialog(report, self)
        dialog.exec()
    
    def delete_report(self, row):
        """Delete a report"""
        reply = QMessageBox.question(
            self,
            'Xác nhận xóa',
            'Bạn có chắc chắn muốn xóa báo cáo này?',
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.table.removeRow(row)
            QMessageBox.information(self, 'Thành công', 'Đã xóa báo cáo!')

class CreateReportDialog(QDialog):
    def __init__(self, username, parent=None):
        super().__init__(parent)
        self.username = username
        self.setWindowTitle('Tạo báo cáo mới')
        self.setMinimumWidth(600)
        self.setMinimumHeight(500)
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        # Title
        title_label = QLabel('<b>Tạo báo cáo nhắc nhở sinh viên</b>')
        title_label.setFont(QFont('Times New Roman', 16))
        title_label.setStyleSheet('color: #2c3e50;')
        
        # Report type
        type_layout = QHBoxLayout()
        type_label = QLabel('Loại báo cáo:')
        type_label.setFont(QFont('Times New Roman', 11))
        type_label.setFixedWidth(120)
        
        self.type_combo = QComboBox()
        self.type_combo.addItems(['Nhắc nhở', 'Thông báo', 'Khen ngợi'])
        self.type_combo.setFont(QFont('Times New Roman', 11))
        self.type_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
        """)
        
        type_layout.addWidget(type_label)
        type_layout.addWidget(self.type_combo)
        
        # Report title
        title_input_layout = QHBoxLayout()
        title_input_label = QLabel('Tiêu đề:')
        title_input_label.setFont(QFont('Times New Roman', 11))
        title_input_label.setFixedWidth(120)
        
        self.title_input = QLineEdit()
        self.title_input.setFont(QFont('Times New Roman', 11))
        self.title_input.setPlaceholderText('Nhập tiêu đề báo cáo...')
        self.title_input.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
        """)
        
        title_input_layout.addWidget(title_input_label)
        title_input_layout.addWidget(self.title_input)
        
        # Recipients selection
        recipients_label = QLabel('Gửi đến:')
        recipients_label.setFont(QFont('Times New Roman', 11))
        
        # Class selection
        class_layout = QHBoxLayout()
        self.class_check = QCheckBox('Cả lớp:')
        self.class_check.setFont(QFont('Times New Roman', 11))
        self.class_check.toggled.connect(self.toggle_recipients)
        
        self.class_combo = QComboBox()
        self.class_combo.addItems([
            'Toán cao cấp A1 (MATH101)',
            'Toán rời rạc (MATH205)',
            'Xác suất thống kê (MATH301)'
        ])
        self.class_combo.setFont(QFont('Times New Roman', 11))
        self.class_combo.setEnabled(False)
        self.class_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
            QComboBox:disabled {
                background-color: #f0f0f0;
            }
        """)
        
        class_layout.addWidget(self.class_check)
        class_layout.addWidget(self.class_combo)
        class_layout.addStretch()
        
        # Individual students
        students_layout = QHBoxLayout()
        self.students_check = QCheckBox('Sinh viên cụ thể:')
        self.students_check.setFont(QFont('Times New Roman', 11))
        self.students_check.toggled.connect(self.toggle_recipients)
        
        self.students_input = QLineEdit()
        self.students_input.setFont(QFont('Times New Roman', 11))
        self.students_input.setPlaceholderText('Nhập MSSV, cách nhau bởi dấu phẩy (VD: SV001, SV005, SV012)')
        self.students_input.setEnabled(False)
        self.students_input.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
            QLineEdit:disabled {
                background-color: #f0f0f0;
            }
        """)
        
        students_layout.addWidget(self.students_check)
        students_layout.addWidget(self.students_input)
        
        # Content
        content_label = QLabel('Nội dung:')
        content_label.setFont(QFont('Times New Roman', 11))
        
        self.content_edit = QTextEdit()
        self.content_edit.setFont(QFont('Times New Roman', 11))
        self.content_edit.setPlaceholderText('Nhập nội dung báo cáo...')
        self.content_edit.setStyleSheet("""
            QTextEdit {
                padding: 10px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
        """)
        
        # Buttons
        buttons_layout = QHBoxLayout()
        
        send_btn = QPushButton('Gửi báo cáo')
        send_btn.setFont(QFont('Times New Roman', 11))
        send_btn.setCursor(Qt.PointingHandCursor)
        send_btn.setStyleSheet("""
            QPushButton {
                background-color: #2ecc71;
                color: white;
                padding: 10px 30px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #27ae60;
            }
        """)
        send_btn.clicked.connect(self.send_report)
        
        cancel_btn = QPushButton('Hủy')
        cancel_btn.setFont(QFont('Times New Roman', 11))
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 10px 30px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        cancel_btn.clicked.connect(self.reject)
        
        buttons_layout.addStretch()
        buttons_layout.addWidget(cancel_btn)
        buttons_layout.addWidget(send_btn)
        
        # Add all to layout
        layout.addWidget(title_label)
        layout.addLayout(type_layout)
        layout.addLayout(title_input_layout)
        layout.addWidget(recipients_label)
        layout.addLayout(class_layout)
        layout.addLayout(students_layout)
        layout.addWidget(content_label)
        layout.addWidget(self.content_edit)
        layout.addLayout(buttons_layout)
        
        self.setLayout(layout)
    
    def toggle_recipients(self):
        """Toggle between class and individual student selection"""
        if self.class_check.isChecked():
            self.class_combo.setEnabled(True)
            self.students_check.setChecked(False)
            self.students_input.setEnabled(False)
        elif self.students_check.isChecked():
            self.students_input.setEnabled(True)
            self.class_check.setChecked(False)
            self.class_combo.setEnabled(False)
    
    def send_report(self):
        """Validate and send report"""
        # Validate inputs
        if not self.title_input.text().strip():
            QMessageBox.warning(self, 'Lỗi', 'Vui lòng nhập tiêu đề báo cáo!')
            return
        
        if not self.class_check.isChecked() and not self.students_check.isChecked():
            QMessageBox.warning(self, 'Lỗi', 'Vui lòng chọn đối tượng nhận báo cáo!')
            return
        
        if not self.content_edit.toPlainText().strip():
            QMessageBox.warning(self, 'Lỗi', 'Vui lòng nhập nội dung báo cáo!')
            return
        
        # In real application, save to database and send notifications
        self.accept()

class ViewReportDialog(QDialog):
    def __init__(self, report, parent=None):
        super().__init__(parent)
        self.report = report
        self.setWindowTitle('Chi tiết báo cáo')
        self.setMinimumWidth(600)
        self.setMinimumHeight(400)
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        # Title
        title_label = QLabel(f'<b>{self.report["title"]}</b>')
        title_label.setFont(QFont('Times New Roman', 16))
        title_label.setStyleSheet('color: #2c3e50;')
        title_label.setWordWrap(True)
        
        # Info frame
        info_frame = QFrame()
        info_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border-radius: 5px;
                padding: 15px;
            }
        """)
        info_layout = QVBoxLayout()
        
        # Type
        type_label = QLabel(f'<b>Loại:</b> {self.report["type"]}')
        type_label.setFont(QFont('Times New Roman', 11))
        
        # Sender
        sender_label = QLabel(f'<b>Người gửi:</b> {self.report["sender"]}')
        sender_label.setFont(QFont('Times New Roman', 11))
        
        # Recipients
        recipients_label = QLabel(f'<b>Đối tượng:</b> {self.report["recipients"]}')
        recipients_label.setFont(QFont('Times New Roman', 11))
        recipients_label.setWordWrap(True)
        
        # Date
        date_label = QLabel(f'<b>Ngày gửi:</b> {self.report["date"]}')
        date_label.setFont(QFont('Times New Roman', 11))
        
        info_layout.addWidget(type_label)
        info_layout.addWidget(sender_label)
        info_layout.addWidget(recipients_label)
        info_layout.addWidget(date_label)
        info_frame.setLayout(info_layout)
        
        # Content
        content_label = QLabel('<b>Nội dung:</b>')
        content_label.setFont(QFont('Times New Roman', 11))
        
        content_text = QTextEdit()
        content_text.setFont(QFont('Times New Roman', 11))
        content_text.setPlainText(self.report['content'])
        content_text.setReadOnly(True)
        content_text.setStyleSheet("""
            QTextEdit {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 10px;
            }
        """)
        
        # Close button
        close_btn = QPushButton('Đóng')
        close_btn.setFont(QFont('Times New Roman', 11))
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 10px 30px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        close_btn.clicked.connect(self.accept)
        
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(close_btn)
        
        # Add all to layout
        layout.addWidget(title_label)
        layout.addWidget(info_frame)
        layout.addWidget(content_label)
        layout.addWidget(content_text)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
