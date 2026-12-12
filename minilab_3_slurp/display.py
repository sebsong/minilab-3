from ableton.v3.base import depends, listens
from ableton.v3.control_surface import Component

from .midi import make_display_message

class DisplayTextComponent(Component):
    @depends(send_midi=None)
    def __init__(self, identification, *a, send_midi=None, **k):
        super().__init__(*a, **k)
        self._send_midi = send_midi
        self._identified = identification.is_identified

        self._on_identified.subject = identification
        self._on_selected_track_changed.subject = self.song.view

        if self._identified:
            self.show_selected_track()

    @listens("is_identified")
    def _on_identified(self, is_identified):
        self._identified = is_identified
        if is_identified:
            self.show_selected_track()

    @listens("selected_track")
    def _on_selected_track_changed(self):
        if self._identified:
            self.show_selected_track()

    def show_selected_track(self):
        self.show_text("slurp", self.song.view.selected_track.name)

    def show_text(self, line_1, line_2):
        self._send_midi(make_display_message(line_1, line_2))