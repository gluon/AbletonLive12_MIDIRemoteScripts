from copy import deepcopy
from _Generic.device_parameters import AutoFilter2, AutoShift, ChannelEq, Chorus2, Delay, Drift, DrumCell, OriginalSimpler, PhaserNew, Redux2, Reverb, Saturator
from ableton.v2.base.collection import IndexedDict
from ableton.v3.control_surface import BANK_DEFINITIONS, BANK_MAIN_KEY, BANK_PARAMETERS_KEY
from ableton.v3.live import liveobj_valid
from .banking_util import use
from .display_util import ELLIPSIS_CHAR
AUDIO_CLIP_MAPPING_SENSITIVITIES = {
    'Transpose': (4.0, 0.1),
    'Detune': (4.0, 0.1),
    'Gain': (0.5, 0.1),
}
SHIFTED_PARAMETER_MAPPINGS = {
    'AudioClip': 'Detune',
    'AutoShift': (
        AutoShift.pitch_fine,
        AutoShift.formant_follow,
        AutoShift.pitch_scale_deg,
        AutoShift.vibrato_rate,
    ),
    'DrumCell': (DrumCell.detune, DrumCell.length, DrumCell.vel_vol),
    'OriginalSimpler': (
        OriginalSimpler.detune,
        OriginalSimpler.l_rate,
        OriginalSimpler.l_sync_rate,
        OriginalSimpler.s_length,
    ),
}


def is_shifted_parameter_mapping(device_name, parameter):
    return liveobj_valid(parameter) and parameter.original_name in SHIFTED_PARAMETER_MAPPINGS.get(device_name, ())


