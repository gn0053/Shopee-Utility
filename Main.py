import os, sys
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QAction,
    QPushButton, QWidget, QTabWidget, QVBoxLayout, QGridLayout,
    QLabel, QLineEdit, QComboBox
)

from VersionSettings import VersionDialog

ver = '1.0'

class TabWidget(QWidget):
    def __init__(self, parent):
        super(TabWidget, self).__init__(parent)
        self.layout = QVBoxLayout()
        
        self.tabs = QTabWidget()
        self.shopee_journal_tab = QWidget()
        self.reciept_ready_tab = QWidget()
        # self.tabs.resize(self.parent.width, self.parent.height)
        # self.tabs.resize(300, 200)

        #Set up tabs
        self.tabs.addTab(self.shopee_journal_tab, "Shopee to Journal")
        self.tabs.addTab(self.reciept_ready_tab, "Journal to Reciept")

        #Reports to Journal
        self.shopee_label = QLabel()
        self.shopee_label.setText("Generate journal from shopee")

        self.shopee_excel_path = QLineEdit()
        self.shopee_excel_path.setToolTip("Excel Path")

        self.browse_excel = QPushButton("Browse", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.browse_excel.setMaximumSize(self.browse_excel.minimumSizeHint())
        self.browse_excel.setToolTip("Select excel reports")

        self.version_list = QComboBox()
        self.version_list.setToolTip("Select shopee deduction version")

        self.generate_journal = QPushButton("Generate", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.generate_journal.setMaximumSize(self.generate_journal.minimumSizeHint())
        self.generate_journal.setToolTip("Generate from shopee reports")

        #Journal to Reciept
        self.reciept_label = QLabel()
        self.reciept_label.setText("Generate excel for receipt")

        self.receipt_excel_path = QLineEdit()
        self.receipt_excel_path.setToolTip("Excel Path")

        self.generate_from_journal = QPushButton("Browse", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.generate_from_journal.setMaximumSize(self.generate_from_journal.minimumSizeHint())
        self.generate_from_journal.setToolTip("Generate reciept from journal")

        #add to tab layout
        self.shopee_journal_tab_layout = QGridLayout()
        self.shopee_journal_tab_layout.addWidget(self.shopee_label, 0,0)
        self.shopee_journal_tab_layout.addWidget(self.shopee_excel_path, 1,0)
        self.shopee_journal_tab_layout.addWidget(self.browse_excel, 1,1)

        self.shopee_journal_tab_layout.addWidget(self.version_list, 2,0)
        self.shopee_journal_tab_layout.addWidget(self.generate_journal, 2,1)


        self.reciept_ready_tab_layout = QGridLayout()
        self.reciept_ready_tab_layout.addWidget(self.reciept_label, 0,0)
        self.reciept_ready_tab_layout.addWidget(self.receipt_excel_path, 0,1)
        self.reciept_ready_tab_layout.addWidget(self.generate_from_journal, 0,2)

        self.shopee_journal_tab.setLayout(self.shopee_journal_tab_layout)
        self.reciept_ready_tab.setLayout(self.reciept_ready_tab_layout)
        self.layout.addWidget(self.tabs)
        self.setLayout(self.layout)

class Main(QMainWindow):
    def __init__(self, ver, parent=None):
        super(Main, self).__init__(parent)
    
        self.setGeometry(650, 450, 750, 240)
        self.setWindowTitle("Shopee Utility Build ver. " + ver)
        self.setWindowIcon(QIcon("\\".join(os.path.abspath(__file__).split("\\")[:-1]) + "\\Resources\\media\\gauntlet.ico"))
        
        extractAction1 = QAction("&Versions", self)
        extractAction1.triggered.connect(lambda: self.openVersionSettings())
        self.mainMenu = self.menuBar()
        fileMenu1 = self.mainMenu.addMenu('&Settings')
        fileMenu1.addAction(extractAction1)


        # btn1 = QPushButton("OK", self)
        # btn1.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        # btn1.resize(btn1.minimumSizeHint())
        # btn1.setToolTip("Generate ")
        # self.btn1 = btn1
        
        # btn2 = QPushButton("Exit", self)
        # btn2.clicked.connect(lambda: general_clse(self))
        # btn2.resize(btn2.minimumSizeHint())
        # btn2.setToolTip("Exit Application")
        # self.btn2 = btn2

        self.tab = TabWidget(self)
        self.setCentralWidget(self.tab)
        self.show()
    
    def openVersionSettings(self):
            vaer_dialog = VersionDialog(self)
            vaer_dialog.closing.connect(self.reEnable)
            self.tab.setEnabled(False)
            self.mainMenu.setEnabled(False)
    
    def reEnable(self):
            self.tab.setEnabled(True)
            self.mainMenu.setEnabled(True)
    # def resizeEvent(self, event):
    #     width = self.frameGeometry().width()
    #     height = self.frameGeometry().height()
    #     self.btn1.move(width-210, height-80)
    #     self.btn2.move(width-115, height-80)

    #     QMainWindow.resizeEvent(self, event)

def run():
    app = QApplication(sys.argv)
    GUI = Main(ver)
    sys.exit(app.exec_())
run()