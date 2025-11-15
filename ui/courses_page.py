from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QScrollArea, QGridLayout)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class CoursesPage(QWidget):
    def __init__(self, username='User', role='Admin'):
        super().__init__()
        self.username = username
        self.role = role
        self.current_filter = 'ongoing'  # Default filter
        self.tab_buttons = {}  # Store tab button references
        self.init_ui()
        
    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Header
        header_layout = QHBoxLayout()
        
        header_label = QLabel('<b>Lớp học phần</b>')
        header_label.setFont(QFont('Times New Roman', 24))
        header_label.setStyleSheet('color: #2c3e50;')
        
        add_btn = QPushButton('+ Thêm lớp học')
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
        
        # Tabs for course status
        tabs_layout = QHBoxLayout()
        tabs_layout.setSpacing(10)
        
        self.tab_buttons['ongoing'] = QPushButton('Đang học (8)')
        self.tab_buttons['ongoing'].setFont(QFont('Times New Roman', 11))
        self.tab_buttons['ongoing'].setCursor(Qt.PointingHandCursor)
        self.tab_buttons['ongoing'].clicked.connect(lambda: self.filter_courses('ongoing'))
        
        self.tab_buttons['completed'] = QPushButton('Đã hoàn thành (12)')
        self.tab_buttons['completed'].setFont(QFont('Times New Roman', 11))
        self.tab_buttons['completed'].setCursor(Qt.PointingHandCursor)
        self.tab_buttons['completed'].clicked.connect(lambda: self.filter_courses('completed'))
        
        # Only show "Đang nợ" tab for non-teacher roles
        if self.role != 'Teacher':
            self.tab_buttons['pending'] = QPushButton('Đang nợ (3)')
            self.tab_buttons['pending'].setFont(QFont('Times New Roman', 11))
            self.tab_buttons['pending'].setCursor(Qt.PointingHandCursor)
            self.tab_buttons['pending'].clicked.connect(lambda: self.filter_courses('pending'))
        
        # Update tab styles
        self.update_tab_styles()
        
        tabs_layout.addWidget(self.tab_buttons['ongoing'])
        tabs_layout.addWidget(self.tab_buttons['completed'])
        if self.role != 'Teacher':
            tabs_layout.addWidget(self.tab_buttons['pending'])
        tabs_layout.addStretch()
        
        # Store all courses data
        self.all_courses = self.get_all_courses_data()
        
        # Scroll area for courses
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
        """)
        
        # Initial display
        self.display_courses()
        
        # Add to main layout
        main_layout.addLayout(header_layout)
        main_layout.addLayout(tabs_layout)
        main_layout.addWidget(self.scroll)
        
        self.setLayout(main_layout)
        
    def create_course_card(self, course):
        card = QFrame()
        
        # Color based on status
        if course['status'] == 'ongoing':
            border_color = '#3498db'
        elif course['status'] == 'completed':
            border_color = '#2ecc71'
        else:
            border_color = '#e74c3c'
        
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 10px;
                border-left: 4px solid {border_color};
                padding: 20px;
            }}
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Course name
        name_label = QLabel(f'<b>{course["name"]}</b>')
        name_label.setFont(QFont('Times New Roman', 14))
        name_label.setStyleSheet('color: #2c3e50;')
        
        # Course code
        code_label = QLabel(f'Mã: {course["code"]}')
        code_label.setFont(QFont('Times New Roman', 10))
        code_label.setStyleSheet('color: #7f8c8d;')
        
        # Teacher
        teacher_label = QLabel(f'👨‍🏫 {course["teacher"]}')
        teacher_label.setFont(QFont('Times New Roman', 10))
        teacher_label.setStyleSheet('color: #555;')
        
        # Students count
        students_label = QLabel(f'👥 {course["students"]} sinh viên')
        students_label.setFont(QFont('Times New Roman', 10))
        students_label.setStyleSheet('color: #555;')
        
        # Progress bar
        progress_container = QFrame()
        progress_container.setStyleSheet("""
            QFrame {
                background-color: #e0e0e0;
                border-radius: 5px;
            }
        """)
        progress_container.setFixedHeight(10)
        
        progress_bar = QFrame(progress_container)
        progress_bar.setStyleSheet(f"""
            QFrame {{
                background-color: {border_color};
                border-radius: 5px;
            }}
        """)
        progress_bar.setFixedHeight(10)
        progress_bar.setFixedWidth(int(400 * course['progress'] / 100))
        
        progress_label = QLabel(f'Tiến độ: {course["progress"]}%')
        progress_label.setFont(QFont('Times New Roman', 9))
        progress_label.setStyleSheet('color: #7f8c8d;')
        
        # Action buttons
        buttons_layout = QHBoxLayout()
        
        view_btn = QPushButton('Xem chi tiết')
        view_btn.setFont(QFont('Times New Roman', 9))
        view_btn.setCursor(Qt.PointingHandCursor)
        view_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 8px 15px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        
        edit_btn = QPushButton('Sửa')
        edit_btn.setFont(QFont('Times New Roman', 9))
        edit_btn.setCursor(Qt.PointingHandCursor)
        edit_btn.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 8px 15px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        
        buttons_layout.addWidget(view_btn)
        buttons_layout.addWidget(edit_btn)
        buttons_layout.addStretch()
        
        # Add widgets to card
        layout.addWidget(name_label)
        layout.addWidget(code_label)
        layout.addWidget(teacher_label)
        layout.addWidget(students_label)
        layout.addWidget(progress_container)
        layout.addWidget(progress_label)
        layout.addLayout(buttons_layout)
        
        card.setLayout(layout)
        return card
    
    def get_all_courses_data(self):
        """Get all courses with their status"""
        return {
            'ongoing': [
                {'name': 'Toán cao cấp A1', 'code': 'MATH101', 'teacher': 'TS. Nguyễn Văn A', 'students': 45, 'progress': 75, 'status': 'ongoing'},
                {'name': 'Vật lý đại cương', 'code': 'PHYS201', 'teacher': 'PGS. Trần Thị B', 'students': 38, 'progress': 60, 'status': 'ongoing'},
                {'name': 'Lập trình Python', 'code': 'CS301', 'teacher': 'ThS. Lê Văn C', 'students': 52, 'progress': 85, 'status': 'ongoing'},
                {'name': 'Hóa học hữu cơ', 'code': 'CHEM102', 'teacher': 'TS. Phạm Thị D', 'students': 30, 'progress': 50, 'status': 'ongoing'},
                {'name': 'Kinh tế vi mô', 'code': 'ECON101', 'teacher': 'PGS. Hoàng Văn E', 'students': 60, 'progress': 40, 'status': 'ongoing'},
                {'name': 'Tiếng Anh chuyên ngành', 'code': 'ENG202', 'teacher': 'ThS. Võ Thị F', 'students': 42, 'progress': 70, 'status': 'ongoing'},
                {'name': 'Cơ sở dữ liệu', 'code': 'CS401', 'teacher': 'TS. Đặng Văn G', 'students': 48, 'progress': 55, 'status': 'ongoing'},
                {'name': 'Marketing căn bản', 'code': 'MKT101', 'teacher': 'ThS. Bùi Thị H', 'students': 55, 'progress': 65, 'status': 'ongoing'},
            ],
            'completed': [
                {'name': 'Nhập môn Lập trình', 'code': 'CS101', 'teacher': 'TS. Trần Văn K', 'students': 50, 'progress': 100, 'status': 'completed'},
                {'name': 'Toán rời rạc', 'code': 'MATH201', 'teacher': 'PGS. Lê Thị L', 'students': 45, 'progress': 100, 'status': 'completed'},
                {'name': 'Cấu trúc dữ liệu', 'code': 'CS202', 'teacher': 'TS. Phạm Văn M', 'students': 48, 'progress': 100, 'status': 'completed'},
                {'name': 'Kỹ thuật điện tử', 'code': 'EE101', 'teacher': 'ThS. Hoàng Thị N', 'students': 40, 'progress': 100, 'status': 'completed'},
                {'name': 'Xác suất thống kê', 'code': 'MATH301', 'teacher': 'PGS. Võ Văn O', 'students': 42, 'progress': 100, 'status': 'completed'},
                {'name': 'Hệ điều hành', 'code': 'CS303', 'teacher': 'TS. Đỗ Thị P', 'students': 46, 'progress': 100, 'status': 'completed'},
                {'name': 'Mạng máy tính', 'code': 'CS304', 'teacher': 'ThS. Bùi Văn Q', 'students': 44, 'progress': 100, 'status': 'completed'},
                {'name': 'Triết học Mác-Lênin', 'code': 'POL101', 'teacher': 'TS. Trịnh Thị R', 'students': 60, 'progress': 100, 'status': 'completed'},
                {'name': 'Kinh tế chính trị', 'code': 'POL102', 'teacher': 'PGS. Ngô Văn S', 'students': 55, 'progress': 100, 'status': 'completed'},
                {'name': 'Pháp luật đại cương', 'code': 'LAW101', 'teacher': 'ThS. Lý Thị T', 'students': 58, 'progress': 100, 'status': 'completed'},
                {'name': 'Giáo dục thể chất 1', 'code': 'PE101', 'teacher': 'GV. Mai Văn U', 'students': 65, 'progress': 100, 'status': 'completed'},
                {'name': 'Giáo dục quốc phòng', 'code': 'MIL101', 'teacher': 'GV. Tô Văn V', 'students': 70, 'progress': 100, 'status': 'completed'},
            ],
            'pending': [
                {'name': 'Thuật toán nâng cao', 'code': 'CS402', 'teacher': 'TS. Hà Văn W', 'students': 35, 'progress': 30, 'status': 'pending'},
                {'name': 'Trí tuệ nhân tạo', 'code': 'CS501', 'teacher': 'PGS. Đinh Thị X', 'students': 40, 'progress': 25, 'status': 'pending'},
                {'name': 'An toàn bảo mật', 'code': 'CS403', 'teacher': 'ThS. Phan Văn Y', 'students': 38, 'progress': 20, 'status': 'pending'},
            ]
        }
    
    def display_courses(self):
        """Display courses based on current filter"""
        # Get filtered courses
        courses = self.all_courses[self.current_filter]
        
        # Filter by teacher if role is Teacher
        if self.role in ['Teacher', 'Giảng viên']:
            # Map teacher names to their courses
            teacher_courses_map = {
                'Hàn Minh Tùng': ['Toán cao cấp A1', 'Toán rời rạc'],
                'Nguyễn Tiến Thành': ['Toán cao cấp A1'],
                'Trần Ánh Nguyệt': ['Vật lý đại cương'],
                'Nguyễn Thuận Phong': ['Lập trình Python'],
            }
            
            # Get courses for current teacher
            teacher_course_names = teacher_courses_map.get(self.username, [])
            courses = [c for c in courses if c['name'] in teacher_course_names]
        
        # Create new container
        courses_container = QWidget()
        courses_layout = QGridLayout()
        courses_layout.setSpacing(20)
        
        # Create course cards
        if courses:
            for i, course in enumerate(courses):
                card = self.create_course_card(course)
                row = i // 2
                col = i % 2
                courses_layout.addWidget(card, row, col)
        else:
            # Show empty state
            empty_label = QLabel('Không có môn học nào')
            empty_label.setFont(QFont('Times New Roman', 14))
            empty_label.setStyleSheet('color: #7f8c8d;')
            empty_label.setAlignment(Qt.AlignCenter)
            courses_layout.addWidget(empty_label, 0, 0, 1, 2)
        
        courses_container.setLayout(courses_layout)
        self.scroll.setWidget(courses_container)
    
    def filter_courses(self, status):
        """Filter courses by status"""
        self.current_filter = status
        self.update_tab_styles()
        self.display_courses()
    
    def update_tab_styles(self):
        """Update tab button styles based on current filter"""
        for status, button in self.tab_buttons.items():
            if status == self.current_filter:
                button.setStyleSheet("""
                    QPushButton {
                        background-color: #5dade2;
                        color: white;
                        padding: 10px 20px;
                        border: none;
                        border-radius: 5px;
                    }
                """)
            else:
                button.setStyleSheet("""
                    QPushButton {
                        background-color: white;
                        color: #2c3e50;
                        padding: 10px 20px;
                        border: 1px solid #ddd;
                        border-radius: 5px;
                    }
                    QPushButton:hover {
                        background-color: #f0f0f0;
                    }
                """)
