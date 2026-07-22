#------------------------------------------------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------------------------------------------------------#
#-------------------------------------------------- Table Handle Functions ----------------------------------------------------#
#------------------------------------------------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------------------------------------------------------#
import os
import sys
import pandas as pd
from PySide6.QtCore import QThread, Signal,Qt,QEvent,QTimer,QSettings
from openpyxl import load_workbook
import csv
from PySide6.QtGui import  QGuiApplication, QFont, QFontInfo
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMessageBox,QTableWidget,QTableWidgetItem,QMessageBox
,QButtonGroup)
from core.ui_elements import UIElements



class ExcelHandler:
    def __init__(self, ui_elements: UIElements, guilogic = None):
        super().__init__()
        print("ExcelHandler initialized")
        self.ui = ui_elements  # Store reference to main UI
        self.gui_logic = guilogic

        toop = self.gui_logic.table_loaded
        print(f"table_loaded in Excel_handler is {toop}")

        self.sheet_name = "settpars"  # Default sheet name
        self.edit_in_progress = False  # Track if an edit is in progress
   
        self.Table_Handle()
        

    def settingPara_combobox_fn(self):
        index = self.ui.settingPara_combobox.currentIndex()
        #print(index)
        if index == 0:
            self.gui_logic.deviceSettParams.Order_receive_ParamSett_from_Rect()
        elif index == 1:
            self.gui_logic.deviceSettParams.Send_all_SettingParameters_To_Rectifier(70)
        elif index == 2:
            self.gui_logic.deviceSettParams.Order_receive_Calibration_from_Rect()
        elif index == 3:
            self.gui_logic.deviceSettParams.Send_all_Calibration_To_Rectifier()
        elif index == 5:
            self.export_current_table_to_csv()
        elif index == 6:
            if self.sheet_name == "settpars":
                self.Load_csv_file()
            else:
                QMessageBox.critical(self.guilogic, "Error", "choose The settpars Table !!")
        elif index == 7:
            if self.sheet_name == "calibration":
                self.Load_csv_file()
            else:
                QMessageBox.critical(self.guilogic, "Error", "choose The calibration Table !!")
        elif index == 8:
            if self.sheet_name == "warning":
                self.Load_csv_file()
            else:
                QMessageBox.critical(self.guilogic, "Error", "choose The warning Table !!")
        elif index == 9:
            if self.sheet_name == "flagmode":
                self.Load_csv_file()
            else:
                QMessageBox.critical(self.guilogic, "Error", "choose The flagmode Table !!")

    def ParamSettings_changed(self):
        index = self.ui.settingPara_combobox.currentIndex()
        match index:
            case 0:
                self.ui.table_comboBox.setCurrentIndex(1)
                self.sheet_name="settpars"
            case 1:
                self.ui.table_comboBox.setCurrentIndex(1)
                self.sheet_name="settpars"
            case 2:
                self.ui.table_comboBox.setCurrentIndex(2)
                self.sheet_name="calibration"
            case 3:
                self.ui.table_comboBox.setCurrentIndex(2)
                self.sheet_name="calibration"
            case 4:
                self.ui.table_comboBox.setCurrentIndex(3)
                self.sheet_name="flagmode"
            case 6:
                self.ui.table_comboBox.setCurrentIndex(1)
                self.sheet_name="settpars"
            case 7:
                self.ui.table_comboBox.setCurrentIndex(2)
                self.sheet_name="calibration"
            case 8:
                self.ui.table_comboBox.setCurrentIndex(0)
                self.sheet_name="warning"
            case 9:
                self.ui.table_comboBox.setCurrentIndex(3)
                self.sheet_name="flagmode"
        return index

    def TableSettings_changes(self):
        index = self.ui.table_comboBox.currentIndex()
        currentRow = self.ui.table.currentRow()
        match index:
            case 0:
                self.sheet_name="warning"
            case 1:
                self.sheet_name="settpars"
            case 2:
                self.sheet_name="calibration"
            case 3:
                self.sheet_name="flagmode"
            # case 4:
            #     self.sheet_name="flagswitch"
        self.load_excel(self.sheet_name)
        return self.sheet_name

    def Table_Handle(self):
        # Existing connections
        self.ui.settingPara_combobox.currentIndexChanged.connect(self.ParamSettings_changed)
        self.ui.table_comboBox.currentIndexChanged.connect(self.TableSettings_changes)
        self.ui.refreshTable_pb.clicked.connect(lambda: self.refresh_fn(self.sheet_name))

        # Connect signals
        self.ui.table.cellChanged.connect(self.handle_cell_changed)  # New connection
        
        # Initialize table
        self.sheet_name = "settpars"  
        self.ui.table_comboBox.setCurrentIndex(1)
        #Table layout
        base_width = 102
        self.ui.table.setColumnWidth(0, base_width)
        self.ui.table.setColumnWidth(1, 205)  # 2x width
        self.ui.table.setColumnWidth(2, base_width)
        self.ui.table.setColumnWidth(3, base_width)
        for row in range(self.ui.table.rowCount()):
            self.ui.table.setRowHeight(row, 40)  # or 60 if you want more space


        #self.load_excel(self.sheet_name)
        self.ui.lockTable_pb.setChecked(True)
        self.ui.table.setEditTriggers( QTableWidget.NoEditTriggers)

        self.toggle_table_editing()
        
        # Set edit triggers - double click OR selected click
        #self.ui.table.setEditTriggers(QTableWidget.DoubleClicked | QTableWidget.SelectedClicked)
        self.ui.lockTable_pb.toggled.connect(self.toggle_table_editing)

        # Track edit state
        self.current_edit_cell = None

    def handle_cell_changed(self, row, column):
        if self.ui.lockTable_pb.isChecked():
            return
        item = self.ui.table.item(row, column)
        if item is None:
            print("No item in this cell.")
            self.ui.statusBar.showMessage("No item in this cell.")

            return

        new_value = item.text()
        addr_item = self.ui.table.item(row, 0)
        addr = addr_item.text() if addr_item else "?"

        print(f"Changed cell at row={row}, col={column}, new_value={new_value}, addr={addr}")
        self.ui.statusBar.showMessage(f"Changed cell at row={row}, col={column}, new_value={new_value}, addr={addr}")


            # Calibration Sheet
        if self.sheet_name == "calibration":
            if column in (2, 3):
                print(f"Calibration edit: addr={addr}, col={column}, value={new_value}")
                self.ui.statusBar.showMessage(f"Calibration edit: addr={addr}, col={column}, value={new_value}")              
                self.save_cell_to_excel(row, column, "calibration")
                self.gui_logic.deviceSettParams.Send_all_Calibration_To_Rectifier()
            return

        # settpars Sheet
        if self.sheet_name == "settpars" and column == 2:
            print("Edit in settpars")
            self.save_cell_to_excel(row, column, "settpars")
            self.handle_cell_edit(row, column)
            return

        # flagmode Sheet
        if self.sheet_name == "flagmode" and column == 2:
            print("Edit in flagmode")
            self.save_cell_to_excel(row, column, "flagmode")
            self.handle_cell_edit(row, column)
            return

        # warning Sheet
        if self.sheet_name == "warning" and column == 2:
            print("Edit in warning")
            self.save_cell_to_excel(row, column, "warning")
            self.handle_cell_edit(row, column)
            return

    def handle_cell_edit(self, row, column):
        if self.edit_in_progress:
            print("edit_in_progress ------------> false")
            return
        print("edit_in_progress ------------> True")


        self.edit_in_progress = True

        if not self.ui.lockTable_pb.isChecked():
            sheetname = self.sheet_name
            index = self.ui.settingPara_combobox.currentIndex()

            if sheetname == "settpars" and column == 2:
                item = self.ui.table.item(row, column)
                if item:
                    try:
                        value = int(item.text())

                        # ✅ Get correct address from column 0 of the row
                        addr = int(self.df.iloc[row, 0])
                        self.gui_logic.deviceSettParams.Send_SettingParameters_To_Rectifier(addr, 1, value)
                    except ValueError:
                        print("Invalid number entered")

            if sheetname == "flagmode" and column == 2:
                flag = 0
                for x in range(13):
                    item = self.ui.table.item(x, 2)
                    if item is not None:
                        try:
                            value = int(item.text())
                        except ValueError:
                            value = 0
                        flag += value * (1 << x)
                if flag is not None:
                    try:
                        self.gui_logic.deviceSettParams.Send_SettingParameters_To_Rectifier(17, 1, flag)
                        print("send flag")
                    except ValueError:
                        print("Invalid Flag entered")

            # if sheetname == "calibration" and column in (2, 3):
            #     # ✅ New: editing calibration data in column 2 or 3
            #     try:
            #         value = int(self.ui.table.item(row, column).text())
            #         col_name = self.df.columns[column]
            #         self.df.at[row, col_name] = value

            #         addr = int(self.df.iloc[row, 0])
            #         index_in_full = self.full_df[self.full_df.iloc[:, 0] == addr].index[0]
            #         self.full_df.at[index_in_full, col_name] = value

            #         # Save to Excel
            #         wb = load_workbook(self.excel_path)
            #         ws = wb["calibration"]
            #         excel_row = addr + 2
            #         excel_col = column + 1
            #         ws.cell(row=excel_row, column=excel_col).value = value
            #         wb.save(self.excel_path)

            #         print(f"Saved calibration value {value} to addr {addr} col {column}")
            #         self.Send_all_Calibration_To_Rectifier()

                # except Exception as e:
                #     print(f"Error editing calibration cell: {e}")

        self.edit_in_progress = False

    def load_excel(self, Sheet_name):
        try:
            self.ui.table.blockSignals(True)
            
            file_path = self.get_excel_path()
            self.excel_path = file_path
            self.sheet_name = Sheet_name

            if not os.path.exists(file_path):
                QMessageBox.critical(self.guilogic, "Excel Error", f"File not found:\n{file_path}", QMessageBox.Ok)
                return

            self.full_df = pd.read_excel(file_path, sheet_name=Sheet_name, engine="openpyxl")

            start_text = self.ui.startaddr_lineEdit.text().strip()
            end_text = self.ui.endaddr_lineEdit.text().strip()

            if start_text and end_text:
                try:
                    if not start_text.isdigit() or not end_text.isdigit():
                        raise ValueError("Start/End address must be whole numbers.")

                    start_row = int(start_text)
                    end_row = int(end_text)

                    if start_row < 0 or end_row >= len(self.full_df) or start_row > end_row:
                        raise ValueError("Invalid address range. Check bounds.")

                    self.df = self.full_df[
                        (self.full_df.iloc[:, 0] >= start_row) & 
                        (self.full_df.iloc[:, 0] <= end_row)
                    ].copy()
                except ValueError as e:
                    QMessageBox.critical(self.guilogic, "Invalid Input", str(e), QMessageBox.Ok)
                    print("Showing full sheet - invalid input")
                    self.df = self.full_df.copy()
            else:
                self.df = self.full_df.copy()

            self.ui.table.setRowCount(self.df.shape[0])
            self.ui.table.setColumnCount(self.df.shape[1])
            self.ui.table.setHorizontalHeaderLabels(self.df.columns.astype(str))

            font = QFont("Roboto", 12, QFont.Bold)

            for row in range(self.df.shape[0]):
                self.ui.table.setRowHeight(row, 30)
                for col in range(self.df.shape[1]):
                    cell_val = self.df.iloc[row, col]
                    if pd.isna(cell_val):
                        value = ""
                    elif pd.api.types.is_numeric_dtype(type(cell_val)):
                        value = str(int(cell_val))
                    else:
                        value = str(cell_val)

                    item = QTableWidgetItem(value)
                    item.setTextAlignment(Qt.AlignCenter)
                    item.setFont(font)

                    if col in (0, 1):
                        item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                    self.ui.table.setItem(row, col, item)

            # Column resizing: column 1 (index 1) gets double width
            total_width = self.ui.table.viewport().width() - 2
            num_cols = self.df.shape[1]
            if num_cols > 0:
                unit_width = total_width // (num_cols + 1)  # +1 to make room for double-width column
                for col in range(num_cols):
                    width = unit_width * 2 if col == 1 else unit_width
                    self.ui.table.setColumnWidth(col, width)
            # Resize the table columns too
            self.adjust_table_column_widths()
        except Exception as e:
            QMessageBox.critical(self.guilogic, "Error", f"Failed to load Excel:\n{e}", QMessageBox.Ok)
            print(f"Error loading Excel file: {e}")
        finally:
            self.ui.table.blockSignals(False)

    def refresh_fn(self, Sheet_name):
        try:
            self.ui.startaddr_lineEdit.clear()
            self.ui.endaddr_lineEdit.clear()
            self.ui.table.blockSignals(True)

            file_path = self.get_excel_path()
            self.excel_path = file_path
            self.sheet_name = Sheet_name

            if not os.path.exists(file_path):
                print(f"Error: File not found at {file_path}")
                return

            self.df = pd.read_excel(file_path, sheet_name=Sheet_name, engine="openpyxl")

            self.ui.table.setRowCount(self.df.shape[0])
            self.ui.table.setColumnCount(self.df.shape[1])
            self.ui.table.setHorizontalHeaderLabels(self.df.columns.astype(str))

            font = QFont("Roboto", 12, QFont.Bold)

            for row in range(self.df.shape[0]):
                self.ui.table.setRowHeight(row, 50)
                for col in range(self.df.shape[1]):
                    cell_val = self.df.iloc[row, col]

                    if pd.isna(cell_val):
                        value = ""
                    elif pd.api.types.is_numeric_dtype(type(cell_val)):
                        value = str(int(cell_val))
                    else:
                        value = str(cell_val)

                    item = QTableWidgetItem(value)
                    item.setTextAlignment(Qt.AlignCenter)
                    item.setFont(font)

                    if col in (0, 1):
                        item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                    self.ui.table.setItem(row, col, item)
            

            # Resize the table columns too
            self.adjust_table_column_widths()
        except Exception as e:
            print(f"Error loading Excel file: {e}")
        finally:
            self.ui.table.blockSignals(False)

