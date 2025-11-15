from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QTableWidget, QTableWidgetItem,
                             QHeaderView, QComboBox, QLineEdit, QDialog, QMessageBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class GradesPage(QWidget):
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
        
        header_label = QLabel('<b>Quản lý Điểm số</b>')
        header_label.setFont(QFont('Times New Roman', 24))
        header_label.setStyleSheet('color: #2c3e50;')
        
        # Only show add button for teachers and admins
        if self.role in ['Teacher', 'Giảng viên', 'Admin', 'Super Admin']:
            add_btn = QPushButton('+ Thêm điểm')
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
            add_btn.clicked.connect(self.add_grade)
            header_layout.addWidget(header_label)
            header_layout.addStretch()
            header_layout.addWidget(add_btn)
        else:
            header_layout.addWidget(header_label)
            header_layout.addStretch()
        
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
        if self.role in ['Teacher', 'Giảng viên']:
            # Teachers only see their courses
            course_filter.addItems(['Toán cao cấp A1', 'Toán rời rạc'])
        else:
            course_filter.addItems(['Tất cả môn học', 'Toán cao cấp A1', 'Vật lý đại cương', 'Lập trình Python'])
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
        
        search_input = QLineEdit()
        search_input.setPlaceholderText('Tìm kiếm sinh viên...')
        search_input.setFont(QFont('Times New Roman', 10))
        search_input.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
                min-width: 250px;
            }
        """)
        
        filter_layout.addWidget(QLabel('Môn học:'))
        filter_layout.addWidget(course_filter)
        filter_layout.addWidget(search_input)
        filter_layout.addStretch()
        filter_frame.setLayout(filter_layout)
        
        # Statistics
        stats_frame = QFrame()
        stats_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        stats_layout = QHBoxLayout()
        
        avg_label = QLabel('<b>Điểm TB:</b> <span style="color: #3498db; font-size: 18px;">7.8</span>')
        avg_label.setFont(QFont('Times New Roman', 12))
        
        pass_label = QLabel('<b>Đạt:</b> <span style="color: #2ecc71;">38/45</span>')
        pass_label.setFont(QFont('Times New Roman', 12))
        
        fail_label = QLabel('<b>Chưa đạt:</b> <span style="color: #e74c3c;">7/45</span>')
        fail_label.setFont(QFont('Times New Roman', 12))
        
        stats_layout.addWidget(avg_label)
        stats_layout.addWidget(pass_label)
        stats_layout.addWidget(fail_label)
        stats_layout.addStretch()
        stats_frame.setLayout(stats_layout)
        
        # Grades table
        table_frame = QFrame()
        table_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        
        table_layout = QVBoxLayout()
        
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            'Mã SV', 'Họ tên', 'Lớp', 'Chuyên cần', 'Giữa kỳ', 'Cuối kỳ', 'Tổng kết', 'Hành động'
        ])
        self.table.setRowCount(10)
        
        # Sample data
        self.grades_data = [
            ['SV001', 'Nguyễn Văn A', 'CNTT01', '9.0', '8.5', '8.0', '8.3'],
            ['SV002', 'Trần Thị B', 'CNTT01', '8.5', '7.5', '7.0', '7.5'],
            ['SV003', 'Lê Văn C', 'CNTT01', '9.5', '9.0', '9.5', '9.3'],
            ['SV004', 'Phạm Thị D', 'CNTT01', '7.0', '6.5', '6.0', '6.4'],
            ['SV005', 'Hoàng Văn E', 'CNTT01', '8.0', '8.5', '9.0', '8.6'],
            ['SV006', 'Võ Thị F', 'CNTT01', '6.5', '6.0', '5.5', '5.9'],
            ['SV007', 'Đặng Văn G', 'CNTT01', '9.0', '8.0', '8.5', '8.4'],
            ['SV008', 'Bùi Thị H', 'CNTT01', '7.5', '7.0', '7.5', '7.3'],
            ['SV009', 'Trịnh Văn I', 'CNTT01', '8.5', '9.0', '8.5', '8.7'],
            ['SV010', 'Ngô Thị K', 'CNTT01', '9.5', '9.5', '10.0', '9.7'],
        ]
        
        self.populate_table()
        
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setStyleSheet("""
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
        
        table_layout.addWidget(self.table)
        table_frame.setLayout(table_layout)
        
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
        
        # Add to main layout
        main_layout.addLayout(header_layout)
        main_layout.addWidget(filter_frame)
        main_layout.addWidget(stats_frame)
        main_layout.addWidget(table_frame)
        main_layout.addWidget(export_btn, alignment=Qt.AlignLeft)
        
        self.setLayout(main_layout)
    
    def populate_table(self):
        """Populate the grades table with data"""
        for i, grade in enumerate(self.grades_data):
            for j, value in enumerate(grade):
                item = QTableWidgetItem(value)
                item.setFont(QFont('Times New Roman', 10))
                
                # Color code final grades
                if j == 6:  # Total column
                    try:
                        score = float(value)
                        if score >= 8.5:
                            item.setForeground(Qt.darkGreen)
                        elif score >= 5.0:
                            item.setForeground(Qt.darkBlue)
                        else:
                            item.setForeground(Qt.red)
                    except:
                        pass
                
                self.table.setItem(i, j, item)
            
            # Action buttons (only for teachers/admins)
            if self.role in ['Teacher', 'Giảng viên', 'Admin', 'Super Admin']:
                action_widget = QWidget()
                action_layout = QHBoxLayout()
                action_layout.setContentsMargins(5, 2, 5, 2)
                
                edit_btn = QPushButton('✏️')
                edit_btn.setToolTip('Sửa điểm')
                edit_btn.setCursor(Qt.PointingHandCursor)
                edit_btn.setFixedSize(30, 30)
                edit_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #3498db;
                        color: white;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #2980b9;
                    }
                """)
                edit_btn.clicked.connect(lambda checked, row=i: self.edit_grade(row))
                
                delete_btn = QPushButton('🗑️')
                delete_btn.setToolTip('Xóa điểm')
                delete_btn.setCursor(Qt.PointingHandCursor)
                delete_btn.setFixedSize(30, 30)
                delete_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #e74c3c;
                        color: white;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #c0392b;
                    }
                """)
                delete_btn.clicked.connect(lambda checked, row=i: self.delete_grade(row))
                
                action_layout.addWidget(edit_btn)
                action_layout.addWidget(delete_btn)
                action_widget.setLayout(action_layout)
                
                self.table.setCellWidget(i, 7, action_widget)
    
    def add_grade(self):
        """Add new grade entry"""
        dialog = GradeEditDialog(parent=self)
        if dialog.exec():
            data = dialog.get_data()
            QMessageBox.information(self, 'Thành công', f'Đã thêm điểm cho sinh viên {data["name"]}')
    
    def edit_grade(self, row):
        """Edit existing grade"""
        student_id = self.table.item(row, 0).text()
        student_name = self.table.item(row, 1).text()
        
        dialog = GradeEditDialog(
            student_id=student_id,
            student_name=student_name,
            attendance=self.table.item(row, 3).text(),
            midterm=self.table.item(row, 4).text(),
            final=self.table.item(row, 5).text(),
            parent=self
        )
        
        if dialog.exec():
            data = dialog.get_data()
            self.table.item(row, 3).setText(data['attendance'])
            self.table.item(row, 4).setText(data['midterm'])
            self.table.item(row, 5).setText(data['final'])
            # Recalculate total
            total = (float(data['attendance']) * 0.1 + float(data['midterm']) * 0.3 + float(data['final']) * 0.6)
            self.table.item(row, 6).setText(f'{total:.1f}')
            QMessageBox.information(self, 'Thành công', 'Đã cập nhật điểm!')
    
    def delete_grade(self, row):
        """Delete grade entry"""
        student_name = self.table.item(row, 1).text()
        reply = QMessageBox.question(
            self, 
            'Xác nhận xóa', 
            f'Bạn có chắc chắn muốn xóa điểm của sinh viên {student_name}?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.table.removeRow(row)
            QMessageBox.information(self, 'Thành công', 'Đã xóa điểm!')


class GradeEditDialog(QDialog):
    """Dialog for adding/editing grades"""
    
    def __init__(self, student_id='', student_name='', attendance='', midterm='', final='', parent=None):
        super().__init__(parent)
        self.student_id = student_id
        self.student_name = student_name
        self.attendance = attendance
        self.midterm = midterm
        self.final = final
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Nhập điểm')
        self.setFixedSize(400, 350)
        self.setModal(True)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)
        
        # Title
        title = QLabel('<b>Nhập điểm sinh viên</b>')
        title.setFont(QFont('Times New Roman', 16))
        title.setStyleSheet('color: #2c3e50;')
        title.setAlignment(Qt.AlignCenter)
        
        # Student ID
        if not self.student_id:
            id_label = QLabel('Mã sinh viên:')
            id_label.setFont(QFont('Times New Roman', 10))
            self.id_input = QLineEdit()
            self.id_input.setPlaceholderText('Nhập mã sinh viên')
            layout.addWidget(id_label)
            layout.addWidget(self.id_input)
            
            name_label = QLabel('Họ tên:')
            name_label.setFont(QFont('Times New Roman', 10))
            self.name_input = QLineEdit()
            self.name_input.setPlaceholderText('Nhập họ tên')
            layout.addWidget(name_label)
            layout.addWidget(self.name_input)
        else:
            info_label = QLabel(f'<b>{self.student_name}</b> ({self.student_id})')
            info_label.setFont(QFont('Times New Roman', 12))
            info_label.setStyleSheet('color: #2c3e50;')
            layout.addWidget(info_label)
        
        # Grades
        attendance_label = QLabel('Điểm chuyên cần (0-10):')
        attendance_label.setFont(QFont('Times New Roman', 10))
        self.attendance_input = QLineEdit(self.attendance)
        self.attendance_input.setPlaceholderText('0-10')
        
        midterm_label = QLabel('Điểm giữa kỳ (0-10):')
        midterm_label.setFont(QFont('Times New Roman', 10))
        self.midterm_input = QLineEdit(self.midterm)
        self.midterm_input.setPlaceholderText('0-10')
        
        final_label = QLabel('Điểm cuối kỳ (0-10):')
        final_label.setFont(QFont('Times New Roman', 10))
        self.final_input = QLineEdit(self.final)
        self.final_input.setPlaceholderText('0-10')
        
        # Styling for inputs
        input_style = """
            QLineEdit {
                padding: 8px;
                border: 2px solid #ddd;
                border-radius: 5px;
                font-size: 12px;
            }
            QLineEdit:focus {
                border: 2px solid #5dade2;
            }
        """
        if not self.student_id:
            self.id_input.setStyleSheet(input_style)
            self.name_input.setStyleSheet(input_style)
        self.attendance_input.setStyleSheet(input_style)
        self.midterm_input.setStyleSheet(input_style)
        self.final_input.setStyleSheet(input_style)
        
        # Buttons
        buttons_layout = QHBoxLayout()
        
        save_btn = QPushButton('💾 Lưu')
        save_btn.setFont(QFont('Times New Roman', 10))
        save_btn.setCursor(Qt.PointingHandCursor)
        save_btn.setFixedHeight(40)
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
        save_btn.clicked.connect(self.save)
        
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
        
        buttons_layout.addWidget(save_btn)
        buttons_layout.addWidget(cancel_btn)
        
        # Add widgets to layout
        layout.addWidget(title)
        layout.addWidget(attendance_label)
        layout.addWidget(self.attendance_input)
        layout.addWidget(midterm_label)
        layout.addWidget(self.midterm_input)
        layout.addWidget(final_label)
        layout.addWidget(self.final_input)
        layout.addLayout(buttons_layout)
        
        self.setLayout(layout)
        
        self.setStyleSheet("""
            QDialog {
                background-color: white;
            }
        """)
    
    def save(self):
        """Validate and save grades"""
        try:
            attendance = float(self.attendance_input.text())
            midterm = float(self.midterm_input.text())
            final = float(self.final_input.text())
            
            if not (0 <= attendance <= 10 and 0 <= midterm <= 10 and 0 <= final <= 10):
                raise ValueError('Điểm phải từ 0-10')
            
            self.accept()
        except ValueError as e:
            QMessageBox.warning(self, 'Lỗi', f'Vui lòng nhập điểm hợp lệ (0-10)!\n{str(e)}')
    
    def get_data(self):
        """Get entered data"""
        return {
            'id': self.id_input.text() if not self.student_id else self.student_id,
            'name': self.name_input.text() if not self.student_name else self.student_name,
            'attendance': self.attendance_input.text(),
            'midterm': self.midterm_input.text(),
            'final': self.final_input.text()
        }
