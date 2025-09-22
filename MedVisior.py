import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QGraphicsDropShadowEffect
from PyQt5.QtGui import QFont, QPixmap, QColor, QIcon
from PyQt5.QtCore import Qt, QPropertyAnimation, QPoint, QEasingCurve

class MedVisorUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MedVisor")
        self.setFixedSize(1000, 650)
        self.is_dark_mode = False

        self.background_label = QLabel(self)
        self.background_label.setGeometry(0, 0, self.width(), self.height())
        self.set_background("bck.png")

        self.add_title()
        self.add_buttons()
        self.add_theme_toggle_button()

    def set_background(self, image_path):
        pixmap = QPixmap(image_path).scaled(self.size(), Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
        self.background_label.setPixmap(pixmap)
        self.background_label.lower()

    def add_title(self):
        self.title = QLabel("MedVisor", self)
        self.title.setFont(QFont("Segoe UI", 42, QFont.Bold))
        self.title.setStyleSheet("color: #143D59;")
        self.title.setFixedWidth(400)
        self.title.setAlignment(Qt.AlignCenter)
        self.title.move((self.width() - self.title.width()) // 2, 40)

    def add_buttons(self):
        btn_info = [
            ("Tumor Detection", 300),
            ("Bone Fracture", 380),
            ("About", 460),
            ("Exit", 540)
        ]

        self.buttons = []
        self.animations = []

        for text, y_pos in btn_info:
            btn = QPushButton(text, self)
            btn.setFont(QFont("Segoe UI", 14))
            btn.setFixedSize(300, 50)
            btn.setStyleSheet(self.get_button_style(False))

            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(15)
            shadow.setOffset(0, 3)
            shadow.setColor(QColor(20, 93, 160))
            btn.setGraphicsEffect(shadow)

            final_x = (self.width() - btn.width()) // 2
            btn.move(-400, y_pos)

            anim = QPropertyAnimation(btn, b"pos", self)
            anim.setDuration(1500)
            anim.setStartValue(QPoint(-400, y_pos))
            anim.setEndValue(QPoint(final_x, y_pos))
            anim.setEasingCurve(QEasingCurve.OutCubic)
            anim.start()

            self.buttons.append(btn)
            self.animations.append(anim)

    def add_theme_toggle_button(self):
        self.theme_btn = QPushButton(self)
        self.theme_btn.setIcon(QIcon("moon.png"))  # ماه
        self.theme_btn.setIconSize(QPixmap("moon.png").size())
        self.theme_btn.setFixedSize(48, 48)
        self.theme_btn.move(self.width() - 60, 20)
        self.theme_btn.setStyleSheet("background-color: transparent; border: none;")
        self.theme_btn.clicked.connect(self.toggle_theme)

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode

        # تغییر آیکون
        self.theme_btn.setIcon(QIcon("sun.png") if self.is_dark_mode else QIcon("moon.png"))

        # پس‌زمینه
        bg_image = "bck2.png" if self.is_dark_mode else "bck.png"
        self.set_background(bg_image)

        # رنگ عنوان
        self.title.setStyleSheet(f"color: {'#D1C4E9' if self.is_dark_mode else '#143D59'};")

        # استایل دکمه‌ها
        for btn in self.buttons:
            btn.setStyleSheet(self.get_button_style(self.is_dark_mode))

    def get_button_style(self, dark):
        if dark:
            return """
                QPushButton {
                    background-color: #4B0082;
                    color: #EDE7F6;
                    border: 2px solid #7B1FA2;
                    border-radius: 15px;
                }
                QPushButton:hover {
                    background-color: #6A1B9A;
                }
            """
        else:
            return """
                QPushButton {
                    background-color: #2E8BC0;
                    color: #FFFFFF;
                    border: 2px solid #145DA0;
                    border-radius: 15px;
                }
                QPushButton:hover {
                    background-color: #1C658C;
                }
            """

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MedVisorUI()
    window.show()
    sys.exit(app.exec_())