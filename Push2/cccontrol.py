
from ableton.v2.base import EventObject, find_if, listens, liveobj_valid
from ableton.v2.control_surface import LiveObjectDecorator, get_parameter_by_name
from .device_options import DeviceOnOffOption, DeviceSwitchOption, DeviceTriggerOption


class CcControlDeviceDecorator(LiveObjectDecorator, EventObject):
    def __init__(self, *a, **k):
        super(CcControlDeviceDecorator, self).__init__(*a, **k)
        self._options = self._create_options()
        self.register_disconnectables(self._options)

    @property
    def options(self):
        return self._options

    def _create_options(self):
        def get_parameter_by_original_name(name):
            return find_if(lambda p: p.original_name == name, self._live_object.parameters)

        def call_resend():
            if liveobj_valid(self._live_object):
                return self._live_object.resend()
            else:
                return None
        return (DeviceTriggerOption(name='Resend', callback=call_resend), DeviceOnOffOption(name='Button', property_host=get_parameter_by_original_name('Custom 1')))
