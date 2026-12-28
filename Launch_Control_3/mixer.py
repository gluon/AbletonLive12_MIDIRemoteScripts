
from ableton.v3.base import listenable_property
from ableton.v3.control_surface.components import MixerComponent as MixerComponentBase
from ableton.v3.control_surface.components import SendIndexControlComponent as SendIndexControlComponentBase
from .display import make_encoder_mode_text


class SendIndexControlComponent(SendIndexControlComponentBase):
    pass

    @listenable_property
    def send_name(self):
        return self._song.return_tracks[self.send_index].name if self._song.return_tracks else 'No Sends'

    def notify_num_sends(self):
        super().notify_num_sends()
        self.notify_send_name()

    def _notify_send_range(self, _):
        self.notify(self.notifications.generic, make_encoder_mode_text(self.send_name))
        self.notify_send_name()


class MixerComponent(MixerComponentBase):
    pass

    def __init__(self, *a, **k):
        super().__init__(*a, send_index_control_component_type=SendIndexControlComponent, **k)
