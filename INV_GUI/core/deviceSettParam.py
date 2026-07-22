#########################################################################
#########################################################################
#  This file is part of the Sigma Rectifier Control Software.
#  for receiving and sending setting parameters and calibration data to/from the rectifier
#  This module handles the communication with the rectifier for setting parameters and calibration data.
#########################################################################
#########################################################################


# Import necessary modules
from openpyxl import load_workbook
import pandas as pd
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMessageBox,QTableWidget,QTableWidgetItem,QMessageBox
,QButtonGroup)
from ui.main_window import Ui_CustomQMainWindow
from PySide6.QtCore import QTimer
from threading import Lock
import array
from core.serial_handler import SerialHandler
from core.ui_elements import UIElements

#------------------------------------------------------------------------------------------------------------------------------#
#------------------------------------------------------- Global Variables ------------------------------------------------------#
#------------------------------------------------------------------------------------------------------------------------------#
max_char_to_show = 2000

class DeviceSettParam():
    def __init__(self, ui_elements: UIElements, guilogic = None):
        super().__init__()
        print("DeviceSettParam initialized")
        #self.ui = ui_elements  # Store reference to main UI
        self.gui_logic = guilogic

        toop = self.gui_logic.table_loaded
        print(f"table_loaded in DeviceSettPars is {toop}")
        # self.app = app
        # self.role = role
        self.excel_path = "sigma.xlsx"
        self.sendcal_flag = False

        # Initialize serial port and thread
        self.lock = Lock()
        self.data_lock = Lock()
        self.data_arr = array.array('i')

    def Order_receive_ParamSett_from_Rect(self):
        """Send command to MCU to Receive Setting Parameters """
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            data = [11,2,0,1]
            self.gui_logic.serial_handler.send_comm_bytes(data)
            self.gui_logic.statusBar.showMessage("Order to Receive setting parameters from Device.")              
            self.gui_logic.sendPara_flag = True
            return True
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    #data = [11,2,0,1]

    def Order_receive_Calibration_from_Rect(self):
        """Send command to MCU to Receive Calibration Setting """
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [4,0]
            self.gui_logic.serial_handler.send_comm_bytes(data)
            self.sendcal_flag = True
            print("Order to Receive setting parameters from Device.")
            self.gui_logic.statusBar.showMessage("Order to Receive setting parameters from Device.")              
            return True
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    #data = [4,0]

    # def handle_raw_data(self, raw_data):
    #             """Handle incoming raw serial data"""

    #             messages = self.gui_logic.serial_handler.process_buffer(raw_data)
    #             #print(f"Raw messages received: {messages}")  # Debugging print
    #             set_index = -1
    #             cal_index = -1

    #             # Get current text browser state
    #             text_browser = self.gui_logic.rec_textBrowser
    #             doc = text_browser.document()

    #             # Clear condition (either lines or size)
    #             if doc.lineCount() > 8 or doc.characterCount() > max_char_to_show:
    #                 text_browser.clear()
    #                 #self.gui_logic.rec_textBrowser_2.clear()
    #                 self.gui_logic.rec_box.clear()
                    
    #                 #text_browser.append("--- Buffer Cleared ---")  # Optional marker
            
            
    #             for message in messages:
    #                 # First update the text browser with the raw message
    #                 #self.gui_logic.rec_textBrowser.insertPlainText(message + "\n")  # Add newline for readability
    #                 # Then process the message for other updates
    #                 self.gui_logic.serial_handler.update_received_data(message)
    #                 set_index= message.find(":Set")
    #                 cal_index = message.find(":cal")
    #                 #end = self.buffer.find("*end")
    #                 if(set_index >= 0 ):
    #                     self.gui_logic.serial_handler.update_received_ParamSett(message)
    #                 if(cal_index >= 0):
    #                     self.gui_logic.serial_handler.update_received_Calibration(message)

    #                 set_index = -1
    #                 cal_index = -1

