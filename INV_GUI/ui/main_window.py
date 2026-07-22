# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QComboBox, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QListWidget,
    QListWidgetItem, QPushButton, QSizePolicy, QSpacerItem,
    QStackedWidget, QStatusBar, QTextBrowser, QToolButton,
    QVBoxLayout, QWidget)

from Custom_Widgets.QCustomQMainWindow import QCustomQMainWindow
import qrc_rc
import qrc_rc

class Ui_CustomQMainWindow(object):
    def setupUi(self, CustomQMainWindow):
        if not CustomQMainWindow.objectName():
            CustomQMainWindow.setObjectName(u"CustomQMainWindow")
        CustomQMainWindow.resize(2090, 988)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(CustomQMainWindow.sizePolicy().hasHeightForWidth())
        CustomQMainWindow.setSizePolicy(sizePolicy)
        CustomQMainWindow.setStyleSheet(u"QMainWindow {\n"
"    background-color: #0f1115;\n"
"}\n"
"\n"
"QStatusBar {\n"
"    background-color: #0f1115;\n"
"    color: #00e5ff;\n"
"    border-top: 1px solid #2a2e36;\n"
"    padding: 5px 10px;\n"
"    font: 700 15pt \"Manrope\";\n"
"}\n"
"\n"
"QStatusBar::item {\n"
"    border: none;\n"
"}")
        self.centralwidget = QWidget(CustomQMainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.title_wid = QWidget(self.centralwidget)
        self.title_wid.setObjectName(u"title_wid")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.title_wid.sizePolicy().hasHeightForWidth())
        self.title_wid.setSizePolicy(sizePolicy1)
        self.gridLayout_3 = QGridLayout(self.title_wid)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_3.setVerticalSpacing(0)
        self.gridLayout_3.setContentsMargins(-1, 0, -1, 0)
        self.horizontalSpacer = QSpacerItem(34, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer, 0, 2, 1, 1)

        self.baud_comboBox = QComboBox(self.title_wid)
        self.baud_comboBox.setObjectName(u"baud_comboBox")
        self.baud_comboBox.setEnabled(True)
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.baud_comboBox.sizePolicy().hasHeightForWidth())
        self.baud_comboBox.setSizePolicy(sizePolicy2)
        self.baud_comboBox.setMaximumSize(QSize(16777215, 30))
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setBold(True)
        self.baud_comboBox.setFont(font)
        self.baud_comboBox.setStyleSheet(u"QComboBox {\n"
"   /* border: 1px solid #ccc;*/\n"
"    border: 1px solid rgb(71, 70, 70);\n"
"\n"
"    border-radius: 10px;\n"
"    padding: 5px;\n"
"    padding-right: 25px; /* Leave space for the arrow */\n"
"	font-family :\"Segoe UI\";\n"
"  	font-weight: bold;\n"
"    font-size: 14px;\n"
"color:#FFAB40;    \n"
"	/*background: #dedede*/\n"
"   background-color: #000000;\n"
"\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    subcontrol-origin: padding;\n"
"    subcontrol-position: top right;\n"
"    width: 20px;\n"
"   /* border-left: 1px solid #FFAB40;*/\n"
"    border-top-right-radius: 10px;\n"
"    border-bottom-right-radius: 10px;\n"
"    background: #000000;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image:url(:/resources/arrow_orange.png);\n"
"    width: 10px;\n"
"    height: 10px;\n"
"}\n"
"")

        self.gridLayout_3.addWidget(self.baud_comboBox, 0, 5, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_2, 0, 1, 1, 1)

        self.connect_p = QPushButton(self.title_wid)
        self.connect_p.setObjectName(u"connect_p")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.connect_p.sizePolicy().hasHeightForWidth())
        self.connect_p.setSizePolicy(sizePolicy3)
        self.connect_p.setMinimumSize(QSize(42, 12))
        self.connect_p.setMaximumSize(QSize(16777215, 40))
        self.connect_p.setStyleSheet(u"/* ----- Connect Button Styles ----- */\n"
"QPushButton#connect_p {\n"
"    min-width: 40px;\n"
"    min-height: 10;\n"
"    /*border: 1px solid #999999;*/\n"
"  border-radius: 8px;\n"
"	font: 600 13pt \"Inter\";\n"
"  	font-weight: bold;\n"
"    background-color: #12232c; \n"
"    border: 1px solid #218195;\n"
"    color: #289db5; /*font color*/\n"
"border: 0.5px solid #289db5;\n"
"    qproperty-icon: url(:/resources/cable.png);\n"
"\n"
"}\n"
"\n"
"QPushButton#connect_p:hover {\n"
"background-color: #0f1e26; /* Gray */\n"
"    color: #289db5;\n"
"   border: 0.5px solid #31c2df;\n"
"	border-radius:8px;}\n"
"\n"
"QPushButton#connect_p:pressed {\n"
"    background: #47282d;\n"
"border: 0.5px solid #cc3535;\n"
"	border-radius: 8px;\n"
"\n"
"}\n"
"\n"
"QPushButton#connect_p:checked {\n"
"    background-color: #47282d; /* Red */\n"
"border: 0.5px solid #cc3535;\n"
"    color: #bc3331;\n"
"    qproperty-icon: url(:/resources/disconnect.png);\n"
"\n"
"}\n"
"\n"
"QPushButton#connect_p:checked:hover {\n"
"border: 0.5px"
                        " solid #cc3535;\n"
"    background-color: #271619; /* Darker red */\n"
"    color: #bc3331;\n"
"}\n"
"\n"
"QPushButton#connect_p:checked:pressed {\n"
"   /* background-color: #B71C1C; /* Dark red */\n"
" background-color: #0f1e26;\n"
"    color: #289db5;\n"
"\n"
"\n"
"}")
        self.connect_p.setIconSize(QSize(22, 22))
        self.connect_p.setCheckable(True)

        self.gridLayout_3.addWidget(self.connect_p, 0, 6, 1, 1)

        self.com_comboBox = QComboBox(self.title_wid)
        self.com_comboBox.setObjectName(u"com_comboBox")
        self.com_comboBox.setEnabled(True)
        sizePolicy2.setHeightForWidth(self.com_comboBox.sizePolicy().hasHeightForWidth())
        self.com_comboBox.setSizePolicy(sizePolicy2)
        self.com_comboBox.setMaximumSize(QSize(16777215, 30))
        self.com_comboBox.setFont(font)
        self.com_comboBox.setStyleSheet(u"QComboBox {\n"
"   /* border: 1px solid #ccc;*/\n"
"    border: 1px solid rgb(71, 70, 70);\n"
"\n"
"    border-radius: 10px;\n"
"    padding: 5px;\n"
"    padding-right: 25px; /* Leave space for the arrow */\n"
"	font-family :\"Segoe UI\";\n"
"  	font-weight: bold;\n"
"    font-size: 14px;\n"
"color:#FFAB40;    \n"
"	/*background: #dedede*/\n"
"   background-color: #000000;\n"
"\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    subcontrol-origin: padding;\n"
"    subcontrol-position: top right;\n"
"    width: 20px;\n"
"   /* border-left: 1px solid #FFAB40;*/\n"
"    border-top-right-radius: 10px;\n"
"    border-bottom-right-radius: 10px;\n"
"    background: #000000;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image:url(:/resources/arrow_orange.png);\n"
"    width: 10px;\n"
"    height: 10px;\n"
"}\n"
"")

        self.gridLayout_3.addWidget(self.com_comboBox, 0, 3, 1, 1)

        self.PFCGUI = QLabel(self.title_wid)
        self.PFCGUI.setObjectName(u"PFCGUI")
        self.PFCGUI.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.PFCGUI.setAutoFillBackground(False)
        self.PFCGUI.setStyleSheet(u"font: 600 30pt \" UI\";\n"
"/*font: 700 36pt \"Montserrat\";*/\n"
"font: 800 35pt \"Manrope ExtraBold\";\n"
"\n"
"color: #00E5FF;")
        self.PFCGUI.setScaledContents(True)
        self.PFCGUI.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_3.addWidget(self.PFCGUI, 0, 0, 1, 1)


        self.gridLayout.addWidget(self.title_wid, 0, 0, 1, 2)

        self.Nav_wid = QWidget(self.centralwidget)
        self.Nav_wid.setObjectName(u"Nav_wid")
        self.gridLayout_2 = QGridLayout(self.Nav_wid)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.frame_30 = QFrame(self.Nav_wid)
        self.frame_30.setObjectName(u"frame_30")
        self.frame_30.setStyleSheet(u"   QFrame{\n"
" background-color: #0c151d;\n"
"    border-radius: 10px;\n"
"\n"
"}\n"
"\n"
"QToolButton\n"
"{\n"
"    background: transparent;\n"
"    border: none;\n"
"\n"
"    border-radius: 10px;\n"
"\n"
"    padding: 10px;\n"
"\n"
"    text-align: left;\n"
"\n"
"    color: #D7DCE2;\n"
"\n"
"    font: 11pt \"Segoe UI\";\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background: #1B222C;\n"
"}\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #152A36;\n"
"\n"
"    border: 1px solid #23C7F5;\n"
"\n"
"    color: #23C7F5;\n"
"}\n"
"QLabel#Nav_title\n"
"{\n"
"   font: 600 16pt \"Montserrat\";\n"
"    color: #c8d1d5;\n"
"    padding-left: 1px;\n"
" background: transparent;\n"
"    border: none;\n"
"}")
        self.frame_30.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_30.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.frame_30)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.frame_31 = QFrame(self.frame_30)
        self.frame_31.setObjectName(u"frame_31")
        self.frame_31.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_31.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_31)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.Nav_title = QLabel(self.frame_31)
        self.Nav_title.setObjectName(u"Nav_title")

        self.horizontalLayout_5.addWidget(self.Nav_title)

        self.toolButton_3 = QToolButton(self.frame_31)
        self.toolButton_3.setObjectName(u"toolButton_3")
        icon = QIcon()
        icon.addFile(u":/resources/menu.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.toolButton_3.setIcon(icon)
        self.toolButton_3.setIconSize(QSize(30, 30))
        self.toolButton_3.setCheckable(True)
        self.toolButton_3.setAutoExclusive(True)
        self.toolButton_3.setAutoRepeatDelay(300)
        self.toolButton_3.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)
        self.toolButton_3.setAutoRaise(False)

        self.horizontalLayout_5.addWidget(self.toolButton_3)


        self.verticalLayout_12.addWidget(self.frame_31)

        self.frame_32 = QFrame(self.frame_30)
        self.frame_32.setObjectName(u"frame_32")
        self.frame_32.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_32.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_19 = QVBoxLayout(self.frame_32)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.btnDashboard = QToolButton(self.frame_32)
        self.btnDashboard.setObjectName(u"btnDashboard")
        icon1 = QIcon()
        icon1.addFile(u":/resources/home.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnDashboard.setIcon(icon1)
        self.btnDashboard.setIconSize(QSize(25, 25))
        self.btnDashboard.setCheckable(True)
        self.btnDashboard.setAutoExclusive(True)
        self.btnDashboard.setAutoRepeatDelay(300)
        self.btnDashboard.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        self.btnDashboard.setAutoRaise(False)

        self.verticalLayout_19.addWidget(self.btnDashboard)

        self.btnMeasurments = QToolButton(self.frame_32)
        self.btnMeasurments.setObjectName(u"btnMeasurments")
        self.btnMeasurments.setStyleSheet(u"")
        icon2 = QIcon()
        icon2.addFile(u":/resources/meter.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnMeasurments.setIcon(icon2)
        self.btnMeasurments.setIconSize(QSize(25, 25))
        self.btnMeasurments.setCheckable(True)
        self.btnMeasurments.setAutoExclusive(True)
        self.btnMeasurments.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)

        self.verticalLayout_19.addWidget(self.btnMeasurments)

        self.btnSettings = QToolButton(self.frame_32)
        self.btnSettings.setObjectName(u"btnSettings")
        icon3 = QIcon()
        icon3.addFile(u":/resources/settings.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnSettings.setIcon(icon3)
        self.btnSettings.setIconSize(QSize(25, 25))
        self.btnSettings.setCheckable(True)
        self.btnSettings.setAutoExclusive(True)
        self.btnSettings.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)

        self.verticalLayout_19.addWidget(self.btnSettings)

        self.btnCtrlPnl = QToolButton(self.frame_32)
        self.btnCtrlPnl.setObjectName(u"btnCtrlPnl")
        icon4 = QIcon()
        icon4.addFile(u":/resources/tune.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnCtrlPnl.setIcon(icon4)
        self.btnCtrlPnl.setIconSize(QSize(25, 25))
        self.btnCtrlPnl.setCheckable(True)
        self.btnCtrlPnl.setAutoExclusive(True)
        self.btnCtrlPnl.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)

        self.verticalLayout_19.addWidget(self.btnCtrlPnl)

        self.btnAlarms = QToolButton(self.frame_32)
        self.btnAlarms.setObjectName(u"btnAlarms")
        icon5 = QIcon()
        icon5.addFile(u":/resources/warning_amber.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnAlarms.setIcon(icon5)
        self.btnAlarms.setIconSize(QSize(25, 25))
        self.btnAlarms.setCheckable(True)
        self.btnAlarms.setAutoExclusive(True)
        self.btnAlarms.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)

        self.verticalLayout_19.addWidget(self.btnAlarms)

        self.btnHelp = QToolButton(self.frame_32)
        self.btnHelp.setObjectName(u"btnHelp")
        icon6 = QIcon()
        icon6.addFile(u":/resources/help_outline.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnHelp.setIcon(icon6)
        self.btnHelp.setIconSize(QSize(25, 25))
        self.btnHelp.setCheckable(True)
        self.btnHelp.setAutoExclusive(True)
        self.btnHelp.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)

        self.verticalLayout_19.addWidget(self.btnHelp)

        self.frame_33 = QFrame(self.frame_32)
        self.frame_33.setObjectName(u"frame_33")
        self.frame_33.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_33.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_19.addWidget(self.frame_33)


        self.verticalLayout_12.addWidget(self.frame_32)

        self.verticalLayout_12.setStretch(1, 1)

        self.gridLayout_2.addWidget(self.frame_30, 0, 0, 1, 1)


        self.gridLayout.addWidget(self.Nav_wid, 1, 0, 1, 1)

        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page_controlPanel = QWidget()
        self.page_controlPanel.setObjectName(u"page_controlPanel")
        self.stackedWidget.addWidget(self.page_controlPanel)
        self.page_settings = QWidget()
        self.page_settings.setObjectName(u"page_settings")
        self.gridLayout_23 = QGridLayout(self.page_settings)
        self.gridLayout_23.setObjectName(u"gridLayout_23")
        self.sys_Img_2 = QWidget(self.page_settings)
        self.sys_Img_2.setObjectName(u"sys_Img_2")
        self.gridLayout_21 = QGridLayout(self.sys_Img_2)
        self.gridLayout_21.setObjectName(u"gridLayout_21")
        self.frame_67 = QFrame(self.sys_Img_2)
        self.frame_67.setObjectName(u"frame_67")
        self.frame_67.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_67.setFrameShadow(QFrame.Shadow.Plain)
        self.gridLayout_22 = QGridLayout(self.frame_67)
        self.gridLayout_22.setObjectName(u"gridLayout_22")
        self.sys_img_2 = QLabel(self.frame_67)
        self.sys_img_2.setObjectName(u"sys_img_2")
        self.sys_img_2.setPixmap(QPixmap(u":/resources/ssyss.png"))
        self.sys_img_2.setScaledContents(True)

        self.gridLayout_22.addWidget(self.sys_img_2, 0, 0, 1, 1, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout_21.addWidget(self.frame_67, 0, 0, 1, 1)


        self.gridLayout_23.addWidget(self.sys_Img_2, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.page_settings)
        self.page_measurements = QWidget()
        self.page_measurements.setObjectName(u"page_measurements")
        self.stackedWidget.addWidget(self.page_measurements)
        self.page_help = QWidget()
        self.page_help.setObjectName(u"page_help")
        self.gridLayout_24 = QGridLayout(self.page_help)
        self.gridLayout_24.setObjectName(u"gridLayout_24")
        self.pwr_met_2 = QWidget(self.page_help)
        self.pwr_met_2.setObjectName(u"pwr_met_2")
        self.verticalLayout_30 = QVBoxLayout(self.pwr_met_2)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.controlPanel_frame_2 = QFrame(self.pwr_met_2)
        self.controlPanel_frame_2.setObjectName(u"controlPanel_frame_2")
        self.controlPanel_frame_2.setStyleSheet(u"\n"
"QFrame#controlPanel_frame\n"
"{\n"
"    background: #191d22 ;\n"
"    border: 1px solid #464545;\n"
"    border-radius: 8px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"/*Title_frame*/\n"
"QFrame#Title_frame_4\n"
"{\n"
"    background: #191d22;\n"
"    padding-left: 0px;\n"
"    margin: 1px;\n"
"    border-radius: 8px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
"QLabel#tctrl_text\n"
"{\n"
"   font: 600 18pt \"Montserrat\";\n"
"    color: #c8d1d5;\n"
"    padding-left: 1px;\n"
" background: transparent;\n"
"    border: none;\n"
"}\n"
"/*info_frame*/\n"
"QFrame#btn_frame\n"
"{\n"
"    background: #0e141b;\n"
"    border-radius: 8px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"    color: #FFAB40;\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
""
                        "\n"
"QLabel\n"
"{\n"
"   font: 400 12pt \"Montserrat\";\n"
"    color: #c8d1d5;\n"
"    padding-left: 1px;\n"
" background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"/* ===================================Clear Buttons=================================== */\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.controlPanel_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.controlPanel_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_31 = QVBoxLayout(self.controlPanel_frame_2)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.Title_frame_5 = QFrame(self.controlPanel_frame_2)
        self.Title_frame_5.setObjectName(u"Title_frame_5")
        self.Title_frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.Title_frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_32 = QHBoxLayout(self.Title_frame_5)
        self.horizontalLayout_32.setSpacing(0)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.horizontalLayout_32.setContentsMargins(6, 6, -1, 6)
        self.tctrl_text_3 = QLabel(self.Title_frame_5)
        self.tctrl_text_3.setObjectName(u"tctrl_text_3")

        self.horizontalLayout_32.addWidget(self.tctrl_text_3)

        self.horizontalLayout_32.setStretch(0, 3)

        self.verticalLayout_31.addWidget(self.Title_frame_5)

        self.btn_frame_2 = QFrame(self.controlPanel_frame_2)
        self.btn_frame_2.setObjectName(u"btn_frame_2")
        self.btn_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.btn_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_32 = QVBoxLayout(self.btn_frame_2)
        self.verticalLayout_32.setSpacing(0)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.verticalLayout_32.setContentsMargins(-1, -1, 9, -1)
        self.frame_68 = QFrame(self.btn_frame_2)
        self.frame_68.setObjectName(u"frame_68")
        self.frame_68.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_68.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_33 = QVBoxLayout(self.frame_68)
        self.verticalLayout_33.setSpacing(0)
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.verticalLayout_33.setContentsMargins(-1, 0, -1, 0)
        self.label_4 = QLabel(self.frame_68)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_33.addWidget(self.label_4)

        self.frame_69 = QFrame(self.frame_68)
        self.frame_69.setObjectName(u"frame_69")
        self.frame_69.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_69.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_69)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.btn_sys_off_2 = QToolButton(self.frame_69)
        self.btn_sys_off_2.setObjectName(u"btn_sys_off_2")
        sizePolicy.setHeightForWidth(self.btn_sys_off_2.sizePolicy().hasHeightForWidth())
        self.btn_sys_off_2.setSizePolicy(sizePolicy)
        self.btn_sys_off_2.setStyleSheet(u"QToolButton\n"
"{\n"
"    background: #19181c;\n"
"   border: 2px solid #bc3331;\n"
"    border-radius: 18px;\n"
"\n"
"    color: white;\n"
"    padding-left: 14px;\n"
"    padding-right: 14px;\n"
"\n"
" color: #bc3331;\n"
"\n"
"font: 400 12pt \"Segoe UI\";\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background: #2b181b;\n"
"    border: 2px solid #f33f3f;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background: #47282d;\n"
"}\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #561616;\n"
"    border: 1px solid #cc3535;\n"
"}\n"
"\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #431111;\n"
"}")
        icon7 = QIcon()
        icon7.addFile(u":/resources/OFF.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_sys_off_2.setIcon(icon7)
        self.btn_sys_off_2.setIconSize(QSize(50, 50))
        self.btn_sys_off_2.setCheckable(True)
        self.btn_sys_off_2.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.btn_sys_off_2.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_6.addWidget(self.btn_sys_off_2)

        self.btn_sys_on_2 = QToolButton(self.frame_69)
        self.btn_sys_on_2.setObjectName(u"btn_sys_on_2")
        sizePolicy.setHeightForWidth(self.btn_sys_on_2.sizePolicy().hasHeightForWidth())
        self.btn_sys_on_2.setSizePolicy(sizePolicy)
        self.btn_sys_on_2.setStyleSheet(u"QToolButton\n"
"{\n"
"    background-color: #161c20;\n"
"    border: 2px solid #2E7D32;\n"
"    border-radius: 14px;\n"
"    color: #4ADE80;\n"
"    \n"
"font: 400 12pt \"Segoe UI\";\n"
"\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background-color: #16231D;\n"
"\n"
"    border: 2px solid #4ADE80;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background-color: #1c4b1e;\n"
"}\n"
"\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #1a6b2a;\n"
"    border: 1px solid #4ADE80;\n"
"}\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #184319;\n"
"}")
        icon8 = QIcon()
        icon8.addFile(u":/resources/ON.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_sys_on_2.setIcon(icon8)
        self.btn_sys_on_2.setIconSize(QSize(50, 50))
        self.btn_sys_on_2.setCheckable(True)
        self.btn_sys_on_2.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.btn_sys_on_2.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_6.addWidget(self.btn_sys_on_2)


        self.verticalLayout_33.addWidget(self.frame_69)


        self.verticalLayout_32.addWidget(self.frame_68)

        self.frame_70 = QFrame(self.btn_frame_2)
        self.frame_70.setObjectName(u"frame_70")
        self.frame_70.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_70.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_34 = QVBoxLayout(self.frame_70)
        self.verticalLayout_34.setSpacing(0)
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.verticalLayout_34.setContentsMargins(-1, 0, -1, 0)
        self.label_5 = QLabel(self.frame_70)
        self.label_5.setObjectName(u"label_5")

        self.verticalLayout_34.addWidget(self.label_5)

        self.frame_71 = QFrame(self.frame_70)
        self.frame_71.setObjectName(u"frame_71")
        self.frame_71.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_71.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_71)
        self.horizontalLayout_9.setSpacing(6)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(-1, 9, -1, 9)
        self.toolButton_13 = QToolButton(self.frame_71)
        self.toolButton_13.setObjectName(u"toolButton_13")
        sizePolicy.setHeightForWidth(self.toolButton_13.sizePolicy().hasHeightForWidth())
        self.toolButton_13.setSizePolicy(sizePolicy)
        self.toolButton_13.setStyleSheet(u"QToolButton\n"
"{\n"
"    background: #19181c;\n"
"   border: 2px solid #bc3331;\n"
"    border-radius: 18px;\n"
"\n"
"    color: white;\n"
"    padding-left: 14px;\n"
"    padding-right: 14px;\n"
"\n"
" color: #bc3331;\n"
"\n"
"font: 400 12pt \"Segoe UI\";\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background: #2b181b;\n"
"    border: 2px solid #f33f3f;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background: #47282d;\n"
"}\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #561616;\n"
"    border: 1px solid #cc3535;\n"
"}\n"
"\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #431111;\n"
"}")
        self.toolButton_13.setIcon(icon7)
        self.toolButton_13.setIconSize(QSize(50, 50))
        self.toolButton_13.setCheckable(True)
        self.toolButton_13.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.toolButton_13.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_9.addWidget(self.toolButton_13)

        self.toolButton_14 = QToolButton(self.frame_71)
        self.toolButton_14.setObjectName(u"toolButton_14")
        sizePolicy.setHeightForWidth(self.toolButton_14.sizePolicy().hasHeightForWidth())
        self.toolButton_14.setSizePolicy(sizePolicy)
        self.toolButton_14.setStyleSheet(u"QToolButton\n"
"{\n"
"    background-color: #161c20;\n"
"    border: 2px solid #2E7D32;\n"
"    border-radius: 14px;\n"
"    color: #4ADE80;\n"
"    \n"
"font: 400 12pt \"Segoe UI\";\n"
"\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background-color: #16231D;\n"
"\n"
"    border: 2px solid #4ADE80;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background-color: #1c4b1e;\n"
"}\n"
"\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #1a6b2a;\n"
"    border: 1px solid #4ADE80;\n"
"}\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #184319;\n"
"}")
        self.toolButton_14.setIcon(icon8)
        self.toolButton_14.setIconSize(QSize(50, 50))
        self.toolButton_14.setCheckable(True)
        self.toolButton_14.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.toolButton_14.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_9.addWidget(self.toolButton_14)


        self.verticalLayout_34.addWidget(self.frame_71)


        self.verticalLayout_32.addWidget(self.frame_70)

        self.frame_72 = QFrame(self.btn_frame_2)
        self.frame_72.setObjectName(u"frame_72")
        self.frame_72.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_72.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_43 = QVBoxLayout(self.frame_72)
        self.verticalLayout_43.setSpacing(0)
        self.verticalLayout_43.setObjectName(u"verticalLayout_43")
        self.verticalLayout_43.setContentsMargins(-1, 0, -1, 0)
        self.label_6 = QLabel(self.frame_72)
        self.label_6.setObjectName(u"label_6")

        self.verticalLayout_43.addWidget(self.label_6)

        self.frame_73 = QFrame(self.frame_72)
        self.frame_73.setObjectName(u"frame_73")
        self.frame_73.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_73.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_33 = QHBoxLayout(self.frame_73)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.toolButton_15 = QToolButton(self.frame_73)
        self.toolButton_15.setObjectName(u"toolButton_15")
        sizePolicy.setHeightForWidth(self.toolButton_15.sizePolicy().hasHeightForWidth())
        self.toolButton_15.setSizePolicy(sizePolicy)
        self.toolButton_15.setStyleSheet(u"QToolButton\n"
"{\n"
"    background: #19181c;\n"
"   border: 2px solid #bc3331;\n"
"    border-radius: 18px;\n"
"\n"
"    color: white;\n"
"    padding-left: 14px;\n"
"    padding-right: 14px;\n"
"\n"
" color: #bc3331;\n"
"\n"
"font: 400 12pt \"Segoe UI\";\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background: #2b181b;\n"
"    border: 2px solid #f33f3f;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background: #47282d;\n"
"}\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #561616;\n"
"    border: 1px solid #cc3535;\n"
"}\n"
"\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #431111;\n"
"}")
        self.toolButton_15.setIcon(icon7)
        self.toolButton_15.setIconSize(QSize(50, 50))
        self.toolButton_15.setCheckable(True)
        self.toolButton_15.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.toolButton_15.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_33.addWidget(self.toolButton_15)

        self.toolButton_16 = QToolButton(self.frame_73)
        self.toolButton_16.setObjectName(u"toolButton_16")
        sizePolicy.setHeightForWidth(self.toolButton_16.sizePolicy().hasHeightForWidth())
        self.toolButton_16.setSizePolicy(sizePolicy)
        self.toolButton_16.setStyleSheet(u"QToolButton\n"
"{\n"
"    background-color: #161c20;\n"
"    border: 2px solid #2E7D32;\n"
"    border-radius: 14px;\n"
"    color: #4ADE80;\n"
"    \n"
"font: 400 12pt \"Segoe UI\";\n"
"\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background-color: #16231D;\n"
"\n"
"    border: 2px solid #4ADE80;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background-color: #1c4b1e;\n"
"}\n"
"\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #1a6b2a;\n"
"    border: 1px solid #4ADE80;\n"
"}\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #184319;\n"
"}")
        self.toolButton_16.setIcon(icon8)
        self.toolButton_16.setIconSize(QSize(50, 50))
        self.toolButton_16.setCheckable(True)
        self.toolButton_16.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.toolButton_16.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_33.addWidget(self.toolButton_16)


        self.verticalLayout_43.addWidget(self.frame_73)


        self.verticalLayout_32.addWidget(self.frame_72)


        self.verticalLayout_31.addWidget(self.btn_frame_2)

        self.verticalLayout_31.setStretch(1, 2)

        self.verticalLayout_30.addWidget(self.controlPanel_frame_2)


        self.gridLayout_24.addWidget(self.pwr_met_2, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.page_help)
        self.page_alarms = QWidget()
        self.page_alarms.setObjectName(u"page_alarms")
        self.stackedWidget.addWidget(self.page_alarms)
        self.page_dashboard = QWidget()
        self.page_dashboard.setObjectName(u"page_dashboard")
        self.gridLayout_13 = QGridLayout(self.page_dashboard)
        self.gridLayout_13.setObjectName(u"gridLayout_13")
        self.pwr_met = QWidget(self.page_dashboard)
        self.pwr_met.setObjectName(u"pwr_met")
        self.verticalLayout_4 = QVBoxLayout(self.pwr_met)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.controlPanel_frame = QFrame(self.pwr_met)
        self.controlPanel_frame.setObjectName(u"controlPanel_frame")
        self.controlPanel_frame.setStyleSheet(u"\n"
"QFrame#controlPanel_frame\n"
"{\n"
"    background: #191d22 ;\n"
"    border: 1px solid #464545;\n"
"    border-radius: 8px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"/*Title_frame*/\n"
"QFrame#Title_frame_4\n"
"{\n"
"    background: #191d22;\n"
"    padding-left: 0px;\n"
"    margin: 1px;\n"
"    border-radius: 8px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
"QLabel#tctrl_text\n"
"{\n"
"   font: 600 18pt \"Montserrat\";\n"
"    color: #c8d1d5;\n"
"    padding-left: 1px;\n"
" background: transparent;\n"
"    border: none;\n"
"}\n"
"/*info_frame*/\n"
"QFrame#btn_frame\n"
"{\n"
"    background: #0e141b;\n"
"    border-radius: 8px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"    color: #FFAB40;\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
""
                        "\n"
"QLabel\n"
"{\n"
"   font: 400 12pt \"Montserrat\";\n"
"    color: #c8d1d5;\n"
"    padding-left: 1px;\n"
" background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"/* ===================================Clear Buttons=================================== */\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.controlPanel_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.controlPanel_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.controlPanel_frame)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.Title_frame_4 = QFrame(self.controlPanel_frame)
        self.Title_frame_4.setObjectName(u"Title_frame_4")
        self.Title_frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.Title_frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_26 = QHBoxLayout(self.Title_frame_4)
        self.horizontalLayout_26.setSpacing(0)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(6, 6, -1, 6)
        self.tctrl_text = QLabel(self.Title_frame_4)
        self.tctrl_text.setObjectName(u"tctrl_text")

        self.horizontalLayout_26.addWidget(self.tctrl_text)

        self.horizontalLayout_26.setStretch(0, 3)

        self.verticalLayout_5.addWidget(self.Title_frame_4)

        self.btn_frame = QFrame(self.controlPanel_frame)
        self.btn_frame.setObjectName(u"btn_frame")
        self.btn_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.btn_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.btn_frame)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(-1, -1, 9, -1)
        self.frame_5 = QFrame(self.btn_frame)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_5)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(-1, 0, -1, 0)
        self.label = QLabel(self.frame_5)
        self.label.setObjectName(u"label")

        self.verticalLayout_6.addWidget(self.label)

        self.frame_9 = QFrame(self.frame_5)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_9.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.btn_sys_off = QToolButton(self.frame_9)
        self.System_Buttons = QButtonGroup(CustomQMainWindow)
        self.System_Buttons.setObjectName(u"System_Buttons")
        self.System_Buttons.addButton(self.btn_sys_off)
        self.btn_sys_off.setObjectName(u"btn_sys_off")
        sizePolicy.setHeightForWidth(self.btn_sys_off.sizePolicy().hasHeightForWidth())
        self.btn_sys_off.setSizePolicy(sizePolicy)
        self.btn_sys_off.setStyleSheet(u"QToolButton\n"
"{\n"
"    background: #19181c;\n"
"   border: 2px solid #bc3331;\n"
"    border-radius: 18px;\n"
"\n"
"    color: white;\n"
"    padding-left: 14px;\n"
"    padding-right: 14px;\n"
"\n"
" color: #bc3331;\n"
"\n"
"font: 400 12pt \"Segoe UI\";\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background: #2b181b;\n"
"    border: 2px solid #f33f3f;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background: #47282d;\n"
"}\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #561616;\n"
"    border: 1px solid #cc3535;\n"
"}\n"
"\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #431111;\n"
"}")
        self.btn_sys_off.setIcon(icon7)
        self.btn_sys_off.setIconSize(QSize(50, 50))
        self.btn_sys_off.setCheckable(True)
        self.btn_sys_off.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.btn_sys_off.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_3.addWidget(self.btn_sys_off)

        self.btn_sys_on = QToolButton(self.frame_9)
        self.System_Buttons.addButton(self.btn_sys_on)
        self.btn_sys_on.setObjectName(u"btn_sys_on")
        sizePolicy.setHeightForWidth(self.btn_sys_on.sizePolicy().hasHeightForWidth())
        self.btn_sys_on.setSizePolicy(sizePolicy)
        self.btn_sys_on.setStyleSheet(u"QToolButton\n"
"{\n"
"    background-color: #161c20;\n"
"    border: 2px solid #2E7D32;\n"
"    border-radius: 14px;\n"
"    color: #4ADE80;\n"
"    \n"
"font: 400 12pt \"Segoe UI\";\n"
"\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background-color: #16231D;\n"
"\n"
"    border: 2px solid #4ADE80;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background-color: #1c4b1e;\n"
"}\n"
"\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #1a6b2a;\n"
"    border: 1px solid #4ADE80;\n"
"}\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #184319;\n"
"}")
        self.btn_sys_on.setIcon(icon8)
        self.btn_sys_on.setIconSize(QSize(50, 50))
        self.btn_sys_on.setCheckable(True)
        self.btn_sys_on.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.btn_sys_on.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_3.addWidget(self.btn_sys_on)


        self.verticalLayout_6.addWidget(self.frame_9)


        self.verticalLayout_2.addWidget(self.frame_5)

        self.frame_21 = QFrame(self.btn_frame)
        self.frame_21.setObjectName(u"frame_21")
        self.frame_21.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_21.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_21)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(-1, 0, -1, 0)
        self.label_2 = QLabel(self.frame_21)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_9.addWidget(self.label_2)

        self.frame_22 = QFrame(self.frame_21)
        self.frame_22.setObjectName(u"frame_22")
        self.frame_22.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_22.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_22)
        self.horizontalLayout_7.setSpacing(6)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(-1, 9, -1, 9)
        self.toolButton_7 = QToolButton(self.frame_22)
        self.toolButton_7.setObjectName(u"toolButton_7")
        sizePolicy.setHeightForWidth(self.toolButton_7.sizePolicy().hasHeightForWidth())
        self.toolButton_7.setSizePolicy(sizePolicy)
        self.toolButton_7.setStyleSheet(u"QToolButton\n"
"{\n"
"    background: #19181c;\n"
"   border: 2px solid #bc3331;\n"
"    border-radius: 18px;\n"
"\n"
"    color: white;\n"
"    padding-left: 14px;\n"
"    padding-right: 14px;\n"
"\n"
" color: #bc3331;\n"
"\n"
"font: 400 12pt \"Segoe UI\";\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background: #2b181b;\n"
"    border: 2px solid #f33f3f;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background: #47282d;\n"
"}\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #561616;\n"
"    border: 1px solid #cc3535;\n"
"}\n"
"\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #431111;\n"
"}")
        self.toolButton_7.setIcon(icon7)
        self.toolButton_7.setIconSize(QSize(50, 50))
        self.toolButton_7.setCheckable(True)
        self.toolButton_7.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.toolButton_7.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_7.addWidget(self.toolButton_7)

        self.toolButton_8 = QToolButton(self.frame_22)
        self.toolButton_8.setObjectName(u"toolButton_8")
        sizePolicy.setHeightForWidth(self.toolButton_8.sizePolicy().hasHeightForWidth())
        self.toolButton_8.setSizePolicy(sizePolicy)
        self.toolButton_8.setStyleSheet(u"QToolButton\n"
"{\n"
"    background-color: #161c20;\n"
"    border: 2px solid #2E7D32;\n"
"    border-radius: 14px;\n"
"    color: #4ADE80;\n"
"    \n"
"font: 400 12pt \"Segoe UI\";\n"
"\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background-color: #16231D;\n"
"\n"
"    border: 2px solid #4ADE80;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background-color: #1c4b1e;\n"
"}\n"
"\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #1a6b2a;\n"
"    border: 1px solid #4ADE80;\n"
"}\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #184319;\n"
"}")
        self.toolButton_8.setIcon(icon8)
        self.toolButton_8.setIconSize(QSize(50, 50))
        self.toolButton_8.setCheckable(True)
        self.toolButton_8.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.toolButton_8.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_7.addWidget(self.toolButton_8)


        self.verticalLayout_9.addWidget(self.frame_22)


        self.verticalLayout_2.addWidget(self.frame_21)

        self.frame_24 = QFrame(self.btn_frame)
        self.frame_24.setObjectName(u"frame_24")
        self.frame_24.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_24.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.frame_24)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(-1, 0, -1, 0)
        self.label_3 = QLabel(self.frame_24)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout_10.addWidget(self.label_3)

        self.frame_29 = QFrame(self.frame_24)
        self.frame_29.setObjectName(u"frame_29")
        self.frame_29.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_29.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_29)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.toolButton_9 = QToolButton(self.frame_29)
        self.toolButton_9.setObjectName(u"toolButton_9")
        sizePolicy.setHeightForWidth(self.toolButton_9.sizePolicy().hasHeightForWidth())
        self.toolButton_9.setSizePolicy(sizePolicy)
        self.toolButton_9.setStyleSheet(u"QToolButton\n"
"{\n"
"    background: #19181c;\n"
"   border: 2px solid #bc3331;\n"
"    border-radius: 18px;\n"
"\n"
"    color: white;\n"
"    padding-left: 14px;\n"
"    padding-right: 14px;\n"
"\n"
" color: #bc3331;\n"
"\n"
"font: 400 12pt \"Segoe UI\";\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background: #2b181b;\n"
"    border: 2px solid #f33f3f;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background: #47282d;\n"
"}\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #561616;\n"
"    border: 1px solid #cc3535;\n"
"}\n"
"\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #431111;\n"
"}")
        self.toolButton_9.setIcon(icon7)
        self.toolButton_9.setIconSize(QSize(50, 50))
        self.toolButton_9.setCheckable(True)
        self.toolButton_9.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.toolButton_9.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_8.addWidget(self.toolButton_9)

        self.toolButton_10 = QToolButton(self.frame_29)
        self.toolButton_10.setObjectName(u"toolButton_10")
        sizePolicy.setHeightForWidth(self.toolButton_10.sizePolicy().hasHeightForWidth())
        self.toolButton_10.setSizePolicy(sizePolicy)
        self.toolButton_10.setStyleSheet(u"QToolButton\n"
"{\n"
"    background-color: #161c20;\n"
"    border: 2px solid #2E7D32;\n"
"    border-radius: 14px;\n"
"    color: #4ADE80;\n"
"    \n"
"font: 400 12pt \"Segoe UI\";\n"
"\n"
"}\n"
"\n"
"QToolButton:hover\n"
"{\n"
"    background-color: #16231D;\n"
"\n"
"    border: 2px solid #4ADE80;\n"
"}\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background-color: #1c4b1e;\n"
"}\n"
"\n"
"\n"
"QToolButton:checked\n"
"{\n"
"    background: #1a6b2a;\n"
"    border: 1px solid #4ADE80;\n"
"}\n"
"QToolButton:checked:hover\n"
"{\n"
"    background: #184319;\n"
"}")
        self.toolButton_10.setIcon(icon8)
        self.toolButton_10.setIconSize(QSize(50, 50))
        self.toolButton_10.setCheckable(True)
        self.toolButton_10.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.toolButton_10.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout_8.addWidget(self.toolButton_10)


        self.verticalLayout_10.addWidget(self.frame_29)


        self.verticalLayout_2.addWidget(self.frame_24)


        self.verticalLayout_5.addWidget(self.btn_frame)

        self.verticalLayout_5.setStretch(1, 2)

        self.verticalLayout_4.addWidget(self.controlPanel_frame)


        self.gridLayout_13.addWidget(self.pwr_met, 0, 0, 2, 1)

        self.sys_Wid = QWidget(self.page_dashboard)
        self.sys_Wid.setObjectName(u"sys_Wid")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.sys_Wid.sizePolicy().hasHeightForWidth())
        self.sys_Wid.setSizePolicy(sizePolicy4)
        self.gridLayout_6 = QGridLayout(self.sys_Wid)
        self.gridLayout_6.setSpacing(0)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.gridLayout_6.setContentsMargins(0, 0, 0, -1)
        self.frame_7 = QFrame(self.sys_Wid)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(-1, 0, -1, 0)
        self.inverter_frame = QFrame(self.frame_7)
        self.inverter_frame.setObjectName(u"inverter_frame")
        sizePolicy1.setHeightForWidth(self.inverter_frame.sizePolicy().hasHeightForWidth())
        self.inverter_frame.setSizePolicy(sizePolicy1)
        self.inverter_frame.setMinimumSize(QSize(150, 130))
        self.inverter_frame.setStyleSheet(u"QFrame#inverter_frame\n"
"{\n"
"    background: #11161c;\n"
"    border: 2px solid #1e6070;\n"
"    border-radius: 16px;\n"
"    margin: 1px;\n"
"    color: #FFAB40;\n"
"}\n"
"\n"
"QLabel#inverter_title_text\n"
"{\n"
"	font: 600 16pt \"Montserrat\";\n"
"    color: #3cbddf;\n"
"    padding-left: 1px;\n"
"}\n"
"\n"
"/* ====================================================================== */")
        self.inverter_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.inverter_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.inverter_frame)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.title_frame_4 = QFrame(self.inverter_frame)
        self.title_frame_4.setObjectName(u"title_frame_4")
        self.title_frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.title_frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_17 = QGridLayout(self.title_frame_4)
        self.gridLayout_17.setObjectName(u"gridLayout_17")
        self.inverter_title_text = QLabel(self.title_frame_4)
        self.inverter_title_text.setObjectName(u"inverter_title_text")

        self.gridLayout_17.addWidget(self.inverter_title_text, 0, 0, 1, 1)


        self.verticalLayout_13.addWidget(self.title_frame_4)

        self.frame_36 = QFrame(self.inverter_frame)
        self.frame_36.setObjectName(u"frame_36")
        self.frame_36.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_36.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_39 = QHBoxLayout(self.frame_36)
        self.horizontalLayout_39.setSpacing(0)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.horizontalLayout_39.setContentsMargins(-1, 1, -1, 1)
        self.info_7 = QFrame(self.frame_36)
        self.info_7.setObjectName(u"info_7")
        self.info_7.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_7.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_14 = QVBoxLayout(self.info_7)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.frame_45 = QFrame(self.info_7)
        self.frame_45.setObjectName(u"frame_45")
        self.frame_45.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_45.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_40 = QHBoxLayout(self.frame_45)
        self.horizontalLayout_40.setSpacing(3)
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.title_13 = QLabel(self.frame_45)
        self.title_13.setObjectName(u"title_13")
        self.title_13.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #3cbddf;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_40.addWidget(self.title_13)

        self.lbl_inv_volt_rms = QLabel(self.frame_45)
        self.lbl_inv_volt_rms.setObjectName(u"lbl_inv_volt_rms")
        self.lbl_inv_volt_rms.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_40.addWidget(self.lbl_inv_volt_rms)


        self.verticalLayout_14.addWidget(self.frame_45, 0, Qt.AlignmentFlag.AlignVCenter)

        self.frame_47 = QFrame(self.info_7)
        self.frame_47.setObjectName(u"frame_47")
        self.frame_47.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_47.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_41 = QHBoxLayout(self.frame_47)
        self.horizontalLayout_41.setSpacing(6)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.horizontalLayout_41.setContentsMargins(9, 9, 9, 9)
        self.title_14 = QLabel(self.frame_47)
        self.title_14.setObjectName(u"title_14")
        self.title_14.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #3cbddf;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_41.addWidget(self.title_14)

        self.lbl_grid_volt_rms = QLabel(self.frame_47)
        self.lbl_grid_volt_rms.setObjectName(u"lbl_grid_volt_rms")
        self.lbl_grid_volt_rms.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_41.addWidget(self.lbl_grid_volt_rms)


        self.verticalLayout_14.addWidget(self.frame_47, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_39.addWidget(self.info_7)

        self.info_8 = QFrame(self.frame_36)
        self.info_8.setObjectName(u"info_8")
        self.info_8.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_8.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_15 = QVBoxLayout(self.info_8)
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.frame_48 = QFrame(self.info_8)
        self.frame_48.setObjectName(u"frame_48")
        self.frame_48.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_48.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_42 = QHBoxLayout(self.frame_48)
        self.horizontalLayout_42.setSpacing(0)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.horizontalLayout_42.setContentsMargins(0, 9, 0, 9)
        self.title_15 = QLabel(self.frame_48)
        self.title_15.setObjectName(u"title_15")
        self.title_15.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #3cbddf;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_42.addWidget(self.title_15)

        self.lbl_grid_freq = QLabel(self.frame_48)
        self.lbl_grid_freq.setObjectName(u"lbl_grid_freq")
        self.lbl_grid_freq.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_42.addWidget(self.lbl_grid_freq)


        self.verticalLayout_15.addWidget(self.frame_48, 0, Qt.AlignmentFlag.AlignVCenter)

        self.frame_49 = QFrame(self.info_8)
        self.frame_49.setObjectName(u"frame_49")
        self.frame_49.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_49.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_43 = QHBoxLayout(self.frame_49)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.title_16 = QLabel(self.frame_49)
        self.title_16.setObjectName(u"title_16")
        self.title_16.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #3cbddf;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_43.addWidget(self.title_16)

        self.lbl_modulationIndex = QLabel(self.frame_49)
        self.lbl_modulationIndex.setObjectName(u"lbl_modulationIndex")
        self.lbl_modulationIndex.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_43.addWidget(self.lbl_modulationIndex)


        self.verticalLayout_15.addWidget(self.frame_49, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_39.addWidget(self.info_8, 0, Qt.AlignmentFlag.AlignRight)

        self.horizontalLayout_39.setStretch(0, 1)
        self.horizontalLayout_39.setStretch(1, 1)

        self.verticalLayout_13.addWidget(self.frame_36)


        self.horizontalLayout_10.addWidget(self.inverter_frame)

        self.inputGrid_frame = QFrame(self.frame_7)
        self.inputGrid_frame.setObjectName(u"inputGrid_frame")
        sizePolicy1.setHeightForWidth(self.inputGrid_frame.sizePolicy().hasHeightForWidth())
        self.inputGrid_frame.setSizePolicy(sizePolicy1)
        self.inputGrid_frame.setMinimumSize(QSize(75, 120))
        self.inputGrid_frame.setStyleSheet(u"\n"
"QFrame#inputGrid_frame\n"
"{\n"
"    background: #14201f;\n"
"    border: 2px solid #3c5e4f;\n"
"    border-radius: 16px;\n"
"    margin: 1px;\n"
"}\n"
"\n"
"QLabel#grid_title_text\n"
"{\n"
"	font: 600 18pt \"Montserrat\";\n"
"    color: #3aaf6e;\n"
"    padding-left: 1px;\n"
"}\n"
"Line#line_2{\n"
" border: 1.5px  solid #192833\n"
"}\n"
"/* ====================================================================== */")
        self.inputGrid_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.inputGrid_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.inputGrid_frame)
        self.verticalLayout_7.setSpacing(6)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(9, 9, 9, -1)
        self.title_frame_2 = QFrame(self.inputGrid_frame)
        self.title_frame_2.setObjectName(u"title_frame_2")
        self.title_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.title_frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_8 = QGridLayout(self.title_frame_2)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.gridLayout_8.setHorizontalSpacing(6)
        self.gridLayout_8.setContentsMargins(-1, -1, 9, 9)
        self.grid_title_text = QLabel(self.title_frame_2)
        self.grid_title_text.setObjectName(u"grid_title_text")

        self.gridLayout_8.addWidget(self.grid_title_text, 0, 0, 1, 1)


        self.verticalLayout_7.addWidget(self.title_frame_2)

        self.frame_26 = QFrame(self.inputGrid_frame)
        self.frame_26.setObjectName(u"frame_26")
        self.frame_26.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_26.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_22 = QHBoxLayout(self.frame_26)
        self.horizontalLayout_22.setSpacing(0)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_22.setContentsMargins(3, 0, 6, -1)
        self.info_3 = QFrame(self.frame_26)
        self.info_3.setObjectName(u"info_3")
        self.info_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_3.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.info_3)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 1, 0, 1)
        self.frame_27 = QFrame(self.info_3)
        self.frame_27.setObjectName(u"frame_27")
        self.frame_27.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_27.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_24 = QHBoxLayout(self.frame_27)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.title_5 = QLabel(self.frame_27)
        self.title_5.setObjectName(u"title_5")
        self.title_5.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #3aaf6e;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_24.addWidget(self.title_5)

        self.lbl_out_current_rms = QLabel(self.frame_27)
        self.lbl_out_current_rms.setObjectName(u"lbl_out_current_rms")
        self.lbl_out_current_rms.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_24.addWidget(self.lbl_out_current_rms)


        self.verticalLayout_8.addWidget(self.frame_27, 0, Qt.AlignmentFlag.AlignVCenter)

        self.frame_28 = QFrame(self.info_3)
        self.frame_28.setObjectName(u"frame_28")
        self.frame_28.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_28.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_25 = QHBoxLayout(self.frame_28)
        self.horizontalLayout_25.setSpacing(6)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_25.setContentsMargins(9, 9, 9, 9)
        self.title_6 = QLabel(self.frame_28)
        self.title_6.setObjectName(u"title_6")
        self.title_6.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #3aaf6e;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_25.addWidget(self.title_6)

        self.lbl_dcvolt = QLabel(self.frame_28)
        self.lbl_dcvolt.setObjectName(u"lbl_dcvolt")
        self.lbl_dcvolt.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_25.addWidget(self.lbl_dcvolt)


        self.verticalLayout_8.addWidget(self.frame_28, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_22.addWidget(self.info_3)

        self.horizontalLayout_22.setStretch(0, 1)

        self.verticalLayout_7.addWidget(self.frame_26)


        self.horizontalLayout_10.addWidget(self.inputGrid_frame)

        self.load_frame = QFrame(self.frame_7)
        self.load_frame.setObjectName(u"load_frame")
        sizePolicy1.setHeightForWidth(self.load_frame.sizePolicy().hasHeightForWidth())
        self.load_frame.setSizePolicy(sizePolicy1)
        self.load_frame.setMinimumSize(QSize(150, 130))
        self.load_frame.setStyleSheet(u"QFrame#load_frame\n"
"{\n"
"    background: #1d1b26;\n"
"    border: 2px solid #625b78;\n"
"    border-radius: 16px;\n"
"    margin: 1px;\n"
"}\n"
"\n"
"QLabel#load_title_text\n"
"{\n"
"	font: 600 18pt \"Montserrat\";\n"
"    color: #cba4d4;\n"
"    padding-left: 1px;\n"
"}\n"
"Line#line_4{\n"
" border: 1px  solid #cccccc\n"
"}\n"
"/* ====================================================================== */")
        self.load_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.load_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.load_frame)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.title_frame_5 = QFrame(self.load_frame)
        self.title_frame_5.setObjectName(u"title_frame_5")
        self.title_frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.title_frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_14 = QGridLayout(self.title_frame_5)
        self.gridLayout_14.setObjectName(u"gridLayout_14")
        self.load_title_text = QLabel(self.title_frame_5)
        self.load_title_text.setObjectName(u"load_title_text")

        self.gridLayout_14.addWidget(self.load_title_text, 0, 0, 1, 1)


        self.verticalLayout_16.addWidget(self.title_frame_5)

        self.frame_50 = QFrame(self.load_frame)
        self.frame_50.setObjectName(u"frame_50")
        self.frame_50.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_50.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_44 = QHBoxLayout(self.frame_50)
        self.horizontalLayout_44.setSpacing(0)
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.horizontalLayout_44.setContentsMargins(-1, 1, -1, 1)
        self.info_9 = QFrame(self.frame_50)
        self.info_9.setObjectName(u"info_9")
        self.info_9.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_9.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_17 = QVBoxLayout(self.info_9)
        self.verticalLayout_17.setSpacing(0)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.frame_51 = QFrame(self.info_9)
        self.frame_51.setObjectName(u"frame_51")
        self.frame_51.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_51.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_45 = QHBoxLayout(self.frame_51)
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.title_17 = QLabel(self.frame_51)
        self.title_17.setObjectName(u"title_17")
        self.title_17.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #cba4d4;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_45.addWidget(self.title_17)

        self.Inverter_Voltage_RMS_2 = QLabel(self.frame_51)
        self.Inverter_Voltage_RMS_2.setObjectName(u"Inverter_Voltage_RMS_2")
        self.Inverter_Voltage_RMS_2.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_45.addWidget(self.Inverter_Voltage_RMS_2)


        self.verticalLayout_17.addWidget(self.frame_51, 0, Qt.AlignmentFlag.AlignVCenter)

        self.frame_52 = QFrame(self.info_9)
        self.frame_52.setObjectName(u"frame_52")
        self.frame_52.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_52.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_46 = QHBoxLayout(self.frame_52)
        self.horizontalLayout_46.setSpacing(6)
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.horizontalLayout_46.setContentsMargins(9, 9, 9, 9)
        self.title_18 = QLabel(self.frame_52)
        self.title_18.setObjectName(u"title_18")
        self.title_18.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #cba4d4;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_46.addWidget(self.title_18)

        self.Grid_Voltage_RMS_2 = QLabel(self.frame_52)
        self.Grid_Voltage_RMS_2.setObjectName(u"Grid_Voltage_RMS_2")
        self.Grid_Voltage_RMS_2.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_46.addWidget(self.Grid_Voltage_RMS_2)


        self.verticalLayout_17.addWidget(self.frame_52, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_44.addWidget(self.info_9)

        self.info_10 = QFrame(self.frame_50)
        self.info_10.setObjectName(u"info_10")
        self.info_10.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_10.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_18 = QVBoxLayout(self.info_10)
        self.verticalLayout_18.setSpacing(0)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.frame_53 = QFrame(self.info_10)
        self.frame_53.setObjectName(u"frame_53")
        self.frame_53.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_53.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_47 = QHBoxLayout(self.frame_53)
        self.horizontalLayout_47.setSpacing(6)
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.horizontalLayout_47.setContentsMargins(9, 9, 9, 9)
        self.title_19 = QLabel(self.frame_53)
        self.title_19.setObjectName(u"title_19")
        self.title_19.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #cba4d4;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_47.addWidget(self.title_19)

        self.label_18 = QLabel(self.frame_53)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_47.addWidget(self.label_18)


        self.verticalLayout_18.addWidget(self.frame_53, 0, Qt.AlignmentFlag.AlignVCenter)

        self.frame_54 = QFrame(self.info_10)
        self.frame_54.setObjectName(u"frame_54")
        self.frame_54.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_54.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_48 = QHBoxLayout(self.frame_54)
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.title_20 = QLabel(self.frame_54)
        self.title_20.setObjectName(u"title_20")
        self.title_20.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #cba4d4;\n"
"\n"
"	font: 700 12pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_48.addWidget(self.title_20)

        self.label_19 = QLabel(self.frame_54)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"QLabel\n"
"{\n"
"    color: #e0e0e0;\n"
"	font: 700 12pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}")

        self.horizontalLayout_48.addWidget(self.label_19)


        self.verticalLayout_18.addWidget(self.frame_54, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_44.addWidget(self.info_10)

        self.horizontalLayout_44.setStretch(0, 2)
        self.horizontalLayout_44.setStretch(1, 2)

        self.verticalLayout_16.addWidget(self.frame_50)


        self.horizontalLayout_10.addWidget(self.load_frame)


        self.gridLayout_6.addWidget(self.frame_7, 0, 0, 1, 1)


        self.gridLayout_13.addWidget(self.sys_Wid, 0, 1, 1, 1)

        self.system_status_wid = QWidget(self.page_dashboard)
        self.system_status_wid.setObjectName(u"system_status_wid")
        self.system_status_wid.setStyleSheet(u"QLabel#systemstatus_title_text\n"
"{\n"
"	font: 600 18pt \"Montserrat\";\n"
"    color: #cba4d4;\n"
"    padding-left: 1px;\n"
"}\n"
"QWidget#system_status_wid\n"
"{\n"
"\n"
"background: #191d22;\n"
"    border: 2px solid #625b78;\n"
"    border-radius: 16px;\n"
"    margin: 1px;\n"
"}\n"
"\n"
"")
        self.gridLayout_12 = QGridLayout(self.system_status_wid)
        self.gridLayout_12.setObjectName(u"gridLayout_12")
        self.frame_2 = QFrame(self.system_status_wid)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_5 = QGridLayout(self.frame_2)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.systemstatus_title_text = QLabel(self.frame_2)
        self.systemstatus_title_text.setObjectName(u"systemstatus_title_text")

        self.gridLayout_5.addWidget(self.systemstatus_title_text, 0, 0, 1, 1)


        self.gridLayout_12.addWidget(self.frame_2, 0, 0, 1, 1)

        self.frame_4 = QFrame(self.system_status_wid)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_4 = QGridLayout(self.frame_4)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.card_FlgOvrLoad = QFrame(self.frame_4)
        self.card_FlgOvrLoad.setObjectName(u"card_FlgOvrLoad")
        self.card_FlgOvrLoad.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_FlgOvrLoad\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_FlgOvrLoad_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_FlgOvrLoad_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-w"
                        "eight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_FlgOvrLoad_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"ok\"] QLabel#status_FlgOvrLoad_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"ok\"] QLabel#status_FlgOvrLoad_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4"
                        "px solid #EF4444;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"error\"] QLabel#status_FlgOvrLoad_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"error\"] QLabel#status_FlgOvrLoad_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"warning\"] QLabel#status_FlgOvrLoad_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"warning\"] QLabel#status_FlgOvrLoad_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"info\"]"
                        " QLabel#status_FlgOvrLoad_dot\n"
"{\n"
"    background: #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"info\"] QLabel#status_FlgOvrLoad_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"offline\"] QLabel#status_FlgOvrLoad_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_FlgOvrLoad[state=\"offline\"] QLabel#status_FlgOvrLoad_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.card_FlgOvrLoad.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_FlgOvrLoad.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_68 = QHBoxLayout(self.card_FlgOvrLoad)
        self.horizontalLayout_68.setSpacing(6)
        self.horizontalLayout_68.setObjectName(u"horizontalLayout_68")
        self.horizontalLayout_68.setContentsMargins(3, 0, 0, 0)
        self.frame_16 = QFrame(self.card_FlgOvrLoad)
        self.frame_16.setObjectName(u"frame_16")
        self.frame_16.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_16.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_19 = QHBoxLayout(self.frame_16)
        self.horizontalLayout_19.setSpacing(0)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(0, -1, 0, -1)
        self.frame_42 = QFrame(self.frame_16)
        self.frame_42.setObjectName(u"frame_42")
        self.frame_42.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_42.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_40 = QVBoxLayout(self.frame_42)
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.label_94 = QLabel(self.frame_42)
        self.label_94.setObjectName(u"label_94")
        sizePolicy4.setHeightForWidth(self.label_94.sizePolicy().hasHeightForWidth())
        self.label_94.setSizePolicy(sizePolicy4)
        self.label_94.setMaximumSize(QSize(16777215, 16777215))
        font1 = QFont()
        font1.setFamilies([u"Inter"])
        font1.setPointSize(12)
        font1.setWeight(QFont.DemiBold)
        font1.setItalic(False)
        self.label_94.setFont(font1)
        self.label_94.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_40.addWidget(self.label_94)


        self.horizontalLayout_19.addWidget(self.frame_42)

        self.info_FlgOvrLoad_frame = QFrame(self.frame_16)
        self.info_FlgOvrLoad_frame.setObjectName(u"info_FlgOvrLoad_frame")
        self.info_FlgOvrLoad_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_FlgOvrLoad_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_FlgOvrLoad_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_69 = QHBoxLayout(self.info_FlgOvrLoad_frame)
        self.horizontalLayout_69.setObjectName(u"horizontalLayout_69")
        self.horizontalLayout_69.setContentsMargins(-1, -1, 6, -1)
        self.status_FlgOvrLoad_dot = QLabel(self.info_FlgOvrLoad_frame)
        self.status_FlgOvrLoad_dot.setObjectName(u"status_FlgOvrLoad_dot")
        sizePolicy.setHeightForWidth(self.status_FlgOvrLoad_dot.sizePolicy().hasHeightForWidth())
        self.status_FlgOvrLoad_dot.setSizePolicy(sizePolicy)
        self.status_FlgOvrLoad_dot.setMinimumSize(QSize(12, 12))
        self.status_FlgOvrLoad_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_FlgOvrLoad_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_69.addWidget(self.status_FlgOvrLoad_dot)

        self.status_FlgOvrLoad_text = QLabel(self.info_FlgOvrLoad_frame)
        self.status_FlgOvrLoad_text.setObjectName(u"status_FlgOvrLoad_text")
        self.status_FlgOvrLoad_text.setEnabled(True)
        self.status_FlgOvrLoad_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_69.addWidget(self.status_FlgOvrLoad_text)


        self.horizontalLayout_19.addWidget(self.info_FlgOvrLoad_frame)


        self.horizontalLayout_68.addWidget(self.frame_16)


        self.gridLayout_4.addWidget(self.card_FlgOvrLoad, 7, 0, 1, 1)

        self.card_UPS_Mode = QFrame(self.frame_4)
        self.card_UPS_Mode.setObjectName(u"card_UPS_Mode")
        self.card_UPS_Mode.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_UPS_Mode\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_UpsMode_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_upsmode_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 6"
                        "00;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_upsmode_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"ok\"] QLabel#status_upsmode_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"ok\"] QLabel#status_upsmode_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4px solid #EF4444;\n"
""
                        "}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"error\"] QLabel#status_upsmode_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"error\"] QLabel#status_upsmode_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"warning\"] QLabel#status_upsmode_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"warning\"] QLabel#status_upsmode_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"info\"] QLabel#status_upsmode_dot\n"
"{\n"
"    bac"
                        "kground: #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"info\"] QLabel#status_upsmode_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"offline\"] QLabel#status_upsmode_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_UPS_Mode[state=\"offline\"] QLabel#status_upsmode_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"\n"
"")
        self.card_UPS_Mode.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_UPS_Mode.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_60 = QHBoxLayout(self.card_UPS_Mode)
        self.horizontalLayout_60.setSpacing(6)
        self.horizontalLayout_60.setObjectName(u"horizontalLayout_60")
        self.horizontalLayout_60.setContentsMargins(3, 0, 0, 0)
        self.frame_12 = QFrame(self.card_UPS_Mode)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_15 = QHBoxLayout(self.frame_12)
        self.horizontalLayout_15.setSpacing(0)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_15.setContentsMargins(0, -1, 0, -1)
        self.frame_38 = QFrame(self.frame_12)
        self.frame_38.setObjectName(u"frame_38")
        self.frame_38.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_38.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_36 = QVBoxLayout(self.frame_38)
        self.verticalLayout_36.setObjectName(u"verticalLayout_36")
        self.label_90 = QLabel(self.frame_38)
        self.label_90.setObjectName(u"label_90")
        sizePolicy4.setHeightForWidth(self.label_90.sizePolicy().hasHeightForWidth())
        self.label_90.setSizePolicy(sizePolicy4)
        self.label_90.setMaximumSize(QSize(16777215, 16777215))
        self.label_90.setFont(font1)
        self.label_90.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_36.addWidget(self.label_90)


        self.horizontalLayout_15.addWidget(self.frame_38)

        self.info_UpsMode_frame = QFrame(self.frame_12)
        self.info_UpsMode_frame.setObjectName(u"info_UpsMode_frame")
        self.info_UpsMode_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_UpsMode_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_UpsMode_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_61 = QHBoxLayout(self.info_UpsMode_frame)
        self.horizontalLayout_61.setObjectName(u"horizontalLayout_61")
        self.horizontalLayout_61.setContentsMargins(-1, -1, 6, -1)
        self.status_upsmode_dot = QLabel(self.info_UpsMode_frame)
        self.status_upsmode_dot.setObjectName(u"status_upsmode_dot")
        sizePolicy.setHeightForWidth(self.status_upsmode_dot.sizePolicy().hasHeightForWidth())
        self.status_upsmode_dot.setSizePolicy(sizePolicy)
        self.status_upsmode_dot.setMinimumSize(QSize(12, 12))
        self.status_upsmode_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_upsmode_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_61.addWidget(self.status_upsmode_dot)

        self.status_upsmode_text = QLabel(self.info_UpsMode_frame)
        self.status_upsmode_text.setObjectName(u"status_upsmode_text")
        self.status_upsmode_text.setEnabled(True)
        self.status_upsmode_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_61.addWidget(self.status_upsmode_text)


        self.horizontalLayout_15.addWidget(self.info_UpsMode_frame)


        self.horizontalLayout_60.addWidget(self.frame_12)


        self.gridLayout_4.addWidget(self.card_UPS_Mode, 0, 0, 1, 1)

        self.card_Grid_voltage = QFrame(self.frame_4)
        self.card_Grid_voltage.setObjectName(u"card_Grid_voltage")
        self.card_Grid_voltage.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_Grid_voltage\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_GridVoltage_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_grid_voltage_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    f"
                        "ont-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_grid_voltage_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"ok\"] QLabel#status_grid_voltage_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"ok\"] QLabel#status_grid_voltage_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"   "
                        " border-left: 4px solid #EF4444;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"error\"] QLabel#status_grid_voltage_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"error\"] QLabel#status_grid_voltage_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"warning\"] QLabel#status_grid_voltage_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"warning\"] QLabel#status_grid_voltage_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#"
                        "card_Grid_voltage[state=\"info\"] QLabel#status_grid_voltage_dot\n"
