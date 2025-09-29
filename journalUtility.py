import os, sys
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QGroupBox, QAction,
    QPushButton, QWidget, QTabWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QLineEdit, QComboBox, QDialog, QListView
)

ver = '1.0'

class exceptionTab(QWidget):
    def __init__(self, parent):
        super(exceptionTab, self).__init__(parent)
        self.layout = QVBoxLayout(self)
        
        self.tabs = QTabWidget()
        self.version_exception = QWidget()
        self.version_exception_rate = QWidget()

        #version and exceptions
        self.tabs.addTab(self.version_exception, "Versions and Exceptions")
        self.tabs.addTab(self.version_exception_rate, "Version and Exception Rate")

        #version part
        self.version_id = None
        self.version_label = QLabel()
        self.version_label.setText("Version List")

        self.version_list = QListView()

        self.alignment_group = QWidget()
        self.alignment_layout = QHBoxLayout()

        self.up_btn_version = QPushButton("Up", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.up_btn_version.setMaximumSize(self.up_btn_version.minimumSizeHint())
        self.up_btn_version.setToolTip("Move selection up")

        self.down_btn_version = QPushButton("Down", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.down_btn_version.setMaximumSize(self.down_btn_version.minimumSizeHint())
        self.down_btn_version.setToolTip("Move selection down")

        self.alignment_layout.addWidget(self.up_btn_version)
        self.alignment_layout.addWidget(self.down_btn_version)
        self.alignment_group.setLayout(self.alignment_layout)

        self.version_group = QWidget()
        self.version_layout = QHBoxLayout()

        self.version_text = QLineEdit()

        self.add_edit_btn_version = QPushButton("OK", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.add_edit_btn_version.setMaximumSize(self.add_edit_btn_version.minimumSizeHint())
        self.add_edit_btn_version.setToolTip("Add and edit version names")

        self.remove_btn_version = QPushButton("Remove", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.remove_btn_version.setMaximumSize(self.remove_btn_version.minimumSizeHint())
        self.remove_btn_version.setToolTip("Remove selected version")

        self.version_layout.addWidget(self.version_text)
        self.version_layout.addWidget(self.add_edit_btn_version)
        self.version_layout.addWidget(self.remove_btn_version)
        self.version_group.setLayout(self.version_layout)


        #exception part
        self.exception_label = QLabel()
        self.exception_label.setText("Exception List")

        self.exception_list = QListView()
        self.exception_text = QLineEdit()

        self.add_edit_btn_exception = QPushButton("OK", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.add_edit_btn_exception.setMaximumSize(self.add_edit_btn_exception.minimumSizeHint())
        self.add_edit_btn_exception.setToolTip("Add and edit exception names")

        self.remove_btn_exception = QPushButton("Remove", self)
        # generate_from_shopee.clicked.connect(lambda: mode_check(self, job_list.selectedIndexes(), self.ver))
        self.remove_btn_exception.setMaximumSize(self.remove_btn_exception.minimumSizeHint())
        self.remove_btn_exception.setToolTip("Remove selected exception")

        self.exception_group = QWidget()
        self.exception_layout = QHBoxLayout()
        self.exception_layout.addWidget(self.exception_text)
        self.exception_layout.addWidget(self.add_edit_btn_exception)
        self.exception_layout.addWidget(self.remove_btn_exception)
        self.exception_group.setLayout(self.exception_layout)

        #layout
        self.version_layout = QGridLayout(self)
        self.version_layout.addWidget(self.version_label, 0,0)
        self.version_layout.addWidget(self.version_list, 1,0)
        self.version_layout.addWidget(self.alignment_group, 2,0)
        self.version_layout.addWidget(self.version_group, 3,0)
        
        self.version_layout.addWidget(self.exception_label, 0,1)
        self.version_layout.addWidget(self.exception_list, 1,1)
        self.version_layout.addWidget(self.exception_group, 2,1)

        self.version_exception.setLayout(self.version_layout)
        

        #Rates====================================
        self.version_rate_label = QLabel()
        self.version_rate_label.setText("Version List")
        self.version_rates = QListView()

        self.exception_rate_label = QLabel()
        self.exception_rate_label.setText("Exception List")
        self.exception_rates = QListView()

        self.commision_group = QWidget()
        self.commision_layout = QHBoxLayout()
        self.commision_label = QLabel()
        self.commision_label.setText("Commision Rate")
        self.commision_rates = QLineEdit()
        self.commision_layout.addWidget(self.commision_label)
        self.commision_layout.addWidget(self.commision_rates)
        self.commision_group.setLayout(self.commision_layout)

        self.seller_group = QWidget()
        self.seller_layout = QHBoxLayout()
        self.seller_label = QLabel()
        self.seller_label.setText("Seller Rate")
        self.seller_rates = QLineEdit()
        self.seller_layout.addWidget(self.seller_label)
        self.seller_layout.addWidget(self.seller_rates)
        self.seller_group.setLayout(self.seller_layout)
        
        self.transaction_group = QWidget()
        self.transaction_layout = QHBoxLayout()
        self.transaction_label = QLabel()
        self.transaction_label.setText("Transaction Rate")
        self.transaction_rates = QLineEdit()
        self.transaction_layout.addWidget(self.transaction_label)
        self.transaction_layout.addWidget(self.transaction_rates)
        self.transaction_group.setLayout(self.transaction_layout)

        self.witholding_group = QWidget()
        self.witholding_layout = QHBoxLayout()
        self.witholding_label = QLabel()
        self.witholding_label.setText("Witholding Tax Rate")
        self.witholding_rates = QLineEdit()
        self.witholding_layout.addWidget(self.witholding_label)
        self.witholding_layout.addWidget(self.witholding_rates)
        self.witholding_group.setLayout(self.witholding_layout)
        
        self.rates_layout = QGridLayout(self)
        self.rates_layout.addWidget(self.version_rate_label, 0,0)
        self.rates_layout.addWidget(self.version_rates, 1,0)

        self.rates_layout.addWidget(self.exception_rate_label, 0,1)
        self.rates_layout.addWidget(self.exception_rates, 1,1)

        self.rates_layout.addWidget(self.commision_group, 2,0)
        self.rates_layout.addWidget(self.seller_group, 2,1)

        self.rates_layout.addWidget(self.transaction_group, 3,0)
        self.rates_layout.addWidget(self.witholding_group, 3,1)

        self.version_exception_rate.setLayout(self.rates_layout)
        
        self.layout.addWidget(self.tabs)
        self.setLayout(self.layout)

class versionDialog(QDialog):
    def __init__(self, parent):
        super(versionDialog, self).__init__(parent)
        self.setMinimumWidth(410)
        self.setMinimumHeight(600)
        self.tab = exceptionTab(self)
        self.layout = QVBoxLayout(self)
        self.layout.addWidget(self.tab)
        self.setLayout(self.layout)
        self.show()

    def addRecord(self, type):
        pass

    def editRecord(self, type):
        pass

    def removeRecord(self, type):
        pass

    def moveUp(self):
        pass

    def moveDown(self):
        pass

class tabWidget(QWidget):
    def __init__(self, parent):
        super(tabWidget, self).__init__(parent)
        self.layout = QVBoxLayout(self)
        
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
        self.shopee_journal_tab_layout = QGridLayout(self)
        self.shopee_journal_tab_layout.addWidget(self.shopee_label, 0,0)
        self.shopee_journal_tab_layout.addWidget(self.shopee_excel_path, 1,0)
        self.shopee_journal_tab_layout.addWidget(self.browse_excel, 1,1)

        self.shopee_journal_tab_layout.addWidget(self.version_list, 2,0)
        self.shopee_journal_tab_layout.addWidget(self.generate_journal, 2,1)


        self.reciept_ready_tab_layout = QGridLayout(self)
        self.reciept_ready_tab_layout.addWidget(self.reciept_label, 0,0)
        self.reciept_ready_tab_layout.addWidget(self.receipt_excel_path, 0,1)
        self.reciept_ready_tab_layout.addWidget(self.generate_from_journal, 0,2)

        self.shopee_journal_tab.setLayout(self.shopee_journal_tab_layout)
        self.reciept_ready_tab.setLayout(self.reciept_ready_tab_layout)
        self.layout.addWidget(self.tabs)

class main(QMainWindow):
    def __init__(self, ver, parent=None):
        super(main, self).__init__(parent)
    
        self.setGeometry(650, 450, 750, 240)
        self.setWindowTitle("Gauntlet Utility Build ver. " + ver)
        self.setWindowIcon(QIcon("\\".join(os.path.abspath(__file__).split("\\")[:-1]) + "\\Resources\\media\\gauntlet.ico"))
        
        extractAction1 = QAction("&Versions", self)
        extractAction1.triggered.connect(lambda: versionDialog(self))
        mainMenu = self.menuBar()
        fileMenu1 = mainMenu.addMenu('&Settings')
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

        self.tab = tabWidget(self)
        self.setCentralWidget(self.tab)
        self.show()
        
    # def resizeEvent(self, event):
    #     width = self.frameGeometry().width()
    #     height = self.frameGeometry().height()
    #     self.btn1.move(width-210, height-80)
    #     self.btn2.move(width-115, height-80)

    #     QMainWindow.resizeEvent(self, event)

def run():
    app = QApplication(sys.argv)
    GUI = main(ver)
    sys.exit(app.exec_())
run()