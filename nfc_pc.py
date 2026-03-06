import time

class NFCReader:
    def __init__(self, cs_pin="D5"):
        """
        Mock initialization that mimics the PN532 setup.
        """
        self.cs_pin = cs_pin
        print(f"--- [MOCK] PN532 Initialized on pin {self.cs_pin} ---")
        # Mimic the firmware version tuple: (ic, ver, rev, support)
        self.firmware_version = (0x32, 2, 6, 0x07) 
        print(f"Mock Firmware: {self.firmware_version[1]}.{self.firmware_version[2]}")

    def read_uid(self, timeout=0.5):
        """
        Mimics the real library by returning a bytearray or None.
        Enter a hex string (e.g., '045fab') to simulate a card.
        """
        # Brief sleep to prevent 100% CPU usage during "polling"
        time.sleep(0.1)
        
        raw_input = input("\n[MOCK SCAN] Enter Hex (e.g. 01020304) or press Enter to skip: ").strip()
        
        if not raw_input:
            return None

        try:
            # Convert the hex string into a real bytearray (matches the PN532 output)
            # This allows you to test code like: [hex(i) for i in uid]
            return bytearray.fromhex(raw_input)
        except ValueError:
            print("Error: Please enter a valid hex string (even number of characters, 0-9, A-F).")
            return None

    def listen(self):
        """
        Looping logic identical to the production version.
        """
        print("Mock Listener Active. Waiting for 'card' input...")
        try:
            while True:
                uid = self.read_uid()
                if uid:
                    # This formatting mimics how you'd display it on a Pi
                    uid_hex = ":".join([hex(i) for i in uid])
                    print(f"Found card with UID: {uid_hex}")
                    print(f"Raw Type: {type(uid)}") # Should be <class 'bytearray'>
        except KeyboardInterrupt:
            print("\nStopping Mock Reader.")

# --- Test Execution ---
if __name__ == "__main__":
    reader = NFCReader()
    reader.listen()