from _Generic.device_parameters import Amp, AutoFilter, AutoFilter2, AutoPan, AutoPan2, BeatRepeat, Cabinet, ChannelEq, Chorus, Chorus2, Collision, Compressor2, Corpus, Delay, Drift, DrumBuss, DrumCell, Echo, Eq8, Erosion, Erosion2, FilterDelay, FilterEQ3, Flanger, FrequencyShifter, Gate, GlueCompressor, GrainDelay, Hybrid, InstrumentImpulse, InstrumentMeld, InstrumentVector, Limiter, Looper, LoungeLizard, MidiArpeggiator, MidiCcControl, MidiChord, MidiNoteLength, MidiPitcher, MidiRandom, MidiScale, MidiVelocity, MultibandDynamics, MultiSampler, Operator, OriginalSimpler, Overdrive, Pedal, Phaser, PhaserNew, ProxyAudioEffectDevice, RackDevice, Redux, Redux2, Resonator, Reverb, Roar, Saturator, Shifter, Spectral, StereoGain, StringStudio, Transmute, Tube, UltraAnalog, Vinyl, Vocoder
from ableton.v2.base.collection import IndexedDict
from . import BANK_MAIN_KEY, BANK_PARAMETERS_KEY, use
BANK_DEFINITIONS = {}


def _meld_drop_oscillator_section(x):
    return x.replace('A Osc ', '').replace('B Osc ', '')


RACK_BANKS = IndexedDict(
    (
        (
            'Macros',
            {
                BANK_PARAMETERS_KEY: (
                    RackDevice.macro_1,
                    RackDevice.macro_2,
                    RackDevice.macro_3,
                    RackDevice.macro_4,
                    RackDevice.macro_5,
                    RackDevice.macro_6,
                    RackDevice.macro_7,
                    RackDevice.macro_8,
                ),
            },
        ),
        (
            'Macros 2',
            {
                BANK_PARAMETERS_KEY: (
                    RackDevice.macro_9,
                    RackDevice.macro_10,
                    RackDevice.macro_11,
                    RackDevice.macro_12,
                    RackDevice.macro_13,
                    RackDevice.macro_14,
                    RackDevice.macro_15,
                    RackDevice.macro_16,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['AudioEffectGroupDevice'] = RACK_BANKS
BANK_DEFINITIONS['MidiEffectGroupDevice'] = RACK_BANKS
BANK_DEFINITIONS['InstrumentGroupDevice'] = RACK_BANKS
BANK_DEFINITIONS['DrumGroupDevice'] = RACK_BANKS
BANK_DEFINITIONS['Amp'] = IndexedDict(
    (
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Amp.amp_type,
                    Amp.bass,
                    Amp.middle,
                    Amp.treble,
                    Amp.presence,
                    Amp.input_gain,
                    Amp.volume,
                    Amp.dry_wet,
                ),
            },
        ),
        ('Dual/Mono', {BANK_PARAMETERS_KEY: (Amp.dual_mono, '', '', '', '', '', '', '')}),
    ),
)
BANK_DEFINITIONS['UltraAnalog'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    UltraAnalog.f1_freq,
                    UltraAnalog.f1_resonance,
                    UltraAnalog.osc1_shape,
                    UltraAnalog.osc1_octave,
                    UltraAnalog.osc2_shape,
                    UltraAnalog.osc2_octave,
                    UltraAnalog.osc2_detune,
                    UltraAnalog.volume,
                ),
            },
        ),
        (
            'Oscillators',
            {
                BANK_PARAMETERS_KEY: (
                    UltraAnalog.osc1_level,
                    UltraAnalog.osc1_octave,
                    UltraAnalog.osc1_semi,
                    UltraAnalog.osc1_shape,
                    UltraAnalog.osc2_level,
                    UltraAnalog.osc2_octave,
                    UltraAnalog.osc2_semi,
                    UltraAnalog.osc2_shape,
                ),
            },
        ),
        (
            'Filters',
            {
                BANK_PARAMETERS_KEY: (
                    UltraAnalog.osc1_balance,
                    UltraAnalog.f1_freq,
                    UltraAnalog.f1_resonance,
                    UltraAnalog.f1_type,
                    UltraAnalog.osc2_balance,
                    UltraAnalog.f2_freq,
                    UltraAnalog.f2_resonance,
                    UltraAnalog.f2_type,
                ),
            },
        ),
        (
            'Filter Envelopes',
            {
                BANK_PARAMETERS_KEY: (
                    UltraAnalog.feg1_attack,
                    UltraAnalog.feg1_decay,
                    UltraAnalog.feg1_sustain,
                    UltraAnalog.feg1_rel,
                    UltraAnalog.feg2_attack,
                    UltraAnalog.feg2_decay,
                    UltraAnalog.feg2_sustain,
                    UltraAnalog.feg2_rel,
                ),
            },
        ),
        (
            'Filter Modulation',
            {
                BANK_PARAMETERS_KEY: (
                    UltraAnalog.f1_on_off,
                    UltraAnalog.f1_freq_lfo,
                    UltraAnalog.f1_freq_env,
                    UltraAnalog.f1_res_lfo,
                    UltraAnalog.f2_on_off,
                    UltraAnalog.f2_freq_lfo,
                    UltraAnalog.f2_freq_env,
                    UltraAnalog.f2_res_lfo,
                ),
            },
        ),
        (
            'Volume Envelopes',
            {
                BANK_PARAMETERS_KEY: (
                    UltraAnalog.aeg1_attack,
                    UltraAnalog.aeg1_decay,
                    UltraAnalog.aeg1_sustain,
                    UltraAnalog.aeg1_rel,
                    UltraAnalog.aeg2_attack,
                    UltraAnalog.aeg2_decay,
                    UltraAnalog.aeg2_sustain,
                    UltraAnalog.aeg2_rel,
                ),
            },
        ),
        (
            'Mix',
            {
                BANK_PARAMETERS_KEY: (
                    UltraAnalog.amp1_level,
                    UltraAnalog.amp1_pan,
                    UltraAnalog.lfo1_shape,
                    use(UltraAnalog.lfo1_speed).if_parameter(UltraAnalog.lfo1_sync).has_value('Hertz').else_use(
                        UltraAnalog.lfo1_sncrate,
                    ),
                    UltraAnalog.amp2_level,
                    UltraAnalog.amp2_pan,
                    UltraAnalog.lfo2_shape,
                    use(UltraAnalog.lfo2_speed).if_parameter(UltraAnalog.lfo2_sync).has_value('Hertz').else_use(
                        UltraAnalog.lfo2_sncrate,
                    ),
                ),
            },
        ),
        (
            'Output',
            {
                BANK_PARAMETERS_KEY: (
                    UltraAnalog.volume,
                    UltraAnalog.noise_on_off,
                    UltraAnalog.noise_level,
                    UltraAnalog.noise_color,
                    UltraAnalog.unison_on_off,
                    UltraAnalog.unison_detune,
                    UltraAnalog.vib_on_off,
                    UltraAnalog.vib_amount,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MidiArpeggiator'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    MidiArpeggiator.style,
                    use(MidiArpeggiator.synced_rate).if_parameter(MidiArpeggiator.sync_on).has_value('On').else_use(
                        MidiArpeggiator.free_rate,
                    ),
                    MidiArpeggiator.gate,
                    MidiArpeggiator.offset,
                    MidiArpeggiator.hold_on,
                    MidiArpeggiator.tranpose_key,
                    MidiArpeggiator.transp_steps,
                    MidiArpeggiator.transp_dist,
                ),
            },
        ),
        (
            'Rhythm',
            {
                BANK_PARAMETERS_KEY: (
                    MidiArpeggiator.sync_on,
                    use(MidiArpeggiator.synced_rate).if_parameter(MidiArpeggiator.sync_on).has_value('On').else_use(
                        MidiArpeggiator.free_rate,
                    ),
                    MidiArpeggiator.groove,
                    MidiArpeggiator.offset,
                    MidiArpeggiator.repeats,
                    MidiArpeggiator.gate,
                    MidiArpeggiator.retrigger_mode,
                    MidiArpeggiator.ret_interval,
                ),
            },
        ),
        (
            'Pitch/Vel.',
            {
                BANK_PARAMETERS_KEY: (
                    MidiArpeggiator.tranpose_mode,
                    MidiArpeggiator.tranpose_key,
                    MidiArpeggiator.transp_steps,
                    MidiArpeggiator.transp_dist,
                    MidiArpeggiator.velocity_on,
                    MidiArpeggiator.vel_retrigger,
                    MidiArpeggiator.velocity_decay,
                    MidiArpeggiator.velocity_target,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['AutoFilter'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(AutoFilter.filter_type).if_parameter(AutoFilter.filter_type).is_available(True).else_use(
                        AutoFilter.filter_type_legacy,
                    ),
                    use(AutoFilter.frequency),
                    use(AutoFilter.resonance).if_parameter(AutoFilter.resonance).is_available(True).else_use(
                        AutoFilter.resonance_legacy,
                    ),
                    use(AutoFilter.filter_circuit_lp_hp).if_parameter(AutoFilter.filter_type).has_value_in(('Lowpass', 'Highpass')).else_use(
                        AutoFilter.filter_circuit_bp_no_morph,
                    ),
                    use(AutoFilter.morph).if_parameter(AutoFilter.filter_type).has_value('Morph').else_use(AutoFilter.drive).if_parameter(AutoFilter.drive).is_available(
                        True,
                    ),
                    AutoFilter.lfo_amount,
                    AutoFilter.lfo_sync,
                    use(AutoFilter.lfo_frequency).if_parameter(AutoFilter.lfo_sync).has_value('Free').else_use(
                        AutoFilter.lfo_sync_rate,
                    ),
                ),
            },
        ),
        (
            'Envelope',
            {
                BANK_PARAMETERS_KEY: (
                    use(AutoFilter.filter_type).if_parameter(AutoFilter.filter_type).is_available(True).else_use(
                        AutoFilter.filter_type_legacy,
                    ),
                    use(AutoFilter.frequency),
                    use(AutoFilter.resonance).if_parameter(AutoFilter.resonance).is_available(True).else_use(
                        AutoFilter.resonance_legacy,
                    ),
                    use(AutoFilter.morph).if_parameter(AutoFilter.filter_type).has_value('Morph').else_use(AutoFilter.drive).if_parameter(AutoFilter.drive).is_available(
                        True,
                    ),
                    use(AutoFilter.slope).if_parameter(AutoFilter.slope).is_available(True),
                    AutoFilter.env_attack,
                    AutoFilter.env_release,
                    AutoFilter.env_modulation,
                ),
            },
        ),
        (
            'LFO',
            {
                BANK_PARAMETERS_KEY: (
                    AutoFilter.lfo_amount,
                    AutoFilter.lfo_waveform,
                    AutoFilter.lfo_sync,
                    use(AutoFilter.lfo_frequency).if_parameter(AutoFilter.lfo_sync).has_value('Free').else_use(
                        AutoFilter.lfo_sync_rate,
                    ),
                    use(AutoFilter.lfo_offset).if_parameter(AutoFilter.lfo_sync).has_value('Sync').else_use(
                        AutoFilter.lfo_stereo_mode,
                    ),
                    use(AutoFilter.lfo_phase).if_parameter(AutoFilter.lfo_sync).has_value('Sync').or_parameter(AutoFilter.lfo_stereo_mode).has_value('Phase').else_use(
                        AutoFilter.lfo_spin,
                    ),
                    AutoFilter.lfo_quantize_on,
                    AutoFilter.lfo_quantize_rate,
                ),
            },
        ),
        (
            'Sidechain',
            {
                BANK_PARAMETERS_KEY: (
                    AutoFilter.s_c_on,
                    AutoFilter.s_c_mix,
                    AutoFilter.s_c_gain,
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
BANK_DEFINITIONS['AutoFilter2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    AutoFilter2.filter_type,
                    use(AutoFilter2.control).if_parameter(AutoFilter2.filter_type).has_value('DJ').else_use(AutoFilter2.pitch).if_parameter(AutoFilter2.filter_type).has_value('Vowel').else_use(
                        AutoFilter2.frequency,
                    ),
                    use(AutoFilter2.formant).if_parameter(AutoFilter2.filter_type).has_value('Vowel').else_use(
                        AutoFilter2.resonance,
                    ),
                    AutoFilter2.filter_morph,
                    AutoFilter2.circuit,
                    AutoFilter2.drive,
                    AutoFilter2.output,
                    AutoFilter2.dry_wet,
                ),
            },
        ),
        (
            'LFO',
            {
                BANK_PARAMETERS_KEY: (
                    AutoFilter2.lfo_wave,
                    AutoFilter2.lfo_amount,
                    AutoFilter2.lfo_mode,
                    use(AutoFilter2.lfo_freq).if_parameter(AutoFilter2.lfo_mode).has_value('Rate').else_use(AutoFilter2.lfo_16th).if_parameter(AutoFilter2.lfo_mode).has_value('Sixteenth').else_use(AutoFilter2.lfo_time).if_parameter(AutoFilter2.lfo_mode).has_value('Time').else_use(
                        AutoFilter2.lfo_synced,
                    ),
                    AutoFilter2.lfo_stereo_mode,
                    use(AutoFilter2.lfo_phase).if_parameter(AutoFilter2.lfo_stereo_mode).has_value('Phase').else_use(
                        AutoFilter2.lfo_spin,
                    ),
                    AutoFilter2.lfo_offset,
                    AutoFilter2.lfo_morph,
                ),
            },
        ),
        (
            'Envelope',
            {
                BANK_PARAMETERS_KEY: (
                    AutoFilter2.env_amount,
                    AutoFilter2.env_hold_on,
                    AutoFilter2.env_attack,
                    AutoFilter2.env_release,
                    AutoFilter2.s_c_eq_on,
                    AutoFilter2.s_c_eq_type,
                    AutoFilter2.s_c_eq_freq,
                    use(AutoFilter2.s_c_eq_q).if_parameter(AutoFilter2.s_c_eq_type).has_value('High pass').else_use(AutoFilter2.s_c_eq_q).if_parameter(AutoFilter2.s_c_eq_type).has_value('Low pass').else_use(AutoFilter2.s_c_eq_q).if_parameter(AutoFilter2.s_c_eq_type).has_value('Band pass').else_use(
                        AutoFilter2.s_c_eq_gain,
                    ),
                ),
            },
        ),
        (
            'Quantization',
            {
                BANK_PARAMETERS_KEY: (
                    AutoFilter2.lfo_q_mode,
                    use(AutoFilter2.lfo_steps).if_parameter(AutoFilter2.lfo_q_mode).has_value('Steps').else_use(
                        AutoFilter2.lfo_sh,
                    ),
                    AutoFilter2.env_sh_on,
                    AutoFilter2.env_sh,
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['AutoPan'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    AutoPan.amount,
                    AutoPan.shape,
                    AutoPan.invert,
                    AutoPan.waveform,
                    AutoPan.lfo_type,
                    use(AutoPan.sync_rate).if_parameter(AutoPan.lfo_type).has_value('Beats').else_use(
                        AutoPan.frequency,
                    ),
                    use(AutoPan.stereo_mode).if_parameter(AutoPan.lfo_type).has_value('Frequency').else_use(
                        AutoPan.offset,
                    ),
                    use(AutoPan.width_random).if_parameter(AutoPan.waveform).has_value('S&H Width').else_use(AutoPan.phase).if_parameter(AutoPan.lfo_type).has_value('Beats').else_use(AutoPan.spin).if_parameter(AutoPan.stereo_mode).has_value('Spin').else_use(
                        AutoPan.phase,
                    ),
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['AutoPan2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    AutoPan2.lfo_amount,
                    use(AutoPan2.lfo_freq).if_parameter(AutoPan2.lfo_mode).has_value('Rate').else_use(AutoPan2.lfo_time).if_parameter(AutoPan2.lfo_mode).has_value('Time').else_use(AutoPan2.lfo_16th).if_parameter(AutoPan2.lfo_mode).has_value('16th').else_use(
                        AutoPan2.lfo_synced,
                    ),
                    AutoPan2.lfo_mode,
                    use(AutoPan2.lfo_wave).if_parameter(AutoPan2.mode).has_value('Panning').else_use(
                        AutoPan2.lfo_invert,
                    ),
                    use(AutoPan2.lfo_morph).if_parameter(AutoPan2.mode).has_value('Panning').else_use(
                        AutoPan2.tremolo_morph,
                    ),
                    use(AutoPan2.harmonic).if_parameter(AutoPan2.mode).has_value('Tremolo').else_use(AutoPan2.lfo_phase).if_parameter(AutoPan2.lfo_stereo_mode).has_value('Phase').else_use(
                        AutoPan2.lfo_spin,
                    ),
                    AutoPan2.lfo_attack,
                    use(AutoPan2.dyn_lfo_mod).with_name('Dynamic Mod'),
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['BeatRepeat'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    BeatRepeat.grid,
                    BeatRepeat.interval,
                    BeatRepeat.offset,
                    BeatRepeat.gate,
                    BeatRepeat.pitch,
                    BeatRepeat.pitch_decay,
                    BeatRepeat.variation,
                    BeatRepeat.chance,
                ),
            },
        ),
        (
            'Filt/Mix',
            {
                BANK_PARAMETERS_KEY: (
                    BeatRepeat.filter_on,
                    BeatRepeat.filter_freq,
                    BeatRepeat.filter_width,
                    '',
                    BeatRepeat.mix_type,
                    BeatRepeat.volume,
                    BeatRepeat.decay,
                    BeatRepeat.chance,
                ),
            },
        ),
        (
            'Repeat Rate',
            {
                BANK_PARAMETERS_KEY: (
                    BeatRepeat.repeat,
                    BeatRepeat.interval,
                    BeatRepeat.offset,
                    BeatRepeat.gate,
                    BeatRepeat.grid,
                    BeatRepeat.block_triplets,
                    BeatRepeat.variation,
                    BeatRepeat.variation_type,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Cabinet'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Cabinet.cabinet_type,
                    Cabinet.microphone_type,
                    Cabinet.microphone_position,
                    Cabinet.dual_mono,
                    '',
                    '',
                    '',
                    Cabinet.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MidiCcControl'] = IndexedDict(
    (
        (
            '1-8',
            {
                BANK_PARAMETERS_KEY: (
                    MidiCcControl.mod_wheel,
                    MidiCcControl.pitch_bend,
                    MidiCcControl.pressure,
                    MidiCcControl.custom_a,
                    MidiCcControl.custom_b,
                    MidiCcControl.custom_c,
                    MidiCcControl.custom_d,
                    MidiCcControl.custom_e,
                ),
            },
        ),
        (
            '9-16',
            {
                BANK_PARAMETERS_KEY: (
                    MidiCcControl.custom_f,
                    MidiCcControl.custom_g,
                    MidiCcControl.custom_h,
                    MidiCcControl.custom_i,
                    MidiCcControl.custom_j,
                    MidiCcControl.custom_k,
                    MidiCcControl.custom_l,
                    MidiCcControl.custom_m,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['ChannelEq'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    ChannelEq.highpass_on,
                    use(ChannelEq.low_gain).with_name('Low'),
                    use(ChannelEq.mid_gain).with_name('Mid'),
                    ChannelEq.mid_freq,
                    use(ChannelEq.high_gain).with_name('High'),
                    ChannelEq.output,
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MidiChord'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    MidiChord.shift1,
                    MidiChord.shift2,
                    MidiChord.shift3,
                    MidiChord.shift4,
                    MidiChord.shift5,
                    MidiChord.velocity5,
                    MidiChord.shift6,
                    MidiChord.velocity6,
                ),
            },
        ),
        (
            'Shift',
            {
                BANK_PARAMETERS_KEY: (
                    MidiChord.shift1,
                    MidiChord.shift2,
                    MidiChord.shift3,
                    MidiChord.shift4,
                    MidiChord.shift5,
                    MidiChord.shift6,
                    '',
                    '',
                ),
            },
        ),
        (
            'Shift %',
            {
                BANK_PARAMETERS_KEY: (
                    MidiChord.velocity1,
                    MidiChord.velocity2,
                    MidiChord.velocity3,
                    MidiChord.velocity4,
                    MidiChord.velocity5,
                    MidiChord.velocity6,
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Chorus'] = IndexedDict(
    (
        (
            'Chorus',
            {
                BANK_PARAMETERS_KEY: (
                    Chorus.lfo_amount,
                    Chorus.lfo_rate,
                    Chorus.delay_1_time,
                    Chorus.delay_1_hipass,
                    Chorus.delay_2_mode,
                    Chorus.delay_2_time,
                    Chorus.feedback,
                    Chorus.dry_wet,
                ),
            },
        ),
        (
            'Other',
            {
                BANK_PARAMETERS_KEY: (
                    Chorus.lfo_extend_on,
                    Chorus.polarity,
                    Chorus.link_on,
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
BANK_DEFINITIONS['Chorus2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Chorus2.mode,
                    Chorus2.rate,
                    Chorus2.amount,
                    Chorus2.feedback,
                    use(Chorus2.offset).if_parameter(Chorus2.mode).has_value('Vibrato').else_use(
                        Chorus2.width,
                    ),
                    Chorus2.output,
                    Chorus2.warmth,
                    Chorus2.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Collision'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Collision.res_1_brightness,
                    Collision.res_1_type,
                    Collision.mallet_stiffness,
                    Collision.mallet_noise_amount,
                    use(Collision.res_1_opening).if_parameter(Collision.res_1_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Collision.res_1_inharmonics,
                    ),
                    Collision.res_1_decay,
                    Collision.res_1_tune,
                    Collision.volume,
                ),
            },
        ),
        (
            'Mallet',
            {
                BANK_PARAMETERS_KEY: (
                    Collision.mallet_on_off,
                    Collision.mallet_volume,
                    Collision.mallet_noise_amount,
                    Collision.mallet_stiffness,
                    Collision.mallet_noise_color,
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'Noise',
            {
                BANK_PARAMETERS_KEY: (
                    Collision.noise_volume,
                    Collision.noise_filter_type,
                    Collision.noise_filter_freq,
                    Collision.noise_filter_q,
                    Collision.noise_attack,
                    Collision.noise_decay,
                    Collision.noise_sustain,
                    Collision.noise_release,
                ),
            },
        ),
        (
            'Resonator 1, Set A',
            {
                BANK_PARAMETERS_KEY: (
                    Collision.res_1_decay,
                    use(Collision.res_1_radius).if_parameter(Collision.res_1_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Collision.res_1_material,
                    ),
                    Collision.res_1_type,
                    Collision.res_1_quality,
                    Collision.res_1_tune,
                    Collision.res_1_fine_tune,
                    Collision.res_1_pitch_env,
                    Collision.res_1_pitch_env_time,
                ),
            },
        ),
        (
            'Resonator 1, Set B',
            {
                BANK_PARAMETERS_KEY: (
                    Collision.res_1_listening_l,
                    Collision.res_1_listening_r,
                    Collision.res_1_hit,
                    Collision.res_1_brightness,
                    Collision.res_1_decay,
                    use(Collision.res_1_radius).if_parameter(Collision.res_1_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Collision.res_1_material,
                    ),
                    use(Collision.res_1_opening).if_parameter(Collision.res_1_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Collision.res_1_inharmonics,
                    ),
                    Collision.res_1_ratio,
                ),
            },
        ),
        (
            'Resonator 2, Set A',
            {
                BANK_PARAMETERS_KEY: (
                    Collision.res_2_decay,
                    use(Collision.res_2_radius).if_parameter(Collision.res_2_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Collision.res_2_material,
                    ),
                    Collision.res_2_type,
                    Collision.res_2_quality,
                    Collision.res_2_tune,
                    Collision.res_2_fine_tune,
                    Collision.res_2_pitch_env,
                    Collision.res_2_pitch_env_time,
                ),
            },
        ),
        (
            'Resonator 2, Set B',
            {
                BANK_PARAMETERS_KEY: (
                    Collision.res_2_listening_l,
                    Collision.res_2_listening_r,
                    Collision.res_2_hit,
                    Collision.res_2_brightness,
                    Collision.res_2_decay,
                    use(Collision.res_2_radius).if_parameter(Collision.res_2_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Collision.res_2_material,
                    ),
                    use(Collision.res_2_opening).if_parameter(Collision.res_2_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Collision.res_2_inharmonics,
                    ),
                    Collision.res_2_ratio,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Compressor2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Compressor2.threshold,
                    use(Compressor2.expansion_ratio).if_parameter(Compressor2.model).has_value('Expand').else_use(
                        Compressor2.ratio,
                    ),
                    Compressor2.model,
                    Compressor2.knee,
                    Compressor2.attack,
                    Compressor2.release,
                    Compressor2.dry_wet,
                    Compressor2.output,
                ),
            },
        ),
        (
            'Sidechain',
            {
                BANK_PARAMETERS_KEY: (
                    Compressor2.s_c_on,
                    Compressor2.s_c_gain,
                    Compressor2.s_c_mix,
                    Compressor2.s_c_listen,
                    Compressor2.s_c_eq_on,
                    Compressor2.s_c_eq_type,
                    Compressor2.s_c_eq_freq,
                    use(Compressor2.s_c_eq_gain).if_parameter(Compressor2.s_c_eq_type).has_value_in(('Low Shelf', 'High Shelf', 'Bell')).else_use(
                        Compressor2.s_c_eq_q,
                    ),
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Compressor2.auto_release_on_off,
                    Compressor2.env_mode,
                    use(Compressor2.makeup).if_parameter(Compressor2.s_c_on).has_value('Off'),
                    Compressor2.lookahead,
                    '',
                    '',
                    Compressor2.dry_wet,
                    Compressor2.output,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Corpus'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Corpus.resonance_type,
                    Corpus.brightness,
                    Corpus.decay,
                    use(Corpus.radius).if_parameter(Corpus.resonance_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Corpus.material,
                    ),
                    use(Corpus.opening).if_parameter(Corpus.resonance_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Corpus.inharmonics,
                    ),
                    Corpus.ratio,
                    use(Corpus.transpose).if_parameter(Corpus.midi_frequency).has_value('On').else_use(
                        Corpus.tune,
                    ),
                    use(Corpus.dry_wet).with_name('Dry/Wet'),
                ),
            },
        ),
        (
            'Body',
            {
                BANK_PARAMETERS_KEY: (
                    Corpus.resonance_type,
                    Corpus.ratio,
                    Corpus.decay,
                    use(Corpus.radius).if_parameter(Corpus.resonance_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Corpus.material,
                    ),
                    use(Corpus.opening).if_parameter(Corpus.resonance_type).has_value_in(('Tube', 'Pipe')).else_use(
                        Corpus.inharmonics,
                    ),
                    Corpus.listening_l,
                    Corpus.listening_r,
                    Corpus.hit,
                ),
            },
        ),
        (
            'LFO',
            {
                BANK_PARAMETERS_KEY: (
                    Corpus.lfo_on,
                    Corpus.lfo_wave,
                    Corpus.lfo_amount,
                    Corpus.lfo_sync,
                    use(Corpus.lfo_freq).if_parameter(Corpus.lfo_sync).has_value('Free').else_use(
                        Corpus.lfo_synced,
                    ),
                    use(Corpus.lfo_stereo_mode).if_parameter(Corpus.lfo_sync).has_value('Free').else_use(
                        Corpus.offset,
                    ),
                    use(Corpus.phase).if_parameter(Corpus.lfo_sync).has_value('Sync').or_parameter(Corpus.lfo_stereo_mode).has_value('Phase').else_use(
                        Corpus.spin,
                    ),
                    '',
                ),
            },
        ),
        (
            'Tune & Sidechain',
            {
                BANK_PARAMETERS_KEY: (
                    Corpus.midi_frequency,
                    Corpus.midi_mode,
                    use(Corpus.transpose).if_parameter(Corpus.midi_frequency).has_value('On').else_use(
                        Corpus.tune,
                    ),
                    Corpus.fine,
                    Corpus.spread,
                    Corpus.brightness,
                    Corpus.note_off,
                    Corpus.off_decay,
                ),
            },
        ),
        (
            'Filter & Mix',
            {
                BANK_PARAMETERS_KEY: (
                    Corpus.filter_on_off,
                    Corpus.mid_freq,
                    Corpus.width,
                    Corpus.resonator_quality,
                    Corpus.bleed,
                    Corpus.gain,
                    use(Corpus.dry_wet).with_name('Dry/Wet'),
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Delay'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(Delay.l_sync_enum).with_name('DlayMd L'),
                    use(Delay.l_16th).if_parameter(Delay.l_sync).has_value('On').else_use(
                        Delay.l_time,
                    ),
                    Delay.l_offset,
                    use(Delay.r_sync_enum).with_name('DlayMd R').if_parameter(Delay.link).has_value('Off').else_use(Delay.l_sync_enum).with_name(
                        'DlayMd L',
                    ),
                    use(Delay.r_16th).if_parameter(Delay.r_sync).has_value('On').and_parameter(Delay.link).has_value('Off').else_use(Delay.r_time).if_parameter(Delay.link).has_value('Off').else_use(Delay.l_16th).if_parameter(Delay.l_sync).has_value('On').else_use(
                        Delay.l_time,
                    ),
                    Delay.r_offset,
                    Delay.feedback,
                    Delay.dry_wet,
                ),
            },
        ),
        (
            'Time',
            {
                BANK_PARAMETERS_KEY: (
                    Delay.smoothing,
                    Delay.link,
                    Delay.ping_pong,
                    Delay.l_offset,
                    Delay.r_offset,
                    Delay.freeze,
                    Delay.feedback,
                    Delay.dry_wet,
                ),
            },
        ),
        (
            'Filter/Mod',
            {
                BANK_PARAMETERS_KEY: (
                    Delay.filter_on,
                    Delay.filter_freq,
                    Delay.filter_width,
                    use(Delay.mod_lfo_freq).with_name('Filter Mod Rate'),
                    Delay.lfo_filter,
                    Delay.lfo_delay,
                    Delay.feedback,
                    Delay.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Drift'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Drift.osc_1_wave,
                    Drift.osc_1_shape,
                    Drift.osc_1_oct,
                    Drift.osc_1_gain,
                    Drift.osc_2_gain,
                    Drift.lp_freq,
                    Drift.lp_res,
                    Drift.volume,
                ),
            },
        ),
        (
            'Oscillator',
            {
                BANK_PARAMETERS_KEY: (
                    Drift.osc_1_wave,
                    Drift.osc_1_shape,
                    Drift.osc_1_oct,
                    Drift.osc_1_gain,
                    Drift.osc_2_wave,
                    Drift.osc_2_detune,
                    Drift.osc_2_oct,
                    Drift.osc_2_gain,
                ),
            },
        ),
        (
            'Filter',
            {
                BANK_PARAMETERS_KEY: (
                    Drift.lp_type,
                    Drift.lp_freq,
                    Drift.lp_res,
                    Drift.hp_freq,
                    Drift.lp_mod_src_1,
                    Drift.lp_mod_amt_1,
                    Drift.lp_mod_src_2,
                    Drift.lp_mod_amt_2,
                ),
            },
        ),
        (
            'Envelopes',
            {
                BANK_PARAMETERS_KEY: (
                    Drift.env_1_attack,
                    Drift.env_1_decay,
                    Drift.env_1_sustain,
                    Drift.env_1_release,
                    Drift.env_2_attack,
                    Drift.env_2_decay,
                    Drift.env_2_sustain,
                    Drift.env_2_release,
                ),
            },
        ),
        (
            'LFO',
            {
                BANK_PARAMETERS_KEY: (
                    Drift.lfo_wave,
                    Drift.lfo_mode,
                    use(Drift.lfo_freq).if_parameter(Drift.lfo_mode).has_value('Freq').else_use(Drift.lfo_ratio).if_parameter(Drift.lfo_mode).has_value('Ratio').else_use(Drift.lfo_time).if_parameter(Drift.lfo_mode).has_value('Time').else_use(
                        Drift.lfo_synced,
                    ),
                    Drift.lfo_amount,
                    Drift.cyc_env_tilt,
                    Drift.cyc_env_hold,
                    Drift.cyc_env_mode,
                    use(Drift.cyc_env_rate).if_parameter(Drift.cyc_env_mode).has_value('Freq').else_use(Drift.cyc_env_ratio).if_parameter(Drift.cyc_env_mode).has_value('Ratio').else_use(Drift.cyc_env_time).if_parameter(Drift.cyc_env_mode).has_value('Time').else_use(
                        Drift.cyc_env_synced,
                    ),
                ),
            },
        ),
        (
            'Modulation',
            {
                BANK_PARAMETERS_KEY: (
                    Drift.osc_1_shape_mod_amt,
                    Drift.pitch_mod_amt_1,
                    Drift.pitch_mod_amt_2,
                    Drift.lp_mod_amt_1,
                    Drift.lp_mod_amt_2,
                    Drift.lfo_mod_amt,
                    Drift.vel_vol,
                    '',
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Drift.voice_mode,
                    use('').if_parameter(Drift.voice_mode).has_value('Poly').else_use(Drift.thickness).if_parameter(Drift.voice_mode).has_value('Mono').else_use(Drift.spread).if_parameter(Drift.voice_mode).has_value('Stereo').else_use(Drift.strength).if_parameter(Drift.voice_mode).has_value(
                        'Unison',
                    ),
                    Drift.voice_count,
                    Drift.glide_time,
                    Drift.drift,
                    Drift.transpose,
                    Drift.noise_gain,
                    Drift.volume,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['DrumBuss'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    DrumBuss.drive,
                    DrumBuss.drive_type,
                    DrumBuss.crunch,
                    DrumBuss.boom_amt,
                    DrumBuss.trim,
                    DrumBuss.damping_freq,
                    DrumBuss.output,
                    DrumBuss.dry_wet,
                ),
            },
        ),
        (
            'Drive',
            {
                BANK_PARAMETERS_KEY: (
                    DrumBuss.drive,
                    DrumBuss.drive_type,
                    DrumBuss.transients,
                    DrumBuss.crunch,
                    DrumBuss.boom_freq,
                    DrumBuss.boom_amt,
                    DrumBuss.boom_decay,
                    DrumBuss.boom_audition,
                ),
            },
        ),
        (
            'Gain',
            {
                BANK_PARAMETERS_KEY: (
                    DrumBuss.trim,
                    DrumBuss.output,
                    DrumBuss.dry_wet,
                    DrumBuss.compressor_on,
                    DrumBuss.damping_freq,
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['DrumCell'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    DrumCell.start,
                    DrumCell.length,
                    DrumCell.transpose,
                    DrumCell.detune,
                    DrumCell.vel_vol,
                    DrumCell.env_mode,
                    DrumCell.pan,
                    DrumCell.volume,
                ),
            },
        ),
        (
            'Filter + FXs',
            {
                BANK_PARAMETERS_KEY: (
                    DrumCell.filter_on,
                    DrumCell.filter_type,
                    DrumCell.filter_freq,
                    DrumCell.filter_res,
                    DrumCell.fx_on,
                    DrumCell.fx_type,
                    use(DrumCell.pitch_env_amt).if_parameter(DrumCell.fx_type).has_value('Pitch Env').else_use(DrumCell.sub_amt).if_parameter(DrumCell.fx_type).has_value('Sub Osc').else_use(DrumCell.noise_amt).if_parameter(DrumCell.fx_type).has_value('Noise').else_use(DrumCell.loop_offset).if_parameter(DrumCell.fx_type).has_value('Loop').else_use(DrumCell.stretch_factor).if_parameter(DrumCell.fx_type).has_value('Stretch').else_use(DrumCell.punch_amt).if_parameter(DrumCell.fx_type).has_value('Punch').else_use(DrumCell._8_bit_rate).if_parameter(DrumCell.fx_type).has_value('8-Bit').else_use(DrumCell.fm_amt).if_parameter(DrumCell.fx_type).has_value('FM').else_use(DrumCell.rm_amt).if_parameter(DrumCell.fx_type).has_value(
                        'Ring Mod',
                    ),
                    use(DrumCell.pitch_env_decay).if_parameter(DrumCell.fx_type).has_value('Pitch Env').else_use(DrumCell.sub_freq).if_parameter(DrumCell.fx_type).has_value('Sub Osc').else_use(DrumCell.noise_color).if_parameter(DrumCell.fx_type).has_value('Noise').else_use(DrumCell.loop_length).if_parameter(DrumCell.fx_type).has_value('Loop').else_use(DrumCell.grain_size).if_parameter(DrumCell.fx_type).has_value('Stretch').else_use(DrumCell.punch_release).if_parameter(DrumCell.fx_type).has_value('Punch').else_use(DrumCell._8_bit_flt_decay).if_parameter(DrumCell.fx_type).has_value('8-Bit').else_use(DrumCell.fm_freq).if_parameter(DrumCell.fx_type).has_value('FM').else_use(DrumCell.rm_freq).if_parameter(DrumCell.fx_type).has_value(
                        'Ring Mod',
                    ),
                ),
            },
        ),
        (
            'Envelope + Mod',
            {
                BANK_PARAMETERS_KEY: (
                    DrumCell.env_mode,
                    DrumCell.attack,
                    DrumCell.hold,
                    DrumCell.decay,
                    DrumCell.vel_vol,
                    DrumCell.mod_dest,
                    DrumCell.mod_amt,
                    DrumCell.volume,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Tube'] = IndexedDict(
    (
        (
            'Character',
            {
                BANK_PARAMETERS_KEY: (
                    Tube.drive,
                    Tube.tube_type,
                    Tube.bias,
                    Tube.tone,
                    Tube.attack,
                    Tube.release,
                    Tube.envelope,
                    Tube.dry_wet,
                ),
            },
        ),
        ('Output', {BANK_PARAMETERS_KEY: ('', '', '', '', '', '', Tube.output, Tube.dry_wet)}),
    ),
)
BANK_DEFINITIONS['FilterEQ3'] = IndexedDict(
    (
        (
            'EQ',
            {
                BANK_PARAMETERS_KEY: (
                    FilterEQ3.lowon,
                    FilterEQ3.midon,
                    FilterEQ3.highon,
                    FilterEQ3.gainlo,
                    FilterEQ3.gainmid,
                    FilterEQ3.gainhi,
                    FilterEQ3.freqlo,
                    FilterEQ3.freqhi,
                ),
            },
        ),
        ('Slope', {BANK_PARAMETERS_KEY: (FilterEQ3.slope, '', '', '', '', '', '', '')}),
    ),
)
BANK_DEFINITIONS['Eq8'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Eq8._1_frequency_a,
                    Eq8._1_gain_a,
                    Eq8._2_frequency_a,
                    Eq8._2_gain_a,
                    Eq8._3_frequency_a,
                    Eq8._3_gain_a,
                    Eq8._4_frequency_a,
                    Eq8._4_gain_a,
                ),
            },
        ),
        (
            'Band On/Off',
            {
                BANK_PARAMETERS_KEY: (
                    Eq8._1_filter_on_a,
                    Eq8._2_filter_on_a,
                    Eq8._3_filter_on_a,
                    Eq8._4_filter_on_a,
                    Eq8._5_filter_on_a,
                    Eq8._6_filter_on_a,
                    Eq8._7_filter_on_a,
                    Eq8._8_filter_on_a,
                ),
            },
        ),
        (
            'Frequency',
            {
                BANK_PARAMETERS_KEY: (
                    Eq8._1_frequency_a,
                    Eq8._2_frequency_a,
                    Eq8._3_frequency_a,
                    Eq8._4_frequency_a,
                    Eq8._5_frequency_a,
                    Eq8._6_frequency_a,
                    Eq8._7_frequency_a,
                    Eq8._8_frequency_a,
                ),
            },
        ),
        (
            'Gain',
            {
                BANK_PARAMETERS_KEY: (
                    Eq8._1_gain_a,
                    Eq8._2_gain_a,
                    Eq8._3_gain_a,
                    Eq8._4_gain_a,
                    Eq8._5_gain_a,
                    Eq8._6_gain_a,
                    Eq8._7_gain_a,
                    Eq8._8_gain_a,
                ),
            },
        ),
        (
            'Resonance',
            {
                BANK_PARAMETERS_KEY: (
                    Eq8._1_q_a,
                    Eq8._2_q_a,
                    Eq8._3_q_a,
                    Eq8._4_q_a,
                    Eq8._5_q_a,
                    Eq8._6_q_a,
                    Eq8._7_q_a,
                    Eq8._8_q_a,
                ),
            },
        ),
        (
            'Filter Type',
            {
                BANK_PARAMETERS_KEY: (
                    Eq8._1_filter_type_a,
                    Eq8._2_filter_type_a,
                    Eq8._3_filter_type_a,
                    Eq8._4_filter_type_a,
                    Eq8._5_filter_type_a,
                    Eq8._6_filter_type_a,
                    Eq8._7_filter_type_a,
                    Eq8._8_filter_type_a,
                ),
            },
        ),
        (
            'Output',
            {BANK_PARAMETERS_KEY: (Eq8.adaptive_q, '', '', '', '', '', Eq8.scale, Eq8.output)},
        ),
        (
            'EQs 3-5',
            {
                BANK_PARAMETERS_KEY: (
                    Eq8._3_gain_a,
                    Eq8._3_frequency_a,
                    Eq8._3_q_a,
                    Eq8._4_gain_a,
                    Eq8._4_frequency_a,
                    Eq8._4_q_a,
                    Eq8._5_gain_a,
                    Eq8._5_frequency_a,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Echo'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(Echo.l_time).with_name('M Time').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync).has_value('Off').else_use(Echo.l_time).if_parameter(Echo.l_sync).has_value('Off').else_use(Echo.l_16th).with_name('M 16th').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync_mode).has_value('16th').else_use(Echo.l_16th).if_parameter(Echo.l_sync_mode).has_value('16th').else_use(Echo.l_synced).with_name('M Synced').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_synced,
                    ),
                    use(Echo.l_sync).with_name('M Sync').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_sync,
                    ),
                    use(Echo.l_sync_mode).with_name('M Sync Mode').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_sync_mode,
                    ),
                    Echo.hp_freq,
                    Echo.lp_freq,
                    Echo.feedback,
                    Echo.input_gain,
                    use(Echo.dry_wet).with_name('Dry/Wet'),
                ),
            },
        ),
        (
            'L/Mid',
            {
                BANK_PARAMETERS_KEY: (
                    use(Echo.l_time).with_name('M Time').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync).has_value('Off').else_use(Echo.l_time).if_parameter(Echo.l_sync).has_value('Off').else_use(Echo.l_16th).with_name('M 16th').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync_mode).has_value('16th').else_use(Echo.l_16th).if_parameter(Echo.l_sync_mode).has_value('16th').else_use(Echo.l_synced).with_name('M Synced').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_synced,
                    ),
                    use(Echo.l_sync).with_name('M Sync').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_sync,
                    ),
                    use(Echo.l_sync_mode).with_name('M Sync Mode').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_sync_mode,
                    ),
                    use(Echo.l_offset).with_name('M Offset').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_offset,
                    ),
                    Echo.link,
                    Echo.feedback,
                    Echo.fb_invert,
                    use(Echo.dry_wet).with_name('Dry/Wet'),
                ),
            },
        ),
        (
            'R/Side',
            {
                BANK_PARAMETERS_KEY: (
                    use(Echo.r_time).with_name('S Time').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.r_sync).has_value('Off').and_parameter(Echo.link).has_value('Off').else_use(Echo.r_time).if_parameter(Echo.r_sync).has_value('Off').and_parameter(Echo.link).has_value('Off').else_use(Echo.r_16th).with_name('S 16th').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.r_sync_mode).has_value('16th').and_parameter(Echo.link).has_value('Off').else_use(Echo.r_16th).if_parameter(Echo.r_sync_mode).has_value('16th').and_parameter(Echo.link).has_value('Off').else_use(Echo.r_synced).with_name('S Synced').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.link).has_value('Off').else_use(Echo.r_synced).if_parameter(Echo.link).has_value('Off').else_use(Echo.l_time).with_name('M Time').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync).has_value('Off').else_use(Echo.l_time).if_parameter(Echo.l_sync).has_value('Off').else_use(Echo.l_16th).with_name('M 16th').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync_mode).has_value('16th').else_use(Echo.l_16th).if_parameter(Echo.l_sync_mode).has_value('16th').else_use(Echo.l_synced).with_name('M Synced').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_synced,
                    ),
                    use(Echo.r_sync).with_name('S Sync').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.link).has_value('Off').else_use(Echo.r_sync).if_parameter(Echo.link).has_value('Off').else_use(Echo.l_sync).with_name('M Sync').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_sync,
                    ),
                    use(Echo.r_sync_mode).with_name('S Sync Mode').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.link).has_value('Off').else_use(Echo.r_sync_mode).if_parameter(Echo.link).has_value('Off').else_use(Echo.l_sync_mode).with_name('M Sync Mode').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.l_sync_mode,
                    ),
                    use(Echo.r_offset).with_name('S Offset').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                        Echo.r_offset,
                    ),
                    Echo.link,
                    Echo.feedback,
                    Echo.fb_invert,
                    use(Echo.dry_wet).with_name('Dry/Wet'),
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Echo.repitch,
                    Echo.channel_mode,
                    Echo.stereo_width,
                    '',
                    Echo.clip_dry,
                    Echo.input_gain,
                    Echo.output,
                    use(Echo.dry_wet).with_name('Dry/Wet'),
                ),
            },
        ),
        (
            'Filter',
            {
                BANK_PARAMETERS_KEY: (
                    Echo.filter_on,
                    Echo.hp_freq,
                    Echo.hp_res,
                    Echo.lp_freq,
                    Echo.lp_res,
                    Echo.input_gain,
                    Echo.output,
                    use(Echo.dry_wet).with_name('Dry/Wet'),
                ),
            },
        ),
        (
            'Modulation',
            {
                BANK_PARAMETERS_KEY: (
                    Echo.lfo_wave,
                    Echo.lfo_sync,
                    use(Echo.lfo_synced).if_parameter(Echo.lfo_sync).has_value('On').else_use(
                        Echo.lfo_freq,
                    ),
                    Echo.lfo_phase,
                    Echo.env_mix,
                    Echo.dly_mod,
                    Echo.flt_mod,
                    Echo.lfo_mod_x4,
                ),
            },
        ),
        (
            'Reverb',
            {
                BANK_PARAMETERS_KEY: (
                    Echo.reverb_level,
                    Echo.reverb_loc,
                    Echo.reverb_decay,
                    '',
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'Gate/Ducking',
            {
                BANK_PARAMETERS_KEY: (
                    Echo.gate_on,
                    Echo.gate_thr,
                    Echo.gate_release,
                    '',
                    Echo.duck_on,
                    Echo.duck_thr,
                    Echo.duck_release,
                    '',
                ),
            },
        ),
        (
            'Noise/Wobble',
            {
                BANK_PARAMETERS_KEY: (
                    Echo.noise_on,
                    Echo.noise_amt,
                    Echo.noise_mrph,
                    '',
                    Echo.wobble_on,
                    Echo.wobble_amt,
                    Echo.wobble_mrph,
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['LoungeLizard'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    LoungeLizard.m_stiffness,
                    LoungeLizard.m_force,
                    LoungeLizard.noise_amount,
                    LoungeLizard.f_tine_vol,
                    LoungeLizard.f_tone_vol,
                    LoungeLizard.f_release,
                    LoungeLizard.p_symmetry,
                    LoungeLizard.volume,
                ),
            },
        ),
        (
            'Mallet',
            {
                BANK_PARAMETERS_KEY: (
                    LoungeLizard.m_stiffness,
                    LoungeLizard.m_force,
                    LoungeLizard.noise_pitch,
                    LoungeLizard.noise_decay,
                    LoungeLizard.noise_amount,
                    LoungeLizard.m_stiff_vel,
                    LoungeLizard.m_force_vel,
                    LoungeLizard.volume,
                ),
            },
        ),
        (
            'Fork',
            {
                BANK_PARAMETERS_KEY: (
                    LoungeLizard.f_tine_color,
                    LoungeLizard.f_tine_decay,
                    LoungeLizard.f_tine_vol,
                    LoungeLizard.f_tone_vol,
                    LoungeLizard.f_tone_decay,
                    LoungeLizard.f_release,
                    LoungeLizard.f_tine_key,
                    LoungeLizard.volume,
                ),
            },
        ),
        (
            'Damper',
            {
                BANK_PARAMETERS_KEY: (
                    LoungeLizard.damp_tone,
                    LoungeLizard.damp_balance,
                    LoungeLizard.damp_amount,
                    '',
                    '',
                    '',
                    '',
                    LoungeLizard.volume,
                ),
            },
        ),
        (
            'Pickup',
            {
                BANK_PARAMETERS_KEY: (
                    LoungeLizard.p_symmetry,
                    LoungeLizard.p_distance,
                    LoungeLizard.p_amp_in,
                    LoungeLizard.p_amp_out,
                    LoungeLizard.pickup_model,
                    LoungeLizard.p_amp_key,
                    '',
                    LoungeLizard.volume,
                ),
            },
        ),
        (
            'Modulation',
            {
                BANK_PARAMETERS_KEY: (
                    LoungeLizard.m_stiff_vel,
                    LoungeLizard.m_stiff_key,
                    LoungeLizard.m_force_vel,
                    LoungeLizard.m_force_key,
                    LoungeLizard.noise_key,
                    LoungeLizard.f_tine_key,
                    LoungeLizard.p_amp_key,
                    LoungeLizard.volume,
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    LoungeLizard.kb_stretch,
                    LoungeLizard.pb_range,
                    '',
                    '',
                    LoungeLizard.voices,
                    LoungeLizard.semitone,
                    LoungeLizard.detune,
                    LoungeLizard.volume,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Erosion'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Erosion.mode,
                    Erosion.frequency,
                    Erosion.width,
                    Erosion.amount,
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Erosion2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Erosion2.amount,
                    Erosion2.noise_blend,
                    Erosion2.frequency,
                    Erosion2.filter_width,
                    Erosion2.stereo_width,
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['ProxyAudioEffectDevice'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    ProxyAudioEffectDevice.input_gain,
                    ProxyAudioEffectDevice.output_gain,
                    ProxyAudioEffectDevice.dry_wet,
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
BANK_DEFINITIONS['FilterDelay'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    FilterDelay._2_filter_freq,
                    FilterDelay._2_filter_width,
                    use(FilterDelay._2_time_delay).if_parameter(FilterDelay._2_delay_mode).has_value('Off').else_use(
                        FilterDelay._2_beat_delay,
                    ),
                    FilterDelay._2_feedback,
                    FilterDelay._1_volume,
                    FilterDelay._2_volume,
                    FilterDelay._3_volume,
                    FilterDelay.dry,
                ),
            },
        ),
        (
            'L Filter',
            {
                BANK_PARAMETERS_KEY: (
                    FilterDelay._1_input_on,
                    FilterDelay._1_filter_freq,
                    FilterDelay._1_filter_width,
                    FilterDelay._1_feedback,
                    FilterDelay._1_delay_mode,
                    use(FilterDelay._1_time_delay).if_parameter(FilterDelay._1_delay_mode).has_value('Off').else_use(
                        FilterDelay._1_beat_delay,
                    ),
                    FilterDelay._1_beat_swing,
                    FilterDelay._1_volume,
                ),
            },
        ),
        (
            'L+R Filter',
            {
                BANK_PARAMETERS_KEY: (
                    FilterDelay._2_input_on,
                    FilterDelay._2_filter_freq,
                    FilterDelay._2_filter_width,
                    FilterDelay._2_feedback,
                    FilterDelay._2_delay_mode,
                    use(FilterDelay._2_time_delay).if_parameter(FilterDelay._2_delay_mode).has_value('Off').else_use(
                        FilterDelay._2_beat_delay,
                    ),
                    FilterDelay._2_beat_swing,
                    FilterDelay._2_volume,
                ),
            },
        ),
        (
            'R Filter',
            {
                BANK_PARAMETERS_KEY: (
                    FilterDelay._3_input_on,
                    FilterDelay._3_filter_freq,
                    FilterDelay._3_filter_width,
                    FilterDelay._3_feedback,
                    FilterDelay._3_delay_mode,
                    use(FilterDelay._3_time_delay).if_parameter(FilterDelay._3_delay_mode).has_value('Off').else_use(
                        FilterDelay._3_beat_delay,
                    ),
                    FilterDelay._3_beat_swing,
                    FilterDelay._3_volume,
                ),
            },
        ),
        (
            'Mix',
            {
                BANK_PARAMETERS_KEY: (
                    FilterDelay._1_pan,
                    FilterDelay._2_pan,
                    FilterDelay._3_pan,
                    '',
                    FilterDelay._1_volume,
                    FilterDelay._2_volume,
                    FilterDelay._3_volume,
                    FilterDelay.dry,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Flanger'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Flanger.lfo_amount,
                    Flanger.sync,
                    use(Flanger.frequency).if_parameter(Flanger.sync).has_value('Free').else_use(
                        Flanger.sync_rate,
                    ),
                    Flanger.delay_time,
                    Flanger.hi_pass,
                    Flanger.env_modulation,
                    Flanger.feedback,
                    Flanger.dry_wet,
                ),
            },
        ),
        (
            'Envelope',
            {
                BANK_PARAMETERS_KEY: (
                    Flanger.env_attack,
                    Flanger.env_release,
                    Flanger.env_modulation,
                    Flanger.hi_pass,
                    Flanger.delay_time,
                    Flanger.feedback,
                    Flanger.polarity,
                    Flanger.dry_wet,
                ),
            },
        ),
        (
            'LFO / S&H',
            {
                BANK_PARAMETERS_KEY: (
                    Flanger.lfo_amount,
                    Flanger.lfo_waveform,
                    Flanger.sync,
                    use(Flanger.frequency).if_parameter(Flanger.sync).has_value('Free').else_use(
                        Flanger.sync_rate,
                    ),
                    use(Flanger.lfo_stereo_mode).if_parameter(Flanger.sync).has_value('Free').else_use(
                        Flanger.lfo_offset,
                    ),
                    use(Flanger.lfo_width_random).if_parameter(Flanger.lfo_waveform).has_value('S&H Width').else_use(Flanger.lfo_phase).if_parameter(Flanger.sync).has_value('Sync').or_parameter(Flanger.lfo_stereo_mode).has_value('Phase').else_use(
                        Flanger.lfo_spin,
                    ),
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['FrequencyShifter'] = IndexedDict(
    (
        (
            'FreqDrive',
            {
                BANK_PARAMETERS_KEY: (
                    FrequencyShifter.mode,
                    use(FrequencyShifter.ring_mod_frequency).if_parameter(FrequencyShifter.mode).has_value('Ring Modulation').else_use(
                        FrequencyShifter.coarse,
                    ),
                    FrequencyShifter.wide,
                    FrequencyShifter.fine,
                    FrequencyShifter.drive_on_off,
                    FrequencyShifter.drive,
                    FrequencyShifter.lfo_amount,
                    FrequencyShifter.dry_wet,
                ),
            },
        ),
        (
            'LFO / S&H',
            {
                BANK_PARAMETERS_KEY: (
                    FrequencyShifter.lfo_amount,
                    FrequencyShifter.lfo_waveform,
                    FrequencyShifter.sync,
                    use(FrequencyShifter.lfo_frequency).if_parameter(FrequencyShifter.sync).has_value('Free').else_use(
                        FrequencyShifter.sync_rate,
                    ),
                    use(FrequencyShifter.lfo_stereo_mode).if_parameter(FrequencyShifter.sync).has_value('Free').else_use(
                        FrequencyShifter.lfo_offset,
                    ),
                    use(FrequencyShifter.lfo_width_random).if_parameter(FrequencyShifter.lfo_waveform).has_value('S&H Width').else_use(FrequencyShifter.lfo_phase).if_parameter(FrequencyShifter.sync).has_value('Sync').or_parameter(FrequencyShifter.lfo_stereo_mode).has_value('Phase').else_use(
                        FrequencyShifter.lfo_spin,
                    ),
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Gate'] = IndexedDict(
    (
        (
            'Gate',
            {
                BANK_PARAMETERS_KEY: (
                    Gate.threshold,
                    Gate._return,
                    Gate.flipmode,
                    Gate.lookahead,
                    Gate.attack,
                    Gate.hold,
                    Gate.release,
                    Gate.floor,
                ),
            },
        ),
        (
            'Sidechain',
            {
                BANK_PARAMETERS_KEY: (
                    Gate.s_c_on,
                    Gate.s_c_gain,
                    Gate.s_c_mix,
                    Gate.s_c_listen,
                    Gate.s_c_eq_on,
                    Gate.s_c_eq_type,
                    Gate.s_c_eq_freq,
                    use(Gate.s_c_eq_gain).if_parameter(Gate.s_c_eq_type).has_value_in(('Low Shelf', 'High Shelf', 'Bell')).else_use(
                        Gate.s_c_eq_q,
                    ),
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['GlueCompressor'] = IndexedDict(
    (
        (
            'Compression',
            {
                BANK_PARAMETERS_KEY: (
                    GlueCompressor.threshold,
                    GlueCompressor.ratio,
                    GlueCompressor.attack,
                    GlueCompressor.release,
                    GlueCompressor.peak_clip_in,
                    GlueCompressor.range,
                    GlueCompressor.output,
                    GlueCompressor.dry_wet,
                ),
            },
        ),
        (
            'Sidechain',
            {
                BANK_PARAMETERS_KEY: (
                    GlueCompressor.s_c_on,
                    GlueCompressor.s_c_gain,
                    GlueCompressor.s_c_mix,
                    '',
                    GlueCompressor.s_c_eq_on,
                    GlueCompressor.s_c_eq_type,
                    GlueCompressor.s_c_eq_freq,
                    use(GlueCompressor.s_c_eq_gain).if_parameter(GlueCompressor.s_c_eq_type).has_value_in(('Low Shelf', 'High Shelf', 'Bell')).else_use(
                        GlueCompressor.s_c_eq_q,
                    ),
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['GrainDelay'] = IndexedDict(
    (
        (
            'Pitch',
            {
                BANK_PARAMETERS_KEY: (
                    GrainDelay.frequency,
                    GrainDelay.pitch,
                    GrainDelay.delay_mode,
                    use(GrainDelay.time_delay).if_parameter(GrainDelay.delay_mode).has_value('Off').else_use(
                        GrainDelay.beat_delay,
                    ),
                    GrainDelay.random,
                    GrainDelay.spray,
                    GrainDelay.feedback,
                    GrainDelay.drywet,
                ),
            },
        ),
        (
            'Time',
            {
                BANK_PARAMETERS_KEY: (
                    GrainDelay.delay_mode,
                    use(GrainDelay.time_delay).if_parameter(GrainDelay.delay_mode).has_value('Off').else_use(
                        GrainDelay.beat_delay,
                    ),
                    GrainDelay.beat_swing,
                    GrainDelay.feedback,
                    '',
                    '',
                    '',
                    GrainDelay.drywet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Hybrid'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(Hybrid.send_gain).with_name('Send'),
                    Hybrid.routing,
                    Hybrid.blend,
                    use(Hybrid.algo_type).with_name('Type'),
                    Hybrid.decay,
                    Hybrid.size,
                    use('').if_parameter(Hybrid.algo_type).has_value('Prism').else_use(Hybrid.ti_waveform).with_name('Wave').if_parameter(Hybrid.algo_type).has_value('Tides').else_use(Hybrid.modulation).with_name(
                        'Mod',
                    ),
                    Hybrid.dry_wet,
                ),
            },
        ),
        (
            'Algorithm Pg1',
            {
                BANK_PARAMETERS_KEY: (
                    use(Hybrid.algo_type).with_name('Type'),
                    Hybrid.decay,
                    Hybrid.size,
                    use(Hybrid.dh_shape).with_name('Shape').if_parameter(Hybrid.algo_type).has_value('Dark Hall').else_use(Hybrid.qz_low_damp).with_name('Low Damping').if_parameter(Hybrid.algo_type).has_value('Quartz').else_use(Hybrid.sh_pitch_shift).with_name('Pitch').if_parameter(Hybrid.algo_type).has_value('Shimmer').else_use(Hybrid.ti_tide).with_name('Tide').if_parameter(Hybrid.algo_type).has_value('Tides').else_use(Hybrid.pr_high_mult).with_name(
                        'High Mult',
                    ),
                    use(Hybrid.dh_bassmult).with_name('Bass Mult').if_parameter(Hybrid.algo_type).has_value('Dark Hall').else_use(Hybrid.qz_distance).with_name('Distance').if_parameter(Hybrid.algo_type).has_value('Quartz').else_use(Hybrid.sh_shimmer).with_name('Shimmer').if_parameter(Hybrid.algo_type).has_value('Shimmer').else_use(Hybrid.ti_rate).with_name('Rate').if_parameter(Hybrid.algo_type).has_value('Tides').else_use(Hybrid.pr_x_over).with_name(
                        'X Over',
                    ),
                    use('').if_parameter(Hybrid.algo_type).has_value('Prism').else_use(Hybrid.ti_waveform).with_name('Wave').if_parameter(Hybrid.algo_type).has_value('Tides').else_use(Hybrid.modulation).with_name(
                        'Mod',
                    ),
                    use(Hybrid.width).with_name('Stereo'),
                    Hybrid.dry_wet,
                ),
            },
        ),
        (
            'Algorithm Pg2',
            {
                BANK_PARAMETERS_KEY: (
                    use(Hybrid.algo_type).with_name('Type'),
                    use(Hybrid.pr_low_mult).with_name('Low Mult').if_parameter(Hybrid.algo_type).has_value('Prism').else_use(
                        Hybrid.damping,
                    ),
                    use(Hybrid.dh_bass_x).with_name('Bass X').if_parameter(Hybrid.algo_type).has_value('Dark Hall').else_use(Hybrid.diffusion).if_parameter(Hybrid.algo_type).has_value_in(('Quartz', 'Shimmer')).else_use(Hybrid.ti_phase).with_name('Phase').if_parameter(Hybrid.algo_type).has_value('Tides').else_use(
                        '',
                    ),
                    use(Hybrid.eq_pre_algo).with_name('Pre Algo'),
                    use(Hybrid.send_gain).with_name('Send'),
                    Hybrid.blend,
                    Hybrid.routing,
                    Hybrid.dry_wet,
                ),
            },
        ),
        (
            'EQ Pg1',
            {
                BANK_PARAMETERS_KEY: (
                    use(Hybrid.eq_pre_algo).with_name('Pre Algo'),
                    use(Hybrid.eq_lo_type).with_name('Low Type'),
                    use(Hybrid.eq_lo_freq).with_name('Low Freq'),
                    use(Hybrid.eq_low_gain).with_name('Low Gain').if_parameter(Hybrid.eq_lo_type).has_value('Shelf').else_use(Hybrid.eq_lo_slope).with_name(
                        'Low Slope',
                    ),
                    use(Hybrid.eq_hi_type).with_name('High Type'),
                    use(Hybrid.eq_hi_freq).with_name('High Freq'),
                    use(Hybrid.eq_hi_gain).if_parameter(Hybrid.eq_hi_type).has_value('Shelf').else_use(Hybrid.eq_hi_slope).with_name(
                        'High Slope',
                    ),
                    Hybrid.dry_wet,
                ),
            },
        ),
        (
            'EQ Pg2',
            {
                BANK_PARAMETERS_KEY: (
                    use(Hybrid.eq_pre_algo).with_name('Pre Algo'),
                    use(Hybrid.eq_peak_1_freq).with_name('2 Freq'),
                    use(Hybrid.eq_peak_1_q).with_name('2 Q'),
                    use(Hybrid.eq_peak_1_gain).with_name('2 Gain'),
                    use(Hybrid.eq_peak_2_freq).with_name('3 Freq'),
                    use(Hybrid.eq_peak_2_q).with_name('3 Q'),
                    use(Hybrid.eq_peak_2_gain).with_name('3 Gain'),
                    Hybrid.dry_wet,
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    use(Hybrid.send_gain).with_name('Send'),
                    use(Hybrid.predelay_sync),
                    use(Hybrid.predelay).if_parameter(Hybrid.predelay_sync).has_value('Off').else_use(Hybrid.predelay_16th).with_name(
                        'Predelay',
                    ),
                    use(Hybrid.predelay_fb).if_parameter(Hybrid.predelay_sync).has_value('Off').else_use(
                        Hybrid.predel_fb_16th,
                    ),
                    Hybrid.vintage,
                    use(Hybrid.width).with_name('Stereo'),
                    Hybrid.blend,
                    Hybrid.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['InstrumentImpulse'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse.global_time,
                    InstrumentImpulse.global_transpose,
                    InstrumentImpulse._1_transpose,
                    InstrumentImpulse._2_transpose,
                    InstrumentImpulse._3_transpose,
                    InstrumentImpulse._4_transpose,
                    InstrumentImpulse._5_transpose,
                    InstrumentImpulse._6_transpose,
                ),
            },
        ),
        (
            'Pad 1',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse._1_start,
                    InstrumentImpulse._1_transpose,
                    InstrumentImpulse._1_stretch_factor,
                    InstrumentImpulse._1_saturator_drive,
                    InstrumentImpulse._1_filter_freq,
                    InstrumentImpulse._1_filter_res,
                    InstrumentImpulse._1_pan,
                    InstrumentImpulse._1_volume,
                ),
            },
        ),
        (
            'Pad 2',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse._2_start,
                    InstrumentImpulse._2_transpose,
                    InstrumentImpulse._2_stretch_factor,
                    InstrumentImpulse._2_saturator_drive,
                    InstrumentImpulse._2_filter_freq,
                    InstrumentImpulse._2_filter_res,
                    InstrumentImpulse._2_pan,
                    InstrumentImpulse._2_volume,
                ),
            },
        ),
        (
            'Pad 3',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse._3_start,
                    InstrumentImpulse._3_transpose,
                    InstrumentImpulse._3_stretch_factor,
                    InstrumentImpulse._3_saturator_drive,
                    InstrumentImpulse._3_filter_freq,
                    InstrumentImpulse._3_filter_res,
                    InstrumentImpulse._3_pan,
                    InstrumentImpulse._3_volume,
                ),
            },
        ),
        (
            'Pad 4',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse._4_start,
                    InstrumentImpulse._4_transpose,
                    InstrumentImpulse._4_stretch_factor,
                    InstrumentImpulse._4_saturator_drive,
                    InstrumentImpulse._4_filter_freq,
                    InstrumentImpulse._4_filter_res,
                    InstrumentImpulse._4_pan,
                    InstrumentImpulse._4_volume,
                ),
            },
        ),
        (
            'Pad 5',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse._5_start,
                    InstrumentImpulse._5_transpose,
                    InstrumentImpulse._5_stretch_factor,
                    InstrumentImpulse._5_saturator_drive,
                    InstrumentImpulse._5_filter_freq,
                    InstrumentImpulse._5_filter_res,
                    InstrumentImpulse._5_pan,
                    InstrumentImpulse._5_volume,
                ),
            },
        ),
        (
            'Pad 6',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse._6_start,
                    InstrumentImpulse._6_transpose,
                    InstrumentImpulse._6_stretch_factor,
                    InstrumentImpulse._6_saturator_drive,
                    InstrumentImpulse._6_filter_freq,
                    InstrumentImpulse._6_filter_res,
                    InstrumentImpulse._6_pan,
                    InstrumentImpulse._6_volume,
                ),
            },
        ),
        (
            'Pad 7',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse._7_start,
                    InstrumentImpulse._7_transpose,
                    InstrumentImpulse._7_stretch_factor,
                    InstrumentImpulse._7_saturator_drive,
                    InstrumentImpulse._7_filter_freq,
                    InstrumentImpulse._7_filter_res,
                    InstrumentImpulse._7_pan,
                    InstrumentImpulse._7_volume,
                ),
            },
        ),
        (
            'Pad 8',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentImpulse._8_start,
                    InstrumentImpulse._8_transpose,
                    InstrumentImpulse._8_stretch_factor,
                    InstrumentImpulse._8_saturator_drive,
                    InstrumentImpulse._8_filter_freq,
                    InstrumentImpulse._8_filter_res,
                    InstrumentImpulse._8_pan,
                    InstrumentImpulse._8_volume,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Limiter'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Limiter.input_gain,
                    Limiter.release,
                    Limiter.ceiling,
                    Limiter.link,
                    Limiter.m_s_link,
                    Limiter.lookahead,
                    Limiter.mode,
                    Limiter.auto,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Looper'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Looper.state,
                    Looper.speed,
                    Looper.reverse,
                    Looper.quantization,
                    Looper.monitor,
                    Looper.song_control,
                    Looper.tempo_control,
                    Looper.feedback,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['InstrumentMeld'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(InstrumentMeld.meldvoice_enginea_oscillator_oscillatortype).with_name(
                        'Osc A Type',
                    ),
                    use(InstrumentMeld.meldvoice_enginea_oscillator_macro1).with_name_transformer(
                        _meld_drop_oscillator_section,
                    ),
                    use(InstrumentMeld.meldvoice_enginea_oscillator_macro2).with_name_transformer(
                        _meld_drop_oscillator_section,
                    ),
                    use(InstrumentMeld.meldvoice_enginea_filter_frequency).with_name('Flt A Freq'),
                    use(InstrumentMeld.meldvoice_engineb_oscillator_oscillatortype).with_name(
                        'Osc B Type',
                    ),
                    use(InstrumentMeld.meldvoice_engineb_oscillator_macro1).with_name_transformer(
                        _meld_drop_oscillator_section,
                    ),
                    use(InstrumentMeld.meldvoice_engineb_oscillator_macro2).with_name_transformer(
                        _meld_drop_oscillator_section,
                    ),
                    use(InstrumentMeld.meldvoice_engineb_filter_frequency).with_name('Flt B Freq'),
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MultibandDynamics'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(MultibandDynamics.above_threshold_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_ratio_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_threshold_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_ratio_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_threshold_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_ratio_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                        'On',
                    ),
                    MultibandDynamics.output,
                    MultibandDynamics.amount,
                ),
            },
        ),
        (
            'Low Band',
            {
                BANK_PARAMETERS_KEY: (
                    MultibandDynamics.band_activator_low,
                    MultibandDynamics.input_gain_low,
                    use(MultibandDynamics.below_threshold_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.below_ratio_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_threshold_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_ratio_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                        'On',
                    ),
                    MultibandDynamics.attack_time_low,
                    MultibandDynamics.release_time_low,
                ),
            },
        ),
        (
            'Mid Band',
            {
                BANK_PARAMETERS_KEY: (
                    MultibandDynamics.band_activator_mid,
                    MultibandDynamics.input_gain_mid,
                    use(MultibandDynamics.below_threshold_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.below_ratio_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_threshold_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_ratio_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                        'On',
                    ),
                    MultibandDynamics.attack_time_mid,
                    MultibandDynamics.release_time_mid,
                ),
            },
        ),
        (
            'High Band',
            {
                BANK_PARAMETERS_KEY: (
                    MultibandDynamics.band_activator_high,
                    MultibandDynamics.input_gain_high,
                    use(MultibandDynamics.below_threshold_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.below_ratio_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_threshold_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                        'On',
                    ),
                    use(MultibandDynamics.above_ratio_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                        'On',
                    ),
                    MultibandDynamics.attack_time_high,
                    MultibandDynamics.release_time_high,
                ),
            },
        ),
        (
            'Mix & Split',
            {
                BANK_PARAMETERS_KEY: (
                    MultibandDynamics.output_gain_low,
                    MultibandDynamics.low_mid_crossover,
                    MultibandDynamics.output_gain_mid,
                    MultibandDynamics.mid_high_crossover,
                    MultibandDynamics.output_gain_high,
                    MultibandDynamics.peak_rms_mode,
                    MultibandDynamics.amount,
                    MultibandDynamics.output,
                ),
            },
        ),
        (
            'Sidechain',
            {
                BANK_PARAMETERS_KEY: (
                    MultibandDynamics.s_c_on,
                    MultibandDynamics.s_c_mix,
                    MultibandDynamics.s_c_gain,
                    '',
                    MultibandDynamics.time_scaling,
                    MultibandDynamics.soft_knee_on_off,
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MidiNoteLength'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(MidiNoteLength.trigger_source).with_name('Trigger Src').if_parameter(MidiNoteLength.latch).has_value(
                        'Off',
                    ),
                    use(MidiNoteLength.sync_on).if_parameter(MidiNoteLength.latch).has_value('Off'),
                    use(MidiNoteLength.synced_length).if_parameter(MidiNoteLength.sync_on).has_value('On').and_parameter(MidiNoteLength.latch).has_value('Off').else_use(MidiNoteLength.time_length).if_parameter(MidiNoteLength.latch).has_value(
                        'Off',
                    ),
                    use(MidiNoteLength.gate).if_parameter(MidiNoteLength.latch).has_value('Off'),
                    use(MidiNoteLength.release_velocity).with_name('Rel Vel').if_parameter(MidiNoteLength.latch).has_value(
                        'Off',
                    ),
                    use(MidiNoteLength.decay_time).if_parameter(MidiNoteLength.latch).has_value(
                        'Off',
                    ),
                    use(MidiNoteLength.decay_key_scale).if_parameter(MidiNoteLength.latch).has_value(
                        'Off',
                    ),
                    MidiNoteLength.latch,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Operator'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Operator.filter_freq,
                    Operator.filter_res,
                    use(Operator.a_coarse).if_parameter(Operator.a_fix_on).has_value('Off').else_use(
                        Operator.a_fix_freq,
                    ),
                    use(Operator.a_fine).if_parameter(Operator.a_fix_on).has_value('Off').else_use(
                        Operator.a_fix_freq_mul,
                    ),
                    use(Operator.b_coarse).if_parameter(Operator.b_fix_on).has_value('Off').else_use(
                        Operator.b_fix_freq,
                    ),
                    use(Operator.b_fine).if_parameter(Operator.b_fix_on).has_value('Off').else_use(
                        Operator.b_fix_freq_mul,
                    ),
                    Operator.osc_b_level,
                    Operator.volume,
                ),
            },
        ),
        (
            'Oscillator A',
            {
                BANK_PARAMETERS_KEY: (
                    Operator.ae_attack,
                    Operator.ae_decay,
                    Operator.ae_sustain,
                    Operator.ae_release,
                    use(Operator.a_coarse).if_parameter(Operator.a_fix_on).has_value('Off').else_use(
                        Operator.a_fix_freq,
                    ),
                    use(Operator.a_fine).if_parameter(Operator.a_fix_on).has_value('Off').else_use(
                        Operator.a_fix_freq_mul,
                    ),
                    Operator.osc_a_lev_vel,
                    Operator.osc_a_level,
                ),
            },
        ),
        (
            'Oscillator B',
            {
                BANK_PARAMETERS_KEY: (
                    Operator.be_attack,
                    Operator.be_decay,
                    Operator.be_sustain,
                    Operator.be_release,
                    use(Operator.b_coarse).if_parameter(Operator.b_fix_on).has_value('Off').else_use(
                        Operator.b_fix_freq,
                    ),
                    use(Operator.b_fine).if_parameter(Operator.b_fix_on).has_value('Off').else_use(
                        Operator.b_fix_freq_mul,
                    ),
                    Operator.osc_b_lev_vel,
                    Operator.osc_b_level,
                ),
            },
        ),
        (
            'Oscillator C',
            {
                BANK_PARAMETERS_KEY: (
                    Operator.ce_attack,
                    Operator.ce_decay,
                    Operator.ce_sustain,
                    Operator.ce_release,
                    use(Operator.c_coarse).if_parameter(Operator.c_fix_on).has_value('Off').else_use(
                        Operator.c_fix_freq,
                    ),
                    use(Operator.c_fine).if_parameter(Operator.c_fix_on).has_value('Off').else_use(
                        Operator.c_fix_freq_mul,
                    ),
                    Operator.osc_c_lev_vel,
                    Operator.osc_c_level,
                ),
            },
        ),
        (
            'Oscillator D',
            {
                BANK_PARAMETERS_KEY: (
                    Operator.de_attack,
                    Operator.de_decay,
                    Operator.de_sustain,
                    Operator.de_release,
                    use(Operator.d_coarse).if_parameter(Operator.d_fix_on).has_value('Off').else_use(
                        Operator.d_fix_freq,
                    ),
                    use(Operator.d_fine).if_parameter(Operator.d_fix_on).has_value('Off').else_use(
                        Operator.d_fix_freq_mul,
                    ),
                    Operator.osc_d_lev_vel,
                    Operator.osc_d_level,
                ),
            },
        ),
        (
            'LFO',
            {
                BANK_PARAMETERS_KEY: (
                    Operator.le_attack,
                    Operator.le_decay,
                    Operator.le_sustain,
                    Operator.le_release,
                    use(Operator.lfo_sync).if_parameter(Operator.lfo_range).has_value('Sync').else_use(
                        Operator.lfo_rate,
                    ),
                    Operator.lfo_amt,
                    Operator.lfo_type,
                    Operator.lfo_r_k,
                ),
            },
        ),
        (
            'Filter',
            {
                BANK_PARAMETERS_KEY: (
                    Operator.fe_attack,
                    Operator.fe_decay,
                    Operator.fe_sustain,
                    Operator.fe_release,
                    Operator.filter_freq,
                    Operator.filter_res,
                    Operator.fe_r_vel,
                    Operator.fe_amount,
                ),
            },
        ),
        (
            'Pitch Modulation',
            {
                BANK_PARAMETERS_KEY: (
                    Operator.pe_attack,
                    Operator.pe_decay,
                    Operator.pe_sustain,
                    Operator.pe_release,
                    Operator.pe_init,
                    Operator.glide_time,
                    Operator.pe_amount,
                    Operator.spread,
                ),
            },
        ),
        (
            'Routing',
            {
                BANK_PARAMETERS_KEY: (
                    Operator.time_key,
                    Operator.panorama,
                    Operator.pan_key,
                    Operator.pan_rnd,
                    Operator.algorithm,
                    Operator.time,
                    Operator.tone,
                    Operator.volume,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Overdrive'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Overdrive.filter_freq,
                    Overdrive.filter_width,
                    Overdrive.drive,
                    Overdrive.tone,
                    Overdrive.preserve_dynamics,
                    '',
                    '',
                    Overdrive.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Pedal'] = IndexedDict(
    (
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Pedal.type,
                    Pedal.drive,
                    Pedal.output,
                    Pedal.bass,
                    Pedal.mid,
                    Pedal.treble,
                    Pedal.sub,
                    Pedal.dry_wet,
                ),
            },
        ),
        (
            'EQ',
            {
                BANK_PARAMETERS_KEY: (
                    '',
                    '',
                    '',
                    Pedal.bass,
                    Pedal.mid,
                    Pedal.treble,
                    '',
                    Pedal.mid_freq,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Phaser'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Phaser.poles,
                    Phaser.frequency,
                    Phaser.feedback,
                    Phaser.env_modulation,
                    Phaser.lfo_amount,
                    Phaser.lfo_sync,
                    use(Phaser.lfo_frequency).if_parameter(Phaser.lfo_sync).has_value('Free').else_use(
                        Phaser.lfo_sync_rate,
                    ),
                    Phaser.dry_wet,
                ),
            },
        ),
        (
            'Envelope',
            {
                BANK_PARAMETERS_KEY: (
                    Phaser.poles,
                    Phaser.type,
                    Phaser.color,
                    Phaser.frequency,
                    Phaser.feedback,
                    Phaser.env_modulation,
                    Phaser.env_attack,
                    Phaser.env_release,
                ),
            },
        ),
        (
            'LFO',
            {
                BANK_PARAMETERS_KEY: (
                    Phaser.lfo_amount,
                    Phaser.lfo_waveform,
                    Phaser.lfo_sync,
                    use(Phaser.lfo_frequency).if_parameter(Phaser.lfo_sync).has_value('Free').else_use(
                        Phaser.lfo_sync_rate,
                    ),
                    use(Phaser.lfo_stereo_mode).if_parameter(Phaser.lfo_sync).has_value('Free').else_use(
                        Phaser.lfo_offset,
                    ),
                    use(Phaser.lfo_width_random).if_parameter(Phaser.lfo_waveform).has_value('S&H Width').else_use(Phaser.lfo_phase).if_parameter(Phaser.lfo_sync).has_value('Sync').or_parameter(Phaser.lfo_stereo_mode).has_value('Phase').else_use(
                        Phaser.lfo_spin,
                    ),
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['PhaserNew'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    PhaserNew.mode,
                    use(PhaserNew.lfo_1_synced).with_name('Rate').if_parameter(PhaserNew.lfo_1_sync).has_value('On').else_use(PhaserNew.lfo_1_freq).with_name(
                        'Freq',
                    ),
                    PhaserNew.lfo_amount,
                    PhaserNew.feedback,
                    use(PhaserNew.notches).if_parameter(PhaserNew.mode).has_value('Phaser').else_use(PhaserNew.flanger_time).with_name('Time').if_parameter(PhaserNew.mode).has_value('Flanger').else_use(PhaserNew.doubler_time).with_name('Time').if_parameter(PhaserNew.mode).has_value(
                        'Doubler',
                    ),
                    PhaserNew.warmth,
                    PhaserNew.output,
                    PhaserNew.dry_wet,
                ),
            },
        ),
        (
            'Details',
            {
                BANK_PARAMETERS_KEY: (
                    PhaserNew.mode,
                    use(PhaserNew.lfo_1_synced).with_name('Rate').if_parameter(PhaserNew.lfo_1_sync).has_value('On').else_use(PhaserNew.lfo_1_freq).with_name(
                        'Freq',
                    ),
                    PhaserNew.lfo_amount,
                    PhaserNew.feedback,
                    use(PhaserNew.notches).if_parameter(PhaserNew.mode).has_value('Phaser').else_use(PhaserNew.flanger_time).with_name('Time').if_parameter(PhaserNew.mode).has_value('Flanger').else_use(PhaserNew.doubler_time).with_name('Time').if_parameter(PhaserNew.mode).has_value(
                        'Doubler',
                    ),
                    use(PhaserNew.fb_invert),
                    PhaserNew.output,
                    PhaserNew.dry_wet,
                ),
            },
        ),
        (
            'LFO2',
            {
                BANK_PARAMETERS_KEY: (
                    use(PhaserNew.lfo_blend).with_name('LFO2 Mix'),
                    use(PhaserNew.lfo_wave).with_name('Waveform'),
                    use(PhaserNew.lfo_morph).with_name('Duty'),
                    use(PhaserNew.lfo_stereo_mode).with_name('Spin On/Off'),
                    use(PhaserNew.lfo_spin).if_parameter(PhaserNew.lfo_stereo_mode).has_value('On').else_use(PhaserNew.lfo_phase).with_name(
                        'Phase',
                    ),
                    use(PhaserNew.lfo_2_sync).with_name('LFO2 Sync'),
                    use(PhaserNew.lfo_2_synced).with_name('LFO2 Rate').if_parameter(PhaserNew.lfo_2_sync).has_value('On').else_use(PhaserNew.lfo_2_freq).with_name(
                        'LFO2 Freq',
                    ),
                    PhaserNew.dry_wet,
                ),
            },
        ),
        (
            'LFO2 Env',
            {
                BANK_PARAMETERS_KEY: (
                    use(PhaserNew.lfo_blend).with_name('LFO2 Mix'),
                    use(PhaserNew.env_enabled).with_name('Env Follow'),
                    PhaserNew.env_amount,
                    use(PhaserNew.env_attack).with_name('Attack'),
                    use(PhaserNew.env_release).with_name('Release'),
                    use(PhaserNew.safe_freq).with_name('Safe Bass'),
                    PhaserNew.output,
                    PhaserNew.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MidiPitcher'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    MidiPitcher.pitch,
                    MidiPitcher.range,
                    MidiPitcher.lowest,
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
BANK_DEFINITIONS['MidiRandom'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    MidiRandom.chance,
                    MidiRandom.choices,
                    MidiRandom.mode,
                    MidiRandom.interval,
                    MidiRandom.sign,
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Redux'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Redux.bit_on,
                    Redux.bit_depth,
                    Redux.sample_mode,
                    use(Redux.sample_hard).if_parameter(Redux.sample_mode).has_value('Hard').else_use(
                        Redux.sample_soft,
                    ),
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Redux2'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Redux2.sample_rate,
                    Redux2.jitter,
                    Redux2.bit_depth,
                    use(Redux2.quantizer_shape).with_name('Shape'),
                    Redux2.dc_shift,
                    Redux2.pre_filter_on,
                    Redux2.post_filter,
                    Redux2.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Resonator'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Resonator.frequency,
                    Resonator.decay,
                    Resonator.color,
                    Resonator.i_gain,
                    Resonator.ii_gain,
                    Resonator.iii_gain,
                    Resonator.width,
                    Resonator.dry_wet,
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Resonator.mode,
                    Resonator.decay,
                    Resonator.const,
                    Resonator.color,
                    '',
                    Resonator.width,
                    Resonator.output,
                    Resonator.dry_wet,
                ),
            },
        ),
        (
            'Filter',
            {
                BANK_PARAMETERS_KEY: (
                    Resonator.filter_on,
                    Resonator.frequency,
                    Resonator.filter_type,
                    '',
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'Mode I & II',
            {
                BANK_PARAMETERS_KEY: (
                    Resonator.i_on,
                    Resonator.i_note,
                    Resonator.i_tune,
                    Resonator.i_gain,
                    Resonator.ii_on,
                    Resonator.ii_pitch,
                    Resonator.ii_tune,
                    Resonator.ii_gain,
                ),
            },
        ),
        (
            'Mode III & IV',
            {
                BANK_PARAMETERS_KEY: (
                    Resonator.iii_on,
                    Resonator.iii_pitch,
                    Resonator.iii_tune,
                    Resonator.iii_gain,
                    Resonator.iv_on,
                    Resonator.iv_pitch,
                    Resonator.iv_tune,
                    Resonator.iv_gain,
                ),
            },
        ),
        (
            'Mode V',
            {
                BANK_PARAMETERS_KEY: (
                    Resonator.v_on,
                    Resonator.v_pitch,
                    Resonator.v_tune,
                    Resonator.v_gain,
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'Mix',
            {
                BANK_PARAMETERS_KEY: (
                    Resonator.i_gain,
                    Resonator.ii_gain,
                    Resonator.iii_gain,
                    Resonator.iv_gain,
                    Resonator.v_gain,
                    '',
                    '',
                    '',
                ),
            },
        ),
        (
            'Pitch',
            {
                BANK_PARAMETERS_KEY: (
                    Resonator.i_note,
                    Resonator.ii_pitch,
                    Resonator.iii_pitch,
                    Resonator.iv_pitch,
                    Resonator.v_pitch,
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Reverb'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Reverb.predelay,
                    Reverb.input_freq,
                    Reverb.chorus_amount,
                    Reverb.stereo_image,
                    Reverb.room_size,
                    Reverb.decay_time,
                    Reverb.diffuse_level,
                    Reverb.dry_wet,
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Reverb.chorus_on,
                    Reverb.chorus_rate,
                    Reverb.chorus_amount,
                    Reverb.density,
                    Reverb.freeze_on,
                    Reverb.flat_on,
                    Reverb.reflect_level,
                    Reverb.diffuse_level,
                ),
            },
        ),
        (
            'Diffusion Network',
            {
                BANK_PARAMETERS_KEY: (
                    Reverb.diff_hi_on,
                    Reverb.diff_hi_freq,
                    Reverb.hishelf_gain,
                    Reverb.diff_lo_on,
                    Reverb.diff_lo_freq,
                    Reverb.lowshelf_gain,
                    Reverb.diffusion,
                    Reverb.scale,
                ),
            },
        ),
        (
            'Input/Reflections',
            {
                BANK_PARAMETERS_KEY: (
                    Reverb.in_lo_cut_on,
                    Reverb.in_hi_cut_on,
                    Reverb.input_freq,
                    Reverb.input_width,
                    Reverb.er_spin_on,
                    Reverb.er_spin_rate,
                    Reverb.er_spin_amount,
                    Reverb.er_shape,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Roar'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Roar.drive,
                    Roar.shaper_1_type,
                    Roar.shaper_1_amt,
                    Roar.shaper_1_bias,
                    Roar.flt_1_freq,
                    Roar.comp_amt,
                    Roar.output,
                    Roar.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MultiSampler'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.filter_freq,
                    MultiSampler.filter_res,
                    MultiSampler.fe_env,
                    MultiSampler.fe_decay,
                    MultiSampler.ve_attack,
                    MultiSampler.ve_release,
                    MultiSampler.transpose,
                    MultiSampler.volume,
                ),
            },
        ),
        (
            'Volume',
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.volume,
                    MultiSampler.ve_attack,
                    MultiSampler.ve_decay,
                    MultiSampler.ve_sustain,
                    MultiSampler.ve_release,
                    MultiSampler.vol_vel,
                    MultiSampler.ve_r_vel,
                    MultiSampler.time,
                ),
            },
        ),
        (
            'Filter',
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.filter_type,
                    use(MultiSampler.filter_morph).if_parameter(MultiSampler.filter_type).has_value('Morph').else_use(
                        MultiSampler.filter_drive,
                    ),
                    MultiSampler.filter_freq,
                    MultiSampler.filter_res,
                    MultiSampler.filt_vel,
                    MultiSampler.filt_key,
                    MultiSampler.fe_env,
                    MultiSampler.shaper_amt,
                ),
            },
        ),
        (
            'Filter Envelope',
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.fe_attack,
                    MultiSampler.fe_peak,
                    MultiSampler.fe_decay,
                    MultiSampler.fe_sustain,
                    MultiSampler.fe_release,
                    MultiSampler.fe_end,
                    MultiSampler.fe_mode,
                    use(MultiSampler.fe_loop).if_parameter(MultiSampler.fe_mode).has_value('Loop').else_use(
                        MultiSampler.fe_retrig,
                    ),
                ),
            },
        ),
        (
            'LFO 1',
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.l_1_on,
                    MultiSampler.l_1_wave,
                    MultiSampler.l_1_sync,
                    use(MultiSampler.l_1_sync_rate).if_parameter(MultiSampler.l_1_sync).has_value('Sync').else_use(
                        MultiSampler.l_1_rate,
                    ),
                    MultiSampler.vol_lfo,
                    MultiSampler.filt_lfo,
                    MultiSampler.pan_lfo,
                    MultiSampler.pitch_lfo,
                ),
            },
        ),
        (
            'LFO 2',
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.l_2_on,
                    MultiSampler.l_2_wave,
                    MultiSampler.l_2_sync,
                    use(MultiSampler.l_2_sync_rate).if_parameter(MultiSampler.l_2_sync).has_value('Sync').else_use(
                        MultiSampler.l_2_rate,
                    ),
                    MultiSampler.l_2_r_key,
                    MultiSampler.l_2_offset,
                    MultiSampler.l_2_st_mode,
                    use(MultiSampler.l_2_spin).if_parameter(MultiSampler.l_2_st_mode).has_value('Spin').else_use(
                        MultiSampler.l_2_phase,
                    ),
                ),
            },
        ),
        (
            'LFO 3',
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.l_3_on,
                    MultiSampler.l_3_wave,
                    MultiSampler.l_3_sync,
                    use(MultiSampler.l_3_sync_rate).if_parameter(MultiSampler.l_3_sync).has_value('Sync').else_use(
                        MultiSampler.l_3_rate,
                    ),
                    MultiSampler.l_3_r_key,
                    MultiSampler.l_3_offset,
                    MultiSampler.l_3_st_mode,
                    use(MultiSampler.l_3_spin).if_parameter(MultiSampler.l_3_st_mode).has_value('Spin').else_use(
                        MultiSampler.l_3_phase,
                    ),
                ),
            },
        ),
        (
            'Oscillator',
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.o_mode,
                    MultiSampler.o_volume,
                    MultiSampler.o_coarse,
                    MultiSampler.o_fine,
                    MultiSampler.oe_attack,
                    MultiSampler.oe_decay,
                    MultiSampler.oe_sustain,
                    MultiSampler.oe_release,
                ),
            },
        ),
        (
            'Pitch',
            {
                BANK_PARAMETERS_KEY: (
                    MultiSampler.transpose,
                    MultiSampler.spread,
                    MultiSampler.pe_env,
                    MultiSampler.pe_attack,
                    MultiSampler.pe_peak,
                    MultiSampler.pe_decay,
                    MultiSampler.pe_sustain,
                    MultiSampler.pe_release,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Saturator'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Saturator.drive,
                    Saturator.type,
                    Saturator.color_on,
                    Saturator.color_amt_low,
                    Saturator.color_freq,
                    Saturator.color_width,
                    Saturator.color_amt_hi,
                    Saturator.output,
                ),
            },
        ),
        (
            'Waveshaper',
            {
                BANK_PARAMETERS_KEY: (
                    Saturator.type,
                    use(Saturator.ws_drive).if_parameter(Saturator.type).has_value('Waveshaper'),
                    use(Saturator.ws_curve).if_parameter(Saturator.type).has_value('Waveshaper'),
                    use(Saturator.ws_depth).if_parameter(Saturator.type).has_value('Waveshaper'),
                    use(Saturator.ws_linearity).if_parameter(Saturator.type).has_value(
                        'Waveshaper',
                    ),
                    use(Saturator.ws_damp).if_parameter(Saturator.type).has_value('Waveshaper'),
                    use(Saturator.ws_period).if_parameter(Saturator.type).has_value('Waveshaper'),
                    Saturator.dry_wet,
                ),
            },
        ),
        (
            'Output',
            {
                BANK_PARAMETERS_KEY: (
                    '',
                    '',
                    '',
                    '',
                    '',
                    Saturator.post_clip_mode,
                    Saturator.output,
                    Saturator.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MidiScale'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    MidiScale.base,
                    MidiScale.transpose,
                    MidiScale.range,
                    MidiScale.lowest,
                    MidiScale.fold,
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Shifter'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Shifter.mode,
                    use(Shifter.pitch_coarse).with_name('Coarse').if_parameter(Shifter.mode).has_value('Pitch').else_use(Shifter.fshift_coarse).with_name('Coarse').if_parameter(Shifter.mode).has_value('Freq').else_use(Shifter.rm_coarse).with_name(
                        'Coarse',
                    ),
                    use(Shifter.pitch_fine).with_name('Spread').if_parameter(Shifter.mode).has_value('Pitch').and_parameter(Shifter.wide).has_value('On').else_use(Shifter.pitch_fine).with_name('Fine').if_parameter(Shifter.mode).has_value('Pitch').else_use(Shifter.mod_fine).with_name('Spread').if_parameter(Shifter.wide).has_value('On').else_use(Shifter.mod_fine).with_name(
                        'Fine',
                    ),
                    use(Shifter.lfo_wave).with_name('Waveform'),
                    Shifter.lfo_sync,
                    use(Shifter.lfo_synced).with_name('S. Rate').if_parameter(Shifter.lfo_sync).has_value('On').else_use(Shifter.lfo_freq).with_name(
                        'Rate',
                    ),
                    use(Shifter.lfo_amt_st).with_name('Amount').if_parameter(Shifter.mode).has_value('Pitch').else_use(Shifter.lfo_amt_hz).with_name(
                        'Amount',
                    ),
                    Shifter.dry_wet,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['OriginalSimpler'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    OriginalSimpler.filter_freq,
                    OriginalSimpler.filter_res,
                    OriginalSimpler.s_start,
                    OriginalSimpler.s_length,
                    OriginalSimpler.ve_attack,
                    OriginalSimpler.ve_release,
                    OriginalSimpler.transpose,
                    OriginalSimpler.volume,
                ),
            },
        ),
        (
            'Amplitude',
            {
                BANK_PARAMETERS_KEY: (
                    OriginalSimpler.ve_attack,
                    OriginalSimpler.ve_decay,
                    OriginalSimpler.ve_sustain,
                    OriginalSimpler.ve_release,
                    OriginalSimpler.s_start,
                    OriginalSimpler.s_loop_length,
                    OriginalSimpler.s_length,
                    OriginalSimpler.s_loop_fade,
                ),
            },
        ),
        (
            'Filter',
            {
                BANK_PARAMETERS_KEY: (
                    OriginalSimpler.fe_attack,
                    OriginalSimpler.fe_decay,
                    OriginalSimpler.fe_sustain,
                    OriginalSimpler.fe_release,
                    OriginalSimpler.filter_freq,
                    OriginalSimpler.filter_res,
                    OriginalSimpler.filt_vel,
                    OriginalSimpler.fe_env,
                ),
            },
        ),
        (
            'LFO',
            {
                BANK_PARAMETERS_KEY: (
                    OriginalSimpler.l_attack,
                    use(OriginalSimpler.l_rate).if_parameter(OriginalSimpler.l_sync).has_value('Free').else_use(
                        OriginalSimpler.l_sync_rate,
                    ),
                    OriginalSimpler.l_r_key,
                    OriginalSimpler.l_wave,
                    OriginalSimpler.vol_lfo,
                    OriginalSimpler.filt_lfo,
                    OriginalSimpler.pitch_lfo,
                    OriginalSimpler.pan_lfo,
                ),
            },
        ),
        (
            'Pitch Modifiers',
            {
                BANK_PARAMETERS_KEY: (
                    OriginalSimpler.pe_attack,
                    OriginalSimpler.pe_decay,
                    OriginalSimpler.pe_sustain,
                    OriginalSimpler.pe_release,
                    OriginalSimpler.glide_time,
                    OriginalSimpler.spread,
                    OriginalSimpler.pan,
                    OriginalSimpler.volume,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Transmute'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    use(Transmute.transpose).if_parameter(Transmute.pitch_mode).has_value('MIDI').else_use(Transmute.freq_hz).with_name('Freq').if_parameter(Transmute.hz_note_mode).has_value('ModulationHertz').else_use(Transmute.note).with_name(
                        'Freq',
                    ),
                    Transmute.hz_note_mode,
                    Transmute.decay,
                    Transmute.stretch,
                    Transmute.shift,
                    Transmute.unison,
                    Transmute.send_gain,
                    use(Transmute.dry_wet).with_name('Dry/Wet'),
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Spectral'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Spectral.frozen,
                    use(Spectral.delay_time).if_parameter(Spectral.delay_mode).has_value('Time').else_use(Spectral.delay_synced).if_parameter(Spectral.delay_mode).has_value('Notes').else_use(Spectral.delay_16th).if_parameter(Spectral.delay_mode).has_value('16th').else_use(Spectral.delay_16th).if_parameter(Spectral.delay_mode).has_value('16th Triplet').else_use(
                        Spectral.delay_16th,
                    ),
                    use(Spectral.delay_feedback).with_name('Feedback'),
                    use(Spectral.delay_frequency_shift).with_name('Shift'),
                    use(Spectral.delay_tilt).with_name('Tilt'),
                    use(Spectral.delay_spray).with_name('Spray'),
                    use(Spectral.delay_mask).with_name('Mask'),
                    use(Spectral.dry_wet).with_name('Dry/Wet'),
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['StringStudio'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.filter_freq,
                    StringStudio.filter_reso,
                    StringStudio.filter_type,
                    StringStudio.exciter_type,
                    StringStudio.e_pos,
                    StringStudio.string_decay,
                    StringStudio.str_damping,
                    StringStudio.volume,
                ),
            },
        ),
        (
            'Exciter and String',
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.exciter_type,
                    StringStudio.string_decay,
                    StringStudio.str_inharmon,
                    StringStudio.str_damping,
                    StringStudio.exc_forcemassprot,
                    StringStudio.exc_fricstiff,
                    StringStudio.exc_velocity,
                    StringStudio.e_pos,
                ),
            },
        ),
        (
            'Damper',
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.damper_on,
                    StringStudio.damper_mass,
                    StringStudio.d_stiffness,
                    StringStudio.d_velocity,
                    StringStudio.damp_pos,
                    StringStudio.d_damping,
                    StringStudio.d_pos_vel,
                    StringStudio.d_pos_abs,
                ),
            },
        ),
        (
            'Termination and Pickup',
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.term_on_off,
                    StringStudio.term_mass,
                    StringStudio.term_fng_stiff,
                    StringStudio.term_fret_stiff,
                    StringStudio.pickup_on_off,
                    StringStudio.pickup_pos,
                    StringStudio.t_mass_vel,
                    StringStudio.t_mass_key,
                ),
            },
        ),
        (
            'Body',
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.body_on_off,
                    StringStudio.body_type,
                    StringStudio.body_size,
                    StringStudio.body_decay,
                    StringStudio.body_low_cut,
                    StringStudio.body_high_cut,
                    StringStudio.body_mix,
                    StringStudio.volume,
                ),
            },
        ),
        (
            'Vibrato',
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.vibrato_on_off,
                    StringStudio.vib_delay,
                    StringStudio.vib_fade_in,
                    StringStudio.vib_speed,
                    StringStudio.vib_amount,
                    StringStudio.vib_modwh,
                    StringStudio.vib_error,
                    StringStudio.volume,
                ),
            },
        ),
        (
            'Filter',
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.filter_on_off,
                    StringStudio.filter_type,
                    StringStudio.filter_freq,
                    StringStudio.filter_reso,
                    StringStudio.freq_env,
                    StringStudio.freq_lfo,
                    StringStudio.reso_env,
                    StringStudio.reso_lfo,
                ),
            },
        ),
        (
            'Envelope and LFO',
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.feg_on_off,
                    StringStudio.feg_attack,
                    StringStudio.feg_decay,
                    StringStudio.feg_sustain,
                    StringStudio.feg_release,
                    StringStudio.lfo_on_off,
                    StringStudio.lfo_shape,
                    use(StringStudio.lfo_syncrate).if_parameter(StringStudio.lfo_sync_on).has_value('Beat').else_use(
                        StringStudio.lfo_speed,
                    ),
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    StringStudio.unison_on_off,
                    StringStudio.uni_detune,
                    StringStudio.porta_on_off,
                    StringStudio.porta_time,
                    StringStudio.voices,
                    StringStudio.octave,
                    StringStudio.semitone,
                    StringStudio.volume,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['StereoGain'] = IndexedDict(
    (
        (
            'Utility',
            {
                BANK_PARAMETERS_KEY: (
                    StereoGain.left_inv,
                    StereoGain.right_inv,
                    StereoGain.channel_mode,
                    use(StereoGain.stereo_width).if_parameter(StereoGain.stereo_width).is_available(True).else_use(
                        StereoGain.mid_side_balance,
                    ),
                    StereoGain.mono,
                    StereoGain.balance,
                    use(StereoGain.output).if_parameter(StereoGain.output).is_available(True).else_use(
                        StereoGain.gain_legacy,
                    ),
                    StereoGain.mute,
                ),
            },
        ),
        (
            'Low Freq',
            {
                BANK_PARAMETERS_KEY: (
                    use(StereoGain.bass_mono).if_parameter(StereoGain.bass_mono).is_available(True),
                    use(StereoGain.bass_freq).if_parameter(StereoGain.bass_freq).is_available(True),
                    '',
                    StereoGain.dc_filter,
                    '',
                    '',
                    '',
                    '',
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['MidiVelocity'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    MidiVelocity.mode,
                    MidiVelocity.drive,
                    MidiVelocity.compand,
                    MidiVelocity.out_hi,
                    MidiVelocity.out_low,
                    MidiVelocity.range,
                    MidiVelocity.lowest,
                    MidiVelocity.random,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Vinyl'] = IndexedDict(
    (
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Vinyl.tracing_on,
                    Vinyl.tracing_drive,
                    Vinyl.tracing_freq,
                    Vinyl.tracing_width,
                    Vinyl.pinch_on,
                    Vinyl.global_drive,
                    Vinyl.crackle_density,
                    Vinyl.crackle_volume,
                ),
            },
        ),
        (
            'Pinch',
            {
                BANK_PARAMETERS_KEY: (
                    Vinyl.pinch_on,
                    Vinyl.pinch_soft_on,
                    Vinyl.pinch_mono_on,
                    Vinyl.pinch_width,
                    Vinyl.pinch_drive,
                    Vinyl.pinch_freq,
                    Vinyl.crackle_density,
                    Vinyl.crackle_volume,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['Vocoder'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    Vocoder.formant_shift,
                    Vocoder.attack_time,
                    Vocoder.release_time,
                    Vocoder.unvoiced_level,
                    Vocoder.gate_threshold,
                    Vocoder.filter_width,
                    Vocoder.envelope_depth,
                    Vocoder.dry_wet,
                ),
            },
        ),
        (
            'Carrier',
            {
                BANK_PARAMETERS_KEY: (
                    Vocoder.noise_rate,
                    Vocoder.noise_crackle,
                    Vocoder.upper_pitch_detection,
                    Vocoder.lower_pitch_detection,
                    Vocoder.oscillator_pitch,
                    Vocoder.oscillator_waveform,
                    '',
                    '',
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    Vocoder.formant_shift,
                    Vocoder.attack_time,
                    Vocoder.release_time,
                    Vocoder.mono_stereo,
                    Vocoder.output,
                    Vocoder.gate_threshold,
                    Vocoder.envelope_depth,
                    Vocoder.dry_wet,
                ),
            },
        ),
        (
            'Filters/Voicing',
            {
                BANK_PARAMETERS_KEY: (
                    Vocoder.filter_width,
                    Vocoder.upper_filter_band,
                    Vocoder.lower_filter_band,
                    Vocoder.precise_retro,
                    Vocoder.unvoiced_level,
                    Vocoder.unvoiced_sensitivity,
                    Vocoder.unvoiced_speed,
                    Vocoder.enhance,
                ),
            },
        ),
    ),
)
BANK_DEFINITIONS['InstrumentVector'] = IndexedDict(
    (
        (
            BANK_MAIN_KEY,
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.osc_1_pos,
                    InstrumentVector.osc_1_transp,
                    InstrumentVector.osc_2_pos,
                    InstrumentVector.osc_2_transp,
                    InstrumentVector.flt_1_freq,
                    InstrumentVector.flt_1_res,
                    InstrumentVector.global_mod_amount,
                    InstrumentVector.volume,
                ),
            },
        ),
        (
            'Oscillator 1',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.osc_1_transp,
                    InstrumentVector.osc_1_detune,
                    InstrumentVector.osc_1_pos,
                    InstrumentVector.osc_1_effect_1,
                    InstrumentVector.osc_1_effect_2,
                    InstrumentVector.osc_1_pan,
                    InstrumentVector.osc_1_gain,
                    InstrumentVector.osc_1_on,
                ),
            },
        ),
        (
            'Oscillator 2',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.osc_2_transp,
                    InstrumentVector.osc_2_detune,
                    InstrumentVector.osc_2_pos,
                    InstrumentVector.osc_2_effect_1,
                    InstrumentVector.osc_2_effect_2,
                    InstrumentVector.osc_2_pan,
                    InstrumentVector.osc_2_gain,
                    InstrumentVector.osc_2_on,
                ),
            },
        ),
        (
            'Filter 1',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.flt_1_on,
                    InstrumentVector.flt_1_freq,
                    InstrumentVector.flt_1_res,
                    use(InstrumentVector.flt_1_morph).if_parameter(InstrumentVector.flt_1_type).has_value('Morph').else_use(
                        InstrumentVector.flt_1_drive,
                    ),
                    InstrumentVector.flt_1_type,
                    InstrumentVector.flt_1_slope,
                    use(InstrumentVector.flt_1_lp_hp).if_parameter(InstrumentVector.flt_1_type).has_value_in(('Lowpass', 'Highpass')).else_use(
                        InstrumentVector.flt_1_bp_no_mo,
                    ),
                    '',
                ),
            },
        ),
        (
            'Filter 2',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.flt_2_on,
                    InstrumentVector.flt_2_freq,
                    InstrumentVector.flt_2_res,
                    use(InstrumentVector.flt_2_morph).if_parameter(InstrumentVector.flt_2_type).has_value('Morph').else_use(
                        InstrumentVector.flt_2_drive,
                    ),
                    InstrumentVector.flt_2_type,
                    InstrumentVector.flt_2_slope,
                    use(InstrumentVector.flt_2_lp_hp).if_parameter(InstrumentVector.flt_2_type).has_value_in(('Lowpass', 'Highpass')).else_use(
                        InstrumentVector.flt_2_bp_no_mo,
                    ),
                    '',
                ),
            },
        ),
        (
            'Amp Envelope',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.amp_attack,
                    InstrumentVector.amp_decay,
                    InstrumentVector.amp_sustain,
                    InstrumentVector.amp_release,
                    InstrumentVector.amp_a_slope,
                    InstrumentVector.amp_d_slope,
                    InstrumentVector.amp_r_slope,
                    InstrumentVector.amp_loop_mode,
                ),
            },
        ),
        (
            'Envelope 2/3',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.env_2_attack,
                    InstrumentVector.env_2_decay,
                    InstrumentVector.env_2_sustain,
                    InstrumentVector.env_2_release,
                    InstrumentVector.env_3_attack,
                    InstrumentVector.env_3_decay,
                    InstrumentVector.env_3_sustain,
                    InstrumentVector.env_3_release,
                ),
            },
        ),
        (
            'LFO 1/2',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.lfo_1_amount,
                    InstrumentVector.lfo_1_wave,
                    use(InstrumentVector.lfo_1_synced).if_parameter(InstrumentVector.lfo_1_sync).has_value('Tempo').else_use(
                        InstrumentVector.lfo_1_freq,
                    ),
                    InstrumentVector.lfo_1_sync,
                    InstrumentVector.lfo_2_amount,
                    InstrumentVector.lfo_2_wave,
                    use(InstrumentVector.lfo_2_synced).if_parameter(InstrumentVector.lfo_2_sync).has_value('Tempo').else_use(
                        InstrumentVector.lfo_2_freq,
                    ),
                    InstrumentVector.lfo_2_sync,
                ),
            },
        ),
        (
            'Global',
            {
                BANK_PARAMETERS_KEY: (
                    InstrumentVector.time,
                    InstrumentVector.global_mod_amount,
                    InstrumentVector.unison_amount,
                    InstrumentVector.transpose,
                    InstrumentVector.glide,
                    InstrumentVector.sub_gain,
                    InstrumentVector.sub_transpose,
                    InstrumentVector.volume,
                ),
            },
        ),
    ),
)
