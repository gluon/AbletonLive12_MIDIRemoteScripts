
from ableton.v3.base import as_ascii
from ableton.v3.control_surface.midi import SYSEX_END, SYSEX_START
SYSEX_HEADER = (SYSEX_START, 0, 33, 38, 0)
IDENTITY_RESPONSE = SYSEX_HEADER + (1, 14, 11, 79, 115, 109, 111, 115, 101)
TEMPO_DISPLAY_ID = 2
TRACK_NAME_DISPLAY_ID = 3
TRACK_VOLUME_DISPLAY_ID = 4
TRACK_PAN_DISPLAY_ID = 5
TRACK_SEND_A_DISPLAY_ID = 6
TRACK_SEND_B_DISPLAY_ID = 7
DEVICE_NAME_DISPLAY_ID = 8
DEVICE_PARAMETER_NAME_DISPLAY_ID = 9
DEVICE_PARAMETER_VALUE_DISPLAY_ID = 10


def make_message(message_id, *payload):
    return SYSEX_HEADER + (message_id, len(payload)) + payload + (SYSEX_END,)


def make_connection_message(is_connected):
    return make_message(1, 5, *as_ascii('Live'), 0, 12, int(is_connected))
