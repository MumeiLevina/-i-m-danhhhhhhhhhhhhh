from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QScrollArea, QWidget)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class SessionDetailDialog(QDialog):
    """Dialog to display session details with topics/knowledge list"""
    
    def __init__(self, session_data, parent=None):
        super().__init__(parent)
        self.session_data = session_data
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Chi tiết buổi học')
        self.setMinimumSize(600, 500)
        self.setModal(True)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        # Header
        header_frame = QFrame()
        header_frame.setStyleSheet("""
            QFrame {
                background-color: #5dade2;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        header_layout = QVBoxLayout()
        
        course_name = QLabel(f'<b>{self.session_data["course"]}</b>')
        course_name.setFont(QFont('Times New Roman', 18))
        course_name.setStyleSheet('color: white;')
        
        session_info = QLabel(
            f'📅 {self.session_data["date"]} | ⏰ {self.session_data["time"]}<br>'
            f'📍 Phòng: {self.session_data["room"]} | 👨‍🏫 {self.session_data["teacher"]}'
        )
        session_info.setFont(QFont('Times New Roman', 11))
        session_info.setStyleSheet('color: white;')
        
        header_layout.addWidget(course_name)
        header_layout.addWidget(session_info)
        header_frame.setLayout(header_layout)
        
        # Topics/Knowledge section
        topics_label = QLabel('<b>Nội dung buổi học:</b>')
        topics_label.setFont(QFont('Times New Roman', 14))
        topics_label.setStyleSheet('color: #2c3e50; margin-top: 10px;')
        
        # Scroll area for topics
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
            }
        """)
        
        # Topics container
        topics_container = QWidget()
        topics_layout = QVBoxLayout()
        topics_layout.setContentsMargins(15, 15, 15, 15)
        topics_layout.setSpacing(15)
        
        # Get topics for this session
        topics = self.get_session_topics()
        
        for i, topic in enumerate(topics, 1):
            topic_frame = self.create_topic_item(i, topic)
            topics_layout.addWidget(topic_frame)
        
        topics_layout.addStretch()
        topics_container.setLayout(topics_layout)
        scroll.setWidget(topics_container)
        
        # Close button
        close_btn = QPushButton('Đóng')
        close_btn.setFont(QFont('Times New Roman', 11))
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setFixedHeight(40)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #5dade2;
                color: white;
                padding: 10px 30px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #3498db;
            }
        """)
        close_btn.clicked.connect(self.accept)
        
        # Add widgets to layout
        layout.addWidget(header_frame)
        layout.addWidget(topics_label)
        layout.addWidget(scroll)
        layout.addWidget(close_btn, alignment=Qt.AlignCenter)
        
        self.setLayout(layout)
        
        # Set style for dialog
        self.setStyleSheet("""
            QDialog {
                background-color: #f5f5f5;
            }
        """)
        
    def create_topic_item(self, index, topic):
        """Create a topic/knowledge item"""
        frame = QFrame()
        frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-left: 3px solid #3498db;
                border-radius: 5px;
                padding: 15px;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(8)
        
        # Topic title
        title = QLabel(f'<b>{index}. {topic["title"]}</b>')
        title.setFont(QFont('Times New Roman', 12))
        title.setStyleSheet('color: #2c3e50;')
        title.setWordWrap(True)
        
        # Topic description
        description = QLabel(topic["description"])
        description.setFont(QFont('Times New Roman', 10))
        description.setStyleSheet('color: #555;')
        description.setWordWrap(True)
        
        # Duration if available
        if "duration" in topic:
            duration_label = QLabel(f'⏱️ Thời lượng: {topic["duration"]} phút')
            duration_label.setFont(QFont('Times New Roman', 9))
            duration_label.setStyleSheet('color: #7f8c8d;')
            layout.addWidget(duration_label)
        
        layout.addWidget(title)
        layout.addWidget(description)
        
        frame.setLayout(layout)
        return frame
    
    def get_session_topics(self):
        """Get topics/knowledge for the session"""
        # In real application, this would fetch from database based on session ID
        # For now, return sample data based on course
        
        topics_database = {
            'Toán cao cấp A1': [
                {
                    'title': 'Giới thiệu về Đạo hàm',
                    'description': 'Khái niệm đạo hàm, ý nghĩa hình học và vật lý của đạo hàm',
                    'duration': 30
                },
                {
                    'title': 'Công thức tính đạo hàm cơ bản',
                    'description': 'Các công thức đạo hàm của hàm sơ cấp: hàm đa thức, hàm lượng giác, hàm mũ, hàm logarit',
                    'duration': 45
                },
                {
                    'title': 'Quy tắc tính đạo hàm',
                    'description': 'Quy tắc tổng, hiệu, tích, thương. Đạo hàm hàm hợp',
                    'duration': 40
                },
                {
                    'title': 'Bài tập thực hành',
                    'description': 'Giải các bài tập về tính đạo hàm và ứng dụng',
                    'duration': 25
                }
            ],
            'Vật lý đại cương': [
                {
                    'title': 'Chuyển động thẳng đều',
                    'description': 'Định nghĩa, công thức, đồ thị vận tốc-thời gian',
                    'duration': 35
                },
                {
                    'title': 'Chuyển động thẳng biến đổi đều',
                    'description': 'Gia tốc, công thức tính quãng đường, vận tốc',
                    'duration': 40
                },
                {
                    'title': 'Thí nghiệm đo gia tốc trọng trường',
                    'description': 'Hướng dẫn sử dụng thiết bị, thu thập và phân tích dữ liệu',
                    'duration': 45
                }
            ],
            'Lập trình Python': [
                {
                    'title': 'Biến và kiểu dữ liệu trong Python',
                    'description': 'Khai báo biến, các kiểu dữ liệu cơ bản: int, float, string, boolean',
                    'duration': 30
                },
                {
                    'title': 'Cấu trúc điều khiển',
                    'description': 'Câu lệnh if-elif-else, vòng lặp for, while',
                    'duration': 45
                },
                {
                    'title': 'Hàm và module',
                    'description': 'Định nghĩa hàm, tham số, return. Import và sử dụng module',
                    'duration': 40
                },
                {
                    'title': 'Bài tập thực hành',
                    'description': 'Viết chương trình giải quyết bài toán thực tế',
                    'duration': 25
                }
            ]
        }
        
        # Return topics for the course, or default topics if not found
        course_name = self.session_data.get('course', '')
        return topics_database.get(course_name, [
            {
                'title': 'Nội dung chính của buổi học',
                'description': 'Các kiến thức và kỹ năng sẽ được truyền đạt trong buổi học này',
                'duration': 120
            }
        ])
