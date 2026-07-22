from PySide6.QtCore import Qt,QEvent,QObject,QTimer
from PySide6.QtGui import  QGuiApplication
from PySide6.QtWidgets import (
    QApplication, QMessageBox,QMessageBox,QMainWindow)
from core.ui_elements import UIElements

SysImgWidth = 1336
SysImgHeight = 695

class InitializationMixin( QMainWindow):
    """Mixin to handle initialization of the main window, UI setup, and scaling fonts,resizing events.,reponsive design. and authority setup."""    
    def __init__(self, guilogic):
        super().__init__()
        print("InitializationMixin initialized")
        #self.ui = ui_elements  # Store reference to main UI
        # ✅ High-DPI safe, screen-aware resizing

        self.gui_logic = guilogic
        # toop = self.gui_logic.table_loaded
        # print(f"table_loaded in Utils is {toop}")

        self.overlay_update_timer = QTimer()
        self.overlay_update_timer.setSingleShot(True)
        # self.overlay_update_timer.timeout.connect(self.update_overlay_positions)

        screen = QApplication.primaryScreen().availableGeometry()

        width = int(screen.width() * 0.93)
        height = int(screen.height() * 0.90)

        print(f"Window initialized at {width}x{height}")

        # self.scale_all_fonts()  # Scale fonts based on window size
       

        # Store image QLabel for reuse
        self.monitor_image = self.gui_logic.sys_img
        # self.monitor_image_2 = self.gui_logic.sys_img_2

        self.InstallEvent_init()

        screen = QGuiApplication.primaryScreen()
         # Store original fonts for scaling
        # self._scaling_widgets = {
        # self.gui_logic.state_lineEdit: self.gui_logic.state_lineEdit.font(),
        # self.gui_logic.alfa_lineEdit: self.gui_logic.alfa_lineEdit.font(),
        # self.gui_logic.alpha_Input_LineEdit: self.gui_logic.alpha_Input_LineEdit.font(),
        # self.gui_logic.freq_lineEdit: self.gui_logic.freq_lineEdit.font()
        #     }
        self.installEventFilter(self)   # Enable global scaling

    def setup_authority(self,role):
        if role == "Engineer":
            print(f"User role is: {role}")
            #self.settings_tab.setVisible(True)
            # self.lockTable_pb.setEnabled(True)
            # self.settingPara_combobox.setEnabled(True)
            # self.function_comboBox.setEnabled(True)
            # self.sysCtrl_on_p.setEnabled(True)
            # self.sysCtrl_off_p.setEnabled(True)
            # self.send_lineEdit.setEnabled(True)
            # You can hide Factory Reset etc. if needed

        elif role == "Admin":
                print(f"User role is: {role}")
                #self.settings_tab.setVisible(False)
                #self.gui_logic.groupBox_2.setVisible(False)
        print(f"Authority setup complete for role: {role}")
    
    def handle_tab_change(self, index):
        if index == 1 and not self.gui_logic.table_loaded:
            self.gui_logic.table.setVisible(False)  # Hide during loading

            QApplication.processEvents()
            # QTimer.singleShot(100, self.gui_logic.excel_handler.load_table_data)
            # QTimer.singleShot(100, self.update_overlay_positions)
            print("Tab changed to Settings")
    #------------------------------------------------------------------------------------------------------------------------------#
    # Function to scale all fonts in the application
    #------------------------------------------------------------------------------------------------------------------------------#
    def scale_all_fonts(self):
        # Calculate scale factor (based on window width or height)
        scale = min(
            self.width() / 1200,  # 1200 = your original design width
            1.5  # Max scale (prevents overly large text)
        )

    def update_overlay_positions(self):

        img = self.monitor_image
        labels = self.overlay_labels
            
        img_geom = img.geometry()
        img_x = img_geom.x()
        img_y = img_geom.y()
        img_width = img_geom.width()
        img_height = img_geom.height()

        scale_factor = min(img_width / 808, img_height / 457)
        print(f"Scaling factor: {scale_factor}")

        for label, x_ratio, y_ratio in labels:
            new_x = int(img_x + x_ratio * img_width)
            new_y = int(img_y + y_ratio * img_height)
            label.move(new_x, new_y)

            font = label.font()
            scaled_size = max(9, 21 * scale_factor)
            font.setPointSizeF(scaled_size)
            label.setFont(font)

    def center_window(self):
        frameGm = self.gui_logic.frameGeometry()
        screen  = QGuiApplication.primaryScreen()
        centerPoint = screen.availableGeometry().center()
        frameGm.moveCenter(centerPoint)
        self.gui_logic.move(frameGm.topLeft())
        print(f"Window centered at {frameGm.topLeft()}")
        #self.setWindowFlags(Qt.Window)

    

    #--------------------------------------------------------------------------#
