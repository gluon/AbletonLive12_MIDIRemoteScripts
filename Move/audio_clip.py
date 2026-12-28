
from ableton.v3.base import EventObject, depends, listenable_property, listens
from ableton.v3.control_surface import IntegerParameter, WrappingParameter
from ableton.v3.live import liveobj_valid


def is_audio_clip(clip):
    return liveobj_valid(clip) and clip.is_audio_clip


class AudioClip(EventObject):
    pass
    name = listenable_property.managed('No Clip')

    @depends(target_track=None)
    def __init__(self, target_track=None, *a, **k):
        super().__init__(*a, **k)
        self._parameters = []
        self._target_track = target_track
        self.__on_clip_changed.subject = self._target_track
        self.__on_clip_changed()

    @property
    def can_have_chains(self):
        return False

    @property
    def class_name(self):
        return 'AudioClip'

    @property
    def canonical_parent(self):
        return self._target_track.target_track

    @listenable_property
    def parameters(self):
        return self._parameters

    @listens('target_clip')
    def __on_clip_changed(self):
        self._disconnect_parameters()
        clip = self._target_track.target_clip
        if is_audio_clip(clip):
            self._parameters = self._create_parameters(clip)
            self.__on_clip_name_changed.subject = clip
        self.notify_parameters()
        self.__on_clip_name_changed()

    def _create_parameters(self, clip):
        return self.register_disconnectables([
            WrappingParameter(name='Device On', parent=self, property_host=clip, source_property='muted', to_property_value=lambda x, _: bool(x), display_value_conversion=lambda x: 'Off' if x else 'On'),
            IntegerParameter(name='Transpose', parent=self, integer_value_host=clip, integer_value_property_name='pitch_coarse', min_value=-48, max_value=48, display_value_conversion='{} st'.format),
            WrappingParameter(name='Gain', parent=self, property_host=clip, source_property='gain', display_value_conversion=lambda _: clip.gain_display_string),
            IntegerParameter(name='Detune', parent=self, integer_value_host=clip, integer_value_property_name='pitch_fine', min_value=-49, max_value=49, display_value_conversion=lambda x: '{} ct'.format(int(x)))])

    def _disconnect_parameters(self):
        for parameter in self._parameters:
            self.disconnect_disconnectable(parameter)
        self._parameters = []

    @listens('name')
    def __on_clip_name_changed(self):
        self.name = self._target_track.target_clip.name or 'Untitled Clip' if is_audio_clip(self._target_track.target_clip) else 'No Clip'
