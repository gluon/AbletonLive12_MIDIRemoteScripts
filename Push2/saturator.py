from enum import IntEnum
from ableton.v2.base import EventObject, liveobj_valid
from ableton.v2.control_surface import LiveObjectDecorator

class SaturatorDeviceDecorator(LiveObjectDecorator, EventObject):

    def __init__(self, *a, **k):
        super(SaturatorDeviceDecorator, self).__init__(*a, **k)
        self._add_switch_option(name='Post Clip Mode', pname='Post Clip Mode', labels=['None', 'Soft', 'Hard'])
        self._add_on_off_option(name='Color On', pname='Color On')
        self.register_disconnectables(self.options)