from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import ButtonControl


class CaptureMidiComponent(Component):
    record_button = ButtonControl()

    @record_button.pressed
    def record_button(self, _):
        if self.song.can_capture_midi:
            self.song.capture_midi()