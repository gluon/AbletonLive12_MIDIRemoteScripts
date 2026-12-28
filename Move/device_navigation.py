
from ableton.v3.base import depends
from ableton.v3.control_surface.components import DeviceNavigationComponent as DeviceNavigationComponentBase
from ableton.v3.control_surface.components import FlattenedDeviceChain
from ableton.v3.control_surface.controls import ButtonControl
from ableton.v3.live import DetailViewController, flatten_device_chain
from .audio_clip import AudioClip


def is_audio_track(song, track):
    return track.has_audio_input and track in song.tracks


class FlattenedDeviceChainWithAudioClip(FlattenedDeviceChain):
    pass

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._audio_clip = None
        self._default_device_list = []

    @property
    def includes_audio_clip(self):
        return bool(self._default_device_list)

    @includes_audio_clip.setter
    def includes_audio_clip(self, include):
        self._default_device_list = [self._audio_clip] if include else []

    def set_audio_clip(self, clip):
        self._audio_clip = clip

    def _update_devices(self, *_):
        self.items = self._default_device_list + flatten_device_chain(self._track)
        self._update_listeners()


class DeviceNavigationComponent(DeviceNavigationComponentBase):
    pass
    scroll_encoder_touch = ButtonControl(color=None)
    mute_button = ButtonControl(color=None)

    @depends(target_track=None)
    def __init__(self, target_track=None, *a, **k):
        super().__init__(*a, item_provider=FlattenedDeviceChainWithAudioClip(), **k)
        self._target_track = target_track
        self._audio_clip = self.register_disconnectable(AudioClip())
        self._item_provider.set_audio_clip(self._audio_clip)
        self._detail_view_controller = DetailViewController(self.application, show_clip=False)
        self._show_device_chain = lambda: None
        self._update_track_selection()

    @scroll_encoder_touch.value
    def scroll_encoder_touch(self, value, _):
        if not self.mute_button.is_pressed and (self.can_scroll_down() or self.can_scroll_up()):
                if value:
                    self._detail_view_controller.show()
                else:
                    self._detail_view_controller.restore()

    def _select_device(self):
        if not self._select_audio_clip(force=self._item_provider.selected_item == self._audio_clip):
            super()._select_device()
            self._device_provider.update_device_selection()

    def _select_audio_clip(self, force=False):
        if self._item_provider.includes_audio_clip and (force or (self._item_provider.selected_item in (None, self._audio_clip) and len(self._item_provider.items) == 1)):
            self._device_provider.device = self._audio_clip
            self._item_provider.selected_item = self._audio_clip
            return True
        else:
            return False

    def _update_device_selection(self):
        super()._update_device_selection()
        self._select_audio_clip()

    def _update_track_selection(self):
        if not hasattr(self, '_audio_clip'):
            return
        else:
            self._item_provider.includes_audio_clip = is_audio_track(self.song, self._target_track.target_track)
            super()._update_track_selection()
            if not self._select_audio_clip():
                self._device_provider.update_device_selection()
