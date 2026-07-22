# Serial Handler for Sigma Monitoring Application
import serial, array
import serial.tools.list_ports
from PySide6.QtGui import  QGuiApplication, QFont, QFontInfo
from PySide6.QtWidgets import (
    QApplication,QMessageBox, QWidget)
from PySide6.QtCore import QThread, Signal,Qt,QEvent,QTimer,QSettings
from ui.main_window import Ui_CustomQMainWindow
import pandas as pd
from core.serial_thread import SerialThread
from threading import Lock
# from core.gui_logic import MainِApp
from core.ui_elements import UIElements

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from datetime import datetime

max_char_to_show= 500
param_bound_start = ":Set"
calib_bound_start = ":cal"
frame_bound_end =  "*" #"end*"

#INV Boundres
INV_ME1_bound_start = ":ME1" # ":rms"
INV_ME2_bound_start = ":ME2" # ":rms"
INV_ST1_bound_start = ":ST1" # ":rms"
INV_ST2_bound_start = ":ST2" # ":rms"
INV_ST3_bound_start = ":ST3" # ":rms"
INV_ST4_bound_start = ":ST4" # ":rms"

#INV Flags
UPS_Mode_flg=0
PLL_Mode_flg=1
Frequency_OK_flg=2
grid_voltage_flg=3
Grid_OK_flg=4
DC_Link_OK_flg=5
WrnOverLoad_flg=6
FlgOverLoad_flg=7
Inverter_Failure_flg=8
Over_Temperature_flg=9
FULL_Bridge_State_flg=10

INV_bound_end = "#*"

