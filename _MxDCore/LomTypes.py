from past.builtins import basestring
from abc import ABC, abstractmethod
from collections import namedtuple
import Live
from _Framework.ControlElement import ControlElement
from _Framework.ControlSurface import ControlSurface
from _Framework.ControlSurfaceComponent import ControlSurfaceComponent
from _Framework.Util import is_iterable
from ableton.v2.base import liveobj_valid, old_hasattr
from _MxDCore import Conversions
from _MxDCore.ControlSurfaceWrapper import ControlProxy, ControlSurfaceWrapper


class PropertyTypeDescription(ABC):
    @property
    @abstractmethod
    def types(self):
        raise NotImplementedError

    @property
    @abstractmethod
    def optional(self):
        raise NotImplementedError


class SingleTypeDescription(PropertyTypeDescription):
    def __init__(self, tp, optional=False):
        self._type = tp
        self._optional = optional

    @property
    def types(self):
        return (self._type,)

    @property
    def optional(self):
        return self._optional

    @property
    def display_name(self):
        return self._type.__name__


class MultiTypeDescription(PropertyTypeDescription):
    def __init__(self, *types):
        self._types = types

    @property
    def types(self):
        return self._types

    @property
    def optional(self):
        return False


class MFLPropertyFormats(object):
    Default, JSON = (0, 1)


_MFLProperty = namedtuple('MFLProperty', 'name format to_json from_json min_epii_version hidden')


def MFLProperty(name, format=MFLPropertyFormats.Default, to_json=None, from_json=None, min_epii_version=((-1), (-1)), hidden=False):
    return _MFLProperty(name, format, to_json, from_json, min_epii_version, hidden)


