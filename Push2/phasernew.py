
from ableton.v2.base import EventObject
from ableton.v2.control_surface import LiveObjectDecorator, get_parameter_by_name
from .device_options import DeviceOnOffOption


class PhaserNewDeviceDecorator(LiveObjectDecorator, EventObject):
    def __init__(self, *a, **k):
        super(PhaserNewDeviceDecorator, self).__init__(*a, **k)
        self.mod_sync_option = DeviceOnOffOption(name='LFO 1 Sync', property_host=get_parameter_by_name(self, 'LFO 1 Sync'))
        self.fb_inv_option = DeviceOnOffOption(name='FB Invert', property_host=get_parameter_by_name(self, 'FB Invert'))
        self.spin_option = DeviceOnOffOption(name='Stereo Mode', property_host=get_parameter_by_name(self, 'LFO Stereo Mode'))
        self.env_fol_option = DeviceOnOffOption(name='Env Follow', property_host=get_parameter_by_name(self, 'Env Enabled'))
        self.mod_sync2_option = DeviceOnOffOption(name='LFO 2 Sync', property_host=get_parameter_by_name(self, 'LFO 2 Sync'))
        self.register_disconnectables(self.options)

    @property
    def options(self):
        return (self.mod_sync_option, self.fb_inv_option, self.spin_option, self.env_fol_option, self.mod_sync2_option)

    @property
    def parameters(self):
        return tuple(self._live_object.parameters)
