from PyQt5.QtWidgets import (
    QPushButton, QWidget, QTabWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QLineEdit, QDialog, QListView
)

from sqlcom import sqlExecute

class ExceptionTab(QWidget):
    def __init__(self, parent):
        super(ExceptionTab, self).__init__(parent)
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
        self.add_edit_btn_version.clicked.connect(self.addVersion)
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
    
    def addVersion(self):
        if len(self.version_text.text().replace(" ", "")):
            latest_order = sqlExecute("SELECT MAX(ver_order) FROM shopee_version", get_all=False)
            order = 1
            if latest_order[0]:
                order = latest_order[0] + 1
            
            sqlExecute("INSERT INTO shopee_version(version, ver_order) VALUES(?, ?)", (self.version_text.text(), order))

class VersionDialog(QDialog):
    def __init__(self, parent):
        super(VersionDialog, self).__init__(parent)
        self.setMinimumWidth(410)
        self.setMinimumHeight(600)
        self.tab = ExceptionTab(self)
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