class SerialHandler(QThread,Ui_CustomQMainWindow):
    def __init__(self, guilogic = None):
        super().__init__()
        print("SerialHandler initialized")
        #self.ui = ui_elements
        self.gui_logic = guilogic

        self.overlay_update_timer = QTimer()
        self.overlay_update_timer.setSingleShot(True)

        toop = self.gui_logic.table_loaded
        print(f"table_loaded in Serial_handler is {toop}")

        self.data_lock = Lock()
        self._first_connection = True  # Flag to track first connection

        self.set_status(self.gui_logic.card_UPS_Mode, self.gui_logic.status_upsmode_text, "offline", "Offline")
        self.set_status(self.gui_logic.card_PLL, self.gui_logic.status_pll_text, "offline", "Offline")
        self.set_status(self.gui_logic.card_FreqPk, self.gui_logic.status_freqok_text, "offline", "Offline")
        
        self.set_status(self.gui_logic.card_Grid_voltage, self.gui_logic.status_grid_voltage_text, "offline", "Offline")
        self.set_status(self.gui_logic.card_Grid, self.gui_logic.status_grid_text, "offline", "Offline")
        
        self.set_status(self.gui_logic.card_DcLink, self.gui_logic.status_dclink_text, "offline", "Offline")
        self.set_status(self.gui_logic.card_WrnOvrLoad, self.gui_logic.status_WrnOvrLoad_text, "offline", "Offline")
        self.set_status(self.gui_logic.card_FlgOvrLoad, self.gui_logic.status_FlgOvrLoad_text, "offline", "Offline")
        
        self.set_status(self.gui_logic.card_InvFail, self.gui_logic.status_InvFail_text, "offline", "Offline")
        self.set_status(self.gui_logic.card_OvrTemp, self.gui_logic.status_OvrTemp_text, "offline", "Offline")
        self.set_status(self.gui_logic.card_FullBridgeState, self.gui_logic.status_FullBridgeState_text, "offline", "Offline")



        self.buffer = ""
        self.setpoint_list = [0] * 100
        self.il1_list = [0] * 100
        self.iref_list = [0] * 100

        self.tst_buffer = []        
        self.tst_buffer_size = 50

        self.adc_count=0



    #------------------------------------------------------------------------------------------------------------------------------#
    #----------------------------------------------- Communication Handle Functions -----------------------------------------------#
    #------------------------------------------------------------------------------------------------------------------------------#
    def connect_serial(self):
        """Connect to the selected COM port and baud rate."""
        port = self.gui_logic.com_comboBox.currentText()
        if '(' in port:  # If it looks like "USB Serial Device (COM18)"
            port = port.split('(')[-1].strip(')')

        #self.gui_logic.com_comboBox_2.setCurrentText(str(port))  # just in case it's not a string

        baudrate = int(self.gui_logic.baud_comboBox.currentText())
        #self.gui_logic.baud_comboBox_2.setCurrentText(str(baudrate))

        self.gui_logic.connect_p.setText("CONNECTING...")
        #self.gui_logic.connect_p_2.setText("Connecting...")
        self.gui_logic.statusBar.showMessage("Connecting...")
        QApplication.processEvents()  # <- This ensures the button text updates immediately

        print(f"Attempting to connect to {port} at {baudrate} baud...")
        self.gui_logic.statusBar.showMessage(f"Attempting to connect to {port} at {baudrate} baud.")

        try:
            # Close any existing connection
            if self.gui_logic.serial_thread and self.gui_logic.serial_thread.isRunning():
                self.gui_logic.serial_thread.stop()
                self.gui_logic.serial_thread.wait()


            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                self.gui_logic.serial_port.close()

            # Open the serial port
            self.gui_logic.serial_port = serial.Serial(port, baudrate, timeout=1)
            print(f"Connected to {port} at {baudrate} baud.")
            self.gui_logic.statusBar.showMessage(f"Connected to {port} at {baudrate} baud.")

            # Start the serial thread for receiving data
            self.gui_logic.serial_thread = SerialThread(self.gui_logic.serial_port)
            self.gui_logic.serial_thread.raw_data_received.connect(self.gui_logic.handle_raw_data)
            self.gui_logic.serial_thread.start()
            
            # Update the connect button text
            self.gui_logic.connect_p.setText("DISCONNECT")
            #self.gui_logic.connect_p_2.setText("DISCONNECT")

            # Save selected COM port
            settings = QSettings("Sigma", "MonitoringApp")
            settings.setValue("last_com_port", port)
            # Only set to standby on FIRST successful connection
            # if self._first_connection:
            #     QTimer.singleShot(500, self.gui_logic.ctrpnl.sys_off)  # Small delay to ensure stability
            #     self._first_connection = False  # Mark as done

        except serial.SerialException as e:
            print(f"Failed to connect to {port}: {e}")
            QMessageBox.critical(self, "Error", f"Failed to connect to {port}: {e}")

    def disconnect_serial(self):
        """Disconnect from the serial port."""
        if self.gui_logic.serial_thread and self.gui_logic.serial_thread.isRunning():
            self.gui_logic.serial_thread.stop()  # Stop the thread
            self.gui_logic.serial_thread.wait()  # Wait for the thread to finish

        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            self.gui_logic.serial_port.close()  # Close the serial port
            print("Disconnected from the serial port.")  # Debugging print
            self.gui_logic.statusBar.showMessage("Disconnected from the serial port.")
        # Update the connect button text
        self.gui_logic.connect_p.setText("CONNECT")
        #self.gui_logic.connect_p_2.setText("CONNECT")

    def toggle_connection(self):
            """Toggle the serial connection (connect/disconnect)."""
            if (self.gui_logic.connect_p.text() == "Connect System" or self.gui_logic.connect_p.text() == "CONNECT SYSTEM" ):
                print(f"button text is {self.gui_logic.connect_p.text()}")
                self.connect_serial()
            else:
                self.disconnect_serial()

    def populate_com_ports(self):
        """Populate the COM port combo boxes with available serial ports."""
        self.gui_logic.com_comboBox.clear()
        #self.gui_logic.com_comboBox_2.clear()

        ports = list(serial.tools.list_ports.comports())

        if not ports:
            print("No COM ports found. Please check your Bluetooth/USB connection.")
            QMessageBox.critical(
                self, 
                "Error", 
                "No COM ports found. Please check your Bluetooth/USB connection."
            )
            return

        # Add only the device name (e.g., COM18)
        for port in ports:
            self.gui_logic.com_comboBox.addItem(port.device)
            #self.gui_logic.com_comboBox_2.addItem(port.device)

        # Load last used COM port
        settings = QSettings("Sigma", "MonitoringApp")
        last_port = settings.value("last_com_port", "")

        if last_port:
            idx1 = self.gui_logic.com_comboBox.findText(last_port)
            # idx2 = self.gui_logic.com_comboBox_2.findText(last_port)
            if idx1 != -1:  # and idx2 != -1:
                self.gui_logic.com_comboBox.setCurrentIndex(idx1)
                # self.gui_logic.com_comboBox_2.setCurrentIndex(idx2)
            else:
                # Default to the first available port
                self.gui_logic.com_comboBox.setCurrentIndex(0)
                # self.gui_logic.com_comboBox_2.setCurrentIndex(0)
        else:
            # Default to the first available port if no saved setting
            self.gui_logic.com_comboBox.setCurrentIndex(0)
            # self.gui_logic.com_comboBox_2.setCurrentIndex(0)

    #------------------------------------------------------------------------------------------------------------------------------#
    #---------------------------------------------- Handle Received Data Functions ------------------------------------------------#
    #------------------------------------------------------------------------------------------------------------------------------#
    def update_received_MES1_data(self, message):
                
        """
        -   Handle incoming data with robust error handling
        -   Extracts the payload from the message and updates the GUI elements accordingly.
        -   The Received Frame is " :ME1 Data chk|chk #* 
        
        """
        
        payload = self.extract_between(message, INV_ME1_bound_start, INV_bound_end) #For ASCII

        try:
            # self.MES1_arr = self.parse_binary_frame(message) #For Binary
            # print(f"Processed data: {self.MES1_arr.tolist()}")
            # print(f"Received MES1 payload: {payload}")  # Debugging print
            if not payload:
                return
            
            with self.data_lock:
                self.MES1_arr = self.convert_MESx_str_To_int(payload)
                
                Inverter_Voltage_RMS =  self.MES1_arr[0]
                Grid_Voltage_RMS =  self.MES1_arr[1]
                Output_Current_RMS = self.MES1_arr[2]
                self.gui_logic.lbl_inv_volt_rms.setText(str(Inverter_Voltage_RMS) + " v")
                self.gui_logic.lbl_grid_volt_rms.setText(str(Grid_Voltage_RMS) + " v")
                self.gui_logic.lbl_out_current_rms.setText(str(Output_Current_RMS) + " A")

        except Exception as e:
            print(f"Data processing error: {e}")
            self.gui_logic.statusBar.showMessage(f"Processing error: {str(e)}")

    def update_received_MES2_data(self, message):
        """
        -   Handle incoming data with robust error handling
        -   Extracts the payload from the message and updates the GUI elements accordingly.
        -   The Received Frame is " :ME2 Data chk|chk #* 

        """
        
        payload = self.extract_between(message, INV_ME2_bound_start, INV_bound_end) #For ASCII

        try:
            # self.data_arr = self.parse_binary_frame(message) #For Binary
            # print(f"Processed data: {self.data_arr.tolist()}")
            # print(f"Received MES2 payload: {payload}")  # Debugging print
            if not payload:
                return
            
            with self.data_lock:
                self.MES2_arr = self.convert_MESx_str_To_int(payload)
                
                DC_Voltage_AVG =  self.MES2_arr[0]
                Grid_Frequency =  self.MES2_arr[1]
                Modulation_Index = self.MES2_arr[2]
               
                self.gui_logic.lbl_dcvolt.setText(str(DC_Voltage_AVG) + "v")
                self.gui_logic.lbl_grid_freq.setText(str(Grid_Frequency) + "Hz")
                self.gui_logic.lbl_modulationIndex.setText(str(Modulation_Index) )
        except Exception as e:
            print(f"Data processing error: {e}")
            self.gui_logic.statusBar.showMessage(f"Processing error: {str(e)}")

    def update_received_ST1_data(self, message):

        """
        -   Handle incoming data with robust error handling
        -   Extracts the payload from the message and updates the GUI elements accordingly.
        -   The Received Frame is " :ME1 Data chk|chk #* 
        
        """
        
        payload = self.extract_between(message, INV_ST1_bound_start, INV_bound_end) #For ASCII

        try:
            # self.ST1_arr = self.parse_binary_frame(message) #For Binary
            # print(f"Processed data: {self.ST1_arr.tolist()}")
            # print(f"Received ST1 payload: {payload}")  # Debugging print
            if not payload:
                return
            
            with self.data_lock:
                self.ST1_arr = self.convert_STx_str_To_int(payload)
                UPS_Mode =  self.ST1_arr[0]
                PLL_Mode =  self.ST1_arr[1]
                Frequency_OK = self.ST1_arr[2]

                UPS_Mode_status = self.flag_Mapping_View(UPS_Mode_flg, UPS_Mode)
                PLL_Mode_status = self.flag_Mapping_View(PLL_Mode_flg, PLL_Mode)
                Frequency_OK_status = self.flag_Mapping_View(Frequency_OK_flg, Frequency_OK)


                #===============UPS Mode Status Update========================#
                if UPS_Mode_status == "TOTAL_OFF_MODE":
                    self.set_status(self.gui_logic.card_UPS_Mode, self.gui_logic.status_upsmode_text, "error", "TOTAL_OFF_MODE")
                elif UPS_Mode_status == "INV_ONLY_MODE":
                    self.set_status(self.gui_logic.card_UPS_Mode, self.gui_logic.status_upsmode_text, "ok", "INV_ONLY_MODE")
                elif UPS_Mode_status == "STATIC_SWITCH_MODE":
                    self.set_status(self.gui_logic.card_UPS_Mode, self.gui_logic.status_upsmode_text, "ok", "STATIC_SWITCH_MODE")
                elif UPS_Mode_status == "DC_PRECHARGE_MODE":
                    self.set_status(self.gui_logic.card_UPS_Mode, self.gui_logic.status_upsmode_text, "ok", "DC_PRECHARGE_MODE")
                #===============PLL Mode Status Update========================#
                if PLL_Mode_status == "PLL_MODE_STANDALONE":
                    self.set_status(self.gui_logic.card_PLL, self.gui_logic.status_pll_text, "ok", "STANDALONE")
                elif PLL_Mode_status == "PLL_MODE_ENTRY_TO_GRID":
                    self.set_status(self.gui_logic.card_PLL, self.gui_logic.status_pll_text, "ok", "ENTRY_TO_GRID")
                elif PLL_Mode_status == "PLL_MODE_SYNC":
                    self.set_status(self.gui_logic.card_PLL, self.gui_logic.status_pll_text, "ok", "SYNC")
                elif PLL_Mode_status == "PLL_MODE_LOCKED":
                    self.set_status(self.gui_logic.card_PLL, self.gui_logic.status_pll_text, "ok", "LOCKED")
                elif PLL_Mode_status == "PLL_MODE_ENTRY_TO_STANDALONE":
                    self.set_status(self.gui_logic.card_PLL, self.gui_logic.status_pll_text, "ok", "ENTRY_TO_STANDALONE")
                elif PLL_Mode_status == "PLL_MODE_VOLTAGE_INDEPENDENT":
                    self.set_status(self.gui_logic.card_PLL, self.gui_logic.status_pll_text, "ok", "VOLTAGE_INDEPENDENT")
                #===============Frequency Status Update========================#
                if Frequency_OK_status == "GridOutFrq":
                    self.set_status(self.gui_logic.card_FreqPk, self.gui_logic.status_freqok_text, "error", "Grid out of Freq")
                elif Frequency_OK_status == "GridFreqOK":
                    self.set_status(self.gui_logic.card_FreqPk, self.gui_logic.status_freqok_text, "ok", "Grid Freq OK")

        except Exception as e:
            print(f"Data processing error: {e}")
            self.gui_logic.statusBar.showMessage(f"Processing error: {str(e)}")

    def update_received_ST2_data(self, message):
        """
        -   Handle incoming data with robust error handling
        -   Extracts the payload from the message and updates the GUI elements accordingly.
        -   The Received Frame is " :ME1 Data chk|chk #* 
        
        """
        payload = self.extract_between(message, INV_ST2_bound_start, INV_bound_end) #For ASCII
        try:
            if not payload:
                return
            
            with self.data_lock:
                self.ST2_arr = self.convert_STx_str_To_int(payload)

                grid_voltage =  self.ST2_arr[0]
                # Frequency_OK =  self.ST2_arr[1]
                Grid_OK =  self.ST2_arr[2]
               
                grid_status = self.flag_Mapping_View(Grid_OK_flg, Grid_OK)
                grid_voltage_status = self.flag_Mapping_View(grid_voltage_flg, grid_voltage)

                #===============grid_voltage Mode Status Update========================#
                if grid_voltage_status == "GridOutRange":
                    self.set_status(self.gui_logic.card_Grid_voltage, self.gui_logic.status_grid_voltage_text, "error", "GridOutRange")
                elif grid_voltage_status == "GridVoltageInMargin":
                    self.set_status(self.gui_logic.card_Grid_voltage, self.gui_logic.status_grid_voltage_text, "ok", "GridVoltageInMargin")
                #===============Grid Mode Status Update========================#
                if grid_status == "GridOutRange":
                    self.set_status(self.gui_logic.card_Grid, self.gui_logic.status_grid_text, "error", "GridOutRange")
                elif grid_status == "GridOK":
                    self.set_status(self.gui_logic.card_Grid, self.gui_logic.status_grid_text, "ok", "GridOK")
        except Exception as e:
            print(f"Data processing error: {e}")
            self.gui_logic.statusBar.showMessage(f"Processing error: {str(e)}")

    def update_received_ST3_data(self, message):
        """
        -   Handle incoming data with robust error handling
        -   Extracts the payload from the message and updates the GUI elements accordingly.
        -   The Received Frame is " :ME1 Data chk|chk #* 
        
        """
        payload = self.extract_between(message, INV_ST3_bound_start, INV_bound_end) #For ASCII

        try:
            # self.MES1_arr = self.parse_binary_frame(message) #For Binary
            # print(f"Processed data: {self.MES1_arr.tolist()}")
            # print(f"Received ST3 payload: {payload}")  # Debugging print
            if not payload:
                return
            
            with self.data_lock:
                self.ST3_arr = self.convert_STx_str_To_int(payload)
                
                DC_Link_OK =  self.ST3_arr[0]
                WrnOverLoad =  self.ST3_arr[1]
                FlgOverLoad = self.ST3_arr[2]

                
                DC_Link_OK_status = self.flag_Mapping_View(DC_Link_OK_flg, DC_Link_OK)
                WrnOverLoad_status = self.flag_Mapping_View(WrnOverLoad_flg, WrnOverLoad)
                FlgOverLoad_status = self.flag_Mapping_View(FlgOverLoad_flg, FlgOverLoad)

                #===============DC_Link_OK_status Mode Status Update========================#
                if DC_Link_OK_status == "DCLinkInMargin":
                    self.set_status(self.gui_logic.card_DcLink, self.gui_logic.status_dclink_text, "ok", "DCLinkInMargin")
                elif DC_Link_OK_status == "DCLinkOutMargin":
                    self.set_status(self.gui_logic.card_DcLink, self.gui_logic.status_dclink_text, "error", "DCLinkOutMargin")
                #===============Warning Over Load Status Update========================#
                if WrnOverLoad_status == "OverLoad":
                    self.set_status(self.gui_logic.card_WrnOvrLoad, self.gui_logic.status_WrnOvrLoad_text, "warning", "Over Load")
                elif WrnOverLoad_status == "NoOverLoad(Normal)":
                    self.set_status(self.gui_logic.card_WrnOvrLoad, self.gui_logic.status_WrnOvrLoad_text, "ok", "No OverLoad")
                #===============Flag Over Load Status Update========================#
                if FlgOverLoad_status == "OverLoad":
                    self.set_status(self.gui_logic.card_FlgOvrLoad, self.gui_logic.status_FlgOvrLoad_text, "warning", "Over Load")
                elif FlgOverLoad_status == "NoOverload":
                    self.set_status(self.gui_logic.card_FlgOvrLoad, self.gui_logic.status_FlgOvrLoad_text, "ok", " No Over Load")

        except Exception as e:
            print(f"Data processing error: {e}")
            self.gui_logic.statusBar.showMessage(f"Processing error: {str(e)}")

    def update_received_ST4_data(self, message):
        """
        -   Handle incoming data with robust error handling
        -   Extracts the payload from the message and updates the GUI elements accordingly.
        -   The Received Frame is " :ST4 Data chk|chk #* 
        
        """
        
        payload = self.extract_between(message, INV_ST4_bound_start, INV_bound_end) #For ASCII

        try:
            # self.MES1_arr = self.parse_binary_frame(message) #For Binary
            # print(f"Processed data: {self.MES1_arr.tolist()}")
            # print(f"Received ST4 payload: {payload}")  # Debugging print
            if not payload:
                return
            
            with self.data_lock:
                self.ST4_arr = self.convert_STx_str_To_int(payload)
        
                Inverter_Failure_Flag =  self.ST4_arr[0]
                Over_Temperature_Flag =  self.ST4_arr[1]
                FULL_Bridge_State = self.ST4_arr[2]

                Inverter_Failure_Flag_status = self.flag_Mapping_View(Inverter_Failure_flg, Inverter_Failure_Flag)
                Over_Temperature_Flag_status = self.flag_Mapping_View(Over_Temperature_flg, Over_Temperature_Flag)
                FULL_Bridge_State_status = self.flag_Mapping_View(FULL_Bridge_State_flg, FULL_Bridge_State)

                #===============Inverter Failure Status Update========================#
                if Inverter_Failure_Flag_status == "InverterOK":
                    self.set_status(self.gui_logic.card_InvFail, self.gui_logic.status_InvFail_text, "ok", "OK")
                elif Inverter_Failure_Flag_status == "InverterFail":
                    self.set_status(self.gui_logic.card_InvFail, self.gui_logic.status_InvFail_text, "error", "Fail")
                #===============Over Temperature Status Update========================#
                if Over_Temperature_Flag_status == "TempOK":
                    self.set_status(self.gui_logic.card_OvrTemp, self.gui_logic.status_OvrTemp_text, "ok", "Temp OK")
                elif Over_Temperature_Flag_status == "OverTemp":
                    self.set_status(self.gui_logic.card_OvrTemp, self.gui_logic.status_OvrTemp_text, "warning", "Over Temp!")
                #===============FULL_Bridge Status Update========================#
                if FULL_Bridge_State_status == "FullBridgeOK":
                    self.set_status(self.gui_logic.card_FullBridgeState, self.gui_logic.status_FullBridgeState_text, "ok", "OK")
                elif FULL_Bridge_State_status == "FullBridgeFail":
                    self.set_status(self.gui_logic.card_FullBridgeState, self.gui_logic.status_FullBridgeState_text, "error", "Failed!")

        except Exception as e:
            print(f"Data processing error: {e}")
            self.gui_logic.statusBar.showMessage(f"Processing error: {str(e)}")

   
    #--------------------------------------------------------------------------#
    #--------------------------------------------------------------------------#
    #-------------------- Data Will be Sent Handle Functions ------------------#
    #--------------------------------------------------------------------------#
    #-------------------------------- Data Sending Functions ------------------#

    def pwm_lineEdit_fn(self):
        """Send PWM command (11 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            try:
                pwm_value = int(self.gui_logic.pwm_lineEdit.text())
                if pwm_value < 0 or pwm_value > 1200:
                    QMessageBox.critical(self, "Error", f"{pwm_value}: Value out of range (0-1200)")
                    return  # Stop processing if value is out of range
                if pwm_value == 1200:
                    pwm_value = 1195  # Max allowed is 1195

                d1 = pwm_value & 0xFF          # Low byte
                d2 = (pwm_value & 0xFF00) >> 8 # High byte
                val = (d2 << 8) | d1
                #self.gui_logic.pwm_en3_lineEdit.setText(str(val))

                
                # Send command (using either string or list format)
                data=[12 , 6 , d2 , d1]
                self.send_comm_bytes(data)
                print(f"LineEdit increased to: {pwm_value}")

                #self.gui_logic.pwm_lineEdit.clear()

            except ValueError:
                pwm_value = 0

        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    def pwm_plus(self):
        """Increase PWM value by 5"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            try:
                pwm_value = int(self.gui_logic.pwm_lineEdit.text())
                pwm_value += 5
                if pwm_value > 1200:
                    pwm_value = 1195  # Max allowed is 1195
                self.gui_logic.pwm_lineEdit.setText(str(pwm_value))

                d1 = pwm_value & 0xFF          # Low byte
                d2 = (pwm_value & 0xFF00) >> 8 # High byte
               
                # Send command (using either string or list format)
                data=[12 , 6 , d2 , d1]
                #data=[7 , 0]   for testing
                self.send_comm_bytes(data)
                print(f"PWM increased to: {pwm_value}")

            except ValueError:
                pass

    def pwm_minus(self):
        """Decrease PWM value by 5"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            try:
                pwm_value = int(self.gui_logic.pwm_lineEdit.text())
                pwm_value -= 5
                if pwm_value < 0:
                    pwm_value = 0  # Min allowed is 0
                self.gui_logic.pwm_lineEdit.setText(str(pwm_value))

                d1 = pwm_value & 0xFF          # Low byte
                d2 = (pwm_value & 0xFF00) >> 8 # High byte
                
                # Send command (using either string or list format)
                data=[12 , 6 , d2 , d1]
                #data=[7 , 2]   for testing
                self.send_comm_bytes(data)
                print(f"PWM decreased to: {pwm_value}")
            except ValueError:
                pass

    def fixedpoint_lineEdit_fn(self):  #not used right now
            """Send PWM command (11 and 4) using the protocol"""
            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                # Convert to list of integers first
                try:
                    setpoint_val = int(self.gui_logic.fixedpoint_lineEdit.text())
                    if setpoint_val < 0 or setpoint_val > 4095:
                        QMessageBox.critical(self, "Error", f"{setpoint_val}: Value out of range (0-4095)")
                        return  # Stop processing if value is out of range
                    if setpoint_val == 4095:
                        setpoint_val = 4090  # Max allowed is 4090

                    d1 = setpoint_val & 0xFF          # Low byte
                    d2 = (setpoint_val & 0xFF00) >> 8 # High byte
                    d3 = (setpoint_val & 0xFF0000) >> 16 # Third byte
                    d4 = (setpoint_val & 0xFF000000) >> 24 # Fourth byte
                    val = (d4 << 24) | (d3 << 16) | (d2 << 8) | d1
                    #self.gui_logic.pwm_en3_lineEdit.setText(str(val))
                    print(f"Setpoint value: {val}")

                    # Send command (using either string or list format)
                    data=[0 , 2,  d4 , d3 , d2 , d1]
                    self.send_comm_bytes(data)


                except ValueError:
                    setpoint_val = 0

            else:
                self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
                print("Serial port is not open.")

    def pi_v_gain_lineEdit_fn(self):
        """Send PWM command (11 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            try:
                pi_v_gain_val = int(self.gui_logic.pi_v_gain_lineEdit.text())
                if pi_v_gain_val < 0 or pi_v_gain_val > 1200:
                    QMessageBox.critical(self, "Error", f"{pi_v_gain_val}: Value out of range (0-1200)")
                    return  # Stop processing if value is out of range
                if pi_v_gain_val == 20:
                    pi_v_gain_val = 20  # Max allowed is 20

                d1 = pi_v_gain_val & 0xFF          # Low byte
                d2 = (pi_v_gain_val & 0xFF00) >> 8 # High byte
                #d3 = (pi_v_gain_val & 0xFF0000) >> 16 # Third byte
                #d4 = (pi_v_gain_val & 0xFF000000) >> 24 # Fourth byte
                val =  (d2 << 8) | d1
                #self.gui_logic.pwm_en3_lineEdit.setText(str(val))
                print(f"PI_V gain value: {val}")

                # Send command (using either string or list format)
                data=[0 , 6 , d2 , d1]
                self.send_comm_bytes(data)


            except ValueError:
                pi_v_gain_val = 0

        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    def waveshp_gain_lineEdit_fn(self):
        """Send PWM command (11 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            try:
                waveshp_gain_val = int(self.gui_logic.waveshp_gain_lineEdit.text())
                if waveshp_gain_val < 0 or waveshp_gain_val > 7000: #1200:
                    QMessageBox.critical(self, "Error", f"{waveshp_gain_val}: Value out of range (0-1200)")
                    return  # Stop processing if value is out of range
                if waveshp_gain_val == 20:
                    waveshp_gain_val = 20  # Max allowed is 20

                d1 = waveshp_gain_val & 0xFF          # Low byte
                d2 = (waveshp_gain_val & 0xFF00) >> 8 # High byte
                #d3 = (waveshp_gain_val & 0xFF0000) >> 16 # Third byte
                #d4 = (waveshp_gain_val & 0xFF000000) >> 24 # Fourth byte
                val =  (d2 << 8) | d1
                #self.gui_logic.pwm_en3_lineEdit.setText(str(val))
                print(f"waveshping gain value: {val}")

                # Send command (using either string or list format)
                data=[0 , 7 , d2 , d1]
                self.send_comm_bytes(data)


            except ValueError:
                waveshp_gain_val = 0

        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    def SETPOINT_V_lineEdit_fn(self):
            """Send PWM command (11 and 4) using the protocol"""
            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                # Convert to list of integers first
                try:
                    setpoint_v_val = int(self.gui_logic.setpoint_v_lineEdit.text())
                    if setpoint_v_val < 0 or setpoint_v_val > 4000:
                        QMessageBox.critical(self, "Error", f"{setpoint_v_val}: Value out of range (0-4000)")
                        return  # Stop processing if value is out of range
                    if setpoint_v_val == 4000:
                        setpoint_v_val = 4000  # Max allowed is 4000

                    d1 = setpoint_v_val & 0xFF          # Low byte
                    d2 = (setpoint_v_val & 0xFF00) >> 8 # High byte
                    d3 = (setpoint_v_val & 0xFF0000) >> 16 # Third byte
                    d4 = (setpoint_v_val & 0xFF000000) >> 24 # Fourth byte
                    val = (d4 << 24) | (d3 << 16) | (d2 << 8) | d1
                    #self.gui_logic.pwm_en3_lineEdit.setText(str(val))
                    print(f"Setpoint value: {val}")

                    # Send command (using either string or list format)
                    data=[0 , 4 , d4 , d3 , d2 , d1]
                    self.send_comm_bytes(data)


                except ValueError:
                    setpoint_v_val = 0

            else:
                self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
                print("Serial port is not open.")

    def kp_lineEdit_fn(self):
            """Send PWM command (11 and 4) using the protocol"""
            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                # Convert to list of integers first
                try:
                    kp_val = int(self.gui_logic.kp_lineEdit.text())
                    if kp_val < 0 or kp_val > 4095:
                        QMessageBox.critical(self, "Error", f"{kp_val}: Value out of range (0-4095)")
                        return  # Stop processing if value is out of range
                    if kp_val == 4095:
                        kp_val = 4090  # Max allowed is 4090

                    d1 = kp_val & 0xFF          # Low byte
                    d2 = (kp_val & 0xFF00) >> 8 # High byte
                    d3 = (kp_val & 0xFF0000) >> 16 # Third byte
                    d4 = (kp_val & 0xFF000000) >> 24 # Fourth byte

                    val = (d4 << 24) | (d3 << 16) | (d2 << 8) | d1
                    #self.gui_logic.pwm_en3_lineEdit.setText(str(val))
                    print(f"Kp value: {val}")

                    
                    # Send command (using either string or list format)
                    data=[0 , 0 , d4 , d3 , d2 , d1]
                    self.send_comm_bytes(data)
                    # print(f"LineEdit increased to: {kp_val}")

                    #self.gui_logic.pwm_lineEdit.clear()

                except ValueError:
                    kp_val = 0

            else:
                self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
                print("Serial port is not open.")

    def ki_lineEdit_fn(self):
            """Send PWM command (11 and 4) using the protocol"""
            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                # Convert to list of integers first
                try:
                    ki_val = int(self.gui_logic.ki_lineEdit.text())
                    scaled_ki = ki_val #int(ki_val * 128)  # e.g., 1.23 → 123

                    if scaled_ki < 0 or scaled_ki > 4095:
                        QMessageBox.critical(self, "Error", f"{scaled_ki}: Value out of range (0-4095)")
                        return  # Stop processing if value is out of range
                    if scaled_ki == 4095:
                        scaled_ki = 4090  # Max allowed is 4090

                    d1 = scaled_ki & 0xFF          # Low byte
                    d2 = (scaled_ki & 0xFF00) >> 8 # High byte
                    d3 = (scaled_ki & 0xFF0000) >> 16 # Third byte
                    d4 = (scaled_ki & 0xFF000000) >> 24 # Fourth byte
                    
                    val = (d4 << 24) | (d3 << 16) | (d2 << 8) | d1

                    #self.gui_logic.pwm_en3_lineEdit.setText(str(val))
                    print(f"Ki value: {val}")

                    
                    # Send command (using either string or list format)
                    data=[0 , 1 , d4 , d3 , d2 , d1]
                    self.send_comm_bytes(data)
                    # print(f"LineEdit increased to: {scaled_ki}")

                    #self.gui_logic.pwm_lineEdit.clear()

                except ValueError:
                    scaled_ki = 0

            else:
                self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
                print("Serial port is not open.")

    def Mode_comboBox_fn(self):
        index = self.gui_logic.Mode_comboBox.currentIndex()
        combox = self.gui_logic.Mode_comboBox.currentText()  # Get selected COM port
        #print(f"Mode_comboBox index = {index}")
        if index == 0:      ##Closed Loop Mode
            self.mode_visible_fn(False)
            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                try:
                    # Send command (using either string or list format)
                    data=[12 , 7 ]
                    self.send_comm_bytes(data)
                    self.gui_logic.statusBar.showMessage("Normal MODE")
                except ValueError:
                    pass
        if index == 1:      ##TestMode
            self.mode_visible_fn(True)
            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                try:
                    # Send command (using either string or list format)
                    data=[12 , 8 ]
                    self.send_comm_bytes(data)
                    self.gui_logic.statusBar.showMessage("TEST MODE")
                except ValueError:
                    pass
        
    def Clsdlp_on(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [0, 4]  # CheckInputVoltage -> 2
            self.send_comm_bytes(data)
            print(f"Closed Loop data is [{data[0]} ,  {data[1]}]")
            self.gui_logic.statusBar.showMessage("Closed Loop ON.")   
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    def Openlp_on(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 5]  # Stand_by -> 0
            self.send_comm_bytes(data)
            print(f"Open Loop data is [{data[0]} ,  {data[1]}]")
            self.gui_logic.statusBar.showMessage("Open Loop ON.")   
        else:
            while(1):
                self.gui_logic.statusBar.showMessage("Serial port is not open.")   
                print("Serial port is not open.")  

    def OFF(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 7]  # CheckInputVoltage -> 2
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Closed Loop data is [{data[0]} ,  {data[1]}]")
            self.gui_logic.statusBar.showMessage("Closed Loop ON.")   
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
#------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------

    #--------------------------------------------------------------------------#
    #------------------------ Frame Handle Functions --------------------------#
    #--------------------------------------------------------------------------#

    def convert_MESx_str_To_int(self, text):
        """Safely convert message to unsigned integer array"""
        result = array.array('I')  # Unsigned 32-bit
        # print(text)
        
        if not text or not isinstance(text, str):
            return result
            
        try:
            # To 6 because each data item in that frame is 6 digits
            for i in range(0, len(text), 6):
                part = text[i:i+6]
                part = part.strip()
                if not part:
                    continue

                num = int(part,10)
                if 0 <= num <= 65536:  # unsigned 32-bit range
                    if num == 65536:  # Ensure it fits in signed int range
                        num = 0
                    result.append(num)
                else:
                    print(f"[convert_MESx_str_To_int] Out-of-range value: {num}")

                #self.gui_logic.il2_LineEdit.setText(str(result.tolist()))
        except ValueError as e:
            print(f"Conversion error in '{text}': {e}")
            
        return result
    
    def convert_STx_str_To_int(self, text):
        """Safely convert message to unsigned integer array"""
        result = array.array('I')  # Unsigned 32-bit
        # print(text)
        
        if not text or not isinstance(text, str):
            return result
            
        try:
            # To 4 because each data item in that frame is 4 digits
            for i in range(0, len(text), 4):
                part = text[i:i+4]
                part = part.strip()
                if not part:
                    continue

                num = int(part,10)
                if 0 <= num <= 65536:  # unsigned 32-bit range
                    if num == 65536:  # Ensure it fits in signed int range
                        num = 0
                    result.append(num)
                else:
                    print(f"[convert_STx_str_To_int] Out-of-range value: {num}")

                # self.gui_logic.il2_LineEdit.setText(str(result.tolist()))
        except ValueError as e:
            print(f"Conversion error in '{text}': {e}")
            
        return result
    
    def process_buffer(self, new_data):
        """
        Extracts valid messages between ':' and '*',
        shows other (non-target) fragments in rec_textBrowser.
        """
        with self.data_lock:
            self.buffer += new_data  # self.buffer is like VB's comm_rx
            messages = []

            self.gui_logic.rec_box.insertPlainText(self.buffer)
            

            xs = self.buffer.find(":")
            xd = self.buffer.find("*")
            lenx = len(self.buffer)

            # Reset buffer if too long (VB: If lenx > 1300 Then comm_rx = "")
            if lenx > 1300:
                self.buffer = ""
                self.gui_logic.rec_box.clear()
                #self.gui_logic.rec_textBrowser_2.clear()

                return messages

            # CASE 1: Valid start and end tags found
            if xs >= 0 and xd >= 0:
                if xd > xs:
                    # Extract full valid message
                    full_message = self.buffer[xs:xd+len("*")]
                    messages.append(full_message)
                    rxdata = self.buffer[:xs] + self.buffer[xd + len("*"):]
                    #self.gui_logic.vout_lineEdit.setText(str(messages))
                    #self.gui_logic.rec_textBrowser_2.insertPlainText(rxdata)

                    # Clear buffer after processing
                    self.buffer = ""
            # CASE 2: Only end* is found
            elif xd >= 0:
                rxdata = self.buffer[xd + len("*"):]
                # self.gui_logic.rec_textBrowser.insertPlainText(rxdata)
                # self.gui_logic.il1_lineEdit.setText(str(rxdata))
                self.buffer = ""

            # CASE 3: Only :rms is found and buffer is too long
            elif xs >= 0 and lenx > 1000:
                self.buffer = ""

            # CASE 4: No :rms and some garbage data
            elif xs == -1 and lenx > 1:
                # self.gui_logic.rec_textBrowser.insertPlainText(self.buffer)
                # self.gui_logic.rec_textBrowser_2.insertPlainText(self.buffer)
                self.buffer = ""
            # CASE 5: Nothing to do yet
            else:
                pass
            return messages

    def extract_between(self,text, start_tag, end_tag):
            start = text.find(start_tag)
            end = text.find(end_tag)
            # print(start, end)
            if start != -1 and end > start:
                # print(f"Extracted payload: {text[start + len(start_tag):end]}")
                return text[start + len(start_tag):end] 

            else:
                return 0  # return empty string if not found properly

    def Two_bytes(self, high_byte, low_byte):
        return (high_byte << 8) | low_byte
    
    def get_element(self,arr, index):
        try:
            return int(arr[index])
        except IndexError:
            return "Index out of range"

    def clear_array(self,arr):
        arr[:] = array.array('i')  # Clear contents

#------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------

    #--------------------------------------------------------------------#
    #------------------------ Helper Functions --------------------------#
    #--------------------------------------------------------------------#
    def set_status(self,card,status_label_txt,state,text):
        """
        card: the parent QFrame
        state: ok | warning | error | offline | info
        text: displayed status text
        """

        card.setProperty("state", state)

        # Find the status label inside the card automatically
        status_label_txt.setText(text)

        self.refresh_widget(card)

    def refresh_widget(self, widget):
        widget.style().unpolish(widget)
        widget.style().polish(widget)

        for child in widget.findChildren(QWidget):
            child.style().unpolish(child)
            child.style().polish(child)
            child.update()

        widget.update()

    def flag_Mapping_View(self,flagHolder,flag):
            flag_mapping = { #Dictionary Approach#
                #UPS_Mode
            0: ["TOTAL_OFF_MODE" , "INV_ONLY_MODE" , "STATIC_SWITCH_MODE" ,"STATIC_INV_MODE", "DC_PRECHARGE_MODE", "UPS_STATE_INV_READY"],
            #PLL_Mode
            1: ["PLL_MODE_STANDALONE" , "PLL_MODE_ENTRY_TO_GRID" , "PLL_MODE_SYNC" , "PLL_MODE_LOCKED" , "PLL_MODE_ENTRY_TO_STANDALONE" , "PLL_MODE_VOLTAGE_INDEPENDENT"],
            #Frequency_OK
            2: ["GridOutFrq" , "GridFreqOK"],
            #grid_voltage
            3: ["GridOutRange" , "GridVoltageInMargin"],
            #Grid_OK
            4: ["GridOutRange" , "GridOK"],
            #DC_Link_OK
            5: ["DCLinkOutMargin" , "DCLinkInMargin"],
            #WrnOverLoad
            6: ["NoOverLoad(Normal)" , "OverLoad"],
            # FlgOverLoad
            7: ["OverLoad" , "NoOverload"],
            # Inverter_Failure_Flag
            8: ["InverterOK" , "InverterFail"],
            # Over_Temperature_Flag
            9: ["TempOK" , "OverTemp"],
            # FULL_Bridge_State
            10: ["FullBridgeFail" , "FullBridgeOK"],
            }
            # flag_text= flag_mapping.get(flagHolder.get(flag, "Error_Flag"))
            flag_text= flag_mapping[flagHolder][flag]

            # print(f"Flag Mapping for flagHolder {flagHolder} and flag {flag}: {flag_text}")
            return flag_text
    
    def convert_rms(self,val):
        return val/100

    def mode_Text(self,flagHolder_num):
        mode=""
        modes = ["Boost_Mode-", "ManualMode-", "Auto_Equalize-", "FloatMode-", "EqualizeMode-", "EarthFault_ShutDown-", "BatDisconnect-", "ShareMode-", "RectifierFail_BuckON-", "ManualHiRate-", "BatteryType-", "EmrgcyAutoMan-", "BatteryTestMode-"]
        for i in range(len(modes)):
            bitmask  = 2**i
            if(flagHolder_num & bitmask == bitmask ):
                mode+=modes[i]
        return mode

    def warning_Text(self,warning_num): #CHARGER
        warning=""
        warnings = ["UtilityFail-", "PhaseSeqError-", "PhaseSeqOk-", "Vi_OverNormal-", "Vi_UnerLimit-", "Vi_OverLimit-", "HsErrBat-", "ByPass_Flag-", "LowBat-", "HsErrLd-", "OverLoad-", "OverLoadBat-", "Current_Limit_Flag-", "ShortCircuitBuck_Flag-", "OverLoadCurrentBuck_Flag-", "BuckFailure-", "CurrentBatteryLoadMax_Flag-", "EarthFaultPos-", "OverTemp-", "ChrgrOV-", "CBtripStat-", "RectifierFail-", "Pol_Battery-", "EarthFaultNeg-", "BatteryFound-", "ShortCircuitBuck_Flag2-", "ChrgrUV-", "OutDCloss-", "InACprblm-", "LdOV-", "LdUV-", "BatteryTestFail-"]
        if(warning_num > 2147483647):
            warning_num=warning_num-2147483648
            warning = warnings[31]
        for i in range(len(warnings)-1): #I  need just 30 so the BatteryTestFail is separated warning
            bitmask  = 2**i
            if(warning_num & bitmask == bitmask ):
                    warning+=warnings[i]
        return warning

    def failure_src_Text(self,state_num): #CHARGER & PFC
        state_mapping = { #Dictionary Approach#
        0: "OK !",
        1: "AC Failed",
        2: "DC Failed",
        3: "TestMode",
        4: "ClosedLoop",
        5: "Sys_Off",
        6: "Bat_Bypass_ON",
        7: "Bat_EMPTY",
        8: "Equalize_Mode",
        9: "BoostState",
        10: "Earth_Fault_State",
        11: "OverTemperature_State",
        12: "Buck_Fail",
        13: "Short_Circuit",
        14: "Mains_Fail",
        15: "Overload_Battery",
        23: "Test_State",
        24: "Closed_Loop_Only"}
        state_t = state_mapping.get(state_num, "Error_State")
        return state_t

    def switch_Text(self,switch_num):
        switch = ""
        switchs = ["RECT-","BUCK-","BYPASS-","BAT_SW-","REL_SW-","RECT_STAR-","Fan-"]
        for i in range(len(switchs)-1):
            bitmask  = 2**i
            if(switch_num & bitmask == bitmask ):
                switch+=switchs[i]
        return switch

#-------------------------------------------------------------------------------------------------------------------#
#---------------------------------------------  General Functions --------------------------------------------------#
#-------------------------------------------------------------------------------------------------------------------#

    def update_received_ParamSett(self, message):
        if not self.gui_logic.sendPara_flag:
            return
        self.gui_logic.sendPara_flag = False

            # ✅ Load only the calibration sheet before modifying
        self.full_df = pd.read_excel(self.excel_path, sheet_name="settpars")
        try:
            payload = self.extract_between(message, param_bound_start, frame_bound_end)
            if not payload or payload.isspace() or payload == frame_bound_end:
                print("Empty or invalid payload received")
                self.gui_logic.statusBar.showMessage("Empty or invalid payload received")
                return

            print("Setting Parameters are: ", payload)
            data_buffer = self.gui_logic.serial_handler.parse_binary_frame(payload)

            if not data_buffer or len(data_buffer) < 71:
                print("Insufficient data in payload")
                self.gui_logic.statusBar.showMessage("Insufficient data in payload")
                return

            # ✅ Update the correct rows based on address (column 0)
            for i in range(70):  #max num of settpars items 
                addr = i  # MCU sends parameters in order 0 to 69
                target_row = self.full_df[self.full_df.iloc[:, 0] == addr]
                if not target_row.empty:
                    index = target_row.index[0]
                    self.full_df.at[index, self.full_df.columns[2]] = int(data_buffer[i + 1])

            # ✅ Save full sheet
            with pd.ExcelWriter(self.excel_path, engine="openpyxl", mode='a', if_sheet_exists='replace') as writer:
                self.full_df.to_excel(writer, sheet_name="settpars", index=False)


            print("All parameters saved using address column.")
            self.gui_logic.statusBar.showMessage("All Parameters Received and Saved to Settings Sheet.")

            self.gui_logic.table_comboBox.setCurrentIndex(1)  # Or 2 for calibration
            self.gui_logic.excel_handler.load_excel("settpars")             # Or "calibration"
        except Exception as e:
            print(f"Data processing error: {e}")
            self.gui_logic.statusBar.showMessage(f"Processing error: {str(e)}")
    #The Received Frame is " :Set len  Data chk|chk end* "

    def update_received_Calibration(self, message):
            if not self.sendcal_flag:
                return
            self.sendcal_flag = False

            try:
                payload = self.gui_logic.serial_handler.extract_between(message, calib_bound_start, frame_bound_end)
                if not payload or payload.isspace() or payload == frame_bound_end:
                    print("Empty or invalid payload received")
                    self.gui_logic.statusBar.showMessage("Empty or invalid payload received")
                    return

                print("Calibration Values are: ", payload)
                data_buffer = self.gui_logic.serial_handler.parse_binary_frame(payload)

                if not data_buffer or len(data_buffer) < 61:  # 27*2 + 5 = 59
                    print("Insufficient data in payload")
                    self.gui_logic.statusBar.showMessage("Insufficient data in payload")
                    return

                # Extract values
                RMS_V = [data_buffer[x * 2] for x in range(27)]
                ADC_V = [data_buffer[x * 2 + 1] for x in range(27)]

                try:
                    Offset = [data_buffer[x + 54] for x in range(5)]
                    Calib_Freq = data_buffer[59]
                except IndexError as e:
                    print(f"Calibration structure error: {e}")
                    self.gui_logic.statusBar.showMessage("Calibration data is incomplete!")
                    return

                print("RMS_V:", RMS_V)
                print("ADC_V:", ADC_V)
                print("Offset:", Offset)

                # ✅ Load only the calibration sheet before modifying
                self.full_df = pd.read_excel(self.excel_path, sheet_name="calibration")

                # ✅ Update full_df by address (column 0)
                for i in range(27):
                    addr = i
                    target_row = self.full_df[self.full_df.iloc[:, 0] == addr]
                    if not target_row.empty:
                        index = target_row.index[0]
                        self.full_df.at[index, self.full_df.columns[2]] = int(RMS_V[i])  # column 2
                        self.full_df.at[index, self.full_df.columns[3]] = int(ADC_V[i])  # column 3
                            
                for i in range(5):
                    addr = i+27
                    target_row = self.full_df[self.full_df.iloc[:, 0] == addr]
                    if not target_row.empty:
                        index = target_row.index[0]
                        self.full_df.at[index, self.full_df.columns[2]] = int(Offset[i])  # column 2
                        self.full_df.at[index, self.full_df.columns[3]] = int(Offset[i])  # column 3

                target_row = self.full_df[self.full_df.iloc[:, 0] == 32]
                if not target_row.empty:
                    index = target_row.index[0]
                    self.full_df.at[index, self.full_df.columns[2]] = int(Calib_Freq)  # Calib_Freq
                

                # ✅ Save full_df to Excel
                with pd.ExcelWriter(self.excel_path, engine="openpyxl", mode='a', if_sheet_exists='replace') as writer:
                    self.full_df.to_excel(writer, sheet_name="calibration", index=False)


                print("Calibration data saved to Excel.")
                self.gui_logic.statusBar.showMessage("Calibration data Received and saved to Calibration Sheet.")              

                self.gui_logic.table_comboBox.setCurrentIndex(2)  # Or 2 for calibration
                self.gui_logic.excel_handler.load_excel("calibration")  # Refresh view range

            except Exception as e:
                print(f"Calibration data processing error: {e}")
                self.gui_logic.statusBar.showMessage(f"Processing error: {str(e)}")
    #The Received Frame is " :Cal len  Data chk|chk end* "

    def send_data(self):
        """Send data through the serial port."""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            data = self.gui_logic.send_lineEdit.text()  # Get text from the input field
            if data:  # If there is data to send
                print(f"Sending: {data}")  # Debugging print
                data_with_null = data + '0'  # Append a null terminator (0) to the data
                self.gui_logic.serial_port.write(data_with_null.encode("utf-8"))  # Encode and send the data
                self.gui_logic.send_lineEdit.clear()  # Clear the input field
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")  # Debugging print

        #The Receiving Frame is "  :rms Data chk|chk end*  "
    #The Sending Frame is "  :rms Data chk|chk end*  "

    def send_comm_bytes(self, data):
        """Send data using custom protocol frame"""
        if not self.gui_logic.serial_port or not self.gui_logic.serial_port.is_open:
            print("Serial port not open")
            return

        # Protocol construction
        frame = bytearray()
        frame.append(ord(':'))  # Start byte
        length = len(data) + 4
        frame.append(length)
        checksum = length
        
        # Add payload
        for byte in data:
            frame.append(byte)
            checksum += byte
        
        # Add checksum
        frame.append((checksum >> 8) & 0xFF)  # High byte
        frame.append(checksum & 0xFF)         # Low byte
        frame.append(ord('*'))                # End byte
        
        # Send data using the correct serial port variable
        self.gui_logic.serial_port.write(frame)
        
        # Debug output
        debug_str = '-'.join(str(b) for b in frame)
        #print(f"Sent frame: {debug_str}")
        #self.ack_textBrowser.append(f"TX: {debug_str}")
    #The Receiving Frame is "  : len Data chk|chk *  " 

    # def mode_visible_fn(self,state):
    #     self.gui_logic.pwm_lineEdit.setVisible(state)
    #     self.gui_logic.pwm_minus_p.setVisible(state)
    #     self.gui_logic.pwm_plus_p.setVisible(state)

    #     self.gui_logic.kp_frame.setVisible(1)
    #     self.gui_logic.ki_frame.setVisible(1)
    #     self.gui_logic.pwmduty_frame.setVisible(state)
    #     self.gui_logic.setpoint_frame.setVisible(state)
    #     #self.gui_logic.system_frame.setVisible(state)

    def sysCtrl_comboBox_fn(self):
        combox = self.gui_logic.sysCtrl_comboBox.currentText()  # Get selected COM port
        #self.gui_logic.sysCtrl_comboBox.currentIndexChanged.connect(self.gui_logic.sysCtrl_comboBox)
        index= self.gui_logic.sysCtrl_comboBox.currentIndex()

        if index >= 0 or index <=2:
            if index == 0:
                self.gui_logic.sysCtrl_on_p.setVisible(True)
                self.gui_logic.sysCtrl_off_p.setVisible(True)
                self.gui_logic.param_text_lineEdit.setVisible(False)
            if index == 1:
                self.gui_logic.sysCtrl_on_p.setVisible(True)
                self.gui_logic.sysCtrl_off_p.setVisible(True)
                self.gui_logic.param_text_lineEdit.setVisible(True)
            if index == 2:
                self.gui_logic.sysCtrl_on_p.setVisible(False)
                self.gui_logic.sysCtrl_off_p.setVisible(False)
                self.gui_logic.param_text_lineEdit.setVisible(True)
                
        else:
        # Default case - hide both buttons if not specified
            self.gui_logic.sysCtrl_on_p.setVisible(False)
            self.gui_logic.sysCtrl_off_p.setVisible(False)
            #self.param_comboBox.setVisible(False)
            self.gui_logic.param_text_lineEdit.setVisible(False)           

    def state_comboBox_fn(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            index = self.gui_logic.state_comboBox.currentIndex()
            item = self.gui_logic.state_comboBox.currentText()

            if(index > 17):
                index = index + 23 - 18 # State_init ->17 Test_State->23 Closed_Loop_Only->24 state_calibration->25 BatteryTest->26
            data = [7, index]  # Use list instead of bytes
            self.send_comm_bytes(data)
            print(f"state: {item}")
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    def function_comboBox_fn(self):
            index = self.gui_logic.function_comboBox.currentIndex()
            # if index == 0:
            #     #self.gui_logic.calib_comboBox.setVisible(False)
            #     #self.gui_logic.calib_point_LineEdit.setVisible(False)
            #     self.Order_receive_ParamSett_from_Rect()
            # if index == 1:
            #     # self.gui_logic.calib_comboBox.setVisible(False)
            #     # self.gui_logic.calib_point_LineEdit.setVisible(False)
            #     self.Send_all_SettingParameters_To_Rectifier(70)
            #     self.gui_logic.statusBar.showMessage("All Setting Parameters Sent.")              
            # if index == 2:
            #     # self.gui_logic.calib_comboBox.setVisible(False)
            #     # self.gui_logic.calib_point_LineEdit.setVisible(False)
            #     self.Order_receive_Calibration_from_Rect()
            # if index == 3:
            #     # self.gui_logic.calib_comboBox.setVisible(False)
            #     # self.gui_logic.calib_point_LineEdit.setVisible(False)
            #     self.Send_all_Calibration_To_Rectifier()
            #     self.gui_logic.statusBar.showMessage("All Calibration Sent.")              

            if index == 0:
                # self.gui_logic.calib_comboBox.setVisible(True)
                # self.gui_logic.calib_point_LineEdit.setVisible(True)
                self.deviceSettParams.calibration_fn()
                self.gui_logic.statusBar.showMessage("Calibration Sent.")
                self.deviceSettParams.update_received_Calibration()
            if index == 1:
                # self.gui_logic.calib_comboBox.setVisible(False)
                # self.gui_logic.calib_point_LineEdit.setVisible(False)
                self.Factory_reset()
            if index == 2:
                # self.gui_logic.calib_comboBox.setVisible(False)
                # self.gui_logic.calib_point_LineEdit.setVisible(False)
                self.Control_reset()

    def function_comboBox_visible_fn(self):
        index = self.gui_logic.function_comboBox.currentIndex()
        print(f"function_comboBox index = {index}")
        if index == 0:
            self.gui_logic.calib_comboBox.setVisible(True)
            self.gui_logic.calib_point_LineEdit.setVisible(True)
        else:
            self.gui_logic.calib_comboBox.setVisible(False)
            self.gui_logic.calib_point_LineEdit.setVisible(False)

    def on_button_click(self):
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            """
        Handles ON button click events, similar to VBA's ON_Button_Click.
        Generates command strings based on combo box selections and sends them.
        """
            input_text = self.gui_logic.param_text_lineEdit.text()
            try:
                input_text = int(input_text)
            except ValueError:
                input_text = 0
            
            # Get current selections
            combo2_index = self.gui_logic.sysCtrl_comboBox.currentIndex()
            #combo3_index = self.param_comboBox.currentIndex() if hasattr(self, 'combo3') else 0

            # Extract bytes from input_text
            d1 =  input_text & 255
            d2 = (input_text & 65280) >> 8
            #d3 = (input_text & 16711680) >> 16
                
            if combo2_index == 0: #auto mode
                data = [13,2,0,1]  
                self.send_comm_bytes(data)
                self.gui_logic.statusBar.showMessage("Automatic Mode!!")   

            elif combo2_index == 1: #Relay Selection
                relay_map = {1: 4, 2: 3, 4: 5, 5: 7, 6: 6, 3: 0} #buck-bypass
                d2 = relay_map.get(d1, d1)
                data = [12,d2]
                self.send_comm_bytes(data)
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    def off_button_click(self):
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            input_text = self.gui_logic.param_text_lineEdit.text()
            try:
                input_text = int(input_text)
            except ValueError:
                input_text = 0

            # Get current selections
            combo2_index = self.gui_logic.sysCtrl_comboBox.currentIndex()

            # Extract bytes from input_text
            d1 = input_text & 0xFF          # Equivalent to input_text And 255
            d2 = (input_text & 0xFF00) >> 8  # Equivalent to (input_text And 65280) / 256
            #d3 = (input_text & 0xFF0000) >> 16  # Equivalent to (input_text And 16711680) / 65536
    
            if combo2_index == 0: #Manual mode
                data = [13,1,0,1]  
                self.send_comm_bytes(data)
                self.gui_logic.statusBar.showMessage("Manual Mode!!")   
            
            elif combo2_index == 1:  # Relay selection
                relay_map = {1: 12,2: 11,4: 13,5: 15,6: 16,3: 0}
                d2 = relay_map.get(d1, d1)  # Default to d1 if not in map
                data = [12,d2]
                self.send_comm_bytes(data)
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    