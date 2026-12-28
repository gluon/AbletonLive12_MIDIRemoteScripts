
from typing import NamedTuple
from Live.PluginDevice import PluginDevice
from Live.Track import Track
from ableton.v3.base import depends, find_if
from ableton.v3.control_surface.components import DeviceNavigationComponent as DeviceNavigateComponentBase
from ableton.v3.control_surface.components import FlattenedDeviceChain as FlattenedDeviceChainBase
from ableton.v3.control_surface.midi import CC_STATUS
from ableton.v3.live import is_device_rack, liveobj_valid
EE_PLUGIN_NAME = 'Ctrl-E'


def make_status_message(has_plugin):
    return (CC_STATUS, 53, 127 if has_plugin else 0)


def flatten_device_chain(track_or_chain):
    devices = []
    chain_devices = track_or_chain.devices if liveobj_valid(track_or_chain) else []
    for device in chain_devices:
        devices.append(device)
        if is_device_rack(device):
            for chain in device.chains:
                devices.extend(flatten_device_chain(chain))
    return devices


class FlattenedDeviceChain(FlattenedDeviceChainBase):
    pass

    def _update_devices(self, *_):
        self.items = flatten_device_chain(self._track)
        self._update_listeners()


class ObjectCache(NamedTuple):
    pass
    track: Track
    plugin: PluginDevice


class DeviceNavigationComponent(DeviceNavigateComponentBase):
    pass

    @depends(send_midi=None)
    def __init__(self, send_midi=None, *a, **k):
        self._object_cache = ObjectCache(None, None)
        self._send_midi = send_midi
        super().__init__(*a, item_provider=FlattenedDeviceChain(), **k)

    def clear_cache(self):
        self._object_cache = ObjectCache(None, None)

    def update(self):
        super().update()
        new_cache = ObjectCache(self._item_provider.track, find_if(lambda d: liveobj_valid(d) and isinstance(d, PluginDevice) and (d.name == EE_PLUGIN_NAME), self._item_provider.items))
        if new_cache != self._object_cache:
            self._send_midi(make_status_message(new_cache.plugin is not None))
        self._object_cache = new_cache
