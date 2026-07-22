import os
import sys
# import qrc

os.environ["QT_SCALE_FACTOR_ROUNDING_POLICY"] = "Floor"

from PySide6.QtWidgets import QApplication,QDialog
from core.login_dialog import LoginDialog
from core.gui_logic import MainApp

if __name__ == "__main__":
    app = QApplication(sys.argv)


    from PySide6.QtGui import QPixmap

    pix = QPixmap(":/resources/ssyss.png")
    print("Pixmap is null =", pix.isNull())
    
    window = MainApp(app)
    window.show()
    sys.exit(app.exec())
    
    # Create and show login window

    # login = LoginDialog()
    # if login.exec() == QDialog.Accepted:
    #     #specify the role of the user
    #     role = login.role
    #     # Create and show Main window
    #     window = MainApp(app, role)
    #     window.show()
    #     sys.exit(app.exec())
    
