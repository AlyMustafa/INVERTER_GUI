# ui_elements.py
from PySide6.QtWidgets import QComboBox, QLabel, QLineEdit, QTextBrowser, QPushButton,QGroupBox,QTabWidget,QTableWidget,QStatusBar

class UIElements:
    def __init__(self):
        # Main Window Elements
        self.com_comboBox: QComboBox = None
        self.com_comboBox_2: QComboBox = None
        self.baud_comboBox: QComboBox = None
        self.baud_comboBox_2: QComboBox = None
        self.settingPara_combobox: QComboBox = None
        self.function_comboBox: QComboBox = None
        self.state_comboBox: QComboBox = None
        self.calib_comboBox: QComboBox = None
        self.table_comboBox: QComboBox = None


        self.connect_p: QPushButton = None
        self.connect_p_2: QPushButton = None
        self.lockTable_pb: QPushButton = None
        self.refreshTable_pb: QPushButton = None


        self.vab_lbl: QLabel = None
        self.vbc_lbl: QLabel = None
        self.vca_lbl : QLabel = None
        self.vrec_lbl: QLabel = None
        self.vload_lbl : QLabel = None
        self.itotal1_lbl: QLabel = None
        self.iload_lbl : QLabel = None
        self.ibat_lbl : QLabel = None

        self.vab_lbl_2 : QLabel = None
        self.vbc_lbl_2 : QLabel = None
        self.vca_lbl_2 : QLabel = None
        self.vrec_lbl_2 : QLabel = None
        self.vload_lbl_2 : QLabel = None
        self.itotal1_lbl_2 : QLabel = None
        self.iload_lbl_2 : QLabel = None
        self.ibat_lbl_2 : QLabel = None
        # Text displays
        self.flag_textBrowser : QTextBrowser = None
        self.warning_textBrowser : QTextBrowser = None
        self.rec_textBrowser : QTextBrowser = None
        self.rec_textBrowser_2 : QTextBrowser = None

        self.switch_textEdit : QLineEdit = None
        
        # Line edits
        self.state_lineEdit : QLineEdit = None
        self.freq_lineEdit : QLineEdit = None
        self.alfa_lineEdit : QLineEdit = None
        self.startaddr_lineEdit : QLineEdit = None
        self.endaddr_lineEdit : QLineEdit = None
        self.alpha_Input_LineEdit : QLineEdit = None
        self.calib_point_LineEdit : QLineEdit = None
        self.send_lineEdit : QLineEdit = None

        
        # System control
        self.sysCtrl_comboBox : QComboBox = None
        self.sysCtrl_on_p : QPushButton = None
        self.sysCtrl_off_p : QPushButton = None
        self.send_p : QPushButton = None
        self.send_p_2 : QPushButton = None
        self.clear_p : QPushButton = None
        self.clear_p_2 : QPushButton = None
        self.param_text_lineEdit : QLineEdit = None

        #Ctrl Pnl
        self.sys_on_p: QPushButton = None
        self.sys_off_p: QPushButton = None
        self.rec_on_p: QPushButton = None
        self.rec_off_p: QPushButton = None
        self.buck_on_p: QPushButton = None
        self.buck_off_p: QPushButton = None
        self.batSw_on_p: QPushButton = None
        self.batSw_off_p: QPushButton = None
        self.bypass_on_p: QPushButton = None
        self.bypass_off_p: QPushButton = None
        self.rel5_on_p: QPushButton = None
        self.rel5_off_p: QPushButton = None
        #Images
        self.sys_img: QLabel = None
        self.sys_img_2: QLabel = None
        #GroupBox
        self.groupBox: QGroupBox= None
        self.groupBox_2: QGroupBox= None
        self.groupBox_3: QGroupBox= None
        self.ctrlPnl_groupBox: QGroupBox= None
        self.Rec_groupBox: QGroupBox= None
        #Tabs
        self.Tabs: QTabWidget= None
        #Table
        self.table: QTableWidget= None
        #statusBar
        self.statusBar: QStatusBar = None






        # Add all other UI elements needed by multiple files
        
    def register_elements(self, **kwargs):
        for name, element in kwargs.items():
            if hasattr(self, name):
                setattr(self, name, element)
            else:
                raise AttributeError(f"UI element {name} not defined in UIElements class")