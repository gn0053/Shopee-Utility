from PyQt5.QtWidgets import (
    QLineEdit, QHBoxLayout, QWidget, QLabel, QPushButton
)

class CLabelEdit(QWidget):
    def __init__(self, parent=None):
        super(CLabelEdit, self).__init__(parent)
        
        self.layout = QHBoxLayout(self)
        self.Label = QLabel(self)
        self.LineEdit = QLineEdit(self)
        self.layout.addWidget(self.Label)
        self.layout.addWidget(self.LineEdit)

        self.setLayout = self.layout

class CTwoButton(QWidget):
    def __init__(self, parent=None):
        super(CTwoButton, self).__init__(parent)
        
        self.layout = QHBoxLayout(self)
        self.btn1 = QPushButton(self)
        self.btn2 = QPushButton(self)
        self.layout.addWidget(self.btn1)
        self.layout.addWidget(self.btn2)

        self.setLayout = self.layout