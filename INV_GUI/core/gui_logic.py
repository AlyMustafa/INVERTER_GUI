import sys
import os
import serial
import serial.tools.list_ports
import array
from PySide6.QtGui import  QGuiApplication, QFont, QFontInfo
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMessageBox,QTableWidget,QTableWidgetItem,QMessageBox
,QButtonGroup)
from PySide6.QtCore import QThread, Signal,Qt,QEvent,QTimer,QSettings
from ui.main_window import Ui_CustomQMainWindow
from threading import Lock
from core.utils import InitializationMixin
from core.deviceSettParam import DeviceSettParam
from core.serial_thread import SerialThread
from core.serial_handler import SerialHandler
from core.ctrlPnl import ControlPanel
from core.excel_handler import ExcelHandler

# from resources import resources  # Ensure resources are loaded
from core.ui_elements import UIElements
# ------------------------------------------------------------------------------------------------------------------------------ #
#                                                      Main GUI Window Class                                                     #
# ------------------------------------------------------------------------------------------------------------------------------ #
max_char_to_show = 2000  # Maximum characters to retain in the text browser

#PFC
param_bound_start = ":Set"
calib_bound_start = ":cal"
frame_bound_end = "end*"
pfc_bound_start = ":shw"

#INV Boundres
INV_ME1_bound_start = ":ME1" # ":rms"
INV_ME2_bound_start = ":ME2" # ":rms"
INV_ST1_bound_start = ":ST1" # ":rms"
INV_ST2_bound_start = ":ST2" # ":rms"
INV_ST3_bound_start = ":ST3" # ":rms"
INV_ST4_bound_start = ":ST4" # ":rms"

INV_bound_end = "#*"

