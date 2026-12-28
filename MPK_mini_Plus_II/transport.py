
from ableton.v3.base import as_ascii
from ableton.v3.control_surface.components import TransportComponent as TransportComponentBase
from ableton.v3.control_surface.controls import ButtonControl, SendValueControl


class TransportComponent(TransportComponentBase):
    pass
    tempo_request_button = ButtonControl(color=None)
    tempo_control = SendValueControl()

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._display_tempo()

    @tempo_request_button.pressed
    def tempo_request_button(self, _):
        self._display_tempo()

    def _display_tempo(self):
        tempo_string = as_ascii('{:.2f}'.format(self.song.tempo))
        if self.tempo_control.value == tempo_string:
            self.tempo_control.update()
        else:
            self.tempo_control.value = tempo_string