_DEVICE_BASE_PROPS = [
    MFLProperty('can_have_chains'),
    MFLProperty('can_have_drum_pads'),
    MFLProperty('canonical_parent'),
    MFLProperty('class_display_name'),
    MFLProperty('class_name'),
    MFLProperty('is_active'),
    MFLProperty('latency_in_ms'),
    MFLProperty('latency_in_samples'),
    MFLProperty('can_compare_ab'),
    MFLProperty('is_using_compare_preset_b'),
    MFLProperty('name'),
    MFLProperty('parameters'),
    MFLProperty('store_chosen_bank'),
    MFLProperty('save_preset_to_compare_ab_slot'),
    MFLProperty('type'),
    MFLProperty('view'),
]
_DEVICE_VIEW_BASE_PROPS = [MFLProperty('canonical_parent'), MFLProperty('is_collapsed')]
_CHAIN_BASE_PROPS = [
    MFLProperty('canonical_parent'),
    MFLProperty('color'),
    MFLProperty('color_index'),
    MFLProperty('delete_device'),
    MFLProperty('devices'),
    MFLProperty('has_audio_input'),
    MFLProperty('has_audio_output'),
    MFLProperty('has_midi_input'),
    MFLProperty('has_midi_output'),
    MFLProperty('insert_device'),
    MFLProperty('is_auto_colored'),
    MFLProperty('mixer_device'),
    MFLProperty('mute'),
    MFLProperty('muted_via_solo'),
    MFLProperty('name'),
    MFLProperty('solo'),
]
AVAILABLE_TYPE_PROPERTIES = {
    Live.Application.Application: (
        MFLProperty('control_surfaces'),
        MFLProperty('current_dialog_button_count'),
        MFLProperty('current_dialog_message'),
        MFLProperty('get_bugfix_version'),
        MFLProperty('get_document'),
        MFLProperty('get_version_string'),
        MFLProperty('get_major_version'),
        MFLProperty('get_minor_version'),
        MFLProperty('open_dialog_count'),
        MFLProperty('press_current_dialog_button'),
        MFLProperty('average_process_usage'),
        MFLProperty('peak_process_usage'),
        MFLProperty('view'),
    ),
    Live.Application.Application.View: (
        MFLProperty('available_main_views'),
        MFLProperty('browse_mode'),
        MFLProperty('canonical_parent'),
        MFLProperty('focus_view'),
        MFLProperty('focused_document_view'),
        MFLProperty('hide_view'),
        MFLProperty('is_view_visible'),
        MFLProperty('scroll_view'),
        MFLProperty('show_view'),
        MFLProperty('toggle_browse'),
        MFLProperty('zoom_view'),
    ),
    Live.Chain.Chain: tuple(_CHAIN_BASE_PROPS),
    Live.ChainMixerDevice.ChainMixerDevice: (
        MFLProperty('canonical_parent'),
        MFLProperty('chain_activator'),
        MFLProperty('panning'),
        MFLProperty('sends'),
        MFLProperty('volume'),
    ),
    Live.Clip.Clip: (
        MFLProperty('add_new_notes', min_epii_version=(4, 3)),
        MFLProperty('add_warp_marker', min_epii_version=(4, 3)),
        MFLProperty('apply_note_modifications', min_epii_version=(4, 3)),
        MFLProperty('available_warp_modes'),
        MFLProperty('canonical_parent'),
        MFLProperty('clear_all_envelopes'),
        MFLProperty('clear_envelope'),
        MFLProperty('color'),
        MFLProperty('color_index'),
        MFLProperty('crop'),
        MFLProperty('deselect_all_notes'),
        MFLProperty('duplicate_loop'),
        MFLProperty('duplicate_notes_by_id'),
        MFLProperty('duplicate_region'),
        MFLProperty('end_marker'),
        MFLProperty('end_time'),
        MFLProperty('file_path'),
        MFLProperty('fire'),
        MFLProperty('gain'),
        MFLProperty('gain_display_string'),
        MFLProperty('get_all_notes_extended'),
        MFLProperty('get_notes', hidden=True),
        MFLProperty('get_notes_by_id', min_epii_version=(4, 3)),
        MFLProperty('get_notes_extended', min_epii_version=(4, 3)),
        MFLProperty('get_selected_notes', hidden=True),
        MFLProperty('get_selected_notes_extended', min_epii_version=(4, 3)),
        MFLProperty('groove'),
        MFLProperty('has_envelopes'),
        MFLProperty('has_groove'),
        MFLProperty('is_arrangement_clip'),
        MFLProperty('is_audio_clip'),
        MFLProperty('is_midi_clip'),
        MFLProperty('is_overdubbing'),
        MFLProperty('is_playing'),
        MFLProperty('is_recording'),
        MFLProperty('is_triggered'),
        MFLProperty('launch_mode'),
        MFLProperty('launch_quantization'),
        MFLProperty('legato'),
        MFLProperty('length'),
        MFLProperty('loop_end'),
        MFLProperty('loop_start'),
        MFLProperty('looping'),
        MFLProperty('move_playing_pos'),
        MFLProperty('move_warp_marker'),
        MFLProperty('muted'),
        MFLProperty('name'),
        MFLProperty('pitch_coarse'),
        MFLProperty('pitch_fine'),
        MFLProperty('playing_position'),
        MFLProperty('position'),
        MFLProperty('quantize'),
        MFLProperty('quantize_pitch'),
        MFLProperty('ram_mode'),
        MFLProperty('remove_notes', hidden=True),
        MFLProperty('remove_notes_by_id', min_epii_version=(4, 3)),
        MFLProperty('remove_notes_extended', min_epii_version=(4, 3)),
        MFLProperty('remove_warp_marker'),
        MFLProperty('replace_selected_notes', hidden=True),
        MFLProperty('root_note'),
        MFLProperty('sample_length'),
        MFLProperty('sample_rate'),
        MFLProperty('scale_intervals'),
        MFLProperty('scale_mode'),
        MFLProperty('scale_name'),
        MFLProperty('scrub'),
        MFLProperty('select_all_notes'),
        MFLProperty('select_notes_by_id'),
        MFLProperty('set_fire_button_state'),
        MFLProperty('set_notes', hidden=True),
        MFLProperty('signature_denominator'),
        MFLProperty('signature_numerator'),
        MFLProperty('start_marker'),
        MFLProperty('start_time'),
        MFLProperty('stop'),
        MFLProperty('stop_scrub'),
        MFLProperty('velocity_amount'),
        MFLProperty('view'),
        MFLProperty(
            'warp_markers',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.warp_markers_to_json,
            min_epii_version=(4, 3),
        ),
        MFLProperty('warp_mode'),
        MFLProperty('warping'),
        MFLProperty('will_record_on_start'),
    ),
    Live.Clip.Clip.View: (
        MFLProperty('canonical_parent'),
        MFLProperty('grid_is_triplet'),
        MFLProperty('grid_quantization'),
        MFLProperty('hide_envelope'),
        MFLProperty('select_envelope_parameter'),
        MFLProperty('show_envelope'),
        MFLProperty('show_loop'),
    ),
    Live.ClipSlot.ClipSlot: (
        MFLProperty('canonical_parent'),
        MFLProperty('clip'),
        MFLProperty('color'),
        MFLProperty('color_index'),
        MFLProperty('controls_other_clips'),
        MFLProperty('create_audio_clip'),
        MFLProperty('create_clip'),
        MFLProperty('delete_clip'),
        MFLProperty('duplicate_clip_to'),
        MFLProperty('fire'),
        MFLProperty('has_clip'),
        MFLProperty('has_stop_button'),
        MFLProperty('is_group_slot'),
        MFLProperty('is_playing'),
        MFLProperty('is_recording'),
        MFLProperty('is_triggered'),
        MFLProperty('playing_status'),
        MFLProperty('set_fire_button_state'),
        MFLProperty('stop'),
        MFLProperty('will_record_on_start'),
    ),
    Live.CompressorDevice.CompressorDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('available_input_routing_channels', format=MFLPropertyFormats.JSON, to_json=Conversions.available_routing_input_channels_to_json, min_epii_version=(4, 3)), MFLProperty('available_input_routing_types', format=MFLPropertyFormats.JSON, to_json=Conversions.available_routing_input_types_to_json, min_epii_version=(4, 3)), MFLProperty('input_routing_channel', format=MFLPropertyFormats.JSON, to_json=Conversions.routing_input_channel_to_json, from_json=Conversions.json_to_input_routing_channel, min_epii_version=(4, 3)), MFLProperty('input_routing_type', format=MFLPropertyFormats.JSON, to_json=Conversions.routing_input_type_to_json, from_json=Conversions.json_to_input_routing_type, min_epii_version=(4, 3))],
    ),
    Live.Device.Device: tuple(_DEVICE_BASE_PROPS),
    Live.Device.Device.View: tuple(_DEVICE_VIEW_BASE_PROPS),
    Live.DeviceParameter.DeviceParameter: (
        MFLProperty('__str__'),
        MFLProperty('automation_state'),
        MFLProperty('canonical_parent'),
        MFLProperty('default_value'),
        MFLProperty('display_value'),
        MFLProperty('is_enabled'),
        MFLProperty('is_quantized'),
        MFLProperty('max'),
        MFLProperty('min'),
        MFLProperty('name'),
        MFLProperty('original_name'),
        MFLProperty('re_enable_automation'),
        MFLProperty('state'),
        MFLProperty('str_for_value'),
        MFLProperty('value'),
        MFLProperty('value_items'),
    ),
    Live.DeviceIO.DeviceIO: (
        MFLProperty(
            'available_routing_channels',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.available_routing_channels_to_json,
            min_epii_version=(4, 4),
        ),
        MFLProperty(
            'available_routing_types',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.available_routing_types_to_json,
            min_epii_version=(4, 4),
        ),
        MFLProperty('canonical_parent'),
        MFLProperty('default_external_routing_channel_is_none'),
        MFLProperty(
            'routing_channel',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.routing_channel_to_json,
            from_json=Conversions.json_to_routing_channel,
            min_epii_version=(4, 4),
        ),
        MFLProperty(
            'routing_type',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.routing_type_to_json,
            from_json=Conversions.json_to_routing_type,
            min_epii_version=(4, 4),
        ),
    ),
    Live.DrumCellDevice.DrumCellDevice: tuple(_DEVICE_BASE_PROPS + [MFLProperty('gain')]),
    Live.DrumChain.DrumChain: tuple(
        _CHAIN_BASE_PROPS + [MFLProperty('in_note'), MFLProperty('out_note'), MFLProperty('choke_group')],
    ),
    Live.DrumPad.DrumPad: (
        MFLProperty('canonical_parent'),
        MFLProperty('chains'),
        MFLProperty('delete_all_chains'),
        MFLProperty('mute'),
        MFLProperty('name'),
        MFLProperty('note'),
        MFLProperty('solo'),
    ),
    Live.Eq8Device.Eq8Device: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('edit_mode'), MFLProperty('global_mode'), MFLProperty('oversample')],
    ),
    Live.Eq8Device.Eq8Device.View: tuple(_DEVICE_VIEW_BASE_PROPS + [MFLProperty('selected_band')]),
    Live.DriftDevice.DriftDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('mod_matrix_filter_source_1_index'), MFLProperty('mod_matrix_filter_source_1_list'), MFLProperty('mod_matrix_filter_source_2_index'), MFLProperty('mod_matrix_filter_source_2_list'), MFLProperty('mod_matrix_lfo_source_index'), MFLProperty('mod_matrix_lfo_source_list'), MFLProperty('mod_matrix_pitch_source_1_index'), MFLProperty('mod_matrix_pitch_source_1_list'), MFLProperty('mod_matrix_pitch_source_2_index'), MFLProperty('mod_matrix_pitch_source_2_list'), MFLProperty('mod_matrix_shape_source_index'), MFLProperty('mod_matrix_shape_source_list'), MFLProperty('mod_matrix_source_1_index'), MFLProperty('mod_matrix_source_1_list'), MFLProperty('mod_matrix_source_2_index'), MFLProperty('mod_matrix_source_2_list'), MFLProperty('mod_matrix_source_3_index'), MFLProperty('mod_matrix_source_3_list'), MFLProperty('mod_matrix_target_1_index'), MFLProperty('mod_matrix_target_1_list'), MFLProperty('mod_matrix_target_2_index'), MFLProperty('mod_matrix_target_2_list'), MFLProperty('mod_matrix_target_3_index'), MFLProperty('mod_matrix_target_3_list'), MFLProperty('pitch_bend_range'), MFLProperty('voice_count_index'), MFLProperty('voice_count_list'), MFLProperty('voice_mode_index'), MFLProperty('voice_mode_list')],
    ),
    Live.Groove.Groove: (
        MFLProperty('base'),
        MFLProperty('canonical_parent'),
        MFLProperty('name'),
        MFLProperty('quantization_amount'),
        MFLProperty('random_amount'),
        MFLProperty('timing_amount'),
        MFLProperty('velocity_amount'),
    ),
    Live.GroovePool.GroovePool: (MFLProperty('canonical_parent'), MFLProperty('grooves')),
    Live.HybridReverbDevice.HybridReverbDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('ir_attack_time'), MFLProperty('ir_category_index'), MFLProperty('ir_category_list'), MFLProperty('ir_decay_time'), MFLProperty('ir_file_index'), MFLProperty('ir_file_list'), MFLProperty('ir_size_factor'), MFLProperty('ir_time_shaping_on')],
    ),
    Live.LooperDevice.LooperDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('clear'), MFLProperty('double_length'), MFLProperty('double_speed'), MFLProperty('export_to_clip_slot'), MFLProperty('half_length'), MFLProperty('half_speed'), MFLProperty('loop_length'), MFLProperty('overdub'), MFLProperty('overdub_after_record'), MFLProperty('play'), MFLProperty('record'), MFLProperty('record_length_index'), MFLProperty('record_length_list'), MFLProperty('stop'), MFLProperty('tempo'), MFLProperty('undo')],
    ),
    Live.MaxDevice.MaxDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('audio_inputs'), MFLProperty('audio_outputs'), MFLProperty('get_bank_count'), MFLProperty('get_bank_name'), MFLProperty('get_bank_parameters'), MFLProperty('midi_inputs'), MFLProperty('midi_outputs')],
    ),
    Live.MeldDevice.MeldDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('selected_engine'), MFLProperty('unison_voices'), MFLProperty('mono_poly'), MFLProperty('poly_voices')],
    ),
    Live.MixerDevice.MixerDevice: (
        MFLProperty('canonical_parent'),
        MFLProperty('crossfade_assign'),
        MFLProperty('crossfader'),
        MFLProperty('cue_volume'),
        MFLProperty('left_split_stereo'),
        MFLProperty('panning'),
        MFLProperty('panning_mode'),
        MFLProperty('right_split_stereo'),
        MFLProperty('sends'),
        MFLProperty('song_tempo'),
        MFLProperty('track_activator'),
        MFLProperty('volume'),
    ),
    Live.PluginDevice.PluginDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('is_editor_open'), MFLProperty('presets'), MFLProperty('selected_preset_index')],
    ),
    Live.RackDevice.RackDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('add_macro'), MFLProperty('can_show_chains'), MFLProperty('chain_selector'), MFLProperty('chains'), MFLProperty('copy_pad'), MFLProperty('delete_selected_variation'), MFLProperty('drum_pads'), MFLProperty('has_drum_pads'), MFLProperty('has_macro_mappings'), MFLProperty('insert_chain'), MFLProperty('is_showing_chains'), MFLProperty('randomize_macros'), MFLProperty('recall_last_used_variation'), MFLProperty('recall_selected_variation'), MFLProperty('remove_macro'), MFLProperty('return_chains'), MFLProperty('selected_variation_index'), MFLProperty('store_variation'), MFLProperty('variation_count'), MFLProperty('visible_drum_pads'), MFLProperty('visible_macro_count')],
    ),
    Live.RackDevice.RackDevice.View: tuple(
        _DEVICE_VIEW_BASE_PROPS + [MFLProperty('drum_pads_scroll_position'), MFLProperty('is_showing_chain_devices'), MFLProperty('selected_chain'), MFLProperty('selected_drum_pad')],
    ),
    Live.RoarDevice.RoarDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('routing_mode_index'), MFLProperty('routing_mode_list'), MFLProperty('env_listen')],
    ),
    Live.Sample.Sample: (
        MFLProperty('beats_granulation_resolution'),
        MFLProperty('beats_transient_envelope'),
        MFLProperty('beats_transient_loop_mode'),
        MFLProperty('canonical_parent'),
        MFLProperty('clear_slices'),
        MFLProperty('complex_pro_envelope'),
        MFLProperty('complex_pro_formants'),
        MFLProperty('end_marker'),
        MFLProperty('file_path'),
        MFLProperty('gain'),
        MFLProperty('gain_display_string'),
        MFLProperty('insert_slice'),
        MFLProperty('length'),
        MFLProperty('move_slice'),
        MFLProperty('remove_slice'),
        MFLProperty('reset_slices'),
        MFLProperty('sample_rate'),
        MFLProperty('slices'),
        MFLProperty('slicing_beat_division'),
        MFLProperty('slicing_region_count'),
        MFLProperty('slicing_sensitivity'),
        MFLProperty('slicing_style'),
        MFLProperty('start_marker'),
        MFLProperty('texture_flux'),
        MFLProperty('texture_grain_size'),
        MFLProperty('tones_grain_size'),
        MFLProperty('warp_mode'),
        MFLProperty(
            'warp_markers',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.warp_markers_to_json,
            min_epii_version=(4, 3),
        ),
        MFLProperty('warping'),
    ),
    Live.Scene.Scene: (
        MFLProperty('canonical_parent'),
        MFLProperty('clip_slots'),
        MFLProperty('color'),
        MFLProperty('color_index'),
        MFLProperty('fire'),
        MFLProperty('fire_as_selected'),
        MFLProperty('is_empty'),
        MFLProperty('is_triggered'),
        MFLProperty('name'),
        MFLProperty('set_fire_button_state'),
        MFLProperty('tempo'),
        MFLProperty('tempo_enabled'),
        MFLProperty('time_signature_numerator'),
        MFLProperty('time_signature_denominator'),
        MFLProperty('time_signature_enabled'),
    ),
    Live.ShifterDevice.ShifterDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('pitch_bend_range'), MFLProperty('pitch_mode_index')],
    ),
    Live.SimplerDevice.SimplerDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('can_warp_as'), MFLProperty('can_warp_double'), MFLProperty('can_warp_half'), MFLProperty('crop'), MFLProperty('guess_playback_length'), MFLProperty('multi_sample_mode'), MFLProperty('pad_slicing'), MFLProperty('playback_mode'), MFLProperty('playing_position'), MFLProperty('playing_position_enabled'), MFLProperty('replace_sample'), MFLProperty('retrigger'), MFLProperty('reverse'), MFLProperty('sample'), MFLProperty('slicing_playback_mode'), MFLProperty('voices'), MFLProperty('warp_as'), MFLProperty('warp_double'), MFLProperty('warp_half')],
    ),
    Live.SimplerDevice.SimplerDevice.View: tuple(
        _DEVICE_VIEW_BASE_PROPS + [MFLProperty('selected_slice')],
    ),
    Live.Song.Song: (
        MFLProperty('appointed_device'),
        MFLProperty('arrangement_overdub'),
        MFLProperty('back_to_arranger'),
        MFLProperty('can_capture_midi'),
        MFLProperty('can_jump_to_next_cue'),
        MFLProperty('can_jump_to_prev_cue'),
        MFLProperty('can_redo'),
        MFLProperty('can_undo'),
        MFLProperty('capture_and_insert_scene'),
        MFLProperty('capture_midi'),
        MFLProperty('clip_trigger_quantization'),
        MFLProperty('continue_playing'),
        MFLProperty('count_in_duration'),
        MFLProperty('create_audio_track'),
        MFLProperty('create_midi_track'),
        MFLProperty('create_return_track'),
        MFLProperty('create_scene'),
        MFLProperty('cue_points'),
        MFLProperty('current_song_time'),
        MFLProperty('delete_return_track'),
        MFLProperty('delete_scene'),
        MFLProperty('delete_track'),
        MFLProperty('duplicate_scene'),
        MFLProperty('duplicate_track'),
        MFLProperty('exclusive_arm'),
        MFLProperty('exclusive_solo'),
        MFLProperty('file_path'),
        MFLProperty('find_device_position'),
        MFLProperty('force_link_beat_time'),
        MFLProperty('get_beats_loop_length'),
        MFLProperty('get_beats_loop_start'),
        MFLProperty('get_current_beats_song_time'),
        MFLProperty('get_current_smpte_song_time'),
        MFLProperty('groove_amount'),
        MFLProperty('groove_pool'),
        MFLProperty('is_ableton_link_enabled'),
        MFLProperty('is_ableton_link_start_stop_sync_enabled'),
        MFLProperty('is_counting_in'),
        MFLProperty('is_cue_point_selected'),
        MFLProperty('is_playing'),
        MFLProperty('jump_by'),
        MFLProperty('jump_to_next_cue'),
        MFLProperty('jump_to_prev_cue'),
        MFLProperty('last_event_time'),
        MFLProperty('loop'),
        MFLProperty('loop_length'),
        MFLProperty('loop_start'),
        MFLProperty('master_track'),
        MFLProperty('metronome'),
        MFLProperty('midi_recording_quantization'),
        MFLProperty('move_device'),
        MFLProperty('name'),
        MFLProperty('nudge_down'),
        MFLProperty('nudge_up'),
        MFLProperty('tempo_follower_enabled'),
        MFLProperty('overdub'),
        MFLProperty('play_selection'),
        MFLProperty('punch_in'),
        MFLProperty('punch_out'),
        MFLProperty('re_enable_automation'),
        MFLProperty('re_enable_automation_enabled'),
        MFLProperty('record_mode'),
        MFLProperty('redo'),
        MFLProperty('return_tracks'),
        MFLProperty('root_note'),
        MFLProperty('scale_intervals'),
        MFLProperty('scale_mode'),
        MFLProperty('scale_name'),
        MFLProperty('scenes'),
        MFLProperty('scrub_by'),
        MFLProperty('select_on_launch'),
        MFLProperty('session_automation_record'),
        MFLProperty('session_record'),
        MFLProperty('session_record_status'),
        MFLProperty('set_or_delete_cue'),
        MFLProperty('signature_denominator'),
        MFLProperty('signature_numerator'),
        MFLProperty('song_length'),
        MFLProperty('start_playing'),
        MFLProperty('start_time'),
        MFLProperty('stop_all_clips'),
        MFLProperty('stop_playing'),
        MFLProperty('swing_amount'),
        MFLProperty('tap_tempo'),
        MFLProperty('tempo'),
        MFLProperty('tracks'),
        MFLProperty('trigger_session_record'),
        MFLProperty('tuning_system'),
        MFLProperty('undo'),
        MFLProperty('view'),
        MFLProperty('visible_tracks'),
    ),
    Live.Song.Song.View: (
        MFLProperty('canonical_parent'),
        MFLProperty('detail_clip'),
        MFLProperty('draw_mode'),
        MFLProperty('follow_song'),
        MFLProperty('highlighted_clip_slot'),
        MFLProperty('mod_mapping_device'),
        MFLProperty('mod_mapping_parameter'),
        MFLProperty('select_device'),
        MFLProperty('selected_chain'),
        MFLProperty('selected_parameter'),
        MFLProperty('selected_scene'),
        MFLProperty('selected_track'),
    ),
    Live.TuningSystem.TuningSystem: (
        MFLProperty('canonical_parent'),
        MFLProperty('name'),
        MFLProperty('pseudo_octave_in_cents'),
        MFLProperty(
            'lowest_note',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.lowest_note_to_json,
            from_json=Conversions.json_to_note,
            min_epii_version=(4, 3),
        ),
        MFLProperty(
            'highest_note',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.highest_note_to_json,
            from_json=Conversions.json_to_note,
            min_epii_version=(4, 3),
        ),
        MFLProperty(
            'reference_pitch',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.reference_pitch_to_json,
            from_json=Conversions.json_to_reference_pitch,
        ),
        MFLProperty(
            'note_tunings',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.note_tunings_to_json,
            from_json=Conversions.json_to_note_tunings,
            min_epii_version=(4, 3),
        ),
    ),
    Live.Song.CuePoint: (
        MFLProperty('canonical_parent'),
        MFLProperty('jump'),
        MFLProperty('name'),
        MFLProperty('time'),
    ),
    Live.TakeLane.TakeLane: (
        MFLProperty('arrangement_clips'),
        MFLProperty('canonical_parent'),
        MFLProperty('create_audio_clip'),
        MFLProperty('create_midi_clip'),
        MFLProperty('name'),
    ),
    Live.Track.Track: (
        MFLProperty('arm'),
        MFLProperty('arrangement_clips'),
        MFLProperty(
            'available_input_routing_channels',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.available_routing_input_channels_to_json,
            min_epii_version=(4, 3),
        ),
        MFLProperty(
            'available_input_routing_types',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.available_routing_input_types_to_json,
            min_epii_version=(4, 3),
        ),
        MFLProperty(
            'available_output_routing_channels',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.available_routing_output_channels_to_json,
            min_epii_version=(4, 3),
        ),
        MFLProperty(
            'available_output_routing_types',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.available_routing_output_types_to_json,
            min_epii_version=(4, 3),
        ),
        MFLProperty('back_to_arranger'),
        MFLProperty('can_be_armed'),
        MFLProperty('can_be_frozen'),
        MFLProperty('can_show_chains'),
        MFLProperty('canonical_parent'),
        MFLProperty('clip_slots'),
        MFLProperty('color'),
        MFLProperty('color_index'),
        MFLProperty('create_audio_clip'),
        MFLProperty('create_midi_clip'),
        MFLProperty('create_take_lane'),
        MFLProperty('current_input_routing', hidden=True),
        MFLProperty('current_input_sub_routing', hidden=True),
        MFLProperty('current_monitoring_state', hidden=True),
        MFLProperty('current_output_routing', hidden=True),
        MFLProperty('current_output_sub_routing', hidden=True),
        MFLProperty('delete_clip'),
        MFLProperty('delete_device'),
        MFLProperty('devices'),
        MFLProperty('duplicate_clip_slot'),
        MFLProperty('duplicate_clip_to_arrangement'),
        MFLProperty('fired_slot_index'),
        MFLProperty('fold_state'),
        MFLProperty('group_track'),
        MFLProperty('has_audio_input'),
        MFLProperty('has_audio_output'),
        MFLProperty('has_midi_input'),
        MFLProperty('has_midi_output'),
        MFLProperty('implicit_arm'),
        MFLProperty('input_meter_left'),
        MFLProperty('input_meter_level'),
        MFLProperty('input_meter_right'),
        MFLProperty(
            'input_routing_channel',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.routing_input_channel_to_json,
            from_json=Conversions.json_to_input_routing_channel,
            min_epii_version=(4, 3),
        ),
        MFLProperty(
            'input_routing_type',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.routing_input_type_to_json,
            from_json=Conversions.json_to_input_routing_type,
            min_epii_version=(4, 3),
        ),
        MFLProperty('input_routings', hidden=True),
        MFLProperty('input_sub_routings', hidden=True),
        MFLProperty('insert_device'),
        MFLProperty('is_foldable'),
        MFLProperty('is_frozen'),
        MFLProperty('is_grouped'),
        MFLProperty('is_part_of_selection'),
        MFLProperty('is_showing_chains'),
        MFLProperty('is_visible'),
        MFLProperty('jump_in_running_session_clip'),
        MFLProperty('mixer_device'),
        MFLProperty('mute'),
        MFLProperty('muted_via_solo'),
        MFLProperty('name'),
        MFLProperty('output_meter_left'),
        MFLProperty('output_meter_level'),
        MFLProperty('output_meter_right'),
        MFLProperty(
            'output_routing_channel',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.routing_output_channel_to_json,
            from_json=Conversions.json_to_output_routing_channel,
            min_epii_version=(4, 3),
        ),
        MFLProperty(
            'output_routing_type',
            format=MFLPropertyFormats.JSON,
            to_json=Conversions.routing_output_type_to_json,
            from_json=Conversions.json_to_output_routing_type,
            min_epii_version=(4, 3),
        ),
        MFLProperty('output_routings', hidden=True),
        MFLProperty('output_sub_routings', hidden=True),
        MFLProperty('performance_impact'),
        MFLProperty('playing_slot_index'),
        MFLProperty('solo'),
        MFLProperty('stop_all_clips'),
        MFLProperty('take_lanes'),
        MFLProperty('view'),
    ),
    Live.Track.Track.View: (
        MFLProperty('canonical_parent'),
        MFLProperty('device_insert_mode'),
        MFLProperty('is_collapsed'),
        MFLProperty('select_instrument'),
        MFLProperty('selected_device'),
    ),
    Live.SpectralResonatorDevice.SpectralResonatorDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('frequency_dial_mode'), MFLProperty('midi_gate'), MFLProperty('mod_mode'), MFLProperty('mono_poly'), MFLProperty('pitch_mode'), MFLProperty('pitch_bend_range'), MFLProperty('polyphony')],
    ),
    Live.WavetableDevice.WavetableDevice: tuple(
        _DEVICE_BASE_PROPS + [MFLProperty('add_parameter_to_modulation_matrix'), MFLProperty('filter_routing'), MFLProperty('get_modulation_target_parameter_name'), MFLProperty('get_modulation_value'), MFLProperty('is_parameter_modulatable'), MFLProperty('mono_poly'), MFLProperty('oscillator_1_effect_mode'), MFLProperty('oscillator_1_wavetable_category'), MFLProperty('oscillator_1_wavetable_index'), MFLProperty('oscillator_1_wavetables'), MFLProperty('oscillator_2_effect_mode'), MFLProperty('oscillator_2_wavetable_category'), MFLProperty('oscillator_2_wavetable_index'), MFLProperty('oscillator_2_wavetables'), MFLProperty('oscillator_wavetable_categories'), MFLProperty('poly_voices'), MFLProperty('set_modulation_value'), MFLProperty('unison_mode'), MFLProperty('unison_voice_count'), MFLProperty('visible_modulation_target_names')],
    ),
}
EXTRA_CS_FUNCTIONS = (
    'get_control', 'get_control_names', 'grab_control', 'grab_midi', 'release_control',
    'release_midi', 'send_midi', 'send_receive_sysex',
)
ENUM_TYPES = (
    Live.Song.Quantization,
    Live.Song.RecordingQuantization,
    Live.Song.CaptureMode,
    Live.Clip.GridQuantization,
    Live.DeviceParameter.AutomationState,
    Live.Groove.Base,
    Live.Sample.SlicingStyle,
    Live.Sample.SlicingBeatDivision,
)
TUPLE_TYPES = {
    'arrangement_clips': Live.Clip.Clip,
    'audio_inputs': Live.DeviceIO.DeviceIO,
    'audio_outputs': Live.DeviceIO.DeviceIO,
    'chains': Live.Chain.Chain,
    'clip_slots': Live.ClipSlot.ClipSlot,
    'components': ControlSurfaceComponent,
    'control_surfaces': ControlSurface,
    'controls': ControlElement,
    'cue_points': Live.Song.CuePoint,
    'devices': Live.Device.Device,
    'drum_pads': Live.DrumPad.DrumPad,
    'grooves': Live.Groove.Groove,
    'midi_inputs': Live.DeviceIO.DeviceIO,
    'midi_outputs': Live.DeviceIO.DeviceIO,
    'parameters': Live.DeviceParameter.DeviceParameter,
    'return_chains': Live.Chain.Chain,
    'return_tracks': Live.Track.Track,
    'scenes': Live.Scene.Scene,
    'sends': Live.DeviceParameter.DeviceParameter,
    'take_lanes': Live.TakeLane.TakeLane,
    'tracks': Live.Track.Track,
    'visible_drum_pads': Live.DrumPad.DrumPad,
    'visible_tracks': Live.Track.Track,
}
PROPERTY_TYPES = {
    'chain_activator': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'chain_selector': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'clip': SingleTypeDescription(Live.Clip.Clip),
    'crossfader': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'cue_volume': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'detail_clip': SingleTypeDescription(Live.Clip.Clip),
    'groove': SingleTypeDescription(Live.Groove.Groove),
    'groove_pool': SingleTypeDescription(Live.GroovePool.GroovePool),
    'group_track': SingleTypeDescription(Live.Track.Track),
    'highlighted_clip_slot': SingleTypeDescription(Live.ClipSlot.ClipSlot),
    'mod_mapping_device': SingleTypeDescription(Live.Device.Device, optional=True),
    'left_split_stereo': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'master_track': SingleTypeDescription(Live.Track.Track),
    'mixer_device': MultiTypeDescription(
        Live.MixerDevice.MixerDevice,
        Live.ChainMixerDevice.ChainMixerDevice,
    ),
    'mod_mapping_parameter': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'panning': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'right_split_stereo': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'sample': SingleTypeDescription(Live.Sample.Sample),
    'selected_chain': SingleTypeDescription(Live.Chain.Chain),
    'selected_device': SingleTypeDescription(Live.Device.Device),
    'selected_drum_pad': SingleTypeDescription(Live.DrumPad.DrumPad),
    'selected_parameter': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'selected_scene': SingleTypeDescription(Live.Scene.Scene),
    'selected_track': SingleTypeDescription(Live.Track.Track),
    'song_tempo': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'track_activator': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'volume': SingleTypeDescription(Live.DeviceParameter.DeviceParameter),
    'view': MultiTypeDescription(
        Live.Application.Application.View,
        Live.Song.Song.View,
        Live.Track.Track.View,
        Live.Device.Device.View,
        Live.RackDevice.RackDevice.View,
        Live.Clip.Clip.View,
    ),
}
LIVE_APP = 'live_app'
LIVE_SET = 'live_set'
CONTROL_SURFACES = 'control_surfaces'
THIS_DEVICE = 'this_device'
ROOT_KEYS = (THIS_DEVICE, CONTROL_SURFACES, LIVE_APP, LIVE_SET)


