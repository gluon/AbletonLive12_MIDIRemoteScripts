
from ableton.v3.control_surface import MIDI_NOTE_TYPE, ElementsBase


class Elements(ElementsBase):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.add_button(115, 'Prev_Button')
        self.add_button(116, 'Next_Button')
        self.add_button(117, 'Stop_Button')
        self.add_button(118, 'Play_Button')
        self.add_button(119, 'Record_Button')
        self.add_button_matrix([range(36, 52)], 'Pads', channels=9, msg_type=MIDI_NOTE_TYPE)
        self.add_encoder_matrix([range(70, 78)], 'Encoders')
