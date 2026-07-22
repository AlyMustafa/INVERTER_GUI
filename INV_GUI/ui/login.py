# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
##
## Created by: Qt User Interface Compiler version 6.8.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(674, 454)
        icon = QIcon()
        icon.addFile(u":/resources/business-card.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        Dialog.setWindowIcon(icon)
        Dialog.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.gridLayout_2 = QGridLayout(Dialog)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.frame_5 = QFrame(Dialog)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_4 = QGridLayout(self.frame_5)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.frame_2 = QFrame(self.frame_5)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_3 = QGridLayout(self.frame_2)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.username_lineEdit = QLineEdit(self.frame_2)
        self.username_lineEdit.setObjectName(u"username_lineEdit")
        self.username_lineEdit.setStyleSheet(u"QLineEdit {\n"
"    border: none;\n"
"    border-bottom: 2px solid #ccc;\n"
"    padding: 6px 4px;\n"
"    font-size: 17px;\n"
"    background-color: transparent;\n"
"    color: #333;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border-bottom: 2px solid #0078d7;\n"
"    color: #000;\n"
"}\n"
"\n"
"QLabel {\n"
"    padding-left: 4px;\n"
"}")

        self.gridLayout_3.addWidget(self.username_lineEdit, 2, 0, 1, 1)

        self._lbl = QLabel(self.frame_2)
        self._lbl.setObjectName(u"_lbl")
        self._lbl.setMaximumSize(QSize(16777215, 70))
        self._lbl.setStyleSheet(u"font-family :\"Segoe UI\";\n"
"  	font-weight: bold;\n"
"    font-size: 19px;")

        self.gridLayout_3.addWidget(self._lbl, 1, 0, 1, 1)

        self.password_lineEdit = QLineEdit(self.frame_2)
        self.password_lineEdit.setObjectName(u"password_lineEdit")
        self.password_lineEdit.setStyleSheet(u"QLineEdit {\n"
"    border: none;\n"
"    border-bottom: 2px solid #ccc;\n"
"    padding: 6px 4px;\n"
"    font-size: 17px;\n"
"    background-color: transparent;\n"
"    color: #333;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border-bottom: 2px solid #0078d7;\n"
"    color: #000;\n"
"}\n"
"\n"
"QLabel {\n"
"    padding-left: 4px;\n"
"}")

        self.gridLayout_3.addWidget(self.password_lineEdit, 3, 0, 1, 1)

        self.frame_3 = QFrame(self.frame_2)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setMaximumSize(QSize(16777215, 100))
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.login_b = QPushButton(self.frame_3)
        self.login_b.setObjectName(u"login_b")
        self.login_b.setStyleSheet(u"QPushButton {\n"
"    background-color: #0078d7;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 8px 20px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    font-family: \"Segoe UI\", \"Roboto\", sans-serif;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #005a9e;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #004377;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #cccccc;\n"
"    color: #777777;\n"
"}\n"
"")

        self.horizontalLayout_2.addWidget(self.login_b)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)


        self.gridLayout_3.addWidget(self.frame_3, 4, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_3.addItem(self.verticalSpacer, 6, 0, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_3.addItem(self.verticalSpacer_2, 0, 0, 1, 1)

        self.msg_label = QLabel(self.frame_2)
        self.msg_label.setObjectName(u"msg_label")
        font = QFont()
        font.setPointSize(11)
        self.msg_label.setFont(font)
        self.msg_label.setStyleSheet(u"color:red;")

        self.gridLayout_3.addWidget(self.msg_label, 5, 0, 1, 1)


        self.gridLayout_4.addWidget(self.frame_2, 0, 0, 1, 1)

        self.frame_4 = QFrame(self.frame_5)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout = QGridLayout(self.frame_4)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label = QLabel(self.frame_4)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"")
        self.label.setPixmap(QPixmap(u":/resources/sigma2.jpg"))
        self.label.setScaledContents(False)

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)


        self.gridLayout_4.addWidget(self.frame_4, 0, 1, 1, 1)


        self.gridLayout_2.addWidget(self.frame_5, 0, 0, 1, 1)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Sigma Registration", None))
        self.username_lineEdit.setPlaceholderText(QCoreApplication.translate("Dialog", u"User Name", None))
        self._lbl.setText(QCoreApplication.translate("Dialog", u"Sign In", None))
        self.password_lineEdit.setPlaceholderText(QCoreApplication.translate("Dialog", u"Password", None))
        self.login_b.setText(QCoreApplication.translate("Dialog", u"Log In", None))
        self.msg_label.setText("")
        self.label.setText("")
    # retranslateUi

