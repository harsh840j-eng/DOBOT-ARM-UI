import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QLineEdit
from dobot_controller import DobotController

robot = DobotController()

class DobotUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("DOBOT ARM UI")
        self.setGeometry(200, 200, 300, 300)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("X"))
        self.x = QLineEdit()

        layout.addWidget(QLabel("Y"))
        self.y = QLineEdit()

        layout.addWidget(QLabel("Z"))
        self.z = QLineEdit()

        layout.addWidget(self.x)
        layout.addWidget(self.y)
        layout.addWidget(self.z)

        btn1 = QPushButton("Connect")
        btn2 = QPushButton("Home")
        btn3 = QPushButton("Move")
        btn4 = QPushButton("Disconnect")

        btn1.clicked.connect(robot.connect)
        btn2.clicked.connect(robot.home)
        btn3.clicked.connect(self.move_robot)
        btn4.clicked.connect(robot.disconnect)

        layout.addWidget(btn1)
        layout.addWidget(btn2)
        layout.addWidget(btn3)
        layout.addWidget(btn4)

        self.setLayout(layout)

    def move_robot(self):
        x = float(self.x.text())
        y = float(self.y.text())
        z = float(self.z.text())
        robot.move(x, y, z)

app = QApplication(sys.argv)
window = DobotUI()
window.show()
sys.exit(app.exec_())