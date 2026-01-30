import libevdev
from libevdev import InputEvent

evs = {
    0: libevdev.EV_KEY.KEY_ESC,
    -2: libevdev.EV_KEY.KEY_HOME,
    2: libevdev.EV_KEY.KEY_END,
    -1: libevdev.EV_KEY.KEY_LEFT,
    1: libevdev.EV_KEY.KEY_RIGHT,
    3: libevdev.EV_SYN.SYN_REPORT,
}

class Device():
    def __init__(self):
        dev = libevdev.Device()
        dev.name = 'Presenter'
        dev.enable(libevdev.EV_KEY.KEY_RIGHT)
        dev.enable(libevdev.EV_KEY.KEY_LEFT)
        dev.enable(libevdev.EV_KEY.KEY_ESC)
        dev.enable(libevdev.EV_KEY.KEY_HOME)
        dev.enable(libevdev.EV_KEY.KEY_END)

        self.uinput = dev.create_uinput_device()

    def press(self, key):
        events = [InputEvent(a, b) for a, b in zip([evs[key], evs[key], evs[3]], [1, 0, 0])]
        self.uinput.send_events(events)