# ---------------- Excel File Path Utility ---------------- #

    def get_excel_path(self, filename="sigma.xlsx"):
        """
        Try to find 'sigma.xlsx' in these locations:
        1. Next to the .exe (if frozen by PyInstaller)
        2. Next to the current .py script
        3. Inside a resource folder (PyInstaller _MEIPASS)
        4. Current working directory (fallback)

        Returns:
            str: Full path to the found sigma.xlsx file

        Raises:
            FileNotFoundError: If the file is not found in any known location
        """

        if getattr(sys, 'frozen', False):
            exe_dir = os.path.dirname(sys.executable)
            frozen_path = os.path.join(exe_dir, filename)
            if os.path.exists(frozen_path):
                return frozen_path
            return os.path.join(sys._MEIPASS, filename)
        else:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            script_path = os.path.join(script_dir, filename)
            if os.path.exists(script_path):
                return script_path

        cwd_path = os.path.join(os.getcwd(), filename)
        if os.path.exists(cwd_path):
            return cwd_path

        raise FileNotFoundError(f"Could not find '{filename}' in known locations.")
# --------------------------------------------------------- #

    def Load_csv_file(self):
        """Open a file dialog to select and load a CSV file into the table"""
        from PySide6.QtWidgets import QFileDialog
        
        # Get current sheet type
        current_sheet = self.sheet_name

        # Open file dialog to select CSV
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select CSV File",
            "",
            "CSV Files (*.csv);;All Files (*)"
        )

        if not file_path:
            return

        try:
            # Verify the user wants to proceed
            reply = QMessageBox.question(
                self,
                "Confirm Overwrite",
                f"This will overwrite data in the {current_sheet} sheet. Continue?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            
            if reply != QMessageBox.StandardButton.Yes:
                return
        
            if file_path:
                try:
                    # Verify CSV structure matches current sheet
                    csv_df = pd.read_csv(file_path)
                    excel_df = pd.read_excel(self.excel_path, sheet_name=current_sheet)
                    
                    # Check if columns match (excluding possible value columns)
                    if not set(csv_df.columns).issubset(set(excel_df.columns)):
                        QMessageBox.warning(
                            self,
                            "Structure Mismatch",
                            "CSV columns don't match current sheet structure",
                            QMessageBox.StandardButton.Ok
                        )
                        return
                    # Load into Excel
                    self.import_csv_to_excel(file_path, current_sheet)
                        # Refresh table view
                    self.load_excel(current_sheet)
                    self.ui.statusBar.showMessage(f"CSV loaded into {current_sheet}")
                except Exception as e:
                    QMessageBox.critical(self.guilogic, "Error", f"Failed to load CSV:\n{e}")
                    print(f"Error loading CSV: {e}")
        
        except Exception as e:
            QMessageBox.critical(self.guilogic, "Error", f"Failed to load CSV:\n{e}")
            print(f"Error loading CSV: {e}")

    def import_csv_to_excel_1(self, csv_path):
        """Import CSV data into the current Excel sheet"""
        try:
            # Read CSV
            csv_df = pd.read_csv(csv_path)
            
            # Load current Excel sheet
            wb = load_workbook(self.excel_path)
            ws = wb[self.sheet_name]
            
            # Clear existing data (keep headers)
            for row in ws.iter_rows(min_row=2):
                for cell in row:
                    cell.value = None
                    
            # Write CSV data to Excel
            for r_idx, row in csv_df.iterrows():
                for c_idx, value in enumerate(row):
                    ws.cell(row=r_idx+2, column=c_idx+1, value=value)
                    
            wb.save(self.excel_path)
            print(f"Imported CSV data to Excel sheet: {self.sheet_name}")
            self.ui.statusBar.showMessage(f"Imported CSV data to Excel sheet: {self.sheet_name}")

            
        except Exception as e:
            raise Exception(f"Excel import failed: {str(e)}")

    def import_csv_to_excel(self, csv_path, target_sheet):
        """Import CSV data into specific Excel sheet while preserving structure"""
        try:
            # Read CSV and Excel data
            csv_df = pd.read_csv(csv_path)
            excel_df = pd.read_excel(self.excel_path, sheet_name=target_sheet)
            
            # Create mapping between CSV and Excel columns
            col_map = {}
            for csv_col in csv_df.columns:
                if csv_col in excel_df.columns:
                    col_map[csv_col] = csv_col
                # Allow partial matches for flexibility (e.g., "RMS" vs "RMS Value")
                else:
                    for excel_col in excel_df.columns:
                        if csv_col.lower() in excel_col.lower():
                            col_map[csv_col] = excel_col
                            break
            
            # Verify we found at least one matching column
            if not col_map:
                raise ValueError("No matching columns found between CSV and Excel")
            
            # Load workbook
            wb = load_workbook(self.excel_path)
            ws = wb[target_sheet]
            
            # Determine protected columns (address/name columns)
            protected_cols = 2  # Typically first 2 columns (address and name)
            if target_sheet == "calibration":
                protected_cols = 2  # For calibration: address (0), name (1)
            
            # Clear only the value columns (skip protected columns)
            for row in ws.iter_rows(min_row=2):  # Skip header
                for cell in row[protected_cols:]:  # Only clear value columns
                    cell.value = None
                    
            # Write CSV data to Excel using mapping
            for r_idx, row in csv_df.iterrows():
                excel_row = r_idx + 2  # Excel rows start at 1, +1 for header
                
                for csv_col, excel_col in col_map.items():
                    try:
                        excel_col_idx = excel_df.columns.get_loc(excel_col) + 1
                        # Only write to value columns (skip protected)
                        if excel_col_idx > protected_cols:
                            ws.cell(row=excel_row, column=excel_col_idx, value=row[csv_col])
                    except KeyError:
                        continue  # Skip if column not found
                    
            wb.save(self.excel_path)
            print(f"Imported CSV data to {target_sheet} sheet")
            
            # Auto-refresh the table view
            self.load_excel(target_sheet)
            
        except Exception as e:
            raise Exception(f"Excel import failed: {str(e)}")

    def save_cell_to_excel(self, row, column,sheetname):
        try:
            item = self.ui.table.item(row, column)
            if item is None:
                return  # Nothing to save

            new_value = item.text()
            col_name = self.df.columns[column]

            # If Value column (usually index 2), validate numeric input
            if column == 2:
                try:
                    num_value = int((new_value))  # Always cast to int
                    new_value = num_value
                    print(f"item entered : {new_value}" )

                
                except ValueError:
                    QMessageBox.critical(self.guilogic, "Invalid Input", "Only Integer numbers are allowed.", QMessageBox.Ok)
                    self.ui.table.blockSignals(True)
                    old_value = str(int(self.df.at[row, col_name]))
                    item.setText(old_value)
                    self.ui.table.blockSignals(False)
                    return
            else:
                original_dtype = self.df[col_name].dtype
                if pd.api.types.is_numeric_dtype(original_dtype):
                    try:
                        new_value = float(new_value)
                    except ValueError:
                        print(f"Warning: could not convert '{new_value}' to float; leaving as string.")

            # Update the DataFrame
            self.df.at[row, col_name] = new_value

            # Load Excel file
            wb = load_workbook(self.excel_path)
            ws = wb[sheetname]

            # ✅ Get ADDR value from column 0 of current row
            addr_value = self.df.iloc[row, 0]
            if not isinstance(addr_value, int):
                addr_value = int(float(addr_value))  # Ensure it's numeric and int

            excel_row = int(addr_value) + 2  # 1 for header, 1 for 0-index shift
            excel_col = column + 1

            ws.cell(row=excel_row, column=excel_col).value = new_value
            wb.save(self.excel_path)

            self.ui.statusBar.showMessage(f"Saving to Excel: sheet={sheetname}, row={row}, column={column}, value={new_value}")              
            print(f"Saving to Excel: sheet={sheetname}, row={row}, column={column}, value={new_value}")

            #print(f"Saved '{new_value}' to Excel cell ({excel_row}, {excel_col}) using ADDR {addr_value}.")
        except Exception as e:
            print(f"Error updating Excel file: {e}")

   
    def read_val_from_excell(self, Sheet_name, rows, columns):
        """Read value from Excel with proper error handling"""
        try:
            wb = load_workbook("sigma.xlsx")
            ws = wb[Sheet_name]
            
            # Convert to Excel coordinates (+2 for row, +1 for column)
            excel_row = rows + 2
            excel_col = columns + 1
            
            value = ws.cell(row=excel_row, column=excel_col).value
            
            # Ensure value is numeric (handle None/empty cases)
            if value is None:
                print(f"Warning: Empty cell at ({rows}, {columns})")
                return 0  # Default value or raise exception
            
            # Convert to float then int if needed
            try:
                num_value = int(value)
                if num_value.is_integer():
                    num_value = int(num_value)
                return num_value
            except ValueError:
                print(f"Warning: Non-numeric value at ({rows}, {columns}): {value}")
                return 0
                
        except Exception as e:
            print(f"Error reading Excel: {e}")
            return 0

    def toggle_table_editing(self):
        """Toggle table edit mode using the Designer-created button"""
        is_locked = self.ui.lockTable_pb.isChecked()  # Get current state from toggle button
        
        # Enable or disable editing
        if is_locked:
            self.ui.table.setEditTriggers( QTableWidget.NoEditTriggers)
            self.ui.lockTable_pb.setText("Locked")
            return True           
        else:
            self.ui.table.setEditTriggers(
                QTableWidget.DoubleClicked | 
                QTableWidget.SelectedClicked)
            self.ui.lockTable_pb.setText("UnLocked")

            #self.ui.startaddr_lineEdit.clear()
            #self.ui.endaddr_lineEdit.clear()
            return False

    def adjust_table_column_widths(self):
        if hasattr(self, "df") and self.df is not None and not self.df.empty:
            total_width = self.ui.table.viewport().width() - 2
            num_cols = self.df.shape[1]

            if num_cols > 0:
                base_col_width = total_width // (num_cols + 1)  # +1 gives more width to column 2
                for col in range(num_cols):
                    if col == 1:
                        self.ui.table.setColumnWidth(col, base_col_width * 2)
                    else:
                        self.ui.table.setColumnWidth(col, base_col_width)

    def load_table_data(self):
        self.load_excel(self.sheet_name)
        self.ui.table.setVisible(True)
        self.gui_logic.table_loaded = True

    def export_current_table_to_txt(self):
        try:
            if not hasattr(self, "sheet_name"):
                print("Sheet name not defined.")
                return

            filename = f"{self.sheet_name}.txt"
            with open(filename, "w", encoding="utf-8") as f:
                row_count = self.ui.table.rowCount()
                col_count = self.ui.table.columnCount()

                # Set desired column widths
                col_widths = [8, 35, 10,10]  # Adjust as needed (Address, Name, Value)

                # Write header with alignment
                headers = [self.ui.table.horizontalHeaderItem(i).text() for i in range(col_count)]
                aligned_header = "".join(f"{headers[i]:<{col_widths[i]}}" for i in range(col_count))
                f.write(aligned_header + "\n")
                f.write("-" * sum(col_widths) + "\n")

                # Write each row aligned
                for row in range(row_count):
                    row_data = []
                    for col in range(col_count):
                        item = self.ui.table.item(row, col)
                        text = item.text() if item else ""
                        row_data.append(f"{text:<{col_widths[col]}}")
                    f.write("".join(row_data) + "\n")

            print(f"Table exported and aligned to {filename}")
            self.ui.statusBar.showMessage(f"Exported to {filename}", 3000)
        except Exception as e:
            print(f"Export error: {e}")
            self.ui.statusBar.showMessage(f"Export error: {str(e)}", 3000)

    def export_current_table_to_csv(self):
        try:
            if not hasattr(self, "sheet_name"):
                print("Sheet name not defined.")
                return

            filename = f"{self.sheet_name}.csv"
            row_count = self.ui.table.rowCount()
            col_count = self.ui.table.columnCount()

            with open(filename, "w", newline='', encoding="utf-8") as f:
                writer = csv.writer(f)

                # Write headers
                headers = [self.ui.table.horizontalHeaderItem(i).text() for i in range(col_count)]
                writer.writerow(headers)

                # Write each row
                for row in range(row_count):
                    row_data = []
                    for col in range(col_count):
                        item = self.ui.table.item(row, col)
                        row_data.append(item.text() if item else "")
                    writer.writerow(row_data)

            print(f"CSV exported successfully to {filename}")
            self.ui.statusBar.showMessage(f"CSV exported: {filename}", 3000)
        except Exception as e:
            print(f"CSV export error: {e}")
            self.ui.statusBar.showMessage(f"CSV export error: {str(e)}", 3000)