"{\n"
"    background: #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"info\"] QLabel#status_grid_voltage_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"offline\"] QLabel#status_grid_voltage_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_Grid_voltage[state=\"offline\"] QLabel#status_grid_voltage_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"\n"
"\n"
"")
        self.card_Grid_voltage.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_Grid_voltage.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_64 = QHBoxLayout(self.card_Grid_voltage)
        self.horizontalLayout_64.setSpacing(6)
        self.horizontalLayout_64.setObjectName(u"horizontalLayout_64")
        self.horizontalLayout_64.setContentsMargins(3, 0, 0, 0)
        self.frame_14 = QFrame(self.card_Grid_voltage)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_14.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_17 = QHBoxLayout(self.frame_14)
        self.horizontalLayout_17.setSpacing(0)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalLayout_17.setContentsMargins(0, -1, 0, -1)
        self.frame_40 = QFrame(self.frame_14)
        self.frame_40.setObjectName(u"frame_40")
        self.frame_40.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_40.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_38 = QVBoxLayout(self.frame_40)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.label_92 = QLabel(self.frame_40)
        self.label_92.setObjectName(u"label_92")
        sizePolicy4.setHeightForWidth(self.label_92.sizePolicy().hasHeightForWidth())
        self.label_92.setSizePolicy(sizePolicy4)
        self.label_92.setMaximumSize(QSize(16777215, 16777215))
        self.label_92.setFont(font1)
        self.label_92.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_38.addWidget(self.label_92)


        self.horizontalLayout_17.addWidget(self.frame_40)

        self.info_GridVoltage_frame = QFrame(self.frame_14)
        self.info_GridVoltage_frame.setObjectName(u"info_GridVoltage_frame")
        self.info_GridVoltage_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_GridVoltage_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_GridVoltage_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_65 = QHBoxLayout(self.info_GridVoltage_frame)
        self.horizontalLayout_65.setObjectName(u"horizontalLayout_65")
        self.horizontalLayout_65.setContentsMargins(-1, -1, 6, -1)
        self.status_grid_voltage_dot = QLabel(self.info_GridVoltage_frame)
        self.status_grid_voltage_dot.setObjectName(u"status_grid_voltage_dot")
        sizePolicy.setHeightForWidth(self.status_grid_voltage_dot.sizePolicy().hasHeightForWidth())
        self.status_grid_voltage_dot.setSizePolicy(sizePolicy)
        self.status_grid_voltage_dot.setMinimumSize(QSize(12, 12))
        self.status_grid_voltage_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_grid_voltage_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_65.addWidget(self.status_grid_voltage_dot)

        self.status_grid_voltage_text = QLabel(self.info_GridVoltage_frame)
        self.status_grid_voltage_text.setObjectName(u"status_grid_voltage_text")
        self.status_grid_voltage_text.setEnabled(True)
        self.status_grid_voltage_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_65.addWidget(self.status_grid_voltage_text)


        self.horizontalLayout_17.addWidget(self.info_GridVoltage_frame)


        self.horizontalLayout_64.addWidget(self.frame_14)


        self.gridLayout_4.addWidget(self.card_Grid_voltage, 4, 0, 1, 1)

        self.card_PLL = QFrame(self.frame_4)
        self.card_PLL.setObjectName(u"card_PLL")
        self.card_PLL.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_PLL\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"QFrame#info_Pll_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"QLabel#status_pll_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6p"
                        "x;\n"
