
from ableton.v2.control_surface import DelayDeviceDecorator
from ableton.v2.control_surface import DeviceDecoratorFactory as DeviceDecoratorFactoryBase
from ableton.v2.control_surface import LiveObjectDecorator, SimplerDeviceDecorator


class DeviceDecorator(LiveObjectDecorator):
    pass

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.register_disconnectables(self.create_additional_parameters())

    def create_additional_parameters(self):
        raise NotImplementedError('Must implement this method to return tuple of additional parameters for the device')


class TransmuteDeviceDecorator(DeviceDecorator):
    pass

    def create_additional_parameters(self):
        return (self._add_non_automatable_enum_parameter(name='Hz/Note Mode', list='frequency_dial_mode_list', index='frequency_dial_mode'), self._add_non_automatable_enum_parameter(name='Pitch Mode', list='pitch_mode_list', index='pitch_mode'))


class DriftDeviceDecorator(DeviceDecorator):
    pass

    def create_additional_parameters(self):
        return (self._add_non_automatable_enum_parameter(name='Voice Mode', list='voice_mode_list', index='voice_mode_index'), self._add_non_automatable_enum_parameter(name='Voice Count', list='voice_count_list', index='voice_count_index'), self._add_mod_matrix_parameter('LFO Mod Src', 'lfo_source'), self._add_mod_matrix_parameter('LP Mod Src 1', 'filter_source_1'), self._add_mod_matrix_parameter('LP Mod Src 2', 'filter_source_2'), self._add_mod_matrix_parameter('Mod Dest 1', 'target_1'), self._add_mod_matrix_parameter('Mod Dest 2', 'target_2'), self._add_mod_matrix_parameter('Mod Dest 3', 'target_3'), self._add_mod_matrix_parameter('Mod Source 1', 'source_1'), self._add_mod_matrix_parameter('Mod Source 2', 'source_2'), self._add_mod_matrix_parameter('Mod Source 3', 'source_2'), self._add_mod_matrix_parameter('Pitch Mod Src 1', 'pitch_source_1'), self._add_mod_matrix_parameter('Pitch Mod Src 2', 'pitch_source_2'), self._add_mod_matrix_parameter('Shape Mod Src', 'shape_source'))

    def _add_mod_matrix_parameter(self, display_name, root_name):
        return self._add_non_automatable_enum_parameter(name=display_name, list='mod_matrix_{}_list'.format(root_name), index='mod_matrix_{}_index'.format(root_name))


class RoarDeviceDecorator(DeviceDecorator):
    pass

    def create_additional_parameters(self):
        return (self._add_non_automatable_enum_parameter(name='Routing', list='routing_mode_list', index='routing_mode_index'),)


class DeviceDecoratorFactory(DeviceDecoratorFactoryBase):
    pass
    DECORATOR_CLASSES = {'Delay': DelayDeviceDecorator, 'Drift': DriftDeviceDecorator, 'OriginalSimpler': SimplerDeviceDecorator, 'Roar': RoarDeviceDecorator, 'Transmute': TransmuteDeviceDecorator}