###################################################################################
    def Send_SettingParameters_To_Rectifier(self, firstaddr, length, val):
        """Send parameter to rectifier based on address column (not row index)"""
        try:
            if not isinstance(val, (int, float)):
                raise ValueError(f"Invalid value type: {type(val)}")

            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                print(f"Sending - Addr: {firstaddr}, Value: {val}")
                val = int(val) & 0xFFFF

                high_byte = (val >> 8) & 0xFF
                low_byte = val & 0xFF

                # Use address as is (firstaddr already from column 0)
                data = [9, length, firstaddr, high_byte, low_byte]
                self.gui_logic.serial_handler.send_comm_bytes(data)
                self.gui_logic.statusBar.showMessage("parameter is Sent successfully.")  

            else:
                print("Serial port not open")
        except Exception as e:
            print(f"Send error: {e}")

    def Send_all_SettingParameters_To_Rectifier(self, length):
        data = [9, length, 0] + [0] * (2 * length)

        try:
            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                # ✅ Load the entire Excel sheet once
                wb = load_workbook("sigma.xlsx")
                ws = wb["settpars"]

                for firstaddr in range(length):
                    excel_row = firstaddr + 2  # Excel row = addr + 2
                    cell = ws.cell(row=excel_row, column=3).value  # column 3 == index 2
                    if cell is None:
                        cell = 0
                    try:
                        val = int(cell) & 0xFFFF
                    except ValueError:
                        val = 0

                    data[3 + 2 * firstaddr] = (val >> 8) & 0xFF  # High byte
                    data[4 + 2 * firstaddr] = val & 0xFF        # Low byte

                # Send the full buffer once
                self.gui_logic.serial_handler.send_comm_bytes(data)
                print("Sent all parameters successfully.")
                self.gui_logic.statusBar.showMessage("Sent all parameters successfully.")


            else:
                print("Serial port not open")
        except Exception as e:
            print(f"Send error: {e}")

    def Send_all_Calibration_To_Rectifier(self):
        data = [35]
        try:
            if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
                # ✅ Load the entire Excel sheet once
                wb = load_workbook("sigma.xlsx")
                ws = wb["calibration"]
                ADC_V=[]
                RMS_V=[]

                # ✅ Update full_df by address (column 0)
                for firstaddr in range(27):
                    excel_row = firstaddr + 2  # Excel row = addr + 2
                    rms_val = ws.cell(row=excel_row, column=3).value  # column 3 == index 2
                    adc_val = ws.cell(row=excel_row, column=4).value  # column 4 == index 3

                    if rms_val is None:
                        rms_val = 0
                    if adc_val is None:
                        adc_val = 0

                    try:
                        rms_val = int(rms_val) & 0xFFFF
                        adc_val = int(adc_val) & 0xFFFF
                    except ValueError:
                        rms_val = 0
                        adc_val = 0

                    RMS_V_High = (rms_val >> 8) & 0xFF
                    RMS_V_Low  = rms_val & 0xFF
                    data.append(RMS_V_High)
                    data.append(RMS_V_Low)

                    ADC_V_High = (adc_val >> 8) & 0xFF
                    ADC_V_Low  = adc_val & 0xFF
                    data.append(ADC_V_High)
                    data.append(ADC_V_Low)

                
                for i in range(5):
                    excel_row = i + 2 + 27  # Excel row = addr + 2
                    offset_val = ws.cell(row=excel_row, column=3).value  # column 3 == index 2
                    if offset_val is None:
                        offset_val = 0
        
                    try:
                        offset_val = int(offset_val) & 0xFFFF
                    except ValueError:
                        offset_val = 0

                    offset_High = (offset_val >> 8) & 0xFF  # High byte
                    offset_Low = (offset_val) & 0xFF        # Low byte
                    data.append(offset_High)
                    data.append(offset_Low)

                excel_row = 2 + 27 + 5  # Excel row = addr + 2
                Calib_Freq = ws.cell(row=excel_row, column=3).value  # column 3 == index 2
                if Calib_Freq is None:
                        Calib_Freq = 0
        
                try:
                    Calib_val = int(Calib_Freq) & 0xFFFF
                except ValueError:
                    Calib_val = 0


                Calib_High = (Calib_val >> 16) & 0xFF
                Calib_Mid  = (Calib_val >> 8) & 0xFF
                Calib_Low  = Calib_val & 0xFF
                data.append(Calib_High)
                data.append(Calib_Mid)
                data.append(Calib_Low)


                # Send the full buffer once
                self.gui_logic.serial_handler.send_comm_bytes(data)
                print("Sent all Calibrationers successfully.")
                self.gui_logic.statusBar.showMessage("Sent all Calibrationers successfully.")

            else:
                print("Serial port not open")
        except Exception as e:
            print(f"Send error: {e}")

    def calibration_fn(self):
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            data = []
            val = self.calib_num()
            print("Val = ", val)

            if val is None:
                return
            
            s4 = int(val * 100)
            print("Val * 100 = ", s4)

            s1 = s4 & 0xFF
            s2 = (s4 & 0xFF00) >> 8
            s3 = (s4 & 0xFF0000) >> 16

            n_values = [
                "0-1-1", "0-1-2", "0-2-1", "0-2-2", "0-3-1", "0-3-2",
                "1-1-1", "1-1-2", "1-2-1", "1-2-2", "1-3-1", "1-3-2",
                "1-4-1", "1-4-2", "2-1-1", "2-1-2", "2-2-1", "2-2-2",
                "2-3-1", "2-3-2", "3-1-1", "3-1-2", "3-2-1", "3-2-2",
                "3-3-1","3-3-2","5"]

            index = self.gui_logic.calib_comboBox.currentIndex()
            if 0 <= index < len(n_values):
                n = n_values[index]
                data = self.gui_logic.serial_handler.convert_msg_to_int(n)
                data.append(s3)
                data.append(s2)
                data.append(s1)
                self.gui_logic.serial_handler.send_comm_bytes(data)
                print(f"Data Sent : {data}")

                # auto switch to calibration tab and request values
                self.gui_logic.table_comboBox.setCurrentIndex(2)  # Switch view to calibration table
                QTimer.singleShot(800, self.Order_receive_Calibration_from_Rect)  # Request values after delay

            else:
                data = None  # or handle invalid index
        else:
            self.gui_logic.calib_point_LineEdit.clear()
            
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    def calib_num(self):
        """Enforces up to 3 digits before and after decimal point. Returns int or float."""
        text = self.gui_logic.calib_point_LineEdit.text()
        
        # Allow empty
        if not text:
            return
        
        # Check for invalid characters
        for char in text:
            if not (char.isdigit() or char == '.'):
                self.gui_logic.calib_point_LineEdit.clear()
                QMessageBox.critical(self, "Invalid Input", "Only integer or float numbers are allowed!!", QMessageBox.Ok)
                return

        # Handle float case
        if '.' in text:
            parts = text.split('.')
            if len(parts) != 2:
                self.gui_logic.calib_point_LineEdit.clear()
                QMessageBox.critical(self, "Invalid Input", "Multiple decimals!!", QMessageBox.Ok)
                return

            before_decimal, after_decimal = parts

            if len(before_decimal) > 3 or len(after_decimal) > 3:
                self.gui_logic.calib_point_LineEdit.clear()
                QMessageBox.critical(self, "Invalid Input", "Maximum 3 digits before and after decimal!!", QMessageBox.Ok)
                return

            valid_num = f"{before_decimal[:3]}.{after_decimal[:3]}"
            if text != valid_num:
                self.gui_logic.calib_point_LineEdit.setText(valid_num)

                print(valid_num)
            return float(valid_num)  # ✅ Always return the result

        else:
            # Integer case
            if len(text) > 3:
                valid_num = text[:3]
                self.gui_logic.calib_point_LineEdit.setText(valid_num)
                self.gui_logic.calib_point_LineEdit.clear()
                QMessageBox.critical(self, "Invalid Input", "Only 3 digits allowed!!", QMessageBox.Ok)
                return 
            else:
                valid_num = text
            return int(valid_num)

    def XPulse_Mode_fn(self):
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:

            input_text = self.gui_logic.param_text_lineEdit.text()
            try:
                input_text = int(input_text)
            except ValueError:
                self.gui_logic.param_text_lineEdit.clear()
                QMessageBox.critical(self, "Invalid Input", "Only Integer Numbers allowed!!", QMessageBox.Ok)

            # Get current selections
            combo2_index = self.gui_logic.sysCtrl_comboBox.currentIndex()

            # Extract bytes from input_text
            d1 =  input_text & 255

            if combo2_index == 2: #xPuleMode
                data = [16,d1]
                self.gui_logic.serial_handler.send_comm_bytes(data)
                if d1 == 1:
                    self.gui_logic.statusBar.showMessage("StarMode")
                    print("StarMode")   
                elif d1 == 2:
                    self.gui_logic.statusBar.showMessage("12PulseMode")  # Start Delta
                    print("12PulseMode")
                else:
                    self.gui_logic.statusBar.showMessage("DeltaMode")  # Start Delta
                    print("DeltaMode")

        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")

    def alfa_set_val_fn(self):
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            value = int(self.gui_logic.alpha_Input_LineEdit.text())
            d1 = value & 0xFF          # Low byte
            d2 = (value & 0xFF00) >> 8 # High byte
            # Send command (using either string or list format)
            data=[102 , 0 , d2 , d1]
            self.gui_logic.serial_handler.send_comm_bytes(data)  # As list of integers
            print("alfa_sent")
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
