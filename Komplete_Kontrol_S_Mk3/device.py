
from ableton.v3.control_surface.components import DeviceBankNavigationComponent as DeviceBankNavigationComponentBase
from ableton.v3.control_surface.components import DeviceComponent as DeviceComponentBase
from ableton.v3.control_surface.controls import SendValueControl
from .elements import CONTINUOUS_PARAMETER_SENSITIVITY


class DeviceComponent(DeviceComponentBase):
    pass

    def __init__(self, *a, **k):
        super().__init__(*a, bank_navigation_component_type=DeviceBankNavigationComponent, continuous_parameter_sensitivity=CONTINUOUS_PARAMETER_SENSITIVITY, **k)
        self._show_message = lambda x: None

    def set_bank_detail_control(self, element):
        self._bank_navigation_component.bank_detail_control.set_control_element(element)


class DeviceBankNavigationComponent(DeviceBankNavigationComponentBase):
    pass
    bank_detail_control = SendValueControl()

    def _update_bank_select_buttons(self):
        super()._update_bank_select_buttons()
        bank_detail = (0, 0)
        if self._bank_provider:
            bank_detail = (self._bank_provider.bank_count(), self._bank_provider.index)
        self.bank_detail_control.value = bank_detail