class LomAttributeError(AttributeError):
    pass


class LomObjectError(AttributeError):
    pass


class LomNoteOperationWarning(Exception):
    pass


class LomNoteOperationError(AttributeError):
    pass


def get_available_lom_types():
    return list(AVAILABLE_TYPE_PROPERTIES.keys())


def get_available_properties_for_type(lom_type, epii_version=None, include_hidden=True):
    if epii_version is None:
        epii_version = (float('inf'), float('inf'))
    properties = ()
    for cls in getattr(lom_type, '__mro__', (lom_type,)):
        if cls in AVAILABLE_TYPE_PROPERTIES:
            properties = AVAILABLE_TYPE_PROPERTIES[cls]
            break
    return [
        prop
        for prop in properties
        if epii_version >= prop.min_epii_version and (include_hidden or not prop.hidden)
    ]


def get_available_property_names_for_type(lom_type, epii_version=None, include_hidden=True):
    return [prop.name for prop in get_available_properties_for_type(lom_type, epii_version, include_hidden=include_hidden)]


def is_property_available_for_type(property_name, lom_type, epii_version):
    return property_name in get_available_property_names_for_type(lom_type, epii_version)


def get_available_property_info(lom_type, property_name, epii_version):
    properties = get_available_properties_for_type(lom_type, epii_version)
    prop = [p for p in properties if p.name == property_name]
    return None if not prop else prop[0]


