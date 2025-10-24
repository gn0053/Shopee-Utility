from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QMessageBox

def general_clse(dialog_instance):
    dialog_instance.close()
    
def warningMessage(parent, warnstr, win_title=None):
    
    window_title = ""
    if win_title is not None:
        window_title = win_title
        
    msg = QMessageBox(parent)
    msg.setIcon(QMessageBox.Warning)
    msg.setWindowTitle(window_title)
    msg.setText(warnstr)
    msg.setStandardButtons(QMessageBox.Ok)
    # msg.setWindowIcon(QIcon(os.path.abspath(os.path.join(os.path.dirname( __file__ ), "..", 'Resources', 'media', 'link.ico'))))
    msg.exec_()
    
def infoMessage(parent, infstr, win_title=None):
    window_title = ""
    if win_title is not None:
        window_title = win_title
        
    msg = QMessageBox(parent)
    msg.setIcon(QMessageBox.Information)
    msg.setWindowTitle(window_title)
    msg.setText(infstr)
    msg.setStandardButtons(QMessageBox.Ok)
    # msg.setWindowIcon(QIcon(os.path.abspath(os.path.join(os.path.dirname( __file__ ), "..", 'Resources', 'media', 'link.ico'))))
    msg.exec_()
    
def errorMessage(parent, infstr, win_title=None):
    window_title = ""
    if win_title is not None:
        window_title = win_title
        
    msg = QMessageBox(parent)
    msg.setIcon(QMessageBox.Critical)
    msg.setWindowTitle(window_title)
    msg.setText(infstr)
    msg.setStandardButtons(QMessageBox.Ok)
    # msg.setWindowIcon(QIcon(os.path.abspath(os.path.join(os.path.dirname( __file__ ), "..", 'Resources', 'media', 'link.ico'))))
    msg.exec_()
    
def questionMessage(parent, title="", msg=""):
    msgBox = QMessageBox(parent)
    msgBox.setIcon(QMessageBox.Question)
    # msgBox.setWindowIcon(QIcon(os.path.abspath(os.path.join(os.path.dirname( __file__ ), "..", 'Resources', 'media', 'link.ico'))))
    msgBox.setWindowTitle(title)
    msgBox.setText(msg)
    msgBox.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
    msgBox.setDefaultButton(QMessageBox.Yes)
    return msgBox.exec_()