
from ableton.v3.control_surface import DeviceProvider as DeviceProviderBase
from ableton.v3.live import is_instrument_rack, liveobj_valid
from .audio_clip import AudioClip


class DeviceProvider(DeviceProviderBase):
    pass

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.device_selection_follows_track_selection = False

    @staticmethod
    def can_skip_over_device_rack(device):
        return device.can_have_drum_pads or is_instrument_rack(device)

    def _appoint_device_from_song(self):
        device = self._device_to_appoint(self.song.appointed_device)
        if liveobj_valid(device) or not isinstance(self.device, AudioClip):
            self.device = device
