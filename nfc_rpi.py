import board
import busio
from digitalio import DigitalInOut
from adafruit_pn532.spi import PN532_SPI

class NFCReader:
    def __init__(self, cs_pin=board.D5):
        """
        Initializes the PN532 over SPI.
        :param cs_pin: The Chip Select pin (Default is D5 for the Adafruit Hat).
        """
        # Initialize SPI bus
        self.spi = busio.SPI(board.SCK, board.MOSI, board.MISO)
        self.cs_pin = DigitalInOut(cs_pin)
        
        # Initialize the PN532
        self.pn532 = PN532_SPI(self.spi, self.cs_pin, debug=False)
        
        # Get firmware version to verify connection
        ic, ver, rev, support = self.pn532.firmware_version
        print(f"Connected to PN532! Firmware: {ver}.{rev}")
        
        # Configure for MiFare/NFC cards
        self.pn532.SAM_configuration()

    def read_uid(self, timeout=0.5):
        """
        Scans for a card and returns the UID as a hex string.
        """
        uid = self.pn532.read_passive_target(timeout=timeout)
        if uid is None:
            return None
        
        # Format the byte array into a clean Hex string (e.g., "0x04:0x5f:0xab")
        return bytearray.fromhex(uid)

    def listen(self):
        """
        A blocking loop that prints UIDs as they are detected.
        """
        print("Waiting for card (Ctrl+C to stop)...")
        try:
            while True:
                uid_str = self.read_uid()
                if uid_str:
                    print(f"Card Detected! UID: {uid_str}")
        except KeyboardInterrupt:
            print("\nReader stopped.")

# --- Usage Example ---
if __name__ == "__main__":
    # If your Hat uses a different CS pin, change it here
    reader = NFCReader(cs_pin=board.D5)
    reader.listen()