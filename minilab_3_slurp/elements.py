from ableton.v3.control_surface import MIDI_NOTE_TYPE, MIDI_CC_TYPE, ElementsBase, MapMode
from ableton.v3.control_surface.elements import EncoderElement

NUM_TRACKS = 8
NUM_SCENES = 1


class Elements(ElementsBase):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)

        self.add_button(27, 'Shift_Button', msg_type=MIDI_CC_TYPE, channel=0)

        # Main encoder (relative, sends CC 28); press sends CC 118
        self.add_encoder(28, 'Display_Encoder', map_mode=MapMode.LinearBinaryOffset)
        self.add_encoder(29, 'Display_Encoder_Shift', map_mode=MapMode.LinearBinaryOffset)
        self.add_button(118, 'Display_Encoder_Button')

        # Transport / function buttons — MIDI mode, ch9
        # Physical: Arp=36, Pad=37, Prog/Delete=38, Loop=39, Stop=40, Play=41, Record=42, Tap=43
        self.add_button(36, 'Arp_Button',       msg_type=MIDI_NOTE_TYPE, channel=9)
        self.add_button(37, 'Pad_Button',       msg_type=MIDI_NOTE_TYPE, channel=9)
        self.add_button(38, 'Prog_Button',      msg_type=MIDI_NOTE_TYPE, channel=9)
        self.add_button(39, 'Loop_Button',      msg_type=MIDI_NOTE_TYPE, channel=9)
        self.add_button(40, 'Stop_Button',      msg_type=MIDI_NOTE_TYPE, channel=9)
        self.add_button(41, 'Play_Button',      msg_type=MIDI_NOTE_TYPE, channel=9)
        self.add_button(42, 'Record_Button',    msg_type=MIDI_NOTE_TYPE, channel=9)
        self.add_button(43, 'Tap_Tempo_Button', msg_type=MIDI_NOTE_TYPE, channel=9)

        # Faders (DAW mode CCs, ch0)
        self.add_element('Track_Volume_Fader', EncoderElement, 14)
        self.add_element('Track_Send_A_Fader', EncoderElement, 15)
        self.add_element('Track_Send_B_Fader', EncoderElement, 30)
        self.add_element('Track_Pan_Fader', EncoderElement, 31)

        # Rotaries 1-8 (absolute CC, ch0)
        # CCs: 86, 87, 89, 90, 110, 111, 116, 117
        self.add_matrix(
            [[86, 87, 89, 90, 110, 111, 116, 117]],
            'Encoders',
            msg_type=MIDI_CC_TYPE,
            element_factory=EncoderElement,
            map_mode=MapMode.LinearBinaryOffset,
        )

        # Bank B pads — clip launch (notes 44-51, ch9)
        for i, note in enumerate(range(44, 52)):
            self.add_button(note, f'Clip_Launch_{i + 1}_Button',
                            msg_type=MIDI_NOTE_TYPE, channel=9)