CUSTOM_BANK_DEFINITIONS = deepcopy(BANK_DEFINITIONS)
CUSTOM_BANK_DEFINITIONS['AudioClip'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use('Transpose').if_shift(False).else_use('Detune'),
                    'Gain',
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['AutoFilter2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(AutoFilter2.control).if_parameter(AutoFilter2.filter_type).has_value('DJ').else_use(AutoFilter2.pitch).if_parameter(AutoFilter2.filter_type).has_value('Vowel').else_use(
                        AutoFilter2.frequency,
                    ),
                    use(AutoFilter2.filter_morph).if_parameter(AutoFilter2.filter_type).has_value('Morph').else_use(AutoFilter2.formant).if_parameter(AutoFilter2.filter_type).has_value('Vowel').else_use(
                        AutoFilter2.resonance,
                    ),
                    AutoFilter2.filter_type,
                    AutoFilter2.drive,
                    AutoFilter2.lfo_wave,
                    AutoFilter2.lfo_amount,
                    use(AutoFilter2.lfo_freq).if_parameter(AutoFilter2.lfo_mode).has_value('Rate').else_use(AutoFilter2.lfo_time).if_parameter(AutoFilter2.lfo_mode).has_value('Time').else_use(AutoFilter2.lfo_16th).if_parameter(AutoFilter2.lfo_mode).has_value('Sixteenth').else_use(
                        AutoFilter2.lfo_synced,
                    ),
                    AutoFilter2.dry_wet,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['AutoShift'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    AutoShift.strength,
                    use(AutoShift.smooth_time).with_name('Smooth'),
                    use(AutoShift.pitch_st).with_name('Shift Semitones').if_shift(False).else_use(AutoShift.pitch_fine).with_name(
                        'Detune',
                    ),
                    use(AutoShift.formant_shift).if_shift(False).else_use(AutoShift.formant_follow),
                    use(AutoShift.vibrato_amt).with_name('Vibrato Amount').if_shift(False).else_use(
                        AutoShift.vibrato_rate,
                    ),
                    AutoShift.root,
                    use(AutoShift.scale).if_shift(False).else_use(AutoShift.pitch_scale_deg).with_name(
                        'Shift Scale',
                    ),
                    AutoShift.dry_wet,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['ChannelEq'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    ChannelEq.low_gain,
                    ChannelEq.mid_gain,
                    use(ChannelEq.mid_freq).with_name('Mid Frequency'),
                    ChannelEq.high_gain,
                    use(ChannelEq.highpass_on).with_name('High-Pass'),
                    ChannelEq.output,
                    '',
                    '',
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['Chorus2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Chorus2.mode,
                    Chorus2.rate,
                    Chorus2.amount,
                    use(Chorus2.shape).if_parameter(Chorus2.mode).has_value('Vibrato').else_use(
                        Chorus2.feedback,
                    ),
                    use(Chorus2.hp_freq).with_name('High-Pass Freq'),
                    use('').if_parameter(Chorus2.mode).has_value('Vibrato').else_use(Chorus2.width),
                    Chorus2.warmth,
                    Chorus2.dry_wet,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['Delay'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(Delay.l_16th).with_name('Time in 16ths').if_parameter(Delay.l_sync).has_value('On').else_use(Delay.l_time).with_name(
                        'Time',
                    ),
                    Delay.feedback,
                    use(Delay.filter_freq).with_name('Filter Frequency'),
                    Delay.filter_width,
                    use(Delay.lfo_freq).with_name('Modulation Freq'),
                    use(Delay.lfo_filter).with_name('Filter Modulation'),
                    use(Delay.lfo_delay).with_name('Time Modulation'),
                    Delay.dry_wet,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['Drift'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.osc_1_wave).with_name('Osc 1 Waveform'),
                    Drift.osc_1_shape,
                    Drift.osc_1_gain,
                    Drift.osc_2_gain,
                    use(Drift.lp_freq).with_name('Low-Pass Filter'),
                    use(Drift.lp_res).with_name('Low-Pass Reso'),
                    Drift.env_1_attack,
                    Drift.env_1_release,
                ),
            },
        ),
        (
            'Oscillators',
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.osc_1_wave).with_name('Osc 1 Waveform'),
                    use(Drift.osc_1_oct).with_name('Osc 1 Octave'),
                    Drift.osc_1_shape,
                    Drift.osc_1_gain,
                    use(Drift.osc_2_wave).with_name('Osc 2 Waveform'),
                    use(Drift.osc_2_oct).with_name('Osc 2 Octave'),
                    Drift.osc_2_shape,
                    Drift.osc_2_gain,
                ),
            },
        ),
        (
            'Osc Mod',
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.pitch_mod_src_1).with_name('Mod-1 Source'),
                    use(Drift.pitch_mod_amt_1).with_name('Pitch Mod-1'),
                    use(Drift.pitch_mod_src_2).with_name('Mod-2 Source'),
                    use(Drift.pitch_mod_amt_2).with_name('Pitch Mod-2'),
                    use(Drift.shape_mod_src).with_name('Mod Source'),
                    use(Drift.osc_1_shape_mod_amt).with_name('Osc 1 Shape Mod'),
                    use(Drift.osc_retrig_on).with_name('Phase Reset'),
                    Drift.noise_gain,
                ),
            },
        ),
        (
            'Filters',
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.lp_freq).with_name('Low-Pass Filter'),
                    use(Drift.lp_res).with_name('Low-Pass Reso'),
                    use(Drift.lp_type).with_name('Low-Pass Type'),
                    use(Drift.hp_freq).with_name('High-Pass Filter'),
                    use(Drift.osc_1_flt_on).with_name('Filter Osc 1'),
                    use(Drift.osc_2_flt_on).with_name('Filter Osc 2'),
                    use(Drift.noise_on).with_name('Filter Noise'),
                    '',
                ),
            },
        ),
        (
            'Filter Mod',
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.key_lpf).with_name('Key > Low-Pass'),
                    use(Drift.lp_mod_src_1).with_name('Mod-1 Source'),
                    use(Drift.lp_mod_amt_1).with_name('Low-Pass Mod-1'),
                    use(Drift.lp_mod_src_2).with_name('Mod-2 Source'),
                    use(Drift.lp_mod_amt_2).with_name('Low-Pass Mod-2'),
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'Envelope 1',
            {
                BANK_PARAMETERS_KEY: (
                    Drift.env_1_attack,
                    Drift.env_1_decay,
                    Drift.env_1_sustain,
                    Drift.env_1_release,
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'Envelope 2',
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.env_2_attack).if_parameter(Drift.env_2_cyc_on).has_value('Env').else_use(Drift.cyc_env_tilt).with_name(
                        'Cycling Tilt',
                    ),
                    use(Drift.env_2_decay).if_parameter(Drift.env_2_cyc_on).has_value('Env').else_use(Drift.cyc_env_hold).with_name(
                        'Cycling Hold',
                    ),
                    use(Drift.env_2_sustain).if_parameter(Drift.env_2_cyc_on).has_value('Env').else_use(Drift.cyc_env_rate).with_name('Cycling Rate').if_parameter(Drift.cyc_env_mode).has_value('Freq').else_use(Drift.cyc_env_time).with_name('Cycling Time').if_parameter(Drift.cyc_env_mode).has_value('Time').else_use(Drift.cyc_env_ratio).with_name('Cycling Ratio').if_parameter(Drift.cyc_env_mode).has_value('Ratio').else_use(Drift.cyc_env_synced).with_name(
                        'Cycling Sync',
                    ),
                    use(Drift.env_2_release).if_parameter(Drift.env_2_cyc_on).has_value('Env').else_use(Drift.cyc_env_mode).with_name(
                        'Cycling Mode',
                    ),
                    use(Drift.env_2_cyc_on).with_name('Envelope 2 Mode'),
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'LFO',
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.lfo_wave).with_name('LFO Waveform'),
                    Drift.lfo_mode,
                    use(Drift.lfo_freq).if_parameter(Drift.lfo_mode).has_value('Freq').else_use(Drift.lfo_time).if_parameter(Drift.lfo_mode).has_value('Time').else_use(Drift.lfo_ratio).if_parameter(Drift.lfo_mode).has_value('Ratio').else_use(
                        Drift.lfo_synced,
                    ),
                    use(Drift.lfo_amount).with_name('LFO Amount'),
                    use(Drift.lfo_retrig_on).with_name('LFO Retrigger'),
                    use(Drift.lfo_mod_src).with_name('LFO Mod Source'),
                    use(Drift.lfo_mod_amt).with_name('LFO Modulation'),
                    '',
                ),
            },
        ),
        (
            'Mod 1 & 2',
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.mod_source_1).with_name('Mod-1 Source'),
                    use(Drift.mod_dest_1).with_name('Mod-1 Target'),
                    use(Drift.mod_matrix_amt_1).with_name('Mod-1 Amount'),
                    use(Drift.mod_source_2).with_name('Mod-2 Source'),
                    use(Drift.mod_dest_2).with_name('Mod-2 Target'),
                    use(Drift.mod_matrix_amt_2).with_name('Mod-2 Amount'),
                    '',
                    '',
                ),
            },
        ),
        (
            'Mod 3',
            {
                BANK_PARAMETERS_KEY: (
                    use(Drift.mod_source_3).with_name('Mod-3 Source'),
                    use(Drift.mod_dest_3).with_name('Mod-3 Target'),
                    use(Drift.mod_matrix_amt_3).with_name('Mod-3 Amount'),
                    use(Drift.vel_vol).with_name('Velocity > Vol'),
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Drift.voice_mode,
                    use('').if_parameter(Drift.voice_mode).has_value('Poly').else_use(Drift.thickness).with_name('Mono Thickness').if_parameter(Drift.voice_mode).has_value('Mono').else_use(Drift.spread).with_name('Stereo Spread').if_parameter(Drift.voice_mode).has_value('Stereo').else_use(Drift.strength).with_name('Unison Strength').if_parameter(Drift.voice_mode).has_value(
                        'Unison',
                    ),
                    use(Drift.voice_count).with_name('Voices'),
                    Drift.drift,
                    use(Drift.legato_on).with_name('Legato'),
                    Drift.glide_time,
                    Drift.transpose,
                    Drift.volume,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['DrumCell'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(DrumCell.transpose).if_shift(False).else_use(DrumCell.detune),
                    DrumCell.start,
                    DrumCell.attack,
                    DrumCell.hold,
                    use(DrumCell.decay).if_shift(False).else_use(DrumCell.length),
                    use(DrumCell.fx_type).with_name('Playback Effect'),
                    use(DrumCell.pitch_env_amt).with_name('Pitch Env Amount').if_parameter(DrumCell.fx_type).has_value('Pitch Env').else_use(DrumCell.sub_amt).with_name('Sub Amount').if_parameter(DrumCell.fx_type).has_value('Sub Osc').else_use(DrumCell.noise_amt).with_name('Noise Amount').if_parameter(DrumCell.fx_type).has_value('Noise').else_use(DrumCell.loop_offset).if_parameter(DrumCell.fx_type).has_value('Loop').else_use(DrumCell.stretch_factor).if_parameter(DrumCell.fx_type).has_value('Stretch').else_use(DrumCell.punch_amt).with_name('Punch Amount').if_parameter(DrumCell.fx_type).has_value('Punch').else_use(DrumCell._8_bit_rate).if_parameter(DrumCell.fx_type).has_value('8-Bit').else_use(DrumCell.fm_amt).with_name('FM Amount').if_parameter(DrumCell.fx_type).has_value('FM').else_use(DrumCell.rm_amt).with_name(
                        'Ring Mod Amt',
                    ),
                    use(DrumCell.pitch_env_decay).if_parameter(DrumCell.fx_type).has_value('Pitch Env').else_use(DrumCell.sub_freq).with_name('Sub Frequency').if_parameter(DrumCell.fx_type).has_value('Sub Osc').else_use(DrumCell.noise_color).with_name('Noise Frequency').if_parameter(DrumCell.fx_type).has_value('Noise').else_use(DrumCell.loop_length).if_parameter(DrumCell.fx_type).has_value('Loop').else_use(DrumCell.grain_size).if_parameter(DrumCell.fx_type).has_value('Stretch').else_use(DrumCell.punch_release).if_parameter(DrumCell.fx_type).has_value('Punch').else_use(DrumCell._8_bit_flt_decay).with_name('8-Bit Decay').if_parameter(DrumCell.fx_type).has_value('8-Bit').else_use(DrumCell.fm_freq).with_name('FM Frequency').if_parameter(DrumCell.fx_type).has_value('FM').else_use(DrumCell.rm_freq).with_name(
                        'Ring Mod Freq',
                    ),
                ),
            },
        ),
        (
            'Filter & Setup',
            {
                BANK_PARAMETERS_KEY: (
                    use(DrumCell.filter_freq).with_name('Filter Frequency'),
                    use(DrumCell.filter_gain).if_parameter(DrumCell.filter_type).has_value('Peak').else_use(DrumCell.filter_res).with_name(
                        'Filter Resonance',
                    ),
                    DrumCell.filter_type,
                    use(DrumCell.env_mode).with_name('Envelope Mode'),
                    '',
                    use(DrumCell.mod_dest).with_name('Velocity > {}'.format(ELLIPSIS_CHAR)),
                    use(DrumCell.vel_vol).with_name('Velocity > Vol').if_shift(True).else_use(DrumCell.mod_amt).with_name('Velocity > Filter').if_parameter(DrumCell.mod_dest).has_value('Filter').else_use(DrumCell.mod_amt).with_name('Velocity > Attack').if_parameter(DrumCell.mod_dest).has_value('Attack').else_use(DrumCell.mod_amt).with_name('Velocity > Hold').if_parameter(DrumCell.mod_dest).has_value('Hold').else_use(DrumCell.mod_amt).with_name('Velocity > Decay').if_parameter(DrumCell.mod_dest).has_value('Decay').else_use(DrumCell.mod_amt).with_name('Velocity > FX 1').if_parameter(DrumCell.mod_dest).has_value('FX 1').else_use(DrumCell.mod_amt).with_name(
                        'Velocity > FX 2',
                    ),
                    DrumCell.pan,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['PhaserNew'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    PhaserNew.mode,
                    use(PhaserNew.lfo_1_synced).with_name('Rate').if_parameter(PhaserNew.lfo_1_sync).has_value('On').else_use(PhaserNew.lfo_1_freq).with_name(
                        'Frequency',
                    ),
                    PhaserNew.lfo_amount,
                    PhaserNew.feedback,
                    use('Center Freq').if_parameter(PhaserNew.mode).has_value('Phaser').else_use(PhaserNew.flanger_time).if_parameter(PhaserNew.mode).has_value('Flanger').else_use(PhaserNew.doubler_time).if_parameter(PhaserNew.mode).has_value(
                        'Doubler',
                    ),
                    PhaserNew.notches,
                    PhaserNew.warmth,
                    PhaserNew.dry_wet,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['Redux2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Redux2.sample_rate,
                    Redux2.jitter,
                    Redux2.bit_depth,
                    use(Redux2.quantizer_shape).with_name('Shape'),
                    use(Redux2.pre_filter_on).with_name('Pre-Filter'),
                    use(Redux2.post_filter_on).with_name('Post-Filter'),
                    use(Redux2.post_filter).with_name('Post-Filter Freq'),
                    Redux2.dry_wet,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['Reverb'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Reverb.decay_time,
                    Reverb.room_size,
                    Reverb.input_freq,
                    Reverb.predelay,
                    Reverb.stereo_image,
                    use(Reverb.lowshelf_gain).with_name('Lo Shelf Gain'),
                    use(Reverb.diff_hi_freq).with_name('Hi Filter Freq').if_parameter(Reverb.diff_hi_type).has_value('Lowpass').else_use(Reverb.hishelf_gain).with_name(
                        'Hi Shelf Gain',
                    ),
                    Reverb.dry_wet,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['Saturator'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Saturator.drive,
                    Saturator.type,
                    use(Saturator.color_amt_low).with_name('Color Low'),
                    use(Saturator.color_freq).with_name('Color Frequency'),
                    Saturator.color_width,
                    use(Saturator.color_amt_hi).with_name('Color High'),
                    Saturator.output,
                    Saturator.dry_wet,
                ),
            },
        ),
    ),
)
CUSTOM_BANK_DEFINITIONS['OriginalSimpler'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(OriginalSimpler.transpose).if_shift(False).else_use(OriginalSimpler.detune),
                    use(OriginalSimpler.ve_attack).with_name('Attack').if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.start).if_parameter(OriginalSimpler.mode).does_not_have_value('Slicing').else_use(OriginalSimpler.sensitivity).if_parameter(OriginalSimpler.slice_by).has_value('Transient').else_use(OriginalSimpler.division).if_parameter(OriginalSimpler.slice_by).has_value('Beat').else_use(OriginalSimpler.regions).if_parameter(OriginalSimpler.slice_by).has_value('Region').else_use(
                        '',
                    ),
                    use(OriginalSimpler.nudge).if_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.ve_decay).with_name('Decay').if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.ve_attack).with_name('Attack').if_parameter(OriginalSimpler.mode).has_value('Classic').else_use(
                        OriginalSimpler.end,
                    ),
                    use(OriginalSimpler.ve_sustain).with_name('Sustain').if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.ve_decay).with_name('Decay').if_parameter(OriginalSimpler.mode).has_value('Classic').else_use(
                        OriginalSimpler.fade_in,
                    ),
                    use(OriginalSimpler.s_length).with_name('Playback Length').if_shift(True).and_parameter(OriginalSimpler.mode).has_value('Classic').else_use(OriginalSimpler.ve_release).with_name('Release').if_parameter(OriginalSimpler.multi_sample).has_value('On').or_parameter(OriginalSimpler.mode).has_value('Classic').else_use(
                        OriginalSimpler.fade_out,
                    ),
                    use(OriginalSimpler.filter_freq).with_name('Filter Frequency'),
                    use(OriginalSimpler.filter_res).with_name('Filter Resonance'),
                    use(OriginalSimpler.filt_lfo).with_name('Filter LFO').if_shift(False).else_use(OriginalSimpler.l_rate).with_name('LFO Rate').if_parameter(OriginalSimpler.l_sync).has_value('Free').else_use(OriginalSimpler.l_sync_rate).with_name(
                        'LFO Rate',
                    ),
                ),
            },
        ),
        (
            'Setup',
            {
                BANK_PARAMETERS_KEY: (
                    OriginalSimpler.filter_type,
                    use(OriginalSimpler.ve_mode).with_name('Envelope Mode'),
                    '',
                    '',
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