#------------------------ Event Filter and Scaling Functions -----------------#
#--------------------------------------------------------------------------#
    def InstallEvent_init(self):
        #self.gui_logic.pwm_lineEdit.installEventFilter(self)
        #self.gui_logic.ki_lineEdit.installEventFilter(self)
        #self.gui_logic.kp_lineEdit.installEventFilter(self)
        #self.gui_logic.setpoint_v_lineEdit.installEventFilter(self)
        # self.gui_logic.Amp_LineEdit.installEventFilter(self)
        # self.gui_logic.waveshp_gain_lineEdit.installEventFilter(self)

        #self.gui_logic.Mode_comboBox.3installEventFilter(self)
        # self.gui_logic.state_comboBox.installEventFilter(self)
        # #self.sysCtrl_comboBox.installEventFilter(self)
        # #self.param_comboBox.installEventFilter(self)
        # self.gui_logic.param_text_lineEdit.installEventFilter(self)
        # self.gui_logic.function_comboBox.installEventFilter(self)
        # self.gui_logic.sysCtrl_on_p.installEventFilter(self)
        # self.gui_logic.startaddr_lineEdit.installEventFilter(self)
        # self.gui_logic.endaddr_lineEdit.installEventFilter(self)
        # self.gui_logic.alpha_Input_LineEdit.installEventFilter(self)
        # self.gui_logic.alpha_Input_LineEdit.setFocusPolicy(Qt.StrongFocus)  # Ensure it can receive key events

        # self.gui_logic.table.viewport().installEventFilter(self)
        # self.gui_logic.settingPara_combobox.installEventFilter(self)
        # self.gui_logic.calib_point_LineEdit.installEventFilter(self)
        # self.gui_logic.calib_comboBox.installEventFilter(self)

        # # Store original fonts and enable scaling for these 4 widgets only
        # self._lineedit_fonts  = {
        # self.gui_logic.state_lineEdit: self.gui_logic.state_lineEdit.font(),
        # self.gui_logic.alfa_lineEdit: self.gui_logic.alfa_lineEdit.font(),
        # self.gui_logic.alpha_Input_LineEdit: self.gui_logic.alpha_Input_LineEdit.font(),
        # self.gui_logic.freq_lineEdit: self.gui_logic.freq_lineEdit.font()
        #     }

        # for widget in self._lineedit_fonts .keys():
        #     widget.installEventFilter(self)
        print("Event filters installed for specified widgets.")

    def eventFilter(self, source, event):
        # Handle font scaling for all specified widgets
        # if event.type() == QEvent.Resize:
        #     for widget, base_font in self._scaling_widgets.items():
        #         if widget.isVisible():  # Only scale visible widgets
        #             new_size = max(10, int(widget.height() * 0.3))  # 30% of height
        #             font = base_font
        #             font.setPixelSize(new_size)
        #             widget.setFont(font)
        
        # Your existing key press handling (COMPLETELY UNCHANGED)
        # if event.type() == QEvent.KeyPress and event.key() in (Qt.Key_Return, Qt.Key_Enter):
        #     if source == self.gui_logic.pwm_lineEdit:
        #         self.gui_logic.serial_handler.pwm_lineEdit_fn()
        #         return True
            
        # if event.type() == QEvent.KeyPress and event.key() in (Qt.Key_Return, Qt.Key_Enter):
        #     if source == self.gui_logic.kp_lineEdit:
        #         self.gui_logic.serial_handler.kp_lineEdit_fn()
        #         return True
            
        # if event.type() == QEvent.KeyPress and event.key() in (Qt.Key_Return, Qt.Key_Enter):
        #     if source == self.gui_logic.ki_lineEdit:
        #         self.gui_logic.serial_handler.ki_lineEdit_fn()
        #         return True
            
        # if event.type() == QEvent.KeyPress and event.key() in (Qt.Key_Return, Qt.Key_Enter):
        #     if source == self.gui_logic.setpoint_v_lineEdit:
        #         self.gui_logic.serial_handler.SETPOINT_V_lineEdit_fn()
        #         return True
            
        
        if event.type() == QEvent.KeyPress and event.key() in (Qt.Key_Return, Qt.Key_Enter):
            if source == self.gui_logic.pi_v_gain_lineEdit:
                self.gui_logic.serial_handler.pi_v_gain_lineEdit_fn()
                return True
            
        if event.type() == QEvent.KeyPress and event.key() in (Qt.Key_Return, Qt.Key_Enter):
            if source == self.gui_logic.waveshp_gain_lineEdit:
                self.gui_logic.serial_handler.waveshp_gain_lineEdit_fn()
                return True
            
        if event.type() == QEvent.KeyPress and event.key() in (Qt.Key_Return, Qt.Key_Enter):
            if source == self.gui_logic.Mode_comboBox:
                self.gui_logic.serial_handler.Mode_comboBox_fn()
                return True
        



            # if source == self.gui_logic.function_comboBox:
            #     self.gui_logic.serial_handler.function_comboBox_fn()
            #     return True
            
            # if source == self.gui_logic.calib_point_LineEdit or source == self.gui_logic.calib_comboBox:
            #     self.gui_logic.deviceSettParams.calibration_fn()
            #     return True

            # if source == self.gui_logic.sysCtrl_on_p:
            #     self.gui_logic.serial_handler.on_button_click()
            #     return True

            # if source == self.gui_logic.startaddr_lineEdit or source == self.gui_logic.endaddr_lineEdit:
            #     self.gui_logic.excel_handler.load_excel(self.sheet_name)
            #     return True

            # if source == self.gui_logic.alpha_Input_LineEdit:
            #     try:
            #         self.gui_logic.deviceSettParams.alfa_set_val_fn()
            #     except ValueError:
            #         QMessageBox.warning(self, "Invalid Input", "Please enter a valid number")
            #     return True

            # if source == self.gui_logic.settingPara_combobox:
            #     self.gui_logic.excel_handler.settingPara_combobox_fn()
            #     return True
            
            # if source == self.gui_logic.param_text_lineEdit:
            #     self.gui_logic.deviceSettParams.XPulse_Mode_fn()
            #     return True

            # if hasattr(self, 'current_edit_cell') and self.current_edit_cell and not self.gui_logic.lockTable_pb.isChecked():
            #     row, col = self.current_edit_cell
            #     if col == 2:
            #         self.gui_logic.excel_handler.handle_cell_edit(row, col)
            #     self.current_edit_cell = None
            #     return True
        
        return super().eventFilter(source, event)

        