class MainApp(QMainWindow, Ui_CustomQMainWindow):
    """
    Main GUI Application Window.

    This class initializes the GUI, sets up all core components, connects signals to slots, and 
    manages runtime behavior including UI responsiveness, serial port configuration, and authority-based access control.
    """

    def __init__(self, app):
        """
        Initialize the main application window.

        Parameters:
        - app: QApplication instance
        - role: str, the user's access role ("Admin", "Engineer", etc.)
        """
        super().__init__()
        self.setupUi(self)
        print("MainApp initialized")
        

        # Initialize serial port and thread
        self.serial_port = None
        self.serial_thread = None

        # ----------------------------- CORE COMPONENTS ----------------------------- #
        self.table_loaded = False
        # ----------------------------- CORE LOGIC MODULES INITIALIZATION ----------------------------- #

        # These modules are passed references to both the registered UI elements and the main GUI instance (self),
        # allowing full access to UI components and cross-module coordination.

        self.serial_thread = SerialThread(serial_port=self.serial_port)
        # Background thread for reading data from the serial port, emitting raw data signals for processing

        self.util = InitializationMixin( guilogic=self)  
        # Handles font scaling, DPI-responsiveness, window centering, authority logic, and UI overlay adjustments

        self.serial_handler = SerialHandler( guilogic=self)  
        
        # Manages COM port listing, serial device connection, and serial communication logic

        self.ctrpnl = ControlPanel(guilogic=self)  
        # Centralized logic for enabling/disabling system control buttons based on system state and user role

        ##self.excel_handler = ExcelHandler(ui_elements=self.ui_elements, guilogic=self)  
        # Handles reading/writing to Excel files, table population, and user parameter mapping

        ##self.deviceSettParams = DeviceSettParam(ui_elements=self.ui_elements, guilogic=self)  
        # Handles reading calibration settings and saving parameter changes from table edits

        

        

        # ----------------------------- SYSTEM SETUP ----------------------------- #
        self.app = app
        #self.role = role
        self._last_switch_text = ""
        QTimer.singleShot(0, self.util.center_window)
        #self.util.overlay_update_timer.timeout.connect(self.util.update_overlay_positions)
        #self.util.setup_authority(role=self.role)
        #print(f"Role set to: {self.role}")

        
       
        # UI State Flags
        self.edit_in_progress = False
        self.sendPara_flag = False
        self.sendcal_flag = False
        self._first_connection = True

        # ----------------------------- FINAL INIT ----------------------------- #
        self.init_ui()
       # self.ctrpnl.adjust_buttons_by_switch()

    def init_ui(self):
        """
        Set up the GUI layout and connect signals to slots.
        This includes default tab selection, comboBox population, and signal-slot bindings.
        """
        self.setWindowTitle("SIGMA Monitoring System.")
        #self.Tabs.setCurrentWidget(self.system_tab)
        #self.Tabs.currentChanged.connect(self.util.handle_tab_change)
        self.table_loaded = False

        # Populate comboBoxes
        self.serial_handler.populate_com_ports()
        self.baud_comboBox.addItems(["9600", "19200", "38457", "57600", "115200"])
       # self.baud_comboBox_2.addItems(["9600", "19200", "38457", "57600", "115200"])

        self.connect_p.clicked.connect(self.serial_handler.toggle_connection)
        #self.connect_p_2.clicked.connect(self.serial_handler.toggle_connection)

        # Connect comboBox signals
        #self.Mode_comboBox.setVisible(True)
        #                self.serial_handler.mode_visible_fn(False)
        #self.Mode_comboBox.currentIndexChanged.connect(self.serial_handler.Mode_comboBox_fn)
        # self.function_comboBox.currentIndexChanged.connect(self.serial_handler.function_comboBox_visible_fn)
        # self.settingPara_combobox.currentIndexChanged.connect(self.excel_handler.ParamSettings_changed)
        # self.table_comboBox.currentIndexChanged.connect(self.excel_handler.TableSettings_changes)
        # self.calib_point_LineEdit.editingFinished.connect(self.deviceSettParams.calib_num)
        # Connect state and switch tracking
        # self.state_lineEdit.textChanged.connect(self.ctrpnl.adjust_buttons_by_state)
        # self.switch_textEdit.textChanged.connect(self.ctrpnl.adjust_buttons_by_switch)

        # Trigger core logic
        # #################################     I    N     V    #################################
        self.ctrpnl.check_Buttons_Pressed()
        # self.excel_handler.Table_Handle()
       # QTimer.singleShot(100, self.util.update_overlay_positions)

    def resizeEvent(self, event):
        """
        Override QWidget.resizeEvent to trigger responsive UI updates such as overlay label repositioning 
        and table column auto-resizing.
        """
        super().resizeEvent(event)

        # Overlay responsive labels update
        if hasattr(self.util, 'overlay_update_timer'):
            print("Update Size.............................................!")
            self.util.overlay_update_timer.start(20)

        # Table column resizing
        # self.excel_handler.adjust_table_column_widths()

    def handle_raw_data(self, raw_data):
            """Handle incoming raw serial data"""

            messages = self.serial_handler.process_buffer(raw_data)
            # print(f"Raw messages received: {messages}")  # Debugging print
            MES1_index = -1
            MES2_index = -1
            ST1_index = -1
            ST2_index = -1
            ST3_index = -1
            ST4_index = -1


            # Get current text browser state
            text_browser = self.rec_box
            doc = text_browser.document()

            # Clear condition (either lines or size)
            if doc.lineCount() > 8 or doc.characterCount() > max_char_to_show:
                text_browser.clear()
                self.rec_box.clear()
                
                #text_browser.append("--- Buffer Cleared ---")  # Optional marker
        
        
            for message in messages:
                # First update the text browser with the raw message
                #self.ui.rec_textBrowser.insertPlainText(message + "\n")  # Add newline for readability
                # Then process the message for other updates


                #self.serial_handler.update_tst_data(message)
                MES1_index= message.find(INV_ME1_bound_start)
                MES2_index = message.find(INV_ME2_bound_start)
                ST1_index = message.find(INV_ST1_bound_start)
                ST2_index = message.find(INV_ST2_bound_start)
                ST3_index = message.find(INV_ST3_bound_start)
                ST4_index = message.find(INV_ST4_bound_start)

                

                # end = self.buffer.find("end*")
                if(MES1_index >= 0 ):
                    self.serial_handler.update_received_MES1_data(message)
                if(MES2_index >= 0):
                    self.serial_handler.update_received_MES2_data(message)
                if(ST1_index >= 0):
                    self.serial_handler.update_received_ST1_data(message)
                if(ST2_index >= 0):
                    self.serial_handler.update_received_ST2_data(message)
                if(ST3_index >= 0):
                    self.serial_handler.update_received_ST3_data(message)
                if(ST4_index >= 0):
                    self.serial_handler.update_received_ST4_data(message)