"}\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"QLabel#status_pll_dot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"QFrame#card_PLL[state=\"ok\"] QLabel#status_pll_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"ok\"] QLabel#status_pll_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4px solid #EF4444;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"error\"] QLabel#status_pll_dot\n"
"{\n"
"    "
                        "background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"error\"] QLabel#status_pll_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"warning\"] QLabel#status_pll_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"warning\"] QLabel#status_pll_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"info\"] QLabel#status_pll_dot\n"
"{\n"
"    background: #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"info\"] QLabel#status_pll_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
""
                        "\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"offline\"] QLabel#status_pll_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_PLL[state=\"offline\"] QLabel#status_pll_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}")
        self.card_PLL.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_PLL.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_58 = QHBoxLayout(self.card_PLL)
        self.horizontalLayout_58.setSpacing(6)
        self.horizontalLayout_58.setObjectName(u"horizontalLayout_58")
        self.horizontalLayout_58.setContentsMargins(3, 0, 0, 0)
        self.frame_11 = QFrame(self.card_PLL)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_11 = QHBoxLayout(self.frame_11)
        self.horizontalLayout_11.setSpacing(0)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, -1, 0, -1)
        self.frame_37 = QFrame(self.frame_11)
        self.frame_37.setObjectName(u"frame_37")
        self.frame_37.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_37.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_35 = QVBoxLayout(self.frame_37)
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.label_89 = QLabel(self.frame_37)
        self.label_89.setObjectName(u"label_89")
        sizePolicy4.setHeightForWidth(self.label_89.sizePolicy().hasHeightForWidth())
        self.label_89.setSizePolicy(sizePolicy4)
        self.label_89.setMaximumSize(QSize(16777215, 16777215))
        self.label_89.setFont(font1)
        self.label_89.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_35.addWidget(self.label_89)


        self.horizontalLayout_11.addWidget(self.frame_37)

        self.info_Pll_frame = QFrame(self.frame_11)
        self.info_Pll_frame.setObjectName(u"info_Pll_frame")
        self.info_Pll_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_Pll_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_Pll_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_59 = QHBoxLayout(self.info_Pll_frame)
        self.horizontalLayout_59.setObjectName(u"horizontalLayout_59")
        self.horizontalLayout_59.setContentsMargins(-1, -1, 6, -1)
        self.status_pll_dot = QLabel(self.info_Pll_frame)
        self.status_pll_dot.setObjectName(u"status_pll_dot")
        sizePolicy.setHeightForWidth(self.status_pll_dot.sizePolicy().hasHeightForWidth())
        self.status_pll_dot.setSizePolicy(sizePolicy)
        self.status_pll_dot.setMinimumSize(QSize(12, 12))
        self.status_pll_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_pll_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_59.addWidget(self.status_pll_dot)

        self.status_pll_text = QLabel(self.info_Pll_frame)
        self.status_pll_text.setObjectName(u"status_pll_text")
        self.status_pll_text.setEnabled(True)
        self.status_pll_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_59.addWidget(self.status_pll_text)


        self.horizontalLayout_11.addWidget(self.info_Pll_frame)


        self.horizontalLayout_58.addWidget(self.frame_11)


        self.gridLayout_4.addWidget(self.card_PLL, 5, 0, 1, 1)

        self.card_WrnOvrLoad = QFrame(self.frame_4)
        self.card_WrnOvrLoad.setObjectName(u"card_WrnOvrLoad")
        self.card_WrnOvrLoad.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_WrnOvrLoad\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_WrnOvrLoad_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_WrnOvrLoad_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-w"
                        "eight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_WrnOvrLoad_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"ok\"] QLabel#status_WrnOvrLoad_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"ok\"] QLabel#status_WrnOvrLoad_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4"
                        "px solid #EF4444;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"error\"] QLabel#status_WrnOvrLoad_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"error\"] QLabel#status_WrnOvrLoad_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"warning\"] QLabel#status_WrnOvrLoad_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"warning\"] QLabel#status_WrnOvrLoad_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"info\"]"
                        " QLabel#status_WrnOvrLoad_dot\n"
"{\n"
"    background: #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"info\"] QLabel#status_WrnOvrLoad_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"offline\"] QLabel#status_WrnOvrLoad_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_WrnOvrLoad[state=\"offline\"] QLabel#status_WrnOvrLoad_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"\n"
"")
        self.card_WrnOvrLoad.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_WrnOvrLoad.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_66 = QHBoxLayout(self.card_WrnOvrLoad)
        self.horizontalLayout_66.setSpacing(6)
        self.horizontalLayout_66.setObjectName(u"horizontalLayout_66")
        self.horizontalLayout_66.setContentsMargins(3, 0, 0, 0)
        self.frame_15 = QFrame(self.card_WrnOvrLoad)
        self.frame_15.setObjectName(u"frame_15")
        self.frame_15.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_15.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_18 = QHBoxLayout(self.frame_15)
        self.horizontalLayout_18.setSpacing(0)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(0, -1, 0, -1)
        self.frame_41 = QFrame(self.frame_15)
        self.frame_41.setObjectName(u"frame_41")
        self.frame_41.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_41.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_39 = QVBoxLayout(self.frame_41)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.label_93 = QLabel(self.frame_41)
        self.label_93.setObjectName(u"label_93")
        sizePolicy4.setHeightForWidth(self.label_93.sizePolicy().hasHeightForWidth())
        self.label_93.setSizePolicy(sizePolicy4)
        self.label_93.setMaximumSize(QSize(16777215, 16777215))
        self.label_93.setFont(font1)
        self.label_93.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_39.addWidget(self.label_93)


        self.horizontalLayout_18.addWidget(self.frame_41)

        self.info_WrnOvrLoad_frame = QFrame(self.frame_15)
        self.info_WrnOvrLoad_frame.setObjectName(u"info_WrnOvrLoad_frame")
        self.info_WrnOvrLoad_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_WrnOvrLoad_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_WrnOvrLoad_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_67 = QHBoxLayout(self.info_WrnOvrLoad_frame)
        self.horizontalLayout_67.setObjectName(u"horizontalLayout_67")
        self.horizontalLayout_67.setContentsMargins(-1, -1, 6, -1)
        self.status_WrnOvrLoad_dot = QLabel(self.info_WrnOvrLoad_frame)
        self.status_WrnOvrLoad_dot.setObjectName(u"status_WrnOvrLoad_dot")
        sizePolicy.setHeightForWidth(self.status_WrnOvrLoad_dot.sizePolicy().hasHeightForWidth())
        self.status_WrnOvrLoad_dot.setSizePolicy(sizePolicy)
        self.status_WrnOvrLoad_dot.setMinimumSize(QSize(12, 12))
        self.status_WrnOvrLoad_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_WrnOvrLoad_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_67.addWidget(self.status_WrnOvrLoad_dot)

        self.status_WrnOvrLoad_text = QLabel(self.info_WrnOvrLoad_frame)
        self.status_WrnOvrLoad_text.setObjectName(u"status_WrnOvrLoad_text")
        self.status_WrnOvrLoad_text.setEnabled(True)
        self.status_WrnOvrLoad_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_67.addWidget(self.status_WrnOvrLoad_text)


        self.horizontalLayout_18.addWidget(self.info_WrnOvrLoad_frame)


        self.horizontalLayout_66.addWidget(self.frame_15)


        self.gridLayout_4.addWidget(self.card_WrnOvrLoad, 6, 0, 1, 1)

        self.card_OvrTemp = QFrame(self.frame_4)
        self.card_OvrTemp.setObjectName(u"card_OvrTemp")
        self.card_OvrTemp.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_OvrTemp\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_OvrTemp_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_OvrTemp_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 60"
                        "0;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_OvrTemp_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"ok\"] QLabel#status_OvrTemp_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"ok\"] QLabel#status_OvrTemp_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4px solid #EF4444;\n"
