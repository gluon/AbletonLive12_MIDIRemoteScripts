
from Launch_Control_XL_3.mappings import make_relative_encoder_mode_behavior, set_relative_encoder_mode

def create_mappings(control_surface):
    mappings = { }
    mappings['View_Control'] = dict(prev_track_button = 'track_left_button', next_track_button = 'track_right_button')
    mappings['Session_Navigation'] = dict(page_left_button = 'track_left_button_with_shift', page_right_button = 'track_right_button_with_shift')
    mappings['Daw_Button_Modes'] = dict(support_momentary_mode_cycling = False, cycle_mode_button = 'daw_function_button', solo = dict(component = 'Mixer', solo_buttons = 'daw_buttons'), arm = dict(component = 'Mixer', arm_buttons = 'daw_buttons'), mute = dict(component = 'Mixer', mute_buttons = 'daw_buttons'), track_select = dict(component = 'Mixer', track_select_buttons = 'daw_buttons'))
    mappings['Encoder_Mixer_Modes'] = dict(is_private = True, pan_button = 'page_up_button_with_shift', sends_button = 'page_down_button_with_shift', pan = dict(component = 'Mixer', pan_controls = 'upper_encoders'), sends = dict(component = 'Mixer', send_controls = 'upper_encoders', prev_send_index_button = 'page_up_button', next_send_index_button = 'page_down_button'))
    mappings['Encoder_Modes'] = dict(is_private = True, mode_selection_control = 'encoder_mode_element', daw_mixer = dict(modes = [
        dict(component = 'Mixer', volume_controls = 'lower_encoders'),
        dict(component = 'Encoder_Mixer_Modes'),
        set_relative_encoder_mode(control_surface)], behaviour = make_relative_encoder_mode_behavior(control_surface), index = 1), daw_control = dict(modes = [
        dict(component = 'Device', parameter_controls = 'encoders', prev_bank_button = 'page_up_button', next_bank_button = 'page_down_button'),
        dict(component = 'Device_Navigation', prev_button = 'page_up_button_with_shift', next_button = 'page_down_button_with_shift'),
        set_relative_encoder_mode(control_surface)], behaviour = make_relative_encoder_mode_behavior(control_surface), index = 2))
    return mappings
