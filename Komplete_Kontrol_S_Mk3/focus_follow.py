
import re
from typing import NamedTuple, Tuple
from Live.Device import DeviceType
from Live.PluginDevice import PluginDevice
from ableton.v3.base import depends, find_if
from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import SendValueControl
from ableton.v3.live import liveobj_valid


class FocusFollowPlugin(NamedTuple):
    pass
    name_prefix: str
    parameter_prefix: str
    parameter_indices: Tuple[int]
FOCUS_FOLLOW_PLUGINS = (FocusFollowPlugin('Komplete Kontrol', 'NIKB', (0,)), FocusFollowPlugin('Kontakt', 'NIKT', (2048, 4096)), FocusFollowPlugin('Maschine', 'NIMA', (128,)))
FOCUS_FOLLOW_PARAMETER_NAME_PATTERN = re.compile('^NI[a-zA-Z]{2,}\\d{2,}$')


def get_parameter_name_for_instance(instance):
    param_names = instance.get_parameter_names()
    if param_names:
        for candidate in FOCUS_FOLLOW_PLUGINS:
            if not instance.name.startswith(candidate.name_prefix):
                continue
            else:
                for param_index in candidate.parameter_indices:
                    if param_index < len(param_names) and param_names[param_index].startswith(candidate.parameter_prefix):
                        return param_names[param_index]
        for name in param_names:
            result = FOCUS_FOLLOW_PARAMETER_NAME_PATTERN.findall(name)
            if result:
                return result[0]
    return ''


def find_visible_instance(track_or_chain):
    if liveobj_valid(track_or_chain):
        instrument = find_if(lambda d: d.type == DeviceType.instrument, track_or_chain.devices)
        if liveobj_valid(instrument):
            if isinstance(instrument, PluginDevice):
                return instrument
            else:
                if instrument.can_have_chains and instrument.view.is_showing_chain_devices:
                    return find_visible_instance(instrument.view.selected_chain)
    return None


class FocusFollowComponent(Component):
    pass
    focus_follow_control = SendValueControl()

    @depends(device_chain=None)
    def __init__(self, device_chain=None, *a, **k):
        super().__init__(*a, **k)
        self._device_chain = device_chain
        self.register_slot(self._device_chain, self._update_focus_follow, 'items')
        self._update_focus_follow()

    def _update_focus_follow(self):
        param_name = ''
        instance = find_visible_instance(self._device_chain.track)
        if liveobj_valid(instance):
            param_name = get_parameter_name_for_instance(instance)
        self.focus_follow_control.value = tuple((ord(n) for n in param_name))
