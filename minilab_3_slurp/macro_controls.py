from ableton.v3.control_surface.components import (
    DeviceComponent as DeviceComponentBase,
)
from ableton.v3.control_surface.controls import ButtonControl
from ableton.v3.live import is_device_rack


class MacroControlDeviceComponent(DeviceComponentBase):
    shift_button = ButtonControl()

    def __init__(self, *a, **k):
        self._shifted = False
        super().__init__(*a, **k)

    @shift_button.pressed
    def shift_button(self, _):
        self._set_shifted(True)

    @shift_button.released
    def shift_button(self, _):
        self._set_shifted(False)

    def _set_shifted(self, shifted):
        if self._shifted != shifted:
            self._shifted = shifted
            self._update_parameters()

    def _get_provided_parameters(self):
        device = self.device
        if not self._shifted or not is_device_rack(device):
            return super()._get_provided_parameters()

        macros = device.parameters[1:17]
        return [
            self._create_parameter_info(
                macros[index]
                if (
                    index < len(macros)
                    and index < len(device.macros_mapped)
                )
                else None,
                None,
            )
            for index in range(8, 16)
        ]