import json
try:
    import board
    # If this works, we are likely on a Pi
    from nfc_rpi import NFCReader 
except ModuleNotFoundError:
    # If 'board' fails, we are on a laptop
    from nfc_pc import NFCReader

class Learner:
    def __init__(self,target_file:str) -> None:
        self.file = target_file
        try:
            with open(self.file,'r') as f:
                self.data = json.load(f)
        except FileNotFoundError as e:
            print(f"[ERROR]: Cannot find target file {self.file}!\nException details: {e}")
        self.reader = NFCReader()
    def nfc_get_uid(self):
        print("Scan card now... ")
        uid = self.reader.read_uid()
        if uid is None:
            return 1
        uid = str(int.from_bytes(uid,byteorder='big'))
        self.curr_nfc_data = self.data.get(uid)
        self.curr_nfc_id = uid
        if not self.curr_nfc_data is None:
            res = input("This tag in already in the database! Continue? y/n (Default is yes): ")
            if res.lower() == 'n':
                return 1
        else:
            self.curr_nfc_data = {}
        return 0
    def save_data(self):
        name = input("what is the students name? ")
        self.curr_nfc_data["name"] = name
        new_file = "BLANK"
        self.curr_nfc_data["files"] = []
        while True:
            new_file = input("enter a file, leave input blank to end: ")
            if new_file == "":
                break
            self.curr_nfc_data["files"].append(new_file)
        url = input("does the student have a website? ")
        if url != "":
            self.curr_nfc_data["url"] = url
        self.data[self.curr_nfc_id] = self.curr_nfc_data
        with open(self.file,'w') as f:
            json.dump(self.data,f,indent=4,)
    def run(self):
        try:
            while True:
                if self.nfc_get_uid() == 1:
                    continue
                self.save_data()
        except KeyboardInterrupt:
            print()
            return
        
if __name__ == "__main__":
    learner = Learner("data.json")
    learner.run()
