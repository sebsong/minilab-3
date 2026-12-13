from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import ButtonControl


class UndoComponent(Component):
    undo_button = ButtonControl()

    @undo_button.pressed
    def undo_button(self, _):
        if self.song.can_undo:
            self.song.undo()
