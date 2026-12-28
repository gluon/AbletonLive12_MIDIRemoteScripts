
from MPK_mini_IV.elements import Elements as ElementsBase
TEMPO_MESSAGE_ID = 73


class Elements(ElementsBase):
    def __init__(self, make_message=None, *a, **k):
        super().__init__(*a, make_message=make_message, **k)
        self.add_button(83, 'Pad_Bank_Button')
        self.add_button(120, 'Tempo_Request_Button')
        self.add_modified_control(control=self.loop_button, modifier=self.shift_button)
        self.add_modified_control(control=self.pad_bank_button, modifier=self.shift_button)
        self.add_sysex_element(make_message(TEMPO_MESSAGE_ID)[:(-1)], 'Tempo_Element', lambda bpm: make_message(TEMPO_MESSAGE_ID, *bpm, 0))