"}\n"
""
                        "\n"
"QFrame#card_OvrTemp[state=\"error\"] QLabel#status_OvrTemp_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"error\"] QLabel#status_OvrTemp_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"warning\"] QLabel#status_OvrTemp_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"warning\"] QLabel#status_OvrTemp_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"info\"] QLabel#status_OvrTemp_dot\n"
"{\n"
"    background: #3"
                        "8BDF8;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"info\"] QLabel#status_OvrTemp_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"offline\"] QLabel#status_OvrTemp_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_OvrTemp[state=\"offline\"] QLabel#status_OvrTemp_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"\n"
"")
        self.card_OvrTemp.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_OvrTemp.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_72 = QHBoxLayout(self.card_OvrTemp)
        self.horizontalLayout_72.setSpacing(6)
        self.horizontalLayout_72.setObjectName(u"horizontalLayout_72")
        self.horizontalLayout_72.setContentsMargins(3, 0, 0, 0)
        self.frame_18 = QFrame(self.card_OvrTemp)
        self.frame_18.setObjectName(u"frame_18")
        self.frame_18.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_18.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_21 = QHBoxLayout(self.frame_18)
        self.horizontalLayout_21.setSpacing(0)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(0, -1, 0, -1)
        self.frame_44 = QFrame(self.frame_18)
        self.frame_44.setObjectName(u"frame_44")
        self.frame_44.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_44.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_42 = QVBoxLayout(self.frame_44)
        self.verticalLayout_42.setObjectName(u"verticalLayout_42")
        self.label_96 = QLabel(self.frame_44)
        self.label_96.setObjectName(u"label_96")
        sizePolicy4.setHeightForWidth(self.label_96.sizePolicy().hasHeightForWidth())
        self.label_96.setSizePolicy(sizePolicy4)
        self.label_96.setMaximumSize(QSize(16777215, 16777215))
        self.label_96.setFont(font1)
        self.label_96.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_42.addWidget(self.label_96)


        self.horizontalLayout_21.addWidget(self.frame_44)

        self.info_OvrTemp_frame = QFrame(self.frame_18)
        self.info_OvrTemp_frame.setObjectName(u"info_OvrTemp_frame")
        self.info_OvrTemp_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_OvrTemp_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_OvrTemp_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_73 = QHBoxLayout(self.info_OvrTemp_frame)
        self.horizontalLayout_73.setObjectName(u"horizontalLayout_73")
        self.horizontalLayout_73.setContentsMargins(-1, -1, 6, -1)
        self.status_OvrTemp_dot = QLabel(self.info_OvrTemp_frame)
        self.status_OvrTemp_dot.setObjectName(u"status_OvrTemp_dot")
        sizePolicy.setHeightForWidth(self.status_OvrTemp_dot.sizePolicy().hasHeightForWidth())
        self.status_OvrTemp_dot.setSizePolicy(sizePolicy)
        self.status_OvrTemp_dot.setMinimumSize(QSize(12, 12))
        self.status_OvrTemp_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_OvrTemp_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_73.addWidget(self.status_OvrTemp_dot)

        self.status_OvrTemp_text = QLabel(self.info_OvrTemp_frame)
        self.status_OvrTemp_text.setObjectName(u"status_OvrTemp_text")
        self.status_OvrTemp_text.setEnabled(True)
        self.status_OvrTemp_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_73.addWidget(self.status_OvrTemp_text)


        self.horizontalLayout_21.addWidget(self.info_OvrTemp_frame)


        self.horizontalLayout_72.addWidget(self.frame_18)


        self.gridLayout_4.addWidget(self.card_OvrTemp, 9, 0, 1, 1)

        self.card_DcLink = QFrame(self.frame_4)
        self.card_DcLink.setObjectName(u"card_DcLink")
        self.card_DcLink.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_DcLink\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_DcLink_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_dclink_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
