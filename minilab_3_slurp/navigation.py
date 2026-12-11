from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import EncoderControl


class SceneNavigationComponent(Component):
    """Moves the selected scene up or down in the Session View."""
    scene_encoder = EncoderControl()

    @scene_encoder.value
    def scene_encoder(self, value, _):
        if not value:
            return
        idx_offset = 1 if value > 0 else -1

        scenes = self.song.scenes
        selected = self.song.view.selected_scene
        next_idx = list(scenes).index(selected) + idx_offset
        if 0 <= next_idx < len(scenes):
            self.song.view.selected_scene = scenes[next_idx]
