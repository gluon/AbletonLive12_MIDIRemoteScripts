
from ableton.v3.control_surface.mode import select_mode_for_main_view

def create_mappings(_):
    mappings = { }
    mappings['Focus_Follow'] = dict(focus_follow_control = 'focus_follow_element')
    mappings['Transport'] = dict(play_toggle_button = 'play_button', play_button = 'restart_button', stop_button = 'stop_button', loop_button = 'loop_button', metronome_button = 'metro_button', tap_tempo_button = 'tempo_button', automation_arm_button = 'auto_button', loop_start_encoder = 'loop_start_encoder', arrangement_position_encoder = 'arrangement_position_encoder', tempo_control = 'tempo_element')
    mappings['Launch_And_Stop'] = dict(launch_button = 'clip_launch_button', stop_button = 'track_stop_button')
    mappings['Undo_Redo'] = dict(undo_button = 'undo_button', redo_button = 'redo_button')
    mappings['Clip_Actions'] = dict(quantize_button = 'quantize_button')
    mappings['View_Control'] = dict(scene_encoder = 'scene_encoder', track_encoder = 'track_encoder')
    mappings['Device'] = dict(parameter_controls = 'device_encoders', bank_detail_control = 'device_bank_detail_element')
    mappings['Device_Navigation'] = dict(device_selection_control = 'device_selection_element', device_chain_control = 'device_chain_element')
    mappings['Mixer'] = dict(enable = False, volume_controls = 'volume_encoders', pan_controls = 'pan_encoders', track_select_buttons = 'track_select_element', mute_buttons = 'track_mute_element', solo_buttons = 'track_solo_element', target_track_volume_control = 'track_volume_encoder', target_track_pan_control = 'track_pan_encoder')
    mappings['Recording_Modes'] = dict(session = dict(component = 'Recording', session_record_button = 'record_button', arrangement_record_button = 'count_in_button', selector = select_mode_for_main_view('Session')), arrange = dict(component = 'Recording', arrangement_record_button = 'record_button', session_record_button = 'count_in_button', selector = select_mode_for_main_view('Arranger')))
    mappings['Bank_Modes'] = dict(mode_selection_control = 'bank_mode_encoder', daw = dict(component = 'Session_Navigation', track_bank_encoder = 'bank_encoder'), plugin = dict(component = 'Device', bank_scroll_encoder = 'bank_encoder'))
    return mappings