""
                        "\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_dclink_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_DcLink[state=\"ok\"] QLabel#status_dclink_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_DcLink[state=\"ok\"] QLabel#status_dclink_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4px solid #EF4444;\n"
"}\n"
"\n"
"QFr"
                        "ame#card_DcLink[state=\"error\"] QLabel#status_dclink_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_DcLink[state=\"error\"] QLabel#status_dclink_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_DcLink[state=\"warning\"] QLabel#status_dclink_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_DcLink[state=\"warning\"] QLabel#status_dclink_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_DcLink[state=\"info\"] QLabel#status_dclink_dot\n"
"{\n"
"    background: #38BDF8;\n"
"}\n"
"\n"
""
                        "QFrame#card_DcLink[state=\"info\"] QLabel#status_dclink_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_DcLink[state=\"offline\"] QLabel#status_dclink_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_DcLink[state=\"offline\"] QLabel#status_dclink_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"\n"
"\n"
"")
        self.card_DcLink.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_DcLink.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_34 = QHBoxLayout(self.card_DcLink)
        self.horizontalLayout_34.setSpacing(6)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.horizontalLayout_34.setContentsMargins(3, 0, 0, 0)
        self.frame_3 = QFrame(self.card_DcLink)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, -1, 0, -1)
        self.frame_25 = QFrame(self.frame_3)
        self.frame_25.setObjectName(u"frame_25")
        self.frame_25.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_25.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_23 = QVBoxLayout(self.frame_25)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.label_77 = QLabel(self.frame_25)
        self.label_77.setObjectName(u"label_77")
        sizePolicy4.setHeightForWidth(self.label_77.sizePolicy().hasHeightForWidth())
        self.label_77.setSizePolicy(sizePolicy4)
        self.label_77.setMaximumSize(QSize(16777215, 16777215))
        self.label_77.setFont(font1)
        self.label_77.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_23.addWidget(self.label_77)


        self.horizontalLayout_4.addWidget(self.frame_25)

        self.info_DcLink_frame = QFrame(self.frame_3)
        self.info_DcLink_frame.setObjectName(u"info_DcLink_frame")
        self.info_DcLink_frame.setStyleSheet(u"")
        self.info_DcLink_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_DcLink_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_35 = QHBoxLayout(self.info_DcLink_frame)
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.horizontalLayout_35.setContentsMargins(-1, -1, 6, -1)
        self.status_dclink_dot = QLabel(self.info_DcLink_frame)
        self.status_dclink_dot.setObjectName(u"status_dclink_dot")
        sizePolicy.setHeightForWidth(self.status_dclink_dot.sizePolicy().hasHeightForWidth())
        self.status_dclink_dot.setSizePolicy(sizePolicy)
        self.status_dclink_dot.setMinimumSize(QSize(12, 12))
        self.status_dclink_dot.setStyleSheet(u"")
        self.status_dclink_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_35.addWidget(self.status_dclink_dot)

        self.status_dclink_text = QLabel(self.info_DcLink_frame)
        self.status_dclink_text.setObjectName(u"status_dclink_text")
        self.status_dclink_text.setEnabled(True)
        self.status_dclink_text.setStyleSheet(u"")

        self.horizontalLayout_35.addWidget(self.status_dclink_text)


        self.horizontalLayout_4.addWidget(self.info_DcLink_frame)


        self.horizontalLayout_34.addWidget(self.frame_3)


        self.gridLayout_4.addWidget(self.card_DcLink, 2, 0, 1, 1)

        self.card_InvFail = QFrame(self.frame_4)
        self.card_InvFail.setObjectName(u"card_InvFail")
        self.card_InvFail.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_InvFail\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_InvFail_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_InvFail_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 60"
                        "0;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_InvFail_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"ok\"] QLabel#status_InvFail_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"ok\"] QLabel#status_InvFail_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4px solid #EF4444;\n"
"}\n"
""
                        "\n"
"QFrame#card_InvFail[state=\"error\"] QLabel#status_InvFail_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"error\"] QLabel#status_InvFail_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"warning\"] QLabel#status_InvFail_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"warning\"] QLabel#status_InvFail_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"info\"] QLabel#status_InvFail_dot\n"
"{\n"
"    background: #3"
                        "8BDF8;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"info\"] QLabel#status_InvFail_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"offline\"] QLabel#status_InvFail_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_InvFail[state=\"offline\"] QLabel#status_InvFail_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"\n"
"\n"
"")
        self.card_InvFail.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_InvFail.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_70 = QHBoxLayout(self.card_InvFail)
        self.horizontalLayout_70.setSpacing(6)
        self.horizontalLayout_70.setObjectName(u"horizontalLayout_70")
        self.horizontalLayout_70.setContentsMargins(3, 0, 0, 0)
        self.frame_17 = QFrame(self.card_InvFail)
        self.frame_17.setObjectName(u"frame_17")
        self.frame_17.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_17.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_20 = QHBoxLayout(self.frame_17)
        self.horizontalLayout_20.setSpacing(0)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_20.setContentsMargins(0, -1, 0, -1)
        self.frame_43 = QFrame(self.frame_17)
        self.frame_43.setObjectName(u"frame_43")
        self.frame_43.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_43.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_41 = QVBoxLayout(self.frame_43)
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.label_95 = QLabel(self.frame_43)
        self.label_95.setObjectName(u"label_95")
        sizePolicy4.setHeightForWidth(self.label_95.sizePolicy().hasHeightForWidth())
        self.label_95.setSizePolicy(sizePolicy4)
        self.label_95.setMaximumSize(QSize(16777215, 16777215))
        self.label_95.setFont(font1)
        self.label_95.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_41.addWidget(self.label_95)


        self.horizontalLayout_20.addWidget(self.frame_43)

        self.info_InvFail_frame = QFrame(self.frame_17)
        self.info_InvFail_frame.setObjectName(u"info_InvFail_frame")
        self.info_InvFail_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_InvFail_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_InvFail_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_71 = QHBoxLayout(self.info_InvFail_frame)
        self.horizontalLayout_71.setObjectName(u"horizontalLayout_71")
        self.horizontalLayout_71.setContentsMargins(-1, -1, 6, -1)
        self.status_InvFail_dot = QLabel(self.info_InvFail_frame)
        self.status_InvFail_dot.setObjectName(u"status_InvFail_dot")
        sizePolicy.setHeightForWidth(self.status_InvFail_dot.sizePolicy().hasHeightForWidth())
        self.status_InvFail_dot.setSizePolicy(sizePolicy)
        self.status_InvFail_dot.setMinimumSize(QSize(12, 12))
        self.status_InvFail_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_InvFail_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_71.addWidget(self.status_InvFail_dot)

        self.status_InvFail_text = QLabel(self.info_InvFail_frame)
        self.status_InvFail_text.setObjectName(u"status_InvFail_text")
        self.status_InvFail_text.setEnabled(True)
        self.status_InvFail_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_71.addWidget(self.status_InvFail_text)


        self.horizontalLayout_20.addWidget(self.info_InvFail_frame)


        self.horizontalLayout_70.addWidget(self.frame_17)


        self.gridLayout_4.addWidget(self.card_InvFail, 8, 0, 1, 1)

        self.card_FreqPk = QFrame(self.frame_4)
        self.card_FreqPk.setObjectName(u"card_FreqPk")
        self.card_FreqPk.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_FreqPk\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_FreqOk_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_freqok_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
""
                        "\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_freqok_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_FreqPk[state=\"ok\"] QLabel#status_freqok_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_FreqPk[state=\"ok\"] QLabel#status_freqok_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4px solid #EF4444;\n"
"}\n"
"\n"
"QFr"
                        "ame#card_FreqPk[state=\"error\"] QLabel#status_freqok_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_FreqPk[state=\"error\"] QLabel#status_freqok_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_FreqPk[state=\"warning\"] QLabel#status_freqok_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_FreqPk[state=\"warning\"] QLabel#status_freqok_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_FreqPk[state=\"info\"] QLabel#status_freqok_dot\n"
"{\n"
"    background: #38BDF8;\n"
"}\n"
"\n"
""
                        "QFrame#card_FreqPk[state=\"info\"] QLabel#status_freqok_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_FreqPk[state=\"offline\"] QLabel#status_freqok_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_FreqPk[state=\"offline\"] QLabel#status_freqok_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"")
        self.card_FreqPk.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_FreqPk.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_62 = QHBoxLayout(self.card_FreqPk)
        self.horizontalLayout_62.setSpacing(6)
        self.horizontalLayout_62.setObjectName(u"horizontalLayout_62")
        self.horizontalLayout_62.setContentsMargins(3, 0, 0, 0)
        self.frame_13 = QFrame(self.card_FreqPk)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_16 = QHBoxLayout(self.frame_13)
        self.horizontalLayout_16.setSpacing(0)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(0, -1, 0, -1)
        self.frame_39 = QFrame(self.frame_13)
        self.frame_39.setObjectName(u"frame_39")
        self.frame_39.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_39.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_37 = QVBoxLayout(self.frame_39)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.label_91 = QLabel(self.frame_39)
        self.label_91.setObjectName(u"label_91")
        sizePolicy4.setHeightForWidth(self.label_91.sizePolicy().hasHeightForWidth())
        self.label_91.setSizePolicy(sizePolicy4)
        self.label_91.setMaximumSize(QSize(16777215, 16777215))
        self.label_91.setFont(font1)
        self.label_91.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_37.addWidget(self.label_91)


        self.horizontalLayout_16.addWidget(self.frame_39)

        self.info_FreqOk_frame = QFrame(self.frame_13)
        self.info_FreqOk_frame.setObjectName(u"info_FreqOk_frame")
        self.info_FreqOk_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_FreqOk_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_FreqOk_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_63 = QHBoxLayout(self.info_FreqOk_frame)
        self.horizontalLayout_63.setObjectName(u"horizontalLayout_63")
        self.horizontalLayout_63.setContentsMargins(-1, -1, 6, -1)
        self.status_freqok_dot = QLabel(self.info_FreqOk_frame)
        self.status_freqok_dot.setObjectName(u"status_freqok_dot")
        sizePolicy.setHeightForWidth(self.status_freqok_dot.sizePolicy().hasHeightForWidth())
        self.status_freqok_dot.setSizePolicy(sizePolicy)
        self.status_freqok_dot.setMinimumSize(QSize(12, 12))
        self.status_freqok_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_freqok_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_63.addWidget(self.status_freqok_dot)

        self.status_freqok_text = QLabel(self.info_FreqOk_frame)
        self.status_freqok_text.setObjectName(u"status_freqok_text")
        self.status_freqok_text.setEnabled(True)
        self.status_freqok_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_63.addWidget(self.status_freqok_text)


        self.horizontalLayout_16.addWidget(self.info_FreqOk_frame)


        self.horizontalLayout_62.addWidget(self.frame_13)


        self.gridLayout_4.addWidget(self.card_FreqPk, 3, 0, 1, 1)

        self.card_Grid = QFrame(self.frame_4)
        self.card_Grid.setObjectName(u"card_Grid")
        self.card_Grid.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_Grid\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_grid_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
""
                        "    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_grid_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"ok\"] QLabel#status_grid_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"ok\"] QLabel#status_grid_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_Grid[st"
                        "ate=\"warning\"] QLabel#status_grid_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"warning\"] QLabel#status_grid_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"error\"]\n"
"{\n"
"    border-left: 4px solid #EF4444;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"error\"] QLabel#status_grid_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"error\"] QLabel#status_grid_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"warning\"] QLabel#status_grid_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_Grid[state"
                        "=\"warning\"] QLabel#status_grid_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    border-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"info\"] QLabel#status_grid_dot\n"
