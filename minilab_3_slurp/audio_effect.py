from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import ButtonControl


def _audio_effects(devices):
    for device in devices:
        if device.type == 2 and device.parameters:
            yield device

        if device.can_have_chains:
            for chain in device.chains:
                yield from _audio_effects(chain.devices)


class AudioEffectToggleComponent(Component):
    toggle_button = ButtonControl()

    @toggle_button.pressed
    def toggle_button(self, _):
        track = self.song.view.selected_track
        if track is None:
            return

        effects = list(_audio_effects(track.devices))
        if not effects:
            return

        activators = [effect.parameters[0] for effect in effects]
        target = 0.0 if any(param.value > 0.5 for param in activators) else 1.0

        for activator in activators:
            activator.value = target