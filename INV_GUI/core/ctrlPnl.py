#--------------------------------------------------------------------------#
#--------------------------------------------------------------------------#
#----------------------- Control Panel Functions --------------------------#
#--------------------------------------------------------------------------#
#--------------------------------------------------------------------------#
from py_compile import main
from PySide6.QtGui import  QGuiApplication, QFont, QFontInfo
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMessageBox,QTableWidget,QTableWidgetItem,QMessageBox
,QButtonGroup)

from threading import Lock
import array
from core.ui_elements import UIElements

#----------------------------- System Functions ---------------------------#
class ControlPanel():
    def __init__(self, app=None, guilogic = None):
        super().__init__()
        print("ControlPanel initialized")
        self.gui_logic = guilogic  # Store reference to main UI

        toop = self.gui_logic.table_loaded
        print(f"table_loaded in CtrlPnl is {toop}")

        self.app = app
        #self.role = role
        self._last_switch_text = "" #to triggers on change Only
        # Initialize serial port and thread
        self.lock = Lock()
        self.data_lock = Lock()
        self.data_arr = array.array('i')

        # self.on_buttons = [self.gui_logic.rec_on_p, self.gui_logic.batSw_on_p, self.gui_logic.buck_on_p, self.gui_logic.bypass_on_p, self.gui_logic.rel5_on_p]
        # self.off_buttons = [self.gui_logic.rec_off_p, self.gui_logic.batSw_off_p, self.gui_logic.buck_off_p, self.gui_logic.bypass_off_p, self.gui_logic.rel5_off_p]

        # UI element visibility setup
        # self.gui_logic.sysCtrl_on_p.setVisible(True)
        # self.gui_logic.sysCtrl_off_p.setVisible(True)

        # Connect buttons to their respective methods
        # self.check_Buttons_Pressed()

    def check_Buttons_Pressed(self):

        self.gui_logic.btnDashboard.clicked.connect(
            lambda: self.gui_logic.stackedWidget.setCurrentWidget(self.gui_logic.page_dashboard)
        )

        self.gui_logic.btnMeasurments.clicked.connect(
            lambda: self.gui_logic.stackedWidget.setCurrentWidget(self.gui_logic.page_measurements)
        )

        self.gui_logic.btnSettings.clicked.connect(
            lambda: self.gui_logic.stackedWidget.setCurrentWidget(self.gui_logic.page_settings)
        )

        self.gui_logic.btnCtrlPnl.clicked.connect(
            lambda: self.gui_logic.stackedWidget.setCurrentWidget(self.gui_logic.page_controlPanel)
        )

        self.gui_logic.btnAlarms.clicked.connect(
            lambda: self.gui_logic.stackedWidget.setCurrentWidget(self.gui_logic.page_alarms)
        )

        self.gui_logic.btnHelp.clicked.connect(
            lambda: self.gui_logic.stackedWidget.setCurrentWidget(self.gui_logic.page_help)
        )
        # Connect buttons to their respective methods
        #self.gui_logic.send_p.clicked.connect(self.gui_logic.serial_handler.send_data)
        self.gui_logic.btn_clear.clicked.connect(self.clear_SerialBox)
        # self.gui_logic.pwm_plus_p.clicked.connect(self.gui_logic.serial_handler.pwm_plus)
        # self.gui_logic.pwm_minus_p.clicked.connect(self.gui_logic.serial_handler.pwm_minus)
        # self.gui_logic.input_on_p.clicked.connect(self.gui_logic.serial_handler.Clsdlp_on)
        # self.gui_logic.input_off_p.clicked.connect(self.gui_logic.serial_handler.Openlp_on)
        #self.gui_logic.off_p.clicked.connect(self.gui_logic.serial_handler.OFF)

        #self.gui_logic.clear_p_2.clicked.connect(self.clear_button)

        # # Control Panels
        self.gui_logic.btn_sys_on.clicked.connect(self.sys_on)
        self.gui_logic.btn_sys_off.clicked.connect(self.sys_off)

        # self.gui_logic.rec_on_p.clicked.connect(self.rec_on)
        # self.gui_logic.rec_off_p.clicked.connect(self.rec_off)

        # self.gui_logic.buck_on_p.clicked.connect(self.buck_on)
        # self.gui_logic.buck_off_p.clicked.connect(self.buck_off)

        # self.gui_logic.batSw_on_p.clicked.connect(self.batsw_on)
        # self.gui_logic.batSw_off_p.clicked.connect(self.batsw_off)

        # self.gui_logic.bypass_on_p.clicked.connect(self.bypass_on)
        # self.gui_logic.bypass_off_p.clicked.connect(self.bypass_off)

        # self.gui_logic.rel5_on_p.clicked.connect(self.rel5_on)
        # self.gui_logic.rel5_off_p.clicked.connect(self.rel5_off)

        # self.gui_logic.sysCtrl_on_p.clicked.connect(self.gui_logic.serial_handler.on_button_click)
        # self.gui_logic.sysCtrl_off_p.clicked.connect(self.gui_logic.serial_handler.off_button_click)

    def update_button_style(self, buttons, style):
            for btn in buttons:
                btn.setStyleSheet(style)

    def adjust_buttons_by_state(self):
        state = self.gui_logic.state_lineEdit.text().strip()

        # List of all button groups (find them automatically)
        button_groups = []
        for child in self.gui_logic.findChildren(QButtonGroup):
            button_groups.append(child)
        
        if state == "Test_State" or state == "Closed_Loop_Only":
            self.gui_logic.sys_on_p.setChecked(True)  # Ensure system ON in these states
            self.gui_logic.sys_on_p.setStyleSheet(on_button_style)  # Ensure system ON in these states

            # In other states - reset all buttons
            for group in button_groups:
                group.setExclusive(True)  # Restore radio behavior
                for button in group.buttons():
                    button.setEnabled(True)
                    button.blockSignals(True)  # Prevent signal during reset
                    button.setChecked(False)
                    button.blockSignals(False)
                    
                    # Restore normal style
                    if button in self.on_buttons:
                        button.setStyleSheet(on_default_button_style)
                    else:
                        button.setStyleSheet(off_default_button_style)
                    # self.adjust_buttons_by_switch()

        elif state == "Stand_by":
            # In standby - disable all non-system buttons
            for group in button_groups:
                # Skip system button group if needed
                self.gui_logic.sys_off_p.setChecked(True)
                if self.gui_logic.sys_on_p not in group.buttons():  # Adjust if needed
                    group.setExclusive(False)  # Allow no selection
                    for button in group.buttons():
                        button.setEnabled(False)
                        button.setChecked(False)
                        # Keep colors but make look disabled
                        self.gui_logic.sys_on_p.setStyleSheet(on_default_button_style)
                        self.gui_logic.sys_off_p.setStyleSheet(off_default_button_style)

                        button.setStyleSheet(on_default_button_style)
                        color = "#48a74c" if button in self.gui_logic.on_buttons else "#878787"
                        button.setStyleSheet(f"""
                            QPushButton {{
                                background-color: {color};
                                color: #ffffff;
                                border-radius: 10px;
                                font-family: "Segoe UI";
                                font-weight: bold;
                                font-size: 16px;
                                opacity: 0.7;
                            }}
                        """)
            # self.gui_logic.sys_on_p.setStyleSheet(on_button_style)
            # self.gui_logic.sys_off_p.setStyleSheet(off_button_style)

                    
        else:
            # Update visual state from switch text but disable interaction
            self.adjust_buttons_by_switch()
            self.gui_logic.sys_on_p.setChecked(True)  # Ensure system ON in these states
            self.gui_logic.sys_on_p.setStyleSheet(on_button_style)  # Ensure system ON in these states
            for group in button_groups:
                if self.gui_logic.sys_on_p not in group.buttons():
                    group.setExclusive(False)
                    for button in group.buttons():
                        button.setEnabled(False)  # Prevent user interaction

                        # 🔁 Inverted color logic:
                        # Green if OFF (not checked), Gray if ON (checked)
                        color = "#48a74c" if not button.isChecked() else "#878787"
                        button.setStyleSheet(f"""
                            QPushButton {{
                                background-color: {color};
                                color: #ffffff;
                                border-radius: 10px;
                                font-family: "Segoe UI";
                                font-weight: bold;
                                font-size: 16px;
                                opacity: 0.7;
                            }}
                            # Restore normal style
                        
                        """)
                        if button in self.gui_logic.off_buttons:
                            button.setStyleSheet(off_default_button_style)
                            
    def adjust_buttons_by_switch(self):
        switch_text = self.gui_logic.switch_textEdit.toPlainText().replace("\n", "-").upper().strip()

        # Only proceed if text changed from the last time
        if switch_text == self._last_switch_text:
            return  # 🔁 No change, skip

        self._last_switch_text = switch_text  # Update last seen

        print("✅ adjust_buttons_by_switch() triggered due to new switch text")
        print(f"Switch text parsed: {switch_text}")

        # Reset all buttons
        self.gui_logic.buck_on_p.setChecked(False)
        self.gui_logic.rec_on_p.setChecked(False)
        self.gui_logic.bypass_on_p.setChecked(False)
        self.gui_logic.batSw_on_p.setChecked(False)

        # Check for each keyword
        if "BUCK-" in switch_text:
            print("-> BUCK detected")
            self.gui_logic.buck_on_p.setChecked(True)
            self.gui_logic.statusBar.showMessage("Buck ON.")   
        if "RECT-" in switch_text:
            print("-> RECT detected")
            self.gui_logic.rec_on_p.setChecked(True)
            self.gui_logic.statusBar.showMessage("Rectifier ON.")   
        if "BYPASS-" in switch_text:
            print("-> BYPASS detected")
            self.gui_logic.bypass_on_p.setChecked(True)
            self.gui_logic.statusBar.showMessage("ByPass ON.")   
        if "BAT_SW-" in switch_text:
            print("-> BAT_SW detected")
            self.gui_logic.batSw_on_p.setChecked(True)
            self.gui_logic.statusBar.showMessage("Battery Switch ON.")   

    def sys_on(self):
        """Send relay ON command (12 and 4) using the protocol"""

        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 4]  # CheckInputVoltage -> 2
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"FOr sys_on data is [{data[0]} ,  {data[1]}]")
            self.gui_logic.statusBar.showMessage("SYSTEM ON!!")   

            # self.gui_logic.statusBar.showMessage("System ON.")   
            # self.update_button_style(
            # [self.gui_logic.rec_on_p, self.gui_logic.batSw_on_p, self.gui_logic.buck_on_p, self.gui_logic.bypass_on_p,self.gui_logic.rel5_on_p],on_default_button_style)
            # self.update_button_style(
            # [self.gui_logic.rec_off_p, self.gui_logic.batSw_off_p, self.gui_logic.buck_off_p, self.gui_logic.bypass_off_p,self.gui_logic.rel5_off_p],off_default_button_style)
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")


    def sys_off(self):
        """Send relay ON command (12 and 4) using the protocol"""
        self.gui_logic.statusBar.showMessage("SYSTEM OFF")   

        # if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
        #     # Convert to list of integers first
        #     data = [12, 5]  # Stand_by -> 0
        #     self.gui_logic.serial_handler.send_comm_bytes(data)

        #         # Example: Set UI buttons to off
        #     # self.gui_logic.rec_off_p.setChecked(True)
        #     # self.gui_logic.buck_off_p.setChecked(True)
        #     # self.gui_logic.batSw_off_p.setChecked(True)
        #     # self.gui_logic.bypass_off_p.setChecked(True)
        #     # self.gui_logic.rel5_off_p.setChecked(True)

        #     print(f"FOr sys_off data is [{data[0]} ,  {data[1]}]")
        #     self.gui_logic.statusBar.showMessage("AC Relay OFF.")   
        # else:
        #     while(1):
        #         self.gui_logic.statusBar.showMessage("Serial port is not open.")   
        #         print("Serial port is not open.")
        #   self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
    #----------------------------- Rec Functions ---------------------------#
    def rec_on(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 1]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("Rectifier ON.")   

        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    def rec_off(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 9]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("Rectifier OFF.")              
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    #----------------------------- Buck Functions ---------------------------#
    def buck_on(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 3]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("Buck ON.")   
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    def buck_off(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 11]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("Buck OFF.")   

        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    #----------------------------- Battery Switch Functions ---------------------------#
    def batsw_on(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 5]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("Battery Switch ON.")              
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    def batsw_off(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 13]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("Battery Switch OFF.")              
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    #----------------------------- ByPass Functions ---------------------------#
    def bypass_on(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 4]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("ByPass Switch ON.")              
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    def bypass_off(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 12]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("ByPass Switch OFF.")              
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    #----------------------------- Relay_5 Functions ---------------------------#
    def rel5_on(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 7]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("Relay 5 ON.")              
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    def rel5_off(self):
        """Send relay ON command (12 and 4) using the protocol"""
        if self.gui_logic.serial_port and self.gui_logic.serial_port.is_open:
            # Convert to list of integers first
            data = [12, 15]  # Use list instead of bytes
            self.gui_logic.serial_handler.send_comm_bytes(data)
            print(f"Sent relay ON command: 12, 4")
            self.gui_logic.statusBar.showMessage("Relay 5 OFF.")              
        else:
            self.gui_logic.statusBar.showMessage("Serial port is not open !!")   
            print("Serial port is not open.")
    #----------------------------- Clear Function ---------------------------#
    def clear_SerialBox(self):
        #self.gui_logic.rec_textBrowser_2.clear()
        self.gui_logic.rec_box.clear()
        self.gui_logic.statusBar.showMessage("Event Box Cleared.")

