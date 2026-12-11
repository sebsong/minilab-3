def realign_encoder_values(cs):
    def inner():
        for encoder in cs.elements.encoders_raw:
            encoder.realign_value()

    return inner

def create_mappings(cs):
    return {
        # Main encoder turn → previous / next track
        'View_Control': dict(
            track_encoder='display_encoder',
        ),
        # Main encoder turn + shift -> previous / next scene
        'SceneNavigation': dict(
            scene_encoder='display_encoder_shift'
        ),

        # Encoder press → solo selected track
        'Solo': dict(
            solo_button='display_encoder_button',
        ),

        # Transport
        'Transport': dict(
            play_button='play_button',
            stop_button='stop_button',
        ),

        # Tap button → toggle Session / Arrangement view
        'ViewToggle': dict(
            view_toggle_button='tap_tempo_button',
        ),

        # Record button uses View_Based_Recording so it does the right thing
        # on both audio and MIDI tracks (arms if needed, then records)
        'View_Based_Recording': dict(
            record_button='record_button',
        ),

        # Mixer — faders for selected track and main
        'Mixer': dict(
            target_track_volume_control='track_volume_fader',
            target_track_send_a_control='track_send_a_fader',
            target_track_send_b_control='track_send_b_fader',
            target_track_pan_control='track_pan_fader'
            # TODO: be cute
        ),

        # Undo button → cycle monitoring (In → Auto → Off)
        'Monitoring': dict(
            monitor_button='undo_button',
        ),

        # Bank B pads → clip launch on tracks 1-8 at selected scene row
        'ClipLaunch': dict(
            **{f'clip_launch_{i}_button': f'clip_launch_{i}_button' for i in range(1, 9)}
        ),

        # realign_encoder_values(cs),

        # map encoders to macros
        'Device': dict(
            parameter_controls='encoders',
        ),
    }
