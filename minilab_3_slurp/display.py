from ableton.v3.base import depends, listens
from ableton.v3.control_surface import Component

from .midi import make_display_message

class DisplayTextComponent(Component):
    @depends(send_midi=None)
    def __init__(self, identification, *a, send_midi=None, **k):
        super().__init__(*a, **k)
        self._send_midi = send_midi
        self._on_identified.subject = identification

        # Handle the case where identification happened before this component
        # attached its listener.
        if identification.is_identified:
            self.show_init_text()

    @listens("is_identified")
    def _on_identified(self, is_identified):
        if is_identified:
            self.show_init_text()

    def show_init_text(self):
        self.show_text("slurp", "")

    def show_text(self, line_1, line_2):
        self._send_midi(make_display_message(line_1, line_2))