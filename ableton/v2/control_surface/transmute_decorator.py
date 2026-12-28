
from . import LiveObjectDecorator


class TransmuteDeviceDecorator(LiveObjectDecorator):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._additional_parameters = self._create_parameters()
        self.register_disconnectables(self._additional_parameters)

    @property
    def parameters(self):
        return tuple(self._live_object.parameters) + self._additional_parameters

    def _create_parameters(self):
        return (self._add_non_automatable_enum_parameter(name='Hz/Note Mode', list='frequency_dial_mode_list', index='frequency_dial_mode'), self._add_non_automatable_enum_parameter(name='Pitch Mode', list='pitch_mode_list', index='pitch_mode'))
