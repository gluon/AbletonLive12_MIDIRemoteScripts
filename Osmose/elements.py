
from ableton.v3.base import as_ascii
from ableton.v3.control_surface import ElementsBase, MapMode
from ableton.v3.control_surface.elements import adjust_string
from . import midi
MAP_MODE = MapMode.AccelTwoCompliment
CONTINUOUS_PARAMETER_SENSITIVITY = 0.5


def make_string_format_fn(max_length=20, to_lower=True):
    def inner(text):
        return tuple(as_ascii(adjust_string(text.lower() if to_lower else text, max_length).strip())) + (0,)
    return inner


class Elements(ElementsBase):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.add_button(18, 'Loop_Button')
        self.add_button(23, 'Clip_Launch_Button')
        self.add_button(26, 'Mute_Button')
        self.add_button(27, 'Solo_Button')
        self.add_button(30, 'Capture_Button')
        self.add_button(31, 'Undo_Button')
        self.add_button(32, 'Redo_Button')
        self.add_button(33, 'Quantize_Button')
        self.add_button(35, 'Tap_Tempo_Button')
        self.add_button(36, 'Record_Button')
        self.add_button(37, 'Play_Button')
        self.add_button(38, 'Stop_Button')
        self.add_button(39, 'Metronome_Button')
        self.add_button(40, 'Device_Fold_Button')
        self.add_button(50, 'Add_Marker_Button')
        self.add_encoder(16, 'Position_Encoder')
        self.add_encoder(17, 'Cue_Encoder')
        self.add_encoder(19, 'Loop_Length_Encoder')
        self.add_encoder(20, 'Loop_Start_Encoder')
        self.add_encoder(21, 'Track_Encoder')
        self.add_encoder(22, 'Scene_Encoder')
        self.add_encoder(24, 'Volume_Encoder')
        self.add_encoder(25, 'Pan_Encoder')
        self.add_encoder(28, 'Send_A_Encoder')
        self.add_encoder(29, 'Send_B_Encoder')
        self.add_encoder(34, 'Tempo_Encoder')
        self.add_encoder(52, 'Device_Navigation_Encoder')
        super().add_encoder(51, 'Master_Volume_Encoder')
        self.add_encoder_matrix([range(41, 49)], 'Device_Encoders', map_mode=MAP_MODE, is_feedback_enabled=True, feedback_delay=(-1))
        self.add_display_line(midi.TEMPO_DISPLAY_ID, 'Tempo_Display')
        self.add_display_line(midi.TRACK_NAME_DISPLAY_ID, 'Track_Name_Display')
        self.add_display_line(midi.TRACK_VOLUME_DISPLAY_ID, 'Track_Volume_Display')
        self.add_display_line(midi.TRACK_PAN_DISPLAY_ID, 'Track_Pan_Display', to_lower=False)
        self.add_display_line(midi.TRACK_SEND_A_DISPLAY_ID, 'Track_Send_A_Display')
        self.add_display_line(midi.TRACK_SEND_B_DISPLAY_ID, 'Track_Send_B_Display')
        self.add_display_line(midi.DEVICE_NAME_DISPLAY_ID, 'Device_Name_Display')
        self.add_parameter_display_lines(midi.DEVICE_PARAMETER_NAME_DISPLAY_ID, 'Name')
        self.add_parameter_display_lines(midi.DEVICE_PARAMETER_VALUE_DISPLAY_ID, 'Value')

    def add_display_line(self, identifier, name, to_lower=True):
        self.add_sysex_display_line(midi.make_message(identifier)[:(-2)], name, send_message_generator=lambda text: midi.make_message(identifier, *text), formatting_fn=make_string_format_fn(to_lower=to_lower))

    def add_parameter_display_lines(self, identifier, header):
        def make_message(identifier, parameter_index):
            return lambda text: midi.make_message(identifier, 0, parameter_index, len(text), *text)
        for i in range(8):
            self.add_sysex_display_line(midi.make_message(identifier, 0, 0, i)[:(-1)], 'Device_Parameter_{}_Display_{}'.format(header, i), send_message_generator=make_message(identifier, i), formatting_fn=make_string_format_fn(15))

    def add_button(self, identifier, name, *a, **k):
        super().add_button(identifier, name, *a, is_momentary=False, **k)

    def add_encoder(self, identifier, name, *a, **k):
        super().add_encoder(identifier, name, *a, map_mode=MAP_MODE, mapping_sensitivity=CONTINUOUS_PARAMETER_SENSITIVITY, **k)
