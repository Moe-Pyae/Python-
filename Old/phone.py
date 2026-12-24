class Camear:
    def take_photo(self):
        print("Taking photo.")

    def video(self):
        print("Taking video.")

class Phone:

    def make_call(self):
        print("Making cally.")

    def send_message(self):
        print("Message Sent.")

class SmartPhone(Camear,Phone):
    def browse_internet(self):
        print("Browsing Internet")

smp = SmartPhone()

smp.make_call()
smp.browse_internet()
        