from ableton.v3.control_surface import DeviceBankRegistry as DeviceBankRegistryBase

class DeviceBankRegistry(DeviceBankRegistryBase):
    
    def clear_registry(self):
        self._device_bank_registry = { }