def is_class(class_object):
    return isinstance(class_object, type) or old_hasattr(class_object, '__bases__')


def get_control_surfaces():
    app = Live.Application.get_application()
    return tuple(filter(lambda c: c is not None, app.control_surfaces) if liveobj_valid(app) else [])


def get_root_prop(external_device, prop_key):
    root_properties = {LIVE_APP: Live.Application.get_application, LIVE_SET: lambda: Live.Application.get_application().get_document(), CONTROL_SURFACES: get_control_surfaces}
    return external_device if prop_key == THIS_DEVICE else root_properties[prop_key]()


def cs_base_classes():
    from _Framework.ControlElement import ControlElement
    from _Framework.ControlSurfaceComponent import ControlSurfaceComponent
    from ableton.v2.control_surface import Component as ControlSurfaceComponent2
    from ableton.v2.control_surface import ControlElement as ControlElement2
    from ableton.v3.control_surface import Component as ControlSurfaceComponent3
    return (ControlProxy, ControlSurfaceWrapper, ControlSurfaceComponent, ControlElement, ControlSurfaceComponent2, ControlElement2, ControlSurfaceComponent3)


def is_control_surface(lom_object):
    return isinstance(lom_object, ControlSurfaceWrapper)


def is_lom_object(lom_object, lom_classes):
    return isinstance(lom_object, tuple(lom_classes) + (type(None),)) or isinstance(lom_object, cs_base_classes()) or isinstance(lom_object, Live.Base.Vector)


def is_cplusplus_lom_object(lom_object):
    return isinstance(lom_object, Live.LomObject.LomObject)


def is_object_iterable(obj):
    return not isinstance(obj, basestring) and is_iterable(obj) and (not isinstance(obj, cs_base_classes()))


def verify_object_property(lom_object, property_name, epii_version):
    raise_error = False
    if isinstance(lom_object, cs_base_classes()):
        if not old_hasattr(lom_object, property_name):
            raise_error = True
        pass
    else:
        if not is_property_available_for_type(property_name, type(lom_object), epii_version):
            raise_error = True
    if raise_error:
        raise LomAttributeError('\'%s\' object has no attribute \'%s\'' % (lom_object.__class__.__name__, property_name))
    else:
        return None
