
import json
from dataclasses import dataclass, field
from typing import List, Optional
from Live.Device import Device
from ableton.v3.base import as_ascii, depends, listens_group
from ableton.v3.control_surface.components import DeviceNavigationComponent as DeviceNavigationComponentBase
from ableton.v3.control_surface.components import FlattenedDeviceChain
from ableton.v3.control_surface.controls import SendValueControl, SendValueInputControl
from ableton.v3.live import is_device_rack, liveobj_changed, liveobj_valid, selected_chain


def add_chain_nodes(node, track_or_chain):
    chain_devices = track_or_chain.devices if liveobj_valid(track_or_chain) else []
    for device in chain_devices:
        if is_device_rack(device):
            node.add_child(add_chain_nodes(ChainNode(device), selected_chain(device)))
        else:
            node.add_child(ChainNode(device))
    return node


@dataclass
class ChainNode:
    pass
    device: Device
    children: Optional[List] = field(default_factory=list)

    def add_child(self, node):
        self.children.append(node)

    def get_device(self, indices):
        current_node = self
        for i in indices:
            if current_node.children and i < len(current_node.children):
                    current_node = current_node.children[i]
        return current_node.device

    def get_indices(self, device):
        if self.device == device:
            return ()
        else:
            for i, child in enumerate(self.children):
                path_from_child = child.get_indices(device)
                if path_from_child is not None:
                    return (i,) + path_from_child

    def as_dict(self):
        child_names = []
        for child in self.children:
            if is_device_rack(child.device):
                child_names.append(child.as_dict())
            else:
                child_names.append(child.device.name)
        if self.device.view.is_showing_chain_devices:
            return {'n': self.device.name, 'c': child_names}
        else:
            return {'n': self.device.name}

    def as_bytes(self):
        result = []
        for child in self.children:
            if is_device_rack(child.device):
                json_string = json.dumps(child.as_dict())
                result.extend(list(json_string.encode('utf-8')))
            else:
                result.extend(as_ascii(child.device.name))
            result.append(0)
        return tuple(result)


class DeviceChain(FlattenedDeviceChain):
    pass

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._root_node = None
        self._chain_bytes = []

    @property
    def chain_bytes(self):
        return self._chain_bytes

    def get_selected_device_indices(self):
        if liveobj_valid(self.selected_item):
            return self._root_node.get_indices(self.selected_item)
        else:
            return None

    def get_device_at_indices(self, indices):
        return self._root_node.get_device(indices)

    def _update_listeners(self):
        super()._update_listeners()
        self.__on_device_name_changed.replace_subjects(self.items)

    def _update_devices(self, *_):
        self._root_node = add_chain_nodes(ChainNode(None), self._track)
        self.__on_device_name_changed(None)
        super()._update_devices()

    @listens_group('name')
    def __on_device_name_changed(self, _):
        self._chain_bytes = self._root_node.as_bytes()
        self.notify_items()


class DeviceNavigationComponent(DeviceNavigationComponentBase):
    pass
    device_selection_control = SendValueInputControl()
    device_chain_control = SendValueControl()

    @depends(device_chain=None)
    def __init__(self, device_chain=None, *a, **k):
        super().__init__(*a, item_provider=device_chain, **k)
        self.device_selection_control.value = (0,)
        self.device_chain_control.value = (0,)
        self.register_slot(self._item_provider, self._update_device_selection_task.restart, 'items')

    @device_selection_control.value
    def device_selection_control(self, value, _):
        device = self._item_provider.get_device_at_indices(value)
        if liveobj_valid(device):
            if liveobj_changed(self._item_provider.selected_item, device):
                self._device_provider.select_and_appoint_device(device)
            else:
                if is_device_rack(device):
                    device.view.is_showing_chain_devices = not device.view.is_showing_chain_devices

    def update(self):
        self._update_device_selection()
        super().update()

    def _update_device_selection(self):
        super()._update_device_selection()
        self._update_feedback()

    def _update_feedback(self):
        chain_bytes = self._item_provider.chain_bytes
        self.device_chain_control.value = chain_bytes
        if chain_bytes:
            selected_indices = self._item_provider.get_selected_device_indices()
            if selected_indices:
                self.device_selection_control.value = selected_indices
