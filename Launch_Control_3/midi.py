
from ableton.v3.control_surface.midi import SYSEX_END, SYSEX_START
SYSEX_HEADER = (SYSEX_START, 0, 32, 41, 2, 22)


def make_connection_message(connect=True):
    return SYSEX_HEADER + (2, 127 if connect else 0, SYSEX_END)