"{\n"
"    background: #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"info\"] QLabel#status_grid_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"offline\"] QLabel#status_grid_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_Grid[state=\"offline\"] QLabel#status_grid_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"")
        self.card_Grid.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_Grid.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_30 = QHBoxLayout(self.card_Grid)
        self.horizontalLayout_30.setSpacing(6)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(3, 0, 0, 0)
        self.frame = QFrame(self.card_Grid)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, -1, 0, -1)
        self.frame_23 = QFrame(self.frame)
        self.frame_23.setObjectName(u"frame_23")
        self.frame_23.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_23.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_21 = QVBoxLayout(self.frame_23)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.label_75 = QLabel(self.frame_23)
        self.label_75.setObjectName(u"label_75")
        sizePolicy4.setHeightForWidth(self.label_75.sizePolicy().hasHeightForWidth())
        self.label_75.setSizePolicy(sizePolicy4)
        self.label_75.setMaximumSize(QSize(16777215, 16777215))
        self.label_75.setFont(font1)
        self.label_75.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_21.addWidget(self.label_75)


        self.horizontalLayout_2.addWidget(self.frame_23)

        self.info_Grid_frame = QFrame(self.frame)
        self.info_Grid_frame.setObjectName(u"info_Grid_frame")
        self.info_Grid_frame.setStyleSheet(u"")
        self.info_Grid_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_Grid_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_31 = QHBoxLayout(self.info_Grid_frame)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.horizontalLayout_31.setContentsMargins(-1, -1, 6, -1)
        self.status_grid_dot = QLabel(self.info_Grid_frame)
        self.status_grid_dot.setObjectName(u"status_grid_dot")
        sizePolicy.setHeightForWidth(self.status_grid_dot.sizePolicy().hasHeightForWidth())
        self.status_grid_dot.setSizePolicy(sizePolicy)
        self.status_grid_dot.setMinimumSize(QSize(12, 12))
        self.status_grid_dot.setStyleSheet(u"")
        self.status_grid_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_31.addWidget(self.status_grid_dot)

        self.status_grid_text = QLabel(self.info_Grid_frame)
        self.status_grid_text.setObjectName(u"status_grid_text")
        self.status_grid_text.setEnabled(True)
        self.status_grid_text.setStyleSheet(u"")

        self.horizontalLayout_31.addWidget(self.status_grid_text)


        self.horizontalLayout_2.addWidget(self.info_Grid_frame)


        self.horizontalLayout_30.addWidget(self.frame)


        self.gridLayout_4.addWidget(self.card_Grid, 1, 0, 1, 1)

        self.card_FullBridgeState = QFrame(self.frame_4)
        self.card_FullBridgeState.setObjectName(u"card_FullBridgeState")
        self.card_FullBridgeState.setStyleSheet(u"/* ===========================================================\n"
"   Industrial Status Card\n"
"   =========================================================== */\n"
"\n"
"\n"
"/* ===========================\n"
"   Card\n"
"   =========================== */\n"
"\n"
"QFrame#card_FullBridgeState\n"
"{\n"
"    background-color: #13171d;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Inner Frame\n"
"   =========================== */\n"
"\n"
"QFrame#info_FullBridgeState_frame\n"
"{\n"
"    background-color: #181d21;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Text\n"
"   =========================== */\n"
"\n"
"QLabel#status_FullBridgeState_text\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
""
                        "\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* ===========================\n"
"   Status Dot\n"
"   =========================== */\n"
"\n"
"QLabel#status_FullBridgeState_dot\n"
"{\n"
"    background: #00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"/* ===========================================================\n"
"   OK\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"ok\"]\n"
"{\n"
"    border-left: 4px solid #00C853;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"ok\"] QLabel#status_FullBridgeState_dot\n"
"{\n"
"    background: #00C853;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"ok\"] QLabel#status_FullBridgeState_text\n"
"{\n"
"    color: #4ADE80;\n"
"}\n"
"\n"
"\n"
"/* ===========================================================\n"
"   ERROR\n"
"   =========================================================== */\n"
"\n"
"QFrame[state"
                        "=\"error\"]\n"
"{\n"
"    border-left: 4px solid #EF4444;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"error\"] QLabel#status_FullBridgeState_dot\n"
"{\n"
"    background: #EF4444;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"error\"] QLabel#status_FullBridgeState_text\n"
"{\n"
"    color: #F87171;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   WARNING\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"warning\"]\n"
"{\n"
"    border-left: 4px solid #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"warning\"] QLabel#status_FullBridgeState_dot\n"
"{\n"
"    background: #F59E0B;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"warning\"] QLabel#status_FullBridgeState_text\n"
"{\n"
"    color: #FBBF24;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   INFO\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"info\"]\n"
"{\n"
"    borde"
                        "r-left: 4px solid #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"info\"] QLabel#status_FullBridgeState_dot\n"
"{\n"
"    background: #38BDF8;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"info\"] QLabel#status_FullBridgeState_text\n"
"{\n"
"    color: #7DD3FC;\n"
"}\n"
"\n"
"/* ===========================================================\n"
"   OFFLINE\n"
"   =========================================================== */\n"
"\n"
"QFrame[state=\"offline\"]\n"
"{\n"
"    border-left: 4px solid #616161;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"offline\"] QLabel#status_FullBridgeState_dot\n"
"{\n"
"    background: #757575;\n"
"}\n"
"\n"
"QFrame#card_FullBridgeState[state=\"offline\"] QLabel#status_FullBridgeState_text\n"
"{\n"
"    color: #BDBDBD;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.card_FullBridgeState.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_FullBridgeState.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_76 = QHBoxLayout(self.card_FullBridgeState)
        self.horizontalLayout_76.setObjectName(u"horizontalLayout_76")
        self.horizontalLayout_76.setContentsMargins(3, 0, 0, 0)
        self.frame_20 = QFrame(self.card_FullBridgeState)
        self.frame_20.setObjectName(u"frame_20")
        self.frame_20.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_20.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_23 = QHBoxLayout(self.frame_20)
        self.horizontalLayout_23.setSpacing(0)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_23.setContentsMargins(0, -1, 0, -1)
        self.frame_46 = QFrame(self.frame_20)
        self.frame_46.setObjectName(u"frame_46")
        self.frame_46.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_46.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_44 = QVBoxLayout(self.frame_46)
        self.verticalLayout_44.setObjectName(u"verticalLayout_44")
        self.label_98 = QLabel(self.frame_46)
        self.label_98.setObjectName(u"label_98")
        sizePolicy4.setHeightForWidth(self.label_98.sizePolicy().hasHeightForWidth())
        self.label_98.setSizePolicy(sizePolicy4)
        self.label_98.setMaximumSize(QSize(16777215, 16777215))
        self.label_98.setFont(font1)
        self.label_98.setStyleSheet(u"  	font-weight: bold;\n"
"font: 600 12pt \"Inter\";\n"
"color: #E6E6E6\n"
"\n"
"	")

        self.verticalLayout_44.addWidget(self.label_98)


        self.horizontalLayout_23.addWidget(self.frame_46)

        self.info_FullBridgeState_frame = QFrame(self.frame_20)
        self.info_FullBridgeState_frame.setObjectName(u"info_FullBridgeState_frame")
        self.info_FullBridgeState_frame.setStyleSheet(u"QFrame#info_Grid_frame\n"
"{\n"
"    background-color: #181E25;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 10px;\n"
"    padding-right: 10px;\n"
"}")
        self.info_FullBridgeState_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_FullBridgeState_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_77 = QHBoxLayout(self.info_FullBridgeState_frame)
        self.horizontalLayout_77.setObjectName(u"horizontalLayout_77")
        self.horizontalLayout_77.setContentsMargins(-1, -1, 6, -1)
        self.status_FullBridgeState_dot = QLabel(self.info_FullBridgeState_frame)
        self.status_FullBridgeState_dot.setObjectName(u"status_FullBridgeState_dot")
        sizePolicy.setHeightForWidth(self.status_FullBridgeState_dot.sizePolicy().hasHeightForWidth())
        self.status_FullBridgeState_dot.setSizePolicy(sizePolicy)
        self.status_FullBridgeState_dot.setMinimumSize(QSize(12, 12))
        self.status_FullBridgeState_dot.setStyleSheet(u"QLabel#gridStatusDot\n"
"{\n"
"    background:#00C853;\n"
"	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"ok\"] {\n"
"    background:#00C853;\n"
"   	min-width:12px;\n"
"    max-width:12px\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"warning\"] {\n"
"    background:#FFB300;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"error\"] {\n"
"    background:#F44336;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}\n"
"\n"
"QLabel#gridStatusDot[state=\"offline\"] {\n"
"    background:#616161;\n"
"   	min-width:12px;\n"
"    max-width:12px;\n"
"    min-height:12px;\n"
"    max-height:12px;\n"
"    border-radius:6px;\n"
"}")
        self.status_FullBridgeState_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_77.addWidget(self.status_FullBridgeState_dot)

        self.status_FullBridgeState_text = QLabel(self.info_FullBridgeState_frame)
        self.status_FullBridgeState_text.setObjectName(u"status_FullBridgeState_text")
        self.status_FullBridgeState_text.setEnabled(True)
        self.status_FullBridgeState_text.setStyleSheet(u"/* ===================== OK ===================== */\n"
"QLabel#lblStatusText\n"
"{\n"
"    color: #4ADE80;\n"
"\n"
"    background: transparent;\n"
"\n"
"    border: none;\n"
"\n"
"    font-size: 12pt;\n"
"\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_77.addWidget(self.status_FullBridgeState_text)


        self.horizontalLayout_23.addWidget(self.info_FullBridgeState_frame)


        self.horizontalLayout_76.addWidget(self.frame_20)


        self.gridLayout_4.addWidget(self.card_FullBridgeState, 10, 0, 1, 1)


        self.gridLayout_12.addWidget(self.frame_4, 1, 0, 1, 1)


        self.gridLayout_13.addWidget(self.system_status_wid, 0, 2, 3, 1)

        self.sys_Img = QWidget(self.page_dashboard)
        self.sys_Img.setObjectName(u"sys_Img")
        self.gridLayout_7 = QGridLayout(self.sys_Img)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.frame_8 = QFrame(self.sys_Img)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_8.setFrameShadow(QFrame.Shadow.Plain)
        self.gridLayout_15 = QGridLayout(self.frame_8)
        self.gridLayout_15.setObjectName(u"gridLayout_15")
        self.sys_img = QLabel(self.frame_8)
        self.sys_img.setObjectName(u"sys_img")
        self.sys_img.setPixmap(QPixmap(u":/resources/ssyss.png"))
        self.sys_img.setScaledContents(True)

        self.gridLayout_15.addWidget(self.sys_img, 0, 0, 1, 1, Qt.AlignmentFlag.AlignHCenter)


        self.gridLayout_7.addWidget(self.frame_8, 0, 0, 1, 1)


        self.gridLayout_13.addWidget(self.sys_Img, 1, 1, 1, 1)

        self.card_alarm = QFrame(self.page_dashboard)
        self.card_alarm.setObjectName(u"card_alarm")
        self.card_alarm.setStyleSheet(u"QFrame#card_log\n"
"{\n"
"    background: #1C232D;\n"
"    border: 1px solid #2F3945;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QTextBrowser#warn_box\n"
"{\n"
"    background: #792727;\n"
"    border: 1px solid #474646;\n"
"    border-radius: 8px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QTextBrowser#warn_box:hover\n"
"{\n"
"    border: 1px solid #2B2B2B;\n"
"}\n"
"\n"
"QTextBrowser#warn_box:focus\n"
"{\n"
"    border: 1px solid #2B2B2B;\n"
"}")
        self.card_alarm.setFrameShape(QFrame.Shape.StyledPanel)
        self.card_alarm.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_13 = QHBoxLayout(self.card_alarm)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.frame_6 = QFrame(self.card_alarm)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_9 = QGridLayout(self.frame_6)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.serial_frame = QFrame(self.frame_6)
        self.serial_frame.setObjectName(u"serial_frame")
        self.serial_frame.setStyleSheet(u"QLabel\n"
"{\n"
"   font: 600 12pt \"Montserrat\";\n"
"    color: #c8d1d5;\n"
"    padding-left: 1px;\n"
" background: transparent;\n"
"    border: none;\n"
"}\n"
"QFrame#serial_frame\n"
"{\n"
"    background: #191d22 ;\n"
"    border: 1px solid #464545;\n"
"    border-radius: 8px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QTextBrowser {\n"
"    border: 1px solid #0e141b;\n"
"    border-radius: 10px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"   background-color: #0e141b;\n"
"	font: 500 13pt \"Inter\";\n"
"	\n"
"    color: #289db5;  \n"
"}\n"
"\n"
"QTextBrowser:hover {\n"
"    border: 1px solid rgb(43, 43, 43);\n"
"}\n"
"\n"
"QTextBrowser:focus {\n"
"    border: 1px solid rgb(43, 43, 43);\n"
"}\n"
"\n"
"\n"
"/* ===================================Clear Buttons=================================== */\n"
"\n"
"/* ON Buttons - UNCLICKED */\n"
"QPushButton{\n"
"	border-rad"
                        "ius: 8px;\n"
"	font: 400 6pt \"Inter\";\n"
"  	font-weight: bold;\n"
"    font-size: 12px;\n"
"    background-color: #12232c; \n"
"    border: 1px solid #218195;\n"
"    color: #289db5; /*font color*/\n"
"border: 0.5px solid #289db5;\n"
"\n"
"}\n"
"\n"
"/* ON Buttons - CLICKED/ACTIVE */\n"
"QPushButton:hover {\n"
"    background-color: #0f1e26; /* Gray */\n"
"    color: #289db5;\n"
"   border: 0.5px solid #31c2df;\n"
"	border-radius:8px;\n"
"\n"
"}\n"
"/* ON Buttons - HOVER */\n"
"\n"
"QToolButton:pressed\n"
"{\n"
"    background-color: #e5442f; /* darker green */\n"
"    border: 0.5px solid #c9cacc;\n"
"	border-radius: 8px;\n"
"}\n"
"")
        self.serial_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.serial_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.serial_frame)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.frame_10 = QFrame(self.serial_frame)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_10)
        self.horizontalLayout.setSpacing(5)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, 3, -1, 3)
        self.tctrl_text_2 = QLabel(self.frame_10)
        self.tctrl_text_2.setObjectName(u"tctrl_text_2")
        self.tctrl_text_2.setFrameShadow(QFrame.Shadow.Plain)

        self.horizontalLayout.addWidget(self.tctrl_text_2)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_3)

        self.btn_clear = QPushButton(self.frame_10)
        self.btn_clear.setObjectName(u"btn_clear")
        sizePolicy4.setHeightForWidth(self.btn_clear.sizePolicy().hasHeightForWidth())
        self.btn_clear.setSizePolicy(sizePolicy4)
        self.btn_clear.setCheckable(True)

        self.horizontalLayout.addWidget(self.btn_clear)

        self.horizontalLayout.setStretch(0, 2)
        self.horizontalLayout.setStretch(1, 2)
        self.horizontalLayout.setStretch(2, 1)

        self.verticalLayout_11.addWidget(self.frame_10)

        self.frame_19 = QFrame(self.serial_frame)
        self.frame_19.setObjectName(u"frame_19")
        self.frame_19.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_19.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_10 = QGridLayout(self.frame_19)
        self.gridLayout_10.setObjectName(u"gridLayout_10")
        self.rec_box = QTextBrowser(self.frame_19)
        self.rec_box.setObjectName(u"rec_box")
        sizePolicy4.setHeightForWidth(self.rec_box.sizePolicy().hasHeightForWidth())
        self.rec_box.setSizePolicy(sizePolicy4)
        font2 = QFont()
        font2.setFamilies([u"Inter"])
        font2.setPointSize(13)
        font2.setWeight(QFont.Medium)
        font2.setItalic(False)
        self.rec_box.setFont(font2)
        self.rec_box.setStyleSheet(u"")
        self.rec_box.setReadOnly(False)

        self.gridLayout_10.addWidget(self.rec_box, 0, 0, 1, 1)


        self.verticalLayout_11.addWidget(self.frame_19)

        self.verticalLayout_11.setStretch(0, 1)
        self.verticalLayout_11.setStretch(1, 5)

        self.gridLayout_9.addWidget(self.serial_frame, 0, 0, 1, 1)

        self.log_frame = QFrame(self.frame_6)
        self.log_frame.setObjectName(u"log_frame")
        self.log_frame.setStyleSheet(u"\n"
"QFrame#log_frame\n"
"{\n"
"    background: #0e161f ;\n"
"    border: 1px solid #474646;\n"
"    border-radius: 8px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QFrame#log_frame:hover\n"
"{\n"
"    border: 1px solid #2B2B2B;\n"
"}\n"
"\n"
"QFrame#log_frame:focus\n"
"{\n"
"    border: 1px solid #2B2B2B;\n"
"}\n"
"\n"
"/*Title_frame*/\n"
"QFrame#Title_frame\n"
"{\n"
"    background: #5b1d1d;\n"
"  \n"
"    padding-left: 0px;\n"
"    margin: 1px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
"/*info_frame*/\n"
"QFrame#info_frame\n"
"{\n"
"    background: #792727;\n"
"    border: 1px solid #474646;\n"
"    border-radius: 8px;\n"
"    padding-left: 2px;\n"
"    margin: 1px;\n"
"\n"
"    color: #FFAB40;\n"
"\n"
"    font-family: \"Inter\";\n"
"    font-size: 13pt;\n"
"    font-weight: 600;\n"
"}\n"
""
                        "\n"
"\n"
"\n"
"QLabel#titleText_3\n"
"{\n"
"    color: #8ca9b0;\n"
"    background: transparent;\n"
"    border: none;\n"
"    font: 500 13pt \"Roboto\";\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton#clear_btn2:pressed {\n"
"    background-color: #07090b;\n"
"	border-radius: 5px;\n"
"    padding-bottom: 2px;\n"
"    border: 0.5px solid #c9cacc;\n"
"	border-radius: 10px;\n"
"\n"
" color: #c13e3e; /*font color*/\n"
"}\n"
"/* ====================================================================== */\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.log_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.log_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.log_frame)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.Title_frame_3 = QFrame(self.log_frame)
        self.Title_frame_3.setObjectName(u"Title_frame_3")
        self.Title_frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.Title_frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_14 = QHBoxLayout(self.Title_frame_3)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(-1, 6, -1, 6)
        self.titleText_3 = QLabel(self.Title_frame_3)
        self.titleText_3.setObjectName(u"titleText_3")

        self.horizontalLayout_14.addWidget(self.titleText_3)

        self.horizontalLayout_14.setStretch(0, 3)

        self.verticalLayout_3.addWidget(self.Title_frame_3)

        self.info_frame_3 = QFrame(self.log_frame)
        self.info_frame_3.setObjectName(u"info_frame_3")
        self.info_frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.info_frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_11 = QGridLayout(self.info_frame_3)
        self.gridLayout_11.setObjectName(u"gridLayout_11")
        self.listWidget_3 = QListWidget(self.info_frame_3)
        brush = QBrush(QColor(163, 171, 173, 255))
        brush.setStyle(Qt.NoBrush)
        brush1 = QBrush(QColor(163, 171, 173, 255))
        brush1.setStyle(Qt.NoBrush)
        __qlistwidgetitem = QListWidgetItem(self.listWidget_3)
        __qlistwidgetitem.setBackground(brush1);
        __qlistwidgetitem.setForeground(brush);
        brush2 = QBrush(QColor(163, 171, 173, 255))
        brush2.setStyle(Qt.NoBrush)
        brush3 = QBrush(QColor(163, 171, 173, 255))
        brush3.setStyle(Qt.NoBrush)
        __qlistwidgetitem1 = QListWidgetItem(self.listWidget_3)
        __qlistwidgetitem1.setBackground(brush3);
        __qlistwidgetitem1.setForeground(brush2);
        brush4 = QBrush(QColor(163, 171, 173, 255))
        brush4.setStyle(Qt.NoBrush)
        brush5 = QBrush(QColor(163, 171, 173, 255))
        brush5.setStyle(Qt.NoBrush)
        __qlistwidgetitem2 = QListWidgetItem(self.listWidget_3)
        __qlistwidgetitem2.setBackground(brush5);
        __qlistwidgetitem2.setForeground(brush4);
        QListWidgetItem(self.listWidget_3)
        QListWidgetItem(self.listWidget_3)
        self.listWidget_3.setObjectName(u"listWidget_3")
        self.listWidget_3.setStyleSheet(u"/* ===========================\n"
"   QListWidget / QListView\n"
"   =========================== */\n"
"\n"
"QListWidget,\n"
"QListView\n"
"{\n"
"    background-color: #11161C;\n"
"    border: 1px solid #2F3945;\n"
"    border-radius: 10px;\n"
"    outline: none;\n"
"    padding: 6px;\n"
"}\n"
"\n"
"\n"
"/* ===========================\n"
"   Items\n"
"   =========================== */\n"
"\n"
"QListWidget::item,\n"
"QListView::item\n"
"{\n"
"    background: #0f1821;\n"
"    border: 1px solid #2F3945;\n"
"    border-radius: 8px;\n"
"    padding: 8px;\n"
"    margin: 3px;\n"
"}\n"
"\n"
"QListWidget::item:hover,\n"
"QListView::item:hover\n"
"{\n"
"    background: #252D38;\n"
"    border: 1px solid #3E4957;\n"
"}\n"
"\n"
"QListWidget::item:selected,\n"
"QListView::item:selected\n"
"{\n"
"    background: #2A3440;\n"
"    border: 1px solid #4A90E2;\n"
"}\n"
"\n"
"\n"
"/* ===========================\n"
"   Scroll Bar\n"
"   =========================== */\n"
"\n"
"QScrollBar:vertical\n"
"{\n"
"    background: transpar"
                        "ent;\n"
"    width: 8px;\n"
"    margin: 2px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical\n"
"{\n"
"    background: #47515E;\n"
"    border-radius: 4px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover\n"
"{\n"
"    background: #5B6675;\n"
"}\n"
"\n"
"QScrollBar::add-line:vertical,\n"
"QScrollBar::sub-line:vertical\n"
"{\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical,\n"
"QScrollBar::sub-page:vertical\n"
"{\n"
"    background: transparent;\n"
"}")

        self.gridLayout_11.addWidget(self.listWidget_3, 0, 0, 1, 1)


        self.verticalLayout_3.addWidget(self.info_frame_3)

        self.verticalLayout_3.setStretch(0, 1)
        self.verticalLayout_3.setStretch(1, 6)

        self.gridLayout_9.addWidget(self.log_frame, 0, 2, 1, 1)


        self.horizontalLayout_13.addWidget(self.frame_6)


        self.gridLayout_13.addWidget(self.card_alarm, 2, 0, 1, 2)

        self.stackedWidget.addWidget(self.page_dashboard)

        self.gridLayout.addWidget(self.stackedWidget, 1, 1, 1, 1)

        CustomQMainWindow.setCentralWidget(self.centralwidget)
        self.statusBar = QStatusBar(CustomQMainWindow)
        self.statusBar.setObjectName(u"statusBar")
        CustomQMainWindow.setStatusBar(self.statusBar)

        self.retranslateUi(CustomQMainWindow)

        QMetaObject.connectSlotsByName(CustomQMainWindow)
    # setupUi

    def retranslateUi(self, CustomQMainWindow):
        CustomQMainWindow.setWindowTitle(QCoreApplication.translate("CustomQMainWindow", u"CustomQMainWindow", None))
        self.connect_p.setText(QCoreApplication.translate("CustomQMainWindow", u"CONNECT SYSTEM", None))
        self.PFCGUI.setText(QCoreApplication.translate("CustomQMainWindow", u"INVERTER GUI", None))
        self.Nav_title.setText(QCoreApplication.translate("CustomQMainWindow", u"NAVIGATION", None))
        self.toolButton_3.setText("")
        self.btnDashboard.setText(QCoreApplication.translate("CustomQMainWindow", u"Dashboard", None))
        self.btnMeasurments.setText(QCoreApplication.translate("CustomQMainWindow", u"Measurments", None))
        self.btnSettings.setText(QCoreApplication.translate("CustomQMainWindow", u"Settings", None))
        self.btnCtrlPnl.setText(QCoreApplication.translate("CustomQMainWindow", u"Control Panel", None))
        self.btnAlarms.setText(QCoreApplication.translate("CustomQMainWindow", u"Alarms", None))
        self.btnHelp.setText(QCoreApplication.translate("CustomQMainWindow", u"Help", None))
        self.sys_img_2.setText("")
        self.tctrl_text_3.setText(QCoreApplication.translate("CustomQMainWindow", u"CONTROL PANEL", None))
        self.label_4.setText(QCoreApplication.translate("CustomQMainWindow", u"SYSTEM:", None))
        self.btn_sys_off_2.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER OFF", None))
        self.btn_sys_on_2.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER ON", None))
        self.label_5.setText(QCoreApplication.translate("CustomQMainWindow", u"INVERTER:", None))
        self.toolButton_13.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER OFF", None))
        self.toolButton_14.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER ON", None))
        self.label_6.setText(QCoreApplication.translate("CustomQMainWindow", u"GRID:", None))
        self.toolButton_15.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER OFF", None))
        self.toolButton_16.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER ON", None))
        self.tctrl_text.setText(QCoreApplication.translate("CustomQMainWindow", u"CONTROL PANEL", None))
        self.label.setText(QCoreApplication.translate("CustomQMainWindow", u"SYSTEM:", None))
        self.btn_sys_off.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER OFF", None))
        self.btn_sys_on.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER ON", None))
        self.label_2.setText(QCoreApplication.translate("CustomQMainWindow", u"INVERTER:", None))
        self.toolButton_7.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER OFF", None))
        self.toolButton_8.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER ON", None))
        self.label_3.setText(QCoreApplication.translate("CustomQMainWindow", u"GRID:", None))
        self.toolButton_9.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER OFF", None))
        self.toolButton_10.setText(QCoreApplication.translate("CustomQMainWindow", u"POWER ON", None))
        self.inverter_title_text.setText(QCoreApplication.translate("CustomQMainWindow", u"GRID(INPUT)", None))
        self.title_13.setText(QCoreApplication.translate("CustomQMainWindow", u"Inv Volt:", None))
        self.lbl_inv_volt_rms.setText(QCoreApplication.translate("CustomQMainWindow", u"230 v", None))
        self.title_14.setText(QCoreApplication.translate("CustomQMainWindow", u"Grid Volt:", None))
        self.lbl_grid_volt_rms.setText(QCoreApplication.translate("CustomQMainWindow", u"230 v", None))
        self.title_15.setText(QCoreApplication.translate("CustomQMainWindow", u"Grid Freq:", None))
        self.lbl_grid_freq.setText(QCoreApplication.translate("CustomQMainWindow", u"230 v", None))
        self.title_16.setText(QCoreApplication.translate("CustomQMainWindow", u"M_Idx:", None))
        self.lbl_modulationIndex.setText("")
        self.grid_title_text.setText(QCoreApplication.translate("CustomQMainWindow", u" Grid(INPUT)", None))
        self.title_5.setText(QCoreApplication.translate("CustomQMainWindow", u"I_RMS", None))
        self.lbl_out_current_rms.setText("")
        self.title_6.setText(QCoreApplication.translate("CustomQMainWindow", u"DC_Volt:", None))
        self.lbl_dcvolt.setText("")
        self.load_title_text.setText(QCoreApplication.translate("CustomQMainWindow", u"LOAD", None))
        self.title_17.setText(QCoreApplication.translate("CustomQMainWindow", u"Inv_Volt_RMS:", None))
        self.Inverter_Voltage_RMS_2.setText(QCoreApplication.translate("CustomQMainWindow", u"230 v", None))
        self.frame_52.setStyleSheet(QCoreApplication.translate("CustomQMainWindow", u"QLabel\n"
"{\n"
"    color: #cba4d4;\n"
"\n"
"	font: 700 15pt \"Montserrat\";\n"
"    font-weight: 600;\n"
"\n"
"    padding-left: 6px;\n"
"}", None))
        self.title_18.setText(QCoreApplication.translate("CustomQMainWindow", u"Grid Volt:", None))
        self.Grid_Voltage_RMS_2.setText(QCoreApplication.translate("CustomQMainWindow", u"230 v", None))
        self.title_19.setText(QCoreApplication.translate("CustomQMainWindow", u"Grid Volt:", None))
        self.label_18.setText(QCoreApplication.translate("CustomQMainWindow", u"230 v", None))
        self.title_20.setText(QCoreApplication.translate("CustomQMainWindow", u"Grid Volt:", None))
        self.label_19.setText(QCoreApplication.translate("CustomQMainWindow", u"230 v", None))
        self.systemstatus_title_text.setText(QCoreApplication.translate("CustomQMainWindow", u"SYSTEM STATUS", None))
        self.label_94.setText(QCoreApplication.translate("CustomQMainWindow", u"Flg Over Load", None))
        self.status_FlgOvrLoad_dot.setText("")
        self.status_FlgOvrLoad_text.setText("")
        self.label_90.setText(QCoreApplication.translate("CustomQMainWindow", u"UPS Mode", None))
        self.status_upsmode_dot.setText("")
        self.status_upsmode_text.setText("")
        self.label_92.setText(QCoreApplication.translate("CustomQMainWindow", u"Grid Voltage", None))
        self.status_grid_voltage_dot.setText("")
        self.status_grid_voltage_text.setText("")
        self.label_89.setText(QCoreApplication.translate("CustomQMainWindow", u"PLL Mode", None))
        self.status_pll_dot.setText("")
        self.status_pll_text.setText("")
        self.label_93.setText(QCoreApplication.translate("CustomQMainWindow", u"Wrn Over Load", None))
        self.status_WrnOvrLoad_dot.setText("")
        self.status_WrnOvrLoad_text.setText("")
        self.label_96.setText(QCoreApplication.translate("CustomQMainWindow", u"Over Temperature", None))
        self.status_OvrTemp_dot.setText("")
        self.status_OvrTemp_text.setText("")
        self.label_77.setText(QCoreApplication.translate("CustomQMainWindow", u"DC Link Status", None))
        self.status_dclink_dot.setText("")
        self.status_dclink_text.setText("")
        self.label_95.setText(QCoreApplication.translate("CustomQMainWindow", u"Inverter Failture", None))
        self.status_InvFail_dot.setText("")
        self.status_InvFail_text.setText("")
        self.label_91.setText(QCoreApplication.translate("CustomQMainWindow", u"Freq", None))
        self.status_freqok_dot.setText("")
        self.status_freqok_text.setText("")
        self.label_75.setText(QCoreApplication.translate("CustomQMainWindow", u"Grid Status", None))
        self.status_grid_dot.setText("")
        self.status_grid_text.setText("")
        self.label_98.setText(QCoreApplication.translate("CustomQMainWindow", u"Full Bridge State", None))
        self.status_FullBridgeState_dot.setText("")
        self.status_FullBridgeState_text.setText("")
        self.sys_img.setText("")
        self.tctrl_text_2.setText(QCoreApplication.translate("CustomQMainWindow", u"EVENT LOG", None))
        self.btn_clear.setText(QCoreApplication.translate("CustomQMainWindow", u"Clear", None))
        self.titleText_3.setText(QCoreApplication.translate("CustomQMainWindow", u"EVENT LOG", None))

        __sortingEnabled = self.listWidget_3.isSortingEnabled()
        self.listWidget_3.setSortingEnabled(False)
        ___qlistwidgetitem = self.listWidget_3.item(0)
        ___qlistwidgetitem.setText(QCoreApplication.translate("CustomQMainWindow", u"Low Voltage", None));
        ___qlistwidgetitem1 = self.listWidget_3.item(1)
        ___qlistwidgetitem1.setText(QCoreApplication.translate("CustomQMainWindow", u"Grid Out of Range", None));
        ___qlistwidgetitem2 = self.listWidget_3.item(2)
        ___qlistwidgetitem2.setText(QCoreApplication.translate("CustomQMainWindow", u"Battery Low", None));
        ___qlistwidgetitem3 = self.listWidget_3.item(3)
        ___qlistwidgetitem3.setText(QCoreApplication.translate("CustomQMainWindow", u"Over Tempreture", None));
        ___qlistwidgetitem4 = self.listWidget_3.item(4)
        ___qlistwidgetitem4.setText(QCoreApplication.translate("CustomQMainWindow", u"DC Link Out of Margin", None));
        self.listWidget_3.setSortingEnabled(__sortingEnabled)

    # retranslateUi

