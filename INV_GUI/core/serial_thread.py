# Contains only the SerialThread class
from threading import Lock
from PySide6.QtCore import QThread, Signal
# from core.gui_logic import MainِApp

#------------------------------------------------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------------------------------------------------------#
class SerialThread(QThread):
    # Changed to emit raw data instead of processed messages
    raw_data_received = Signal(str)

    def __init__(self, serial_port):
        super().__init__()
    
        self.serial_port = serial_port
        self._is_running = True
        self.lock = Lock()


    def run(self):
        """
        Continuously reads data from the open serial port in a background thread.

        This function is designed to be run in a separate thread (e.g., using QThread). It performs the following:
        - Checks if the serial port is open and has incoming data.
        - If data is available, acquires a lock to safely read it.
        - Decodes the raw byte data into a UTF-8 string (with error replacement if decoding fails).
        - Emits the decoded data using the `raw_data_received` signal for further processing.

        The loop will continue running until `self._is_running` is set to False.
        Any exceptions during reading are caught and printed, and the loop will break on error.
        """
        while self._is_running:
            if self.serial_port and self.serial_port.is_open:
                try:
                    # Check if there is incoming data waiting to be read
                    if self.serial_port.in_waiting:
                        # Safely read from the serial port (thread-safe)
                        with self.lock: # Lock is acquired here
                            raw = self.serial_port.read(self.serial_port.in_waiting)
                            data = raw.decode('utf-8', errors='replace')  # Decode bytes to string safely
                            self.raw_data_received.emit(data)  # Emit the decoded data
                        # Lock is automatically released here
                except Exception as e:
                    print(f"Serial error: {e}")  # Log any unexpected exceptions
                    break  # Exit the loop if there's a critical error


    def stop(self):
        """
        Gracefully stop the thread's execution.

        This method sets the `_is_running` flag to False, signaling the `run()` loop to exit.
        It then calls `quit()` to request the event loop of the thread (if any) to exit.

        This is a clean way to stop a QThread-based loop without abruptly killing the thread.
        """
        self._is_running = False  # Signal the run loop to stop
        self.quit()               # Exit the thread's event loop (if running)

