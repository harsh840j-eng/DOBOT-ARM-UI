class DobotController:
    def connect(self):
        print("Connected to Dobot")

    def disconnect(self):
        print("Disconnected")

    def home(self):
        print("Home Position")

    def move(self, x, y, z):
        print(f"Moving to X={x}, Y={y}, Z={z}")