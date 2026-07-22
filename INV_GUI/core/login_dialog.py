# login_dialog.py
from PySide6.QtWidgets import QDialog
from ui.login import Ui_Dialog  # Import the generated UI class

class LoginDialog(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.login_b.clicked.connect(self.check_login)
        self.role = None

    def check_login(self):
        username = self.username_lineEdit.text()
        password = self.password_lineEdit.text()

        credentials = {
            "admin": ("admin123", "Admin"),
            "engineer": ("eng123", "Engineer"),
            "1":("1","1"),
            "2":("2","2")
        }

        if username in credentials and credentials[username][0] == password:
            self.role = credentials[username][1]
            self.accept()
        else:
            self.msg_label.setText("Invalid credentials")