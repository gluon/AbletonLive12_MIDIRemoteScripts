

def create_mappings(_):
    mappings = { }
    mappings['Display_Status'] = dict(query_control = 'display_status_query_element', reply_control = 'display_status_reply_element')
    mappings['Transport'] = dict(loop_button = 'loop_button', play_toggle_button = 'play_button', play_pause_button = 'play_button_with_shift', tap_tempo_button = 'tap_tempo_button', metronome_button = 'tap_tempo_button_with_shift', record_quantize_button = 'overdub_button_with_shift', tempo_control = 'tempo_element', tempo_request_button = 'tempo_request_button')
    mappings['View_Based_Recording'] = dict(record_button = 'record_button', overdub_button = 'overdub_button')
    mappings['Undo_Redo'] = dict(undo_button = 'undo_button', redo_button = 'undo_button_with_shift')
    mappings['View_Control'] = dict(track_encoder = 'encoder', scene_encoder = 'encoder_with_shift')
    mappings['Device_Navigation'] = dict(prev_button = 'minus_button', next_button = 'plus_button')
    mappings['Session'] = dict(stop_all_clips_button = 'loop_button_with_shift', selected_scene_launch_button = 'encoder_push_button')
    mappings['Pad_Modes'] = dict(mode_selection_control = 'pad_mode_element', drum = dict(component = 'Drum_Group', matrix = 'pads'), clip = dict(component = 'Session_2', clip_launch_buttons = 'pads'), mixer = dict(modes = [
        dict(component = 'Session', stop_track_clip_buttons = 'pad_bank_a_row_0'),
        dict(component = 'Mixer', arm_buttons = 'pad_bank_a_row_1'),
        dict(component = 'Session_2', stop_track_clip_buttons = 'pad_bank_b_row_0'),
        dict(component = 'Mixer_2', arm_buttons = 'pad_bank_b_row_1')]), mute_and_solo = dict(modes = [
        dict(component = 'Mixer', solo_buttons = 'pad_bank_a_row_0'),
        dict(component = 'Mixer', mute_buttons = 'pad_bank_a_row_1'),
        dict(component = 'Mixer_2', solo_buttons = 'pad_bank_b_row_0'),
        dict(component = 'Mixer_2', mute_buttons = 'pad_bank_b_row_1')]))
    mappings['Knob_Modes'] = dict(device_button = 'minus_button_with_shift', mixer_button = 'plus_button_with_shift', support_momentary_mode_cycling = False, device = dict(component = 'Device', parameter_controls = 'knobs', next_bank_button = 'pad_bank_button_with_shift'), mixer = dict(component = 'Target_Channel_Strip', pan_control = 'knobs_raw[0]', volume_control = 'knobs_raw[4]', send_controls = 'send_knobs', cycle_send_index_button = 'pad_bank_button_with_shift'))
    return mappings