on_button_style  = """
/* ON Buttons - UNCLICKED */
QPushButton{
    border-radius: 10px;
    background-color: #48a74c; /*green */
    color: #ffffff; /*font color*/
    border-radius: 10px;
font-family :"Segoe UI";
    font-weight: bold;
    font-size: 16px;
}

QPushButton:checked {
    background-color: #878787; /* gray */
    color: white;
    border: 0px solid #B71C1C;
    border-radius: 10px;

}

QPushButton:hover {
    background-color: #3c8b3e; /* darker green */
    color: white;
    border-radius: 10px;

}

QPushButton:pressed {
    background-color: #1B5E20;
    border-radius: 10px;
    padding-bottom: 4px;
}
QPushButton:checked:hover {
    background-color: #878787; /* Darker green */
    border-radius: 10px;

}
"""
on_default_button_style = """ /* ON Buttons - UNCLICKED */
QPushButton{
    border-radius: 10px;
    background-color: #48a74c; /*green */
    color: #ffffff; /*font color*/
    border-radius: 10px;
font-family :"Segoe UI";
    font-weight: bold;
    font-size: 16px;
    

}

/* ON Buttons - CLICKED/ACTIVE */
QPushButton:checked {
    background-color: #878787; /* Gray */
    color: white;
    border: 0px solid #1B5E20;
    border-radius: 10px;

}
/* ON Buttons - HOVER */

QPushButton:hover {
    background-color: #3c8b3e; /* darker green */
    color: white;
    border-radius: 10px;

}

QPushButton:checked:hover {
    background-color: #878787; /* Darker green */
    border-radius: 10px;

}

QPushButton:pressed {
    background-color: #1B5E20;
    border-radius: 10px;
    padding-bottom: 4px;
}
"""
off_button_style ="""
/* OFF Buttons - UNCLICKED */
QPushButton{
    background-color: #f90000; /* red */
    color: #ffffff;
    border-radius: 10px;
font-family :"Segoe UI";
    font-weight: bold;
    font-size: 16px;
}

QPushButton:checked {
    background-color: #878787; /* gray */
    color: white;
    border: 0px solid #B71C1C;
    border-radius: 10px;

}

QPushButton:hover {
    background-color: #ab0000; /* dark red */
    color: white;
    border-radius: 10px;

}

QPushButton:pressed {
    background-color: #B71C1C;
    border-radius: 10px;
    padding-bottom: 4px;
    }
    QPushButton:checked:hover {
    background-color: #878787; /* Darker green */
    border-radius: 10px;

}
"""
off_default_button_style =""" /* OFF Buttons - UNCLICKED */
QPushButton{
    background-color: #f90000; /* red */
    color: #ffffff;
	border-radius: 10px;
font-family :"Segoe UI";
  	font-weight: bold;
    font-size: 16px;
	

}

/* OFF Buttons - CLICKED/ACTIVE */
QPushButton:checked {
    background-color: #878787; /* gray */
    color: white;
    border: 0px solid #B71C1C;
	border-radius: 10px;

}

/* ----- OFF BUTTONS ----- */
QPushButton:hover {
    background-color: #ab0000; /* dark red */
    color: white;
	border-radius: 10px;

}

QPushButton:checked:hover {
    background-color: #878787; /* Darker red */
	border-radius: 10px;

}

QPushButton:pressed {
    background-color: #B71C1C;
	border-radius: 10px;
    padding-bottom: 4px;
}

 """