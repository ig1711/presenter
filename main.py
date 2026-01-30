from server import Server
from device import Device

device = Device()

def keypress(key):
    if key not in [-2, -1, 0, 1, 2]: return
    device.press(key)

server = Server(keypress)

def main():
    server.run()

if __name__ == "__main__":
    main()
