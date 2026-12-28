

def create_mappings(_):
    mappings = { }
    mappings['Transport'] = dict(loop_button = 'loop_button', capture_midi_button = 'capture_button', tap_tempo_button = 'tap_tempo_button', play_toggle_button = 'play_button', stop_button = 'stop_button', metronome_button = 'metronome_button', set_cue_button = 'add_marker_button', loop_start_encoder = 'loop_start_encoder', loop_length_encoder = 'loop_length_encoder', tempo_coarse_encoder = 'tempo_encoder', arrangement_position_encoder = 'position_encoder', cue_encoder = 'cue_encoder')
    mappings['View_Based_Recording'] = dict(record_button = 'record_button')
    mappings['Undo_Redo'] = dict(undo_button = 'undo_button', redo_button = 'redo_button')
    mappings['Clip_Actions'] = dict(quantize_button = 'quantize_button')
    mappings['View_Control'] = dict(track_encoder = 'track_encoder', scene_encoder = 'scene_encoder', clip_launch_button = 'clip_launch_button')
    mappings['Device_Navigation'] = dict(scroll_encoder = 'device_navigation_encoder')
    mappings['Device'] = dict(parameter_controls = 'device_encoders', device_fold_button = 'device_fold_button')
    mappings['Mixer'] = dict(master_track_volume_control = 'master_volume_encoder')
    mappings['Target_Channel_Strip'] = dict(volume_control = 'volume_encoder', pan_control = 'pan_encoder', send_a_control = 'send_a_encoder', send_b_control = 'send_b_encoder', mute_button = 'mute_button', solo_button = 'solo_button')
    return mappings
