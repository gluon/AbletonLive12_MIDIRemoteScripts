from _Generic.device_parameters import Amp, AutoFilter, AutoFilter2, AutoPan, AutoPan2, BeatRepeat, Cabinet, ChannelEq, Chorus, Collision, Compressor2, Corpus, Delay, Drift, DrumBuss, DrumCell, Echo, Eq8, Erosion, FilterDelay, FilterEQ3, Flanger, FrequencyShifter, Gate, GlueCompressor, GrainDelay, Hybrid, InstrumentImpulse, InstrumentMeld, InstrumentVector, Limiter, Looper, LoungeLizard, MidiArpeggiator, MidiCcControl, MidiChord, MidiNoteLength, MidiPitcher, MidiRandom, MidiScale, MidiVelocity, MultibandDynamics, MultiSampler, Operator, OriginalSimpler, Overdrive, Pedal, Phaser, PhaserNew, ProxyAudioEffectDevice, RackDevice, Redux, Redux2, Resonator, Reverb, Roar, Saturator, Shifter, Spectral, StereoGain, StringStudio, Transmute, Tube, UltraAnalog, Vinyl, Vocoder
from ableton.v2.base.collection import IndexedDict
from ableton.v2.control_surface import BANK_MAIN_KEY, BANK_PARAMETERS_KEY, use


def _meld_drop_oscillator_section(x):
    return x.replace("A Osc ", "").replace("B Osc ", "")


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
BANK_DEFINITIONS = {
    'AudioEffectGroupDevice': RACK_BANKS,
    'MidiEffectGroupDevice': RACK_BANKS,
    'InstrumentGroupDevice': RACK_BANKS,
    'DrumGroupDevice': RACK_BANKS,
    'UltraAnalog': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(UltraAnalog.osc1_shape).if_parameter(UltraAnalog.osc1_on_off).has_value('On').else_use(UltraAnalog.osc2_shape).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc1_octave).if_parameter(UltraAnalog.osc1_on_off).has_value('On').else_use(UltraAnalog.osc2_octave).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc2_shape).if_parameter(UltraAnalog.osc1_on_off).has_value('On').and_parameter(UltraAnalog.osc2_on_off).has_value('On').else_use(UltraAnalog.osc1_semi).if_parameter(UltraAnalog.osc1_on_off).has_value('On').else_use(UltraAnalog.osc2_semi).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc2_octave).if_parameter(UltraAnalog.osc1_on_off).has_value('On').and_parameter(UltraAnalog.osc2_on_off).has_value('On').else_use(UltraAnalog.osc1_detune).if_parameter(UltraAnalog.osc1_on_off).has_value('On').else_use(UltraAnalog.osc2_detune).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f1_type).if_parameter(UltraAnalog.f1_on_off).has_value('On').else_use(UltraAnalog.f2_type).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f1_freq).if_parameter(UltraAnalog.f1_on_off).has_value('On').else_use(UltraAnalog.f2_freq).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f1_resonance).if_parameter(UltraAnalog.f1_on_off).has_value('On').else_use(UltraAnalog.f2_resonance).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        UltraAnalog.volume,
                    ),
                },
            ),
            (
                'Osc. 1 Shape',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.osc1_on_off,
                        use(UltraAnalog.osc1_shape).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.osc1_on_off).has_value('Off').else_use(UltraAnalog.osc1_pw).if_parameter(UltraAnalog.osc1_shape).has_value(
                            'Rect',
                        ),
                        use('').if_parameter(UltraAnalog.osc1_on_off).has_value('Off').else_use(UltraAnalog.o1_pw_lfo).if_parameter(UltraAnalog.osc1_shape).has_value('Rect').else_use('').if_parameter(UltraAnalog.lfo1_on_off).has_value(
                            'Off',
                        ),
                        use('').if_parameter(UltraAnalog.osc1_on_off).has_value('Off').else_use('').if_parameter(UltraAnalog.osc1_shape).has_value('Noise').else_use('').if_parameter(UltraAnalog.osc1_shape).has_value('Sine').else_use(
                            UltraAnalog.osc1_mode,
                        ),
                        use('').if_parameter(UltraAnalog.osc1_on_off).has_value('Off').else_use('').if_parameter(UltraAnalog.osc1_shape).has_value('Noise').else_use(
                            UltraAnalog.o1_sub_sync,
                        ),
                        use(UltraAnalog.osc1_balance).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc1_level).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Osc. 1 Pitch',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.osc1_on_off,
                        use(UltraAnalog.osc1_octave).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc1_semi).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc1_detune).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.peg1_amount).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.peg1_time).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.o1_keytrack).if_parameter(UltraAnalog.osc1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.osc1_on_off).has_value('Off').else_use('').if_parameter(UltraAnalog.lfo1_on_off).has_value('Off').else_use(
                            UltraAnalog.osc1_lfo,
                        ),
                    ),
                },
            ),
            (
                'Osc. 2 Shape',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.osc2_on_off,
                        use(UltraAnalog.osc2_shape).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.osc2_on_off).has_value('Off').else_use(UltraAnalog.osc2_pw).if_parameter(UltraAnalog.osc2_shape).has_value(
                            'Rect',
                        ),
                        use('').if_parameter(UltraAnalog.osc2_on_off).has_value('Off').else_use(UltraAnalog.o2_pw_lfo).if_parameter(UltraAnalog.osc2_shape).has_value('Rect').else_use('').if_parameter(UltraAnalog.lfo2_on_off).has_value(
                            'Off',
                        ),
                        use('').if_parameter(UltraAnalog.osc2_on_off).has_value('Off').else_use('').if_parameter(UltraAnalog.osc2_shape).has_value('Noise').else_use('').if_parameter(UltraAnalog.osc2_shape).has_value('Sine').else_use(
                            UltraAnalog.osc2_mode,
                        ),
                        use('').if_parameter(UltraAnalog.osc2_on_off).has_value('Off').else_use('').if_parameter(UltraAnalog.osc2_shape).has_value('Noise').else_use(
                            UltraAnalog.o2_sub_sync,
                        ),
                        use(UltraAnalog.osc2_balance).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc2_level).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Osc. 2 Pitch',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.osc2_on_off,
                        use(UltraAnalog.osc2_octave).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc2_semi).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.osc2_detune).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.peg2_amount).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.peg2_time).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.o2_keytrack).if_parameter(UltraAnalog.osc2_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.osc2_on_off).has_value('Off').else_use('').if_parameter(UltraAnalog.lfo2_on_off).has_value('Off').else_use(
                            UltraAnalog.osc2_lfo,
                        ),
                    ),
                },
            ),
            (
                'Filters',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.f1_on_off,
                        use(UltraAnalog.f1_type).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f1_freq).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f1_resonance).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        UltraAnalog.f2_on_off,
                        use(UltraAnalog.f2_type).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f2_freq).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f2_resonance).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Filt. 1 Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.f1_on_off,
                        use(UltraAnalog.feg1_vel).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg1_a_vel).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg1_attack).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg1_decay).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg1_sustain).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg1_s_time).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg1_rel).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Filt. 2 Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.f2_on_off,
                        use(UltraAnalog.feg2_vel).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg2_a_vel).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg2_attack).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg2_decay).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg2_sustain).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg2_s_time).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.feg2_rel).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Filt. Modulation',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.f1_on_off,
                        use(UltraAnalog.f1_freq_lfo).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f1_freq_env).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f1_res_lfo).if_parameter(UltraAnalog.f1_on_off).has_value(
                            'On',
                        ),
                        UltraAnalog.f2_on_off,
                        use(UltraAnalog.f2_freq_lfo).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f2_freq_env).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.f2_res_lfo).if_parameter(UltraAnalog.f2_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Amp',
                {
                    BANK_PARAMETERS_KEY: (
                        use(UltraAnalog.amp1_level).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.amp1_pan).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.amp1_lfo).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.lfo1_on_off).has_value('Off').else_use(UltraAnalog.lfo1_speed).if_parameter(UltraAnalog.lfo1_sync).has_value('Hertz').else_use(
                            UltraAnalog.lfo1_sncrate,
                        ),
                        use(UltraAnalog.amp2_level).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.amp2_pan).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.amp2_lfo).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.lfo2_on_off).has_value('Off').else_use(UltraAnalog.lfo2_speed).if_parameter(UltraAnalog.lfo2_sync).has_value('Hertz').else_use(
                            UltraAnalog.lfo2_sncrate,
                        ),
                    ),
                },
            ),
            (
                'Amp 1 Envelope',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.amp1_on_off,
                        use(UltraAnalog.aeg1_vel).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg1_a_vel).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg1_attack).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg1_decay).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg1_sustain).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg1_s_time).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg1_rel).if_parameter(UltraAnalog.amp1_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Amp 2 Envelope',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.amp2_on_off,
                        use(UltraAnalog.aeg2_vel).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg2_a_vel).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg2_attack).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg2_decay).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg2_sustain).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg2_s_time).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.aeg2_rel).if_parameter(UltraAnalog.amp2_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Noise & Unison',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.noise_on_off,
                        use(UltraAnalog.noise_level).if_parameter(UltraAnalog.noise_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.noise_color).if_parameter(UltraAnalog.noise_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.noise_balance).if_parameter(UltraAnalog.noise_on_off).has_value(
                            'On',
                        ),
                        UltraAnalog.unison_on_off,
                        use(UltraAnalog.unison_detune).if_parameter(UltraAnalog.unison_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.unison_delay).if_parameter(UltraAnalog.unison_on_off).has_value(
                            'On',
                        ),
                        '',
                    ),
                },
            ),
            (
                'Performance',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.glide_on_off,
                        use(UltraAnalog.glide_time).if_parameter(UltraAnalog.glide_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.glide_mode).if_parameter(UltraAnalog.glide_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.glide_legato).if_parameter(UltraAnalog.glide_on_off).has_value(
                            'On',
                        ),
                        UltraAnalog.pb_range,
                        UltraAnalog.key_stretch,
                        UltraAnalog.key_error,
                        UltraAnalog.voices,
                    ),
                },
            ),
            (
                'LFO 1',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.lfo1_on_off,
                        use(UltraAnalog.lfo1_sync).if_parameter(UltraAnalog.lfo1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.lfo1_on_off).has_value('Off').else_use(UltraAnalog.lfo1_speed).if_parameter(UltraAnalog.lfo1_sync).has_value('Hertz').else_use(
                            UltraAnalog.lfo1_sncrate,
                        ),
                        use(UltraAnalog.lfo1_shape).if_parameter(UltraAnalog.lfo1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.lfo1_on_off).has_value('Off').else_use(UltraAnalog.lfo1_pw).if_parameter(UltraAnalog.lfo1_shape).has_value('Rect').else_use(UltraAnalog.lfo1_pw).if_parameter(UltraAnalog.lfo1_shape).has_value(
                            'Tri',
                        ),
                        use(UltraAnalog.lfo1_phase).if_parameter(UltraAnalog.lfo1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.lfo1_delay).if_parameter(UltraAnalog.lfo1_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.lfo1_fade_in).if_parameter(UltraAnalog.lfo1_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'LFO 2',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.lfo2_on_off,
                        use(UltraAnalog.lfo2_sync).if_parameter(UltraAnalog.lfo2_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.lfo2_on_off).has_value('Off').else_use(UltraAnalog.lfo2_speed).if_parameter(UltraAnalog.lfo2_sync).has_value('Hertz').else_use(
                            UltraAnalog.lfo2_sncrate,
                        ),
                        use(UltraAnalog.lfo2_shape).if_parameter(UltraAnalog.lfo2_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(UltraAnalog.lfo2_on_off).has_value('Off').else_use(UltraAnalog.lfo2_pw).if_parameter(UltraAnalog.lfo2_shape).has_value('Rect').else_use(UltraAnalog.lfo2_pw).if_parameter(UltraAnalog.lfo2_shape).has_value(
                            'Tri',
                        ),
                        use(UltraAnalog.lfo2_phase).if_parameter(UltraAnalog.lfo2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.lfo2_delay).if_parameter(UltraAnalog.lfo2_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.lfo2_fade_in).if_parameter(UltraAnalog.lfo2_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Vibrato',
                {
                    BANK_PARAMETERS_KEY: (
                        UltraAnalog.vib_on_off,
                        use(UltraAnalog.vib_amount).if_parameter(UltraAnalog.vib_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.vib_speed).if_parameter(UltraAnalog.vib_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.vib_delay).if_parameter(UltraAnalog.vib_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.vib_fade_in).if_parameter(UltraAnalog.vib_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.vib_error).if_parameter(UltraAnalog.vib_on_off).has_value(
                            'On',
                        ),
                        use(UltraAnalog.vib_modwh).if_parameter(UltraAnalog.vib_on_off).has_value(
                            'On',
                        ),
                        '',
                    ),
                },
            ),
        ),
    ),
    'ChannelEq': IndexedDict(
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
    ),
    'Collision': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(Collision.res_1_type).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use('').if_parameter(Collision.res_1_type).has_value('Tube').else_use('').if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_brightness,
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use('').if_parameter(Collision.res_1_type).has_value('Tube').else_use(Collision.res_1_opening).if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_inharmonics,
                        ),
                        use(Collision.res_1_decay).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use(Collision.res_1_radius).if_parameter(Collision.res_1_type).has_value('Tube').else_use(Collision.res_1_radius).if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_material,
                        ),
                        use(Collision.mallet_stiffness).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_noise_amount).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        Collision.volume,
                    ),
                },
            ),
            (
                'Mix',
                {
                    BANK_PARAMETERS_KEY: (
                        use(Collision.res_1_volume).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use(Collision.panorama).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_1_bleed).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_2_volume).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_2_panorama).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_2_bleed).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        Collision.structure,
                        Collision.volume,
                    ),
                },
            ),
            (
                'Mallet',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.mallet_on_off,
                        use(Collision.mallet_volume).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_noise_amount).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_stiffness).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_noise_color).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        '',
                        use(Collision.mallet_volume_vel).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_noise_amount_vel).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Noise Envelope',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.noise_on_off,
                        use(Collision.noise_volume).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_volume_key).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_volume_vel).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_attack).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_sustain).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_decay).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_release).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Noise Filter',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.noise_on_off,
                        use(Collision.noise_volume).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_filter_type).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_filter_freq).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_filter_q).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_freq_key).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_freq_vel).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                        use(Collision.noise_freq_env).if_parameter(Collision.noise_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Res. 1 Body',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.res_1_on_off,
                        use(Collision.res_1_type).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use(Collision.res_1_ratio).if_parameter(Collision.res_1_type).has_value('Plate').else_use(Collision.res_1_ratio).if_parameter(Collision.res_1_type).has_value(
                            'Membrane',
                        ),
                        use(Collision.res_1_decay).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use(Collision.res_1_radius).if_parameter(Collision.res_1_type).has_value('Tube').else_use(Collision.res_1_radius).if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_material,
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use('').if_parameter(Collision.res_1_type).has_value('Tube').else_use('').if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_listening_l,
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use('').if_parameter(Collision.res_1_type).has_value('Tube').else_use('').if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_listening_r,
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use('').if_parameter(Collision.res_1_type).has_value('Tube').else_use('').if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_hit,
                        ),
                    ),
                },
            ),
            (
                'Res. 1 Tune',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.res_1_on_off,
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use('').if_parameter(Collision.res_1_type).has_value('Tube').else_use('').if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_brightness,
                        ),
                        use(Collision.res_1_quality).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(Collision.res_1_on_off).has_value('Off').else_use('').if_parameter(Collision.res_1_type).has_value('Tube').else_use(Collision.res_1_opening).if_parameter(Collision.res_1_type).has_value('Pipe').else_use(
                            Collision.res_1_inharmonics,
                        ),
                        use(Collision.res_1_tune).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_1_fine_tune).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_1_pitch_env).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_1_pitch_env_time).if_parameter(Collision.res_1_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Res. 2 Body',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.res_2_on_off,
                        use(Collision.res_2_type).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(Collision.res_2_on_off).has_value('Off').else_use(Collision.res_2_ratio).if_parameter(Collision.res_2_type).has_value('Plate').else_use(Collision.res_2_ratio).if_parameter(Collision.res_2_type).has_value(
                            'Membrane',
                        ),
                        use(Collision.res_2_decay).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(Collision.res_2_on_off).has_value('Off').else_use(Collision.res_2_radius).if_parameter(Collision.res_2_type).has_value('Tube').else_use(Collision.res_2_radius).if_parameter(Collision.res_2_type).has_value('Pipe').else_use(
                            Collision.res_2_material,
                        ),
                        use('').if_parameter(Collision.res_2_on_off).has_value('Off').else_use('').if_parameter(Collision.res_2_type).has_value('Tube').else_use('').if_parameter(Collision.res_2_type).has_value('Pipe').else_use(
                            Collision.res_2_listening_l,
                        ),
                        use('').if_parameter(Collision.res_2_on_off).has_value('Off').else_use('').if_parameter(Collision.res_2_type).has_value('Tube').else_use('').if_parameter(Collision.res_2_type).has_value('Pipe').else_use(
                            Collision.res_2_listening_r,
                        ),
                        use('').if_parameter(Collision.res_2_on_off).has_value('Off').else_use('').if_parameter(Collision.res_2_type).has_value('Tube').else_use('').if_parameter(Collision.res_2_type).has_value('Pipe').else_use(
                            Collision.res_2_hit,
                        ),
                    ),
                },
            ),
            (
                'Res. 2 Tune',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.res_2_on_off,
                        use('').if_parameter(Collision.res_2_on_off).has_value('Off').else_use('').if_parameter(Collision.res_2_type).has_value('Tube').else_use('').if_parameter(Collision.res_2_type).has_value('Pipe').else_use(
                            Collision.res_2_brightness,
                        ),
                        use(Collision.res_2_quality).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(Collision.res_2_on_off).has_value('Off').else_use('').if_parameter(Collision.res_2_type).has_value('Tube').else_use(Collision.res_2_opening).if_parameter(Collision.res_2_type).has_value('Pipe').else_use(
                            Collision.res_2_inharmonics,
                        ),
                        use(Collision.res_2_tune).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_2_fine_tune).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_2_pitch_env).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                        use(Collision.res_2_pitch_env_time).if_parameter(Collision.res_2_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'LFO 1',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.lfo_1_on,
                        use(Collision.lfo_1_amount).if_parameter(Collision.lfo_1_on).has_value(
                            'On',
                        ),
                        use(Collision.lfo_1_wave).if_parameter(Collision.lfo_1_on).has_value('On'),
                        use(Collision.lfo_1_sync).if_parameter(Collision.lfo_1_on).has_value('On'),
                        use('').if_parameter(Collision.lfo_1_on).has_value('Off').else_use(Collision.lfo_1_sync_rate).if_parameter(Collision.lfo_1_sync).has_value('Sync').else_use(
                            Collision.lfo_1_freq,
                        ),
                        use(Collision.lfo_1_offset).if_parameter(Collision.lfo_1_on).has_value(
                            'On',
                        ),
                        use(Collision.lfo_1_destination_a).if_parameter(Collision.lfo_1_on).has_value(
                            'On',
                        ),
                        use(Collision.lfo_1_destination_a_amount).if_parameter(Collision.lfo_1_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'LFO 2',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.lfo_2_on,
                        use(Collision.lfo_2_amount).if_parameter(Collision.lfo_2_on).has_value(
                            'On',
                        ),
                        use(Collision.lfo_2_wave).if_parameter(Collision.lfo_2_on).has_value('On'),
                        use(Collision.lfo_2_sync).if_parameter(Collision.lfo_2_on).has_value('On'),
                        use('').if_parameter(Collision.lfo_2_on).has_value('Off').else_use(Collision.lfo_2_sync_rate).if_parameter(Collision.lfo_2_sync).has_value('Sync').else_use(
                            Collision.lfo_2_freq,
                        ),
                        use(Collision.lfo_2_offset).if_parameter(Collision.lfo_2_on).has_value(
                            'On',
                        ),
                        use(Collision.lfo_2_destination_a).if_parameter(Collision.lfo_2_on).has_value(
                            'On',
                        ),
                        use(Collision.lfo_2_destination_a_amount).if_parameter(Collision.lfo_2_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Mallet Mod.',
                {
                    BANK_PARAMETERS_KEY: (
                        Collision.mallet_on_off,
                        use(Collision.mallet_volume_key).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_volume_vel).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_noise_amount_key).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_noise_amount_vel).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_stiffness_key).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        use(Collision.mallet_stiffness_vel).if_parameter(Collision.mallet_on_off).has_value(
                            'On',
                        ),
                        '',
                    ),
                },
            ),
        ),
    ),
    'Drift': IndexedDict(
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
    ),
    'LoungeLizard': IndexedDict(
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
                        LoungeLizard.note_pb_range,
                        '',
                        LoungeLizard.voices,
                        LoungeLizard.semitone,
                        LoungeLizard.detune,
                        LoungeLizard.volume,
                    ),
                },
            ),
        ),
    ),
    'InstrumentImpulse': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._1_transpose,
                        InstrumentImpulse._1_volume,
                        InstrumentImpulse._3_transpose,
                        InstrumentImpulse._3_volume,
                        InstrumentImpulse._7_transpose,
                        InstrumentImpulse._7_volume,
                        InstrumentImpulse._8_transpose,
                        InstrumentImpulse._8_volume,
                    ),
                },
            ),
            (
                'Pad 1',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._1_start,
                        InstrumentImpulse._1_envelope_decay,
                        InstrumentImpulse._1_stretch_factor,
                        InstrumentImpulse._1_saturator_drive,
                        InstrumentImpulse._1_envelope_type,
                        InstrumentImpulse._1_transpose,
                        InstrumentImpulse._1_volume_vel,
                        InstrumentImpulse._1_volume,
                    ),
                },
            ),
            (
                '1 Filt/Mod/Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._1_filter_freq,
                        InstrumentImpulse._1_filter_res,
                        InstrumentImpulse._1_filter_type,
                        InstrumentImpulse._1_filter_vel,
                        InstrumentImpulse._1_filter_random,
                        InstrumentImpulse._1_pan,
                        InstrumentImpulse._1_pan_vel,
                        InstrumentImpulse._1_pan_random,
                    ),
                },
            ),
            (
                'Pad 2',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._2_start,
                        InstrumentImpulse._2_envelope_decay,
                        InstrumentImpulse._2_stretch_factor,
                        InstrumentImpulse._2_saturator_drive,
                        InstrumentImpulse._2_envelope_type,
                        InstrumentImpulse._2_transpose,
                        InstrumentImpulse._2_volume_vel,
                        InstrumentImpulse._2_volume,
                    ),
                },
            ),
            (
                '2 Filt/Mod/Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._2_filter_freq,
                        InstrumentImpulse._2_filter_res,
                        InstrumentImpulse._2_filter_type,
                        InstrumentImpulse._2_filter_vel,
                        InstrumentImpulse._2_filter_random,
                        InstrumentImpulse._2_pan,
                        InstrumentImpulse._2_pan_vel,
                        InstrumentImpulse._2_pan_random,
                    ),
                },
            ),
            (
                'Pad 3',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._3_start,
                        InstrumentImpulse._3_envelope_decay,
                        InstrumentImpulse._3_stretch_factor,
                        InstrumentImpulse._3_saturator_drive,
                        InstrumentImpulse._3_envelope_type,
                        InstrumentImpulse._3_transpose,
                        InstrumentImpulse._3_volume_vel,
                        InstrumentImpulse._3_volume,
                    ),
                },
            ),
            (
                '3 Filt/Mod/Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._3_filter_freq,
                        InstrumentImpulse._3_filter_res,
                        InstrumentImpulse._3_filter_type,
                        InstrumentImpulse._3_filter_vel,
                        InstrumentImpulse._3_filter_random,
                        InstrumentImpulse._3_pan,
                        InstrumentImpulse._3_pan_vel,
                        InstrumentImpulse._3_pan_random,
                    ),
                },
            ),
            (
                'Pad 4',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._4_start,
                        InstrumentImpulse._4_envelope_decay,
                        InstrumentImpulse._4_stretch_factor,
                        InstrumentImpulse._4_saturator_drive,
                        InstrumentImpulse._4_envelope_type,
                        InstrumentImpulse._4_transpose,
                        InstrumentImpulse._4_volume_vel,
                        InstrumentImpulse._4_volume,
                    ),
                },
            ),
            (
                '4 Filt/Mod/Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._4_filter_freq,
                        InstrumentImpulse._4_filter_res,
                        InstrumentImpulse._4_filter_type,
                        InstrumentImpulse._4_filter_vel,
                        InstrumentImpulse._4_filter_random,
                        InstrumentImpulse._4_pan,
                        InstrumentImpulse._4_pan_vel,
                        InstrumentImpulse._4_pan_random,
                    ),
                },
            ),
            (
                'Pad 5',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._5_start,
                        InstrumentImpulse._5_envelope_decay,
                        InstrumentImpulse._5_stretch_factor,
                        InstrumentImpulse._5_saturator_drive,
                        InstrumentImpulse._5_envelope_type,
                        InstrumentImpulse._5_transpose,
                        InstrumentImpulse._5_volume_vel,
                        InstrumentImpulse._5_volume,
                    ),
                },
            ),
            (
                '5 Filt/Mod/Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._5_filter_freq,
                        InstrumentImpulse._5_filter_res,
                        InstrumentImpulse._5_filter_type,
                        InstrumentImpulse._5_filter_vel,
                        InstrumentImpulse._5_filter_random,
                        InstrumentImpulse._5_pan,
                        InstrumentImpulse._5_pan_vel,
                        InstrumentImpulse._5_pan_random,
                    ),
                },
            ),
            (
                'Pad 6',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._6_start,
                        InstrumentImpulse._6_envelope_decay,
                        InstrumentImpulse._6_stretch_factor,
                        InstrumentImpulse._6_saturator_drive,
                        InstrumentImpulse._6_envelope_type,
                        InstrumentImpulse._6_transpose,
                        InstrumentImpulse._6_volume_vel,
                        InstrumentImpulse._6_volume,
                    ),
                },
            ),
            (
                '6 Filt/Mod/Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._6_filter_freq,
                        InstrumentImpulse._6_filter_res,
                        InstrumentImpulse._6_filter_type,
                        InstrumentImpulse._6_filter_vel,
                        InstrumentImpulse._6_filter_random,
                        InstrumentImpulse._6_pan,
                        InstrumentImpulse._6_pan_vel,
                        InstrumentImpulse._6_pan_random,
                    ),
                },
            ),
            (
                'Pad 7',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._7_start,
                        InstrumentImpulse._7_envelope_decay,
                        InstrumentImpulse._7_stretch_factor,
                        InstrumentImpulse._7_saturator_drive,
                        InstrumentImpulse._7_envelope_type,
                        InstrumentImpulse._7_transpose,
                        InstrumentImpulse._7_volume_vel,
                        InstrumentImpulse._7_volume,
                    ),
                },
            ),
            (
                '7 Filt/Mod/Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._7_filter_freq,
                        InstrumentImpulse._7_filter_res,
                        InstrumentImpulse._7_filter_type,
                        InstrumentImpulse._7_filter_vel,
                        InstrumentImpulse._7_filter_random,
                        InstrumentImpulse._7_pan,
                        InstrumentImpulse._7_pan_vel,
                        InstrumentImpulse._7_pan_random,
                    ),
                },
            ),
            (
                'Pad 8',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._8_start,
                        InstrumentImpulse._8_envelope_decay,
                        InstrumentImpulse._8_stretch_factor,
                        InstrumentImpulse._8_saturator_drive,
                        InstrumentImpulse._8_envelope_type,
                        InstrumentImpulse._8_transpose,
                        InstrumentImpulse._8_volume_vel,
                        InstrumentImpulse._8_volume,
                    ),
                },
            ),
            (
                '8 Filt/Mod/Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse._8_filter_freq,
                        InstrumentImpulse._8_filter_res,
                        InstrumentImpulse._8_filter_type,
                        InstrumentImpulse._8_filter_vel,
                        InstrumentImpulse._8_filter_random,
                        InstrumentImpulse._8_pan,
                        InstrumentImpulse._8_pan_vel,
                        InstrumentImpulse._8_pan_random,
                    ),
                },
            ),
            (
                'Global',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentImpulse.global_time,
                        InstrumentImpulse.global_transpose,
                        InstrumentImpulse.global_volume,
                        '',
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'InstrumentMeld': IndexedDict(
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
                        use(InstrumentMeld.meldvoice_enginea_filter_frequency).with_name(
                            'Flt A Freq',
                        ),
                        use(InstrumentMeld.meldvoice_engineb_oscillator_oscillatortype).with_name(
                            'Osc B Type',
                        ),
                        use(InstrumentMeld.meldvoice_engineb_oscillator_macro1).with_name_transformer(
                            _meld_drop_oscillator_section,
                        ),
                        use(InstrumentMeld.meldvoice_engineb_oscillator_macro2).with_name_transformer(
                            _meld_drop_oscillator_section,
                        ),
                        use(InstrumentMeld.meldvoice_engineb_filter_frequency).with_name(
                            'Flt B Freq',
                        ),
                    ),
                },
            ),
        ),
    ),
    'Operator': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(Operator.algorithm).if_parameter(Operator.filter_on).has_value('Off').else_use(
                            Operator.filter_freq,
                        ),
                        use(Operator.filter_res_legacy).if_parameter(Operator.filter_res).is_available(False).and_parameter(Operator.filter_on).has_value('On').else_use(Operator.filter_res).if_parameter(Operator.filter_on).has_value('On').else_use(
                            Operator.tone,
                        ),
                        use('').if_parameter(Operator.osc_a_on).has_value('Off').else_use(Operator.a_coarse).if_parameter(Operator.a_fix_on).has_value('Off').else_use(
                            Operator.a_fix_freq,
                        ),
                        use('').if_parameter(Operator.osc_a_on).has_value('Off').else_use(Operator.a_fine).if_parameter(Operator.a_fix_on).has_value('Off').else_use(
                            Operator.a_fix_freq_mul,
                        ),
                        use('').if_parameter(Operator.osc_b_on).has_value('Off').else_use(Operator.b_coarse).if_parameter(Operator.b_fix_on).has_value('Off').else_use(
                            Operator.b_fix_freq,
                        ),
                        use('').if_parameter(Operator.osc_b_on).has_value('Off').else_use(Operator.b_fine).if_parameter(Operator.b_fix_on).has_value('Off').else_use(
                            Operator.b_fix_freq_mul,
                        ),
                        use(Operator.osc_b_level).if_parameter(Operator.osc_b_on).has_value('On'),
                        Operator.volume,
                    ),
                },
            ),
            (
                'Global',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.time,
                        Operator.time_key,
                        Operator.tone,
                        Operator.algorithm,
                        Operator.panorama,
                        Operator.pan_key,
                        Operator.pan_rnd,
                        Operator.volume,
                    ),
                },
            ),
            (
                'Osc. A',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.osc_a_on,
                        use(Operator.osc_a_level).if_parameter(Operator.osc_a_on).has_value('On'),
                        use(Operator.a_fix_on).if_parameter(Operator.osc_a_on).has_value('On'),
                        use('').if_parameter(Operator.osc_a_on).has_value('Off').else_use(Operator.a_coarse).if_parameter(Operator.a_fix_on).has_value('Off').else_use(
                            Operator.a_fix_freq,
                        ),
                        use('').if_parameter(Operator.osc_a_on).has_value('Off').else_use(Operator.a_fine).if_parameter(Operator.a_fix_on).has_value('Off').else_use(
                            Operator.a_fix_freq_mul,
                        ),
                        use(Operator.osc_a_wave).if_parameter(Operator.osc_a_on).has_value('On'),
                        use(Operator.osc_a_retrig).if_parameter(Operator.osc_a_on).has_value('On'),
                        use('').if_parameter(Operator.osc_a_on).has_value('Off').else_use(Operator.osc_a_phase).if_parameter(Operator.osc_a_retrig).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Osc. A Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.osc_a_on,
                        use(Operator.ae_init).if_parameter(Operator.osc_a_on).has_value('On'),
                        use(Operator.ae_attack).if_parameter(Operator.osc_a_on).has_value('On'),
                        use(Operator.ae_peak).if_parameter(Operator.osc_a_on).has_value('On'),
                        use(Operator.ae_decay).if_parameter(Operator.osc_a_on).has_value('On'),
                        use(Operator.ae_sustain).if_parameter(Operator.osc_a_on).has_value('On'),
                        use(Operator.ae_release).if_parameter(Operator.osc_a_on).has_value('On'),
                        use(Operator.osc_a_lev_vel).if_parameter(Operator.osc_a_on).has_value('On'),
                    ),
                },
            ),
            (
                'Osc. B',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.osc_b_on,
                        use(Operator.osc_b_level).if_parameter(Operator.osc_b_on).has_value('On'),
                        use(Operator.b_fix_on).if_parameter(Operator.osc_b_on).has_value('On'),
                        use('').if_parameter(Operator.osc_b_on).has_value('Off').else_use(Operator.b_coarse).if_parameter(Operator.b_fix_on).has_value('Off').else_use(
                            Operator.b_fix_freq,
                        ),
                        use('').if_parameter(Operator.osc_b_on).has_value('Off').else_use(Operator.b_fine).if_parameter(Operator.b_fix_on).has_value('Off').else_use(
                            Operator.b_fix_freq_mul,
                        ),
                        use(Operator.osc_b_wave).if_parameter(Operator.osc_b_on).has_value('On'),
                        use(Operator.osc_b_retrig).if_parameter(Operator.osc_b_on).has_value('On'),
                        use('').if_parameter(Operator.osc_b_on).has_value('Off').else_use(Operator.osc_b_phase).if_parameter(Operator.osc_b_retrig).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Osc. B Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.osc_b_on,
                        use(Operator.be_init).if_parameter(Operator.osc_b_on).has_value('On'),
                        use(Operator.be_attack).if_parameter(Operator.osc_b_on).has_value('On'),
                        use(Operator.be_peak).if_parameter(Operator.osc_b_on).has_value('On'),
                        use(Operator.be_decay).if_parameter(Operator.osc_b_on).has_value('On'),
                        use(Operator.be_sustain).if_parameter(Operator.osc_b_on).has_value('On'),
                        use(Operator.be_release).if_parameter(Operator.osc_b_on).has_value('On'),
                        use(Operator.osc_b_lev_vel).if_parameter(Operator.osc_b_on).has_value('On'),
                    ),
                },
            ),
            (
                'Osc. C',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.osc_c_on,
                        use(Operator.osc_c_level).if_parameter(Operator.osc_c_on).has_value('On'),
                        use(Operator.c_fix_on).if_parameter(Operator.osc_c_on).has_value('On'),
                        use('').if_parameter(Operator.osc_c_on).has_value('Off').else_use(Operator.c_coarse).if_parameter(Operator.c_fix_on).has_value('Off').else_use(
                            Operator.c_fix_freq,
                        ),
                        use('').if_parameter(Operator.osc_c_on).has_value('Off').else_use(Operator.c_fine).if_parameter(Operator.c_fix_on).has_value('Off').else_use(
                            Operator.c_fix_freq_mul,
                        ),
                        use(Operator.osc_c_wave).if_parameter(Operator.osc_c_on).has_value('On'),
                        use(Operator.osc_c_retrig).if_parameter(Operator.osc_c_on).has_value('On'),
                        use('').if_parameter(Operator.osc_c_on).has_value('Off').else_use(Operator.osc_c_phase).if_parameter(Operator.osc_c_retrig).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Osc. C Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.osc_c_on,
                        use(Operator.ce_init).if_parameter(Operator.osc_c_on).has_value('On'),
                        use(Operator.ce_attack).if_parameter(Operator.osc_c_on).has_value('On'),
                        use(Operator.ce_peak).if_parameter(Operator.osc_c_on).has_value('On'),
                        use(Operator.ce_decay).if_parameter(Operator.osc_c_on).has_value('On'),
                        use(Operator.ce_sustain).if_parameter(Operator.osc_c_on).has_value('On'),
                        use(Operator.ce_release).if_parameter(Operator.osc_c_on).has_value('On'),
                        use(Operator.osc_c_lev_vel).if_parameter(Operator.osc_c_on).has_value('On'),
                    ),
                },
            ),
            (
                'Osc. D',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.osc_d_on,
                        use(Operator.osc_d_level).if_parameter(Operator.osc_d_on).has_value('On'),
                        use(Operator.d_fix_on).if_parameter(Operator.osc_d_on).has_value('On'),
                        use('').if_parameter(Operator.osc_d_on).has_value('Off').else_use(Operator.d_coarse).if_parameter(Operator.d_fix_on).has_value('Off').else_use(
                            Operator.d_fix_freq,
                        ),
                        use('').if_parameter(Operator.osc_d_on).has_value('Off').else_use(Operator.d_fine).if_parameter(Operator.d_fix_on).has_value('Off').else_use(
                            Operator.d_fix_freq_mul,
                        ),
                        use(Operator.osc_d_wave).if_parameter(Operator.osc_d_on).has_value('On'),
                        use(Operator.osc_d_retrig).if_parameter(Operator.osc_d_on).has_value('On'),
                        use('').if_parameter(Operator.osc_d_on).has_value('Off').else_use(Operator.osc_d_phase).if_parameter(Operator.osc_d_retrig).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Osc. D Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.osc_d_on,
                        use(Operator.de_init).if_parameter(Operator.osc_d_on).has_value('On'),
                        use(Operator.de_attack).if_parameter(Operator.osc_d_on).has_value('On'),
                        use(Operator.de_peak).if_parameter(Operator.osc_d_on).has_value('On'),
                        use(Operator.de_decay).if_parameter(Operator.osc_d_on).has_value('On'),
                        use(Operator.de_sustain).if_parameter(Operator.osc_d_on).has_value('On'),
                        use(Operator.de_release).if_parameter(Operator.osc_d_on).has_value('On'),
                        use(Operator.osc_d_lev_vel).if_parameter(Operator.osc_d_on).has_value('On'),
                    ),
                },
            ),
            (
                'Filter',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.filter_on,
                        use('').if_parameter(Operator.filter_on).has_value('Off').else_use(Operator.filter_type).if_parameter(Operator.filter_type).is_available(True).else_use(
                            Operator.filter_type_legacy,
                        ),
                        use(Operator.filter_freq).if_parameter(Operator.filter_on).has_value('On'),
                        use('').if_parameter(Operator.filter_on).has_value('Off').else_use(Operator.filter_res).if_parameter(Operator.filter_res).is_available(True).else_use(
                            Operator.filter_res_legacy,
                        ),
                        use('').if_parameter(Operator.filter_on).has_value('Off').else_use(Operator.filter_circuit_lp_hp).if_parameter(Operator.filter_type).has_value('Lowpass').else_use(Operator.filter_circuit_lp_hp).if_parameter(Operator.filter_type).has_value('Highpass').else_use(
                            Operator.filter_circuit_bp_no_morph,
                        ),
                        use('').if_parameter(Operator.filter_on).has_value('Off').else_use(Operator.filter_morph).if_parameter(Operator.filter_type).has_value('Morph').else_use('').if_parameter(Operator.filter_type).has_value('Lowpass').and_parameter(Operator.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(Operator.filter_type).has_value('Highpass').and_parameter(Operator.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(Operator.filter_type).has_value('Bandpass').and_parameter(Operator.filter_circuit_bp_no_morph).has_value('Clean').else_use('').if_parameter(Operator.filter_type).has_value('Notch').and_parameter(Operator.filter_circuit_bp_no_morph).has_value('Clean').else_use(
                            Operator.filter_drive,
                        ),
                        use(Operator.filter_slope).if_parameter(Operator.filter_on).has_value('On').and_parameter(Operator.filter_slope).is_available(
                            True,
                        ),
                        use(Operator.filt_vel).if_parameter(Operator.filter_on).has_value('On'),
                    ),
                },
            ),
            (
                'Filt. Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        use(Operator.fe_amount).if_parameter(Operator.filter_on).has_value('On'),
                        use(Operator.fe_init).if_parameter(Operator.filter_on).has_value('On'),
                        use(Operator.fe_attack).if_parameter(Operator.filter_on).has_value('On'),
                        use(Operator.fe_peak).if_parameter(Operator.filter_on).has_value('On'),
                        use(Operator.fe_decay).if_parameter(Operator.filter_on).has_value('On'),
                        use(Operator.fe_sustain).if_parameter(Operator.filter_on).has_value('On'),
                        use(Operator.fe_release).if_parameter(Operator.filter_on).has_value('On'),
                        use(Operator.fe_end).if_parameter(Operator.filter_on).has_value('On'),
                    ),
                },
            ),
            (
                'LFO',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.lfo_on,
                        use(Operator.lfo_type).if_parameter(Operator.lfo_on).has_value('On'),
                        use(Operator.lfo_range).if_parameter(Operator.lfo_on).has_value('On'),
                        use('').if_parameter(Operator.lfo_on).has_value('Off').else_use(Operator.lfo_sync).if_parameter(Operator.lfo_range).has_value('Sync').else_use(
                            Operator.lfo_rate,
                        ),
                        use(Operator.lfo_retrigger).if_parameter(Operator.lfo_on).has_value('On'),
                        use(Operator.lfo_amt).if_parameter(Operator.lfo_on).has_value('On'),
                        '',
                        '',
                    ),
                },
            ),
            (
                'LFO Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.lfo_on,
                        use(Operator.le_init).if_parameter(Operator.lfo_on).has_value('On'),
                        use(Operator.le_attack).if_parameter(Operator.lfo_on).has_value('On'),
                        use(Operator.le_peak).if_parameter(Operator.lfo_on).has_value('On'),
                        use(Operator.le_decay).if_parameter(Operator.lfo_on).has_value('On'),
                        use(Operator.le_sustain).if_parameter(Operator.lfo_on).has_value('On'),
                        use(Operator.le_release).if_parameter(Operator.lfo_on).has_value('On'),
                        use(Operator.le_end).if_parameter(Operator.lfo_on).has_value('On'),
                    ),
                },
            ),
            (
                'Pitch',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.transpose,
                        Operator.spread,
                        Operator.glide_on,
                        use(Operator.glide_time).if_parameter(Operator.glide_on).has_value('On'),
                        Operator.pe_on,
                        use(Operator.pe_amount).if_parameter(Operator.pe_on).has_value('On'),
                        use(Operator.lfo_pe).if_parameter(Operator.pe_on).has_value('On'),
                        use(Operator.pe_dst_b).if_parameter(Operator.pe_on).has_value('On'),
                    ),
                },
            ),
            (
                'Pitch Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        Operator.pe_on,
                        use(Operator.pe_attack).if_parameter(Operator.pe_on).has_value('On'),
                        use(Operator.pe_peak).if_parameter(Operator.pe_on).has_value('On'),
                        use(Operator.pe_decay).if_parameter(Operator.pe_on).has_value('On'),
                        use(Operator.pe_sustain).if_parameter(Operator.pe_on).has_value('On'),
                        use(Operator.pe_release).if_parameter(Operator.pe_on).has_value('On'),
                        use(Operator.pe_end).if_parameter(Operator.pe_on).has_value('On'),
                        use(Operator.pe_r_vel).if_parameter(Operator.pe_on).has_value('On'),
                    ),
                },
            ),
        ),
    ),
    'MultiSampler': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.ve_attack,
                        MultiSampler.ve_decay,
                        MultiSampler.ve_sustain,
                        MultiSampler.ve_release,
                        use(MultiSampler.pan).if_parameter(MultiSampler.f_on).has_value('Off').else_use(MultiSampler.filter_type).if_parameter(MultiSampler.filter_type).is_available(True).else_use(
                            MultiSampler.filter_type_legacy,
                        ),
                        use(MultiSampler.transpose).if_parameter(MultiSampler.f_on).has_value('Off').else_use(
                            MultiSampler.filter_freq,
                        ),
                        use(MultiSampler.detune).if_parameter(MultiSampler.f_on).has_value('Off').else_use(MultiSampler.filter_res).if_parameter(MultiSampler.filter_res).is_available(True).else_use(
                            MultiSampler.filter_res_legacy,
                        ),
                        MultiSampler.volume,
                    ),
                },
            ),
            (
                'Volume Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.ve_init,
                        MultiSampler.ve_attack,
                        MultiSampler.ve_peak,
                        MultiSampler.ve_decay,
                        MultiSampler.ve_sustain,
                        MultiSampler.ve_release,
                        MultiSampler.vol_vel,
                        MultiSampler.volume,
                    ),
                },
            ),
            (
                'Env. Loop & Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.ve_mode,
                        use(MultiSampler.ve_loop).if_parameter(MultiSampler.ve_mode).has_value('Loop').else_use(MultiSampler.ve_retrig).if_parameter(MultiSampler.ve_mode).has_value('Beat').else_use(MultiSampler.ve_retrig).if_parameter(MultiSampler.ve_mode).has_value('Sync').else_use(
                            '',
                        ),
                        MultiSampler.ve_r_vel,
                        '',
                        MultiSampler.pan,
                        MultiSampler.pan_rnd,
                        MultiSampler.time,
                        MultiSampler.time_key,
                    ),
                },
            ),
            (
                'Filter',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.f_on,
                        use('').if_parameter(MultiSampler.f_on).has_value('Off').else_use(MultiSampler.filter_type).if_parameter(MultiSampler.filter_type).is_available(True).else_use(
                            MultiSampler.filter_type_legacy,
                        ),
                        use('').if_parameter(MultiSampler.f_on).has_value('Off').else_use(
                            MultiSampler.filter_freq,
                        ),
                        use('').if_parameter(MultiSampler.f_on).has_value('Off').else_use(MultiSampler.filter_res).if_parameter(MultiSampler.filter_res).is_available(True).else_use(
                            MultiSampler.filter_res_legacy,
                        ),
                        use('').if_parameter(MultiSampler.f_on).has_value('Off').else_use(MultiSampler.filter_circuit_lp_hp).if_parameter(MultiSampler.filter_type).has_value('Lowpass').else_use(MultiSampler.filter_circuit_lp_hp).if_parameter(MultiSampler.filter_type).has_value('Highpass').else_use(
                            MultiSampler.filter_circuit_bp_no_morph,
                        ),
                        use('').if_parameter(MultiSampler.f_on).has_value('Off').else_use(MultiSampler.filter_morph).if_parameter(MultiSampler.filter_type).has_value('Morph').else_use('').if_parameter(MultiSampler.filter_type).has_value('Lowpass').and_parameter(MultiSampler.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(MultiSampler.filter_type).has_value('Highpass').and_parameter(MultiSampler.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(MultiSampler.filter_type).has_value('Bandpass').and_parameter(MultiSampler.filter_circuit_bp_no_morph).has_value('Clean').else_use('').if_parameter(MultiSampler.filter_type).has_value('Notch').and_parameter(MultiSampler.filter_circuit_bp_no_morph).has_value('Clean').else_use(
                            MultiSampler.filter_drive,
                        ),
                        use(MultiSampler.filter_slope).if_parameter(MultiSampler.f_on).has_value('On').and_parameter(MultiSampler.filter_slope).is_available(
                            True,
                        ),
                        use(MultiSampler.filt_vel).if_parameter(MultiSampler.f_on).has_value('On'),
                    ),
                },
            ),
            (
                'Filt. Env',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.fe_on,
                        use(MultiSampler.fe_env).if_parameter(MultiSampler.fe_on).has_value('On'),
                        use(MultiSampler.fe_init).if_parameter(MultiSampler.fe_on).has_value('On'),
                        use(MultiSampler.fe_attack).if_parameter(MultiSampler.fe_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.fe_decay).if_parameter(MultiSampler.fe_on).has_value('On'),
                        use(MultiSampler.fe_peak).if_parameter(MultiSampler.fe_on).has_value('On'),
                        use(MultiSampler.fe_sustain).if_parameter(MultiSampler.fe_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.fe_release).if_parameter(MultiSampler.fe_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Shaper',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.fe_on,
                        use(MultiSampler.fe_end).if_parameter(MultiSampler.fe_on).has_value('On'),
                        use(MultiSampler.fe_mode).if_parameter(MultiSampler.fe_on).has_value('On'),
                        use('').if_parameter(MultiSampler.fe_on).has_value('Off').else_use(MultiSampler.fe_loop).if_parameter(MultiSampler.fe_mode).has_value('Loop').else_use(MultiSampler.fe_retrig).if_parameter(MultiSampler.fe_mode).has_value('Beat').else_use(MultiSampler.fe_retrig).if_parameter(MultiSampler.fe_mode).has_value('Sync').else_use(
                            '',
                        ),
                        use(MultiSampler.fe_r_vel).if_parameter(MultiSampler.fe_on).has_value('On'),
                        MultiSampler.shaper_on,
                        use(MultiSampler.shaper_type).if_parameter(MultiSampler.shaper_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.shaper_amt).if_parameter(MultiSampler.shaper_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Osc. pg. 1',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.osc_on,
                        use(MultiSampler.o_mode).if_parameter(MultiSampler.osc_on).has_value('On'),
                        use(MultiSampler.oe_init).if_parameter(MultiSampler.osc_on).has_value('On'),
                        use(MultiSampler.oe_attack).if_parameter(MultiSampler.osc_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.oe_peak).if_parameter(MultiSampler.osc_on).has_value('On'),
                        use(MultiSampler.oe_decay).if_parameter(MultiSampler.osc_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.oe_sustain).if_parameter(MultiSampler.osc_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.oe_release).if_parameter(MultiSampler.osc_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Osc. pg. 2',
                {
                    BANK_PARAMETERS_KEY: (
                        use(MultiSampler.oe_end).if_parameter(MultiSampler.osc_on).has_value('On'),
                        use(MultiSampler.oe_mode).if_parameter(MultiSampler.osc_on).has_value('On'),
                        use('').if_parameter(MultiSampler.osc_on).has_value('Off').else_use(MultiSampler.oe_loop).if_parameter(MultiSampler.oe_mode).has_value('Loop').else_use(MultiSampler.oe_retrig).if_parameter(MultiSampler.oe_mode).has_value('Beat').else_use(MultiSampler.oe_retrig).if_parameter(MultiSampler.oe_mode).has_value('Sync').else_use(
                            '',
                        ),
                        use(MultiSampler.o_type).if_parameter(MultiSampler.osc_on).has_value('On'),
                        use(MultiSampler.o_volume).if_parameter(MultiSampler.osc_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.o_fix_on).if_parameter(MultiSampler.osc_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.osc_on).has_value('Off').else_use(MultiSampler.o_coarse).if_parameter(MultiSampler.o_fix_on).has_value('Off').else_use(
                            MultiSampler.o_fix_freq,
                        ),
                        use('').if_parameter(MultiSampler.osc_on).has_value('Off').else_use(MultiSampler.o_fine).if_parameter(MultiSampler.o_fix_on).has_value('Off').else_use(
                            MultiSampler.o_fix_freq_mul,
                        ),
                    ),
                },
            ),
            (
                'Pitch Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.pe_on,
                        use(MultiSampler.pe_env).if_parameter(MultiSampler.pe_on).has_value('On'),
                        use(MultiSampler.pe_init).if_parameter(MultiSampler.pe_on).has_value('On'),
                        use(MultiSampler.pe_attack).if_parameter(MultiSampler.pe_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.pe_peak).if_parameter(MultiSampler.pe_on).has_value('On'),
                        use(MultiSampler.pe_decay).if_parameter(MultiSampler.pe_on).has_value('On'),
                        use(MultiSampler.pe_sustain).if_parameter(MultiSampler.pe_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.pe_release).if_parameter(MultiSampler.pe_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Pitch Env. 2',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.pe_on,
                        use(MultiSampler.pe_end).if_parameter(MultiSampler.pe_on).has_value('On'),
                        use(MultiSampler.pe_r_vel).if_parameter(MultiSampler.pe_on).has_value('On'),
                        use(MultiSampler.pe_mode).if_parameter(MultiSampler.pe_on).has_value('On'),
                        use('').if_parameter(MultiSampler.pe_on).has_value('Off').else_use(MultiSampler.pe_loop).if_parameter(MultiSampler.pe_mode).has_value('Loop').else_use(MultiSampler.pe_retrig).if_parameter(MultiSampler.pe_mode).has_value('Beat').else_use(MultiSampler.pe_retrig).if_parameter(MultiSampler.pe_mode).has_value('Sync').else_use(
                            '',
                        ),
                        '',
                        '',
                        '',
                    ),
                },
            ),
            (
                'Pitch/Glide',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.pe_on,
                        MultiSampler.spread,
                        MultiSampler.transpose,
                        MultiSampler.detune,
                        MultiSampler.key_zone_shift,
                        MultiSampler.glide_mode,
                        use(MultiSampler.glide_time).if_parameter(MultiSampler.glide_mode).has_value(
                            'On',
                        ),
                        '',
                    ),
                },
            ),
            (
                'LFO1 pg. 1',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.l_1_on,
                        use(MultiSampler.l_1_wave).if_parameter(MultiSampler.l_1_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.l_1_sync).if_parameter(MultiSampler.l_1_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.l_1_on).has_value('Off').else_use(MultiSampler.l_1_sync_rate).if_parameter(MultiSampler.l_1_sync).has_value('Sync').else_use(
                            MultiSampler.l_1_rate,
                        ),
                        use(MultiSampler.vol_lfo).if_parameter(MultiSampler.l_1_on).has_value('On'),
                        use(MultiSampler.filt_lfo).if_parameter(MultiSampler.l_1_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.pan_lfo).if_parameter(MultiSampler.l_1_on).has_value('On'),
                        use(MultiSampler.pitch_lfo).if_parameter(MultiSampler.l_1_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'LFO1 pg. 2',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.l_1_on,
                        use(MultiSampler.l_1_retrig).if_parameter(MultiSampler.l_1_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.l_1_on).has_value('Off').else_use(MultiSampler.l_1_offset).if_parameter(MultiSampler.l_1_retrig).has_value('On').else_use(
                            '',
                        ),
                        use(MultiSampler.l_1_attack).if_parameter(MultiSampler.l_1_on).has_value(
                            'On',
                        ),
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
            (
                'LFO2 pg. 1',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.l_2_on,
                        use(MultiSampler.l_2_wave).if_parameter(MultiSampler.l_2_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.l_2_sync).if_parameter(MultiSampler.l_2_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.l_2_on).has_value('Off').else_use(MultiSampler.l_2_sync_rate).if_parameter(MultiSampler.l_2_sync).has_value('Sync').else_use(
                            MultiSampler.l_2_rate,
                        ),
                        use(MultiSampler.l_2_retrig).if_parameter(MultiSampler.l_2_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.l_2_on).has_value('Off').else_use(MultiSampler.l_2_offset).if_parameter(MultiSampler.l_2_retrig).has_value('On').else_use(
                            '',
                        ),
                        use(MultiSampler.l_2_attack).if_parameter(MultiSampler.l_2_on).has_value(
                            'On',
                        ),
                        '',
                    ),
                },
            ),
            (
                'LFO2 pg. 2',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.l_2_on,
                        use(MultiSampler.l_2_st_mode).if_parameter(MultiSampler.l_2_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.l_2_on).has_value('Off').else_use(MultiSampler.l_2_spin).if_parameter(MultiSampler.l_2_st_mode).has_value('Spin').else_use(
                            MultiSampler.l_2_phase,
                        ),
                        '',
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
            (
                'LFO3 pg. 1',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.l_3_on,
                        use(MultiSampler.l_3_wave).if_parameter(MultiSampler.l_3_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.l_3_sync).if_parameter(MultiSampler.l_3_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.l_3_on).has_value('Off').else_use(MultiSampler.l_3_sync_rate).if_parameter(MultiSampler.l_3_sync).has_value('Sync').else_use(
                            MultiSampler.l_3_rate,
                        ),
                        use(MultiSampler.l_3_retrig).if_parameter(MultiSampler.l_3_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.l_3_on).has_value('Off').else_use(MultiSampler.l_3_offset).if_parameter(MultiSampler.l_3_retrig).has_value('On').else_use(
                            '',
                        ),
                        use(MultiSampler.l_3_attack).if_parameter(MultiSampler.l_3_on).has_value(
                            'On',
                        ),
                        '',
                    ),
                },
            ),
            (
                'LFO3 pg. 2',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.l_3_on,
                        use(MultiSampler.l_3_st_mode).if_parameter(MultiSampler.l_3_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(MultiSampler.l_3_on).has_value('Off').else_use(MultiSampler.l_3_spin).if_parameter(MultiSampler.l_3_st_mode).has_value('Spin').else_use(
                            MultiSampler.l_3_phase,
                        ),
                        '',
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
            (
                'Aux Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.ae_on,
                        use(MultiSampler.ae_env).if_parameter(MultiSampler.ae_on).has_value('On'),
                        use(MultiSampler.ae_init).if_parameter(MultiSampler.ae_on).has_value('On'),
                        use(MultiSampler.ae_attack).if_parameter(MultiSampler.ae_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.ae_peak).if_parameter(MultiSampler.ae_on).has_value('On'),
                        use(MultiSampler.ae_decay).if_parameter(MultiSampler.ae_on).has_value('On'),
                        use(MultiSampler.ae_sustain).if_parameter(MultiSampler.ae_on).has_value(
                            'On',
                        ),
                        use(MultiSampler.ae_release).if_parameter(MultiSampler.ae_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Aux Env. 2',
                {
                    BANK_PARAMETERS_KEY: (
                        MultiSampler.ae_on,
                        use(MultiSampler.ae_end).if_parameter(MultiSampler.ae_on).has_value('Off'),
                        use(MultiSampler.ae_r_vel).if_parameter(MultiSampler.ae_on).has_value(
                            'Off',
                        ),
                        use(MultiSampler.ae_mode).if_parameter(MultiSampler.ae_on).has_value('Off'),
                        use('').if_parameter(MultiSampler.ae_on).has_value('Off').else_use(MultiSampler.ae_loop).if_parameter(MultiSampler.ae_mode).has_value('Loop').else_use(MultiSampler.ae_retrig).if_parameter(MultiSampler.ae_mode).has_value('Beat').else_use(MultiSampler.ae_retrig).if_parameter(MultiSampler.ae_mode).has_value('Sync').else_use(
                            '',
                        ),
                        '',
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'OriginalSimpler': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(OriginalSimpler.ve_attack).if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(
                            OriginalSimpler.start,
                        ),
                        use(OriginalSimpler.ve_decay).if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(
                            OriginalSimpler.end,
                        ),
                        use(OriginalSimpler.ve_sustain).if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.fade_in).if_parameter(OriginalSimpler.mode).has_value('One-Shot').else_use(OriginalSimpler.nudge).if_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.s_start).if_parameter(OriginalSimpler.mode).has_value(
                            'Classic',
                        ),
                        use(OriginalSimpler.ve_release).if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.fade_out).if_parameter(OriginalSimpler.mode).has_value('One-Shot').else_use(OriginalSimpler.playback).if_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.s_length).if_parameter(OriginalSimpler.mode).has_value(
                            'Classic',
                        ),
                        use(OriginalSimpler.pan).if_parameter(OriginalSimpler.multi_sample).has_value('On').and_parameter(OriginalSimpler.f_on).has_value('Off').else_use(OriginalSimpler.filter_type).if_parameter(OriginalSimpler.filter_type).is_available(True).and_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.filter_type_legacy).if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.transpose).if_parameter(OriginalSimpler.mode).has_value('One-Shot').else_use(OriginalSimpler.s_loop_on).if_parameter(OriginalSimpler.mode).has_value(
                            'Classic',
                        ),
                        use(OriginalSimpler.filter_freq).if_parameter(OriginalSimpler.multi_sample).has_value('On').and_parameter(OriginalSimpler.f_on).has_value('On').else_use(OriginalSimpler.transpose).if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.gain).if_parameter(OriginalSimpler.mode).has_value('One-Shot').else_use(OriginalSimpler.slice_by).if_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.s_loop_length).if_parameter(OriginalSimpler.mode).has_value('Classic').and_parameter(OriginalSimpler.s_loop_on).has_value('On').else_use(
                            OriginalSimpler.transpose,
                        ),
                        use(OriginalSimpler.detune).if_parameter(OriginalSimpler.multi_sample).has_value('On').and_parameter(OriginalSimpler.f_on).has_value('Off').else_use(OriginalSimpler.filter_res).if_parameter(OriginalSimpler.filter_res).is_available(True).and_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.filter_res_legacy).if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(OriginalSimpler.trigger_mode).if_parameter(OriginalSimpler.mode).has_value('One-Shot').else_use(OriginalSimpler.sensitivity).if_parameter(OriginalSimpler.slice_by).has_value('Transient').and_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.division).if_parameter(OriginalSimpler.slice_by).has_value('Beat').and_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.regions).if_parameter(OriginalSimpler.slice_by).has_value('Region').and_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.pad_slicing).if_parameter(OriginalSimpler.slice_style).has_value('Manual').and_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.trigger_mode).if_parameter(OriginalSimpler.mode).has_value('Slicing').else_use(OriginalSimpler.s_loop_fade).if_parameter(OriginalSimpler.mode).has_value('Classic').and_parameter(OriginalSimpler.warp).has_value('Off').else_use(
                            OriginalSimpler.detune,
                        ),
                        use(OriginalSimpler.volume).if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(
                            OriginalSimpler.mode,
                        ),
                    ),
                },
            ),
            (
                'Global',
                {
                    BANK_PARAMETERS_KEY: (
                        OriginalSimpler.glide_mode,
                        use('').if_parameter(OriginalSimpler.glide_mode).has_value('Off').else_use(
                            OriginalSimpler.glide_time,
                        ),
                        OriginalSimpler.voices,
                        OriginalSimpler.transpose,
                        OriginalSimpler.detune,
                        OriginalSimpler.vol_vel,
                        OriginalSimpler.gain,
                        OriginalSimpler.volume,
                    ),
                },
            ),
            (
                'Volume Envelope',
                {
                    BANK_PARAMETERS_KEY: (
                        use(OriginalSimpler.ve_attack).if_parameter(OriginalSimpler.mode).has_value('Classic').else_use(
                            OriginalSimpler.fade_in,
                        ),
                        use(OriginalSimpler.ve_decay).if_parameter(OriginalSimpler.mode).has_value('Classic').else_use(
                            OriginalSimpler.fade_out,
                        ),
                        use(OriginalSimpler.ve_sustain).if_parameter(OriginalSimpler.mode).has_value(
                            'Classic',
                        ),
                        use(OriginalSimpler.ve_release).if_parameter(OriginalSimpler.mode).has_value(
                            'Classic',
                        ),
                        OriginalSimpler.filt_vel,
                        OriginalSimpler.vol_vel,
                        OriginalSimpler.vol_lfo,
                        OriginalSimpler.volume,
                    ),
                },
            ),
            (
                'Warp',
                {
                    BANK_PARAMETERS_KEY: (
                        use('').if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use(
                            OriginalSimpler.warp,
                        ),
                        use('').if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use('').if_parameter(OriginalSimpler.warp).has_value('Off').else_use(
                            OriginalSimpler.warp_mode,
                        ),
                        use('').if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use('').if_parameter(OriginalSimpler.warp).has_value('Off').else_use(OriginalSimpler.preserve).if_parameter(OriginalSimpler.warp_mode).has_value('Beats').else_use(OriginalSimpler.grain_size_tones).if_parameter(OriginalSimpler.warp_mode).has_value('Tones').else_use(OriginalSimpler.grain_size_texture).if_parameter(OriginalSimpler.warp_mode).has_value('Texture').else_use(OriginalSimpler.formants).if_parameter(OriginalSimpler.warp_mode).has_value(
                            'Pro',
                        ),
                        use('').if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use('').if_parameter(OriginalSimpler.warp).has_value('Off').else_use(OriginalSimpler.loop_mode).if_parameter(OriginalSimpler.warp_mode).has_value('Beats').else_use(OriginalSimpler.flux).if_parameter(OriginalSimpler.warp_mode).has_value('Texture').else_use(OriginalSimpler.envelope_complex_pro).if_parameter(OriginalSimpler.warp_mode).has_value(
                            'Pro',
                        ),
                        use('').if_parameter(OriginalSimpler.multi_sample).has_value('On').else_use('').if_parameter(OriginalSimpler.warp).has_value('Off').else_use(OriginalSimpler.envelope).if_parameter(OriginalSimpler.warp_mode).has_value(
                            'Beats',
                        ),
                        '',
                        '',
                        '',
                    ),
                },
            ),
            (
                'Filter',
                {
                    BANK_PARAMETERS_KEY: (
                        OriginalSimpler.f_on,
                        use('').if_parameter(OriginalSimpler.f_on).has_value('Off').else_use(OriginalSimpler.filter_type).if_parameter(OriginalSimpler.filter_type).is_available(True).else_use(
                            OriginalSimpler.filter_type_legacy,
                        ),
                        use(OriginalSimpler.filter_freq).if_parameter(OriginalSimpler.f_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(OriginalSimpler.f_on).has_value('Off').else_use(OriginalSimpler.filter_res).if_parameter(OriginalSimpler.filter_res).is_available(True).else_use(
                            OriginalSimpler.filter_res_legacy,
                        ),
                        use('').if_parameter(OriginalSimpler.f_on).has_value('Off').else_use(OriginalSimpler.filter_circuit_lp_hp).if_parameter(OriginalSimpler.filter_type).has_value('Lowpass').else_use(OriginalSimpler.filter_circuit_lp_hp).if_parameter(OriginalSimpler.filter_type).has_value('Highpass').else_use(
                            OriginalSimpler.filter_circuit_bp_no_morph,
                        ),
                        use('').if_parameter(OriginalSimpler.f_on).has_value('Off').else_use(OriginalSimpler.filter_morph).if_parameter(OriginalSimpler.filter_type).has_value('Morph').else_use('').if_parameter(OriginalSimpler.filter_type).has_value('Lowpass').and_parameter(OriginalSimpler.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(OriginalSimpler.filter_type).has_value('Highpass').and_parameter(OriginalSimpler.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(OriginalSimpler.filter_type).has_value('Bandpass').and_parameter(OriginalSimpler.filter_circuit_bp_no_morph).has_value('Clean').else_use('').if_parameter(OriginalSimpler.filter_type).has_value('Notch').and_parameter(OriginalSimpler.filter_circuit_bp_no_morph).has_value('Clean').else_use(
                            OriginalSimpler.filter_drive,
                        ),
                        use(OriginalSimpler.filter_slope).if_parameter(OriginalSimpler.f_on).has_value('On').and_parameter(OriginalSimpler.filter_slope).is_available(
                            True,
                        ),
                        use(OriginalSimpler.filt_lfo).if_parameter(OriginalSimpler.f_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Filter Envelope',
                {
                    BANK_PARAMETERS_KEY: (
                        OriginalSimpler.fe_on,
                        use(OriginalSimpler.fe_attack).if_parameter(OriginalSimpler.fe_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.fe_decay).if_parameter(OriginalSimpler.fe_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.fe_sustain).if_parameter(OriginalSimpler.fe_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.fe_release).if_parameter(OriginalSimpler.fe_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.filter_freq).if_parameter(OriginalSimpler.fe_on).has_value('On').and_parameter(OriginalSimpler.f_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.filter_res).if_parameter(OriginalSimpler.fe_on).has_value('On').and_parameter(OriginalSimpler.f_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.fe_env).if_parameter(OriginalSimpler.fe_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Pitch Envelope',
                {
                    BANK_PARAMETERS_KEY: (
                        OriginalSimpler.pe_on,
                        use(OriginalSimpler.pe_attack).if_parameter(OriginalSimpler.pe_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.pe_decay).if_parameter(OriginalSimpler.pe_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.pe_sustain).if_parameter(OriginalSimpler.pe_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.pe_release).if_parameter(OriginalSimpler.pe_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.pe_env).if_parameter(OriginalSimpler.pe_on).has_value(
                            'On',
                        ),
                        '',
                        '',
                    ),
                },
            ),
            (
                'LFO',
                {
                    BANK_PARAMETERS_KEY: (
                        OriginalSimpler.l_on,
                        use(OriginalSimpler.l_wave).if_parameter(OriginalSimpler.l_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.l_sync).if_parameter(OriginalSimpler.l_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(OriginalSimpler.l_on).has_value('Off').else_use(OriginalSimpler.l_rate).if_parameter(OriginalSimpler.l_sync).has_value('Free').else_use(
                            OriginalSimpler.l_sync_rate,
                        ),
                        use(OriginalSimpler.l_attack).if_parameter(OriginalSimpler.l_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.l_r_key).if_parameter(OriginalSimpler.l_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.l_retrig).if_parameter(OriginalSimpler.l_on).has_value(
                            'On',
                        ),
                        use(OriginalSimpler.l_offset).if_parameter(OriginalSimpler.l_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Pan',
                {
                    BANK_PARAMETERS_KEY: (
                        OriginalSimpler.pan,
                        OriginalSimpler.spread,
                        OriginalSimpler.pan_rnd,
                        OriginalSimpler.pan_lfo,
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'StringStudio': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(StringStudio.exciter_type).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_forcemassprot).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_fricstiff).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_velocity).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.e_pos).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        StringStudio.string_decay,
                        StringStudio.str_damping,
                        StringStudio.volume,
                    ),
                },
            ),
            (
                'Exciter',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.exc_on_off,
                        use(StringStudio.exciter_type).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_forcemassprot).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_fricstiff).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_velocity).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.e_pos).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.e_pos_abs).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        StringStudio.volume,
                    ),
                },
            ),
            (
                'String & Pickup',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.string_decay,
                        StringStudio.s_decay_key,
                        StringStudio.s_decay_ratio,
                        StringStudio.str_inharmon,
                        StringStudio.str_damping,
                        StringStudio.s_damp_key,
                        StringStudio.pickup_on_off,
                        use(StringStudio.pickup_pos).if_parameter(StringStudio.pickup_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Damper',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.damper_on,
                        use(StringStudio.damper_mass).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use(StringStudio.d_stiffness).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use(StringStudio.damp_pos).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use(StringStudio.d_damping).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use(StringStudio.damper_gated).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(StringStudio.damper_on).has_value('Off').else_use(StringStudio.d_velocity).if_parameter(StringStudio.damper_gated).has_value('On').else_use(
                            '',
                        ),
                        use(StringStudio.d_pos_abs).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Termination',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.term_on_off,
                        use(StringStudio.term_mass).if_parameter(StringStudio.term_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.term_fng_stiff).if_parameter(StringStudio.term_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.term_fret_stiff).if_parameter(StringStudio.term_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.t_mass_vel).if_parameter(StringStudio.term_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.t_mass_key).if_parameter(StringStudio.term_on_off).has_value(
                            'On',
                        ),
                        '',
                        StringStudio.volume,
                    ),
                },
            ),
            (
                'Body',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.body_on_off,
                        use(StringStudio.body_type).if_parameter(StringStudio.body_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.body_size).if_parameter(StringStudio.body_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.body_decay).if_parameter(StringStudio.body_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.body_low_cut).if_parameter(StringStudio.body_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.body_high_cut).if_parameter(StringStudio.body_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.body_mix).if_parameter(StringStudio.body_on_off).has_value(
                            'On',
                        ),
                        StringStudio.volume,
                    ),
                },
            ),
            (
                'Filter',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.filter_on_off,
                        use(StringStudio.filter_freq).if_parameter(StringStudio.filter_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.filter_reso).if_parameter(StringStudio.filter_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.filter_type).if_parameter(StringStudio.filter_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.freq_env).if_parameter(StringStudio.filter_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.freq_lfo).if_parameter(StringStudio.filter_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.reso_env).if_parameter(StringStudio.filter_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.reso_lfo).if_parameter(StringStudio.filter_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'LFO',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.lfo_on_off,
                        use(StringStudio.lfo_shape).if_parameter(StringStudio.lfo_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.lfo_sync_on).if_parameter(StringStudio.lfo_on_off).has_value(
                            'On',
                        ),
                        use('').if_parameter(StringStudio.lfo_on_off).has_value('Off').else_use(StringStudio.lfo_syncrate).if_parameter(StringStudio.lfo_sync_on).has_value('Beat').else_use(
                            StringStudio.lfo_speed,
                        ),
                        use(StringStudio.lfo_delay).if_parameter(StringStudio.lfo_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.lfo_fade_in).if_parameter(StringStudio.lfo_on_off).has_value(
                            'On',
                        ),
                        '',
                        '',
                    ),
                },
            ),
            (
                'Vibrato',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.vibrato_on_off,
                        use(StringStudio.vib_delay).if_parameter(StringStudio.vibrato_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.vib_fade_in).if_parameter(StringStudio.vibrato_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.vib_speed).if_parameter(StringStudio.vibrato_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.vib_amount).if_parameter(StringStudio.vibrato_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.vib_modwh).if_parameter(StringStudio.vibrato_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.vib_error).if_parameter(StringStudio.vibrato_on_off).has_value(
                            'On',
                        ),
                        '',
                    ),
                },
            ),
            (
                'Unison & Portamento',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.unison_on_off,
                        use(StringStudio.unison_voices).if_parameter(StringStudio.unison_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.uni_delay).if_parameter(StringStudio.unison_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.uni_detune).if_parameter(StringStudio.unison_on_off).has_value(
                            'On',
                        ),
                        StringStudio.porta_on_off,
                        use(StringStudio.porta_time).if_parameter(StringStudio.porta_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.porta_legato).if_parameter(StringStudio.porta_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.porta_prop).if_parameter(StringStudio.porta_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Global 1',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.octave,
                        StringStudio.semitone,
                        StringStudio.fine_tune,
                        StringStudio.pb_range,
                        use(StringStudio.note_pb_range).with_name('Note PB'),
                        '',
                        '',
                        '',
                    ),
                },
            ),
            (
                'Global 2',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.voices,
                        StringStudio.stretch,
                        StringStudio.error,
                        StringStudio.key_priority,
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
            (
                'Filt. Env.',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.feg_on_off,
                        use(StringStudio.feg_attack).if_parameter(StringStudio.feg_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.feg_decay).if_parameter(StringStudio.feg_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.feg_sustain).if_parameter(StringStudio.feg_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.feg_release).if_parameter(StringStudio.feg_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.feg_att_vel).if_parameter(StringStudio.feg_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.feg_vel).if_parameter(StringStudio.feg_on_off).has_value(
                            'On',
                        ),
                        '',
                    ),
                },
            ),
            (
                'Exciter Mod.',
                {
                    BANK_PARAMETERS_KEY: (
                        use(StringStudio.exc_forcemassprot_vel).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_forcemassprot_key).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_fricstiff_vel).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_fricstiff_key).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_vel_vel).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.exc_vel_key).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.e_pos_vel).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                        use(StringStudio.e_pos_key).if_parameter(StringStudio.exc_on_off).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Mass Mod.',
                {
                    BANK_PARAMETERS_KEY: (
                        use(StringStudio.d_mass_key).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use(StringStudio.d_stiff_key).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use(StringStudio.d_pos_key).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use(StringStudio.d_pos_vel).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use(StringStudio.damper_gated).if_parameter(StringStudio.damper_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(StringStudio.damper_on).has_value('Off').else_use(StringStudio.d_velo_key).if_parameter(StringStudio.damper_gated).has_value('On').else_use(
                            '',
                        ),
                        '',
                        '',
                    ),
                },
            ),
            (
                'MIDI Mod.',
                {
                    BANK_PARAMETERS_KEY: (
                        StringStudio.press_dest_a,
                        StringStudio.press_amt_a,
                        StringStudio.press_dest_b,
                        StringStudio.press_amt_b,
                        StringStudio.slide_dest_a,
                        StringStudio.slide_amt_a,
                        StringStudio.slide_dest_b,
                        StringStudio.slide_amt_b,
                    ),
                },
            ),
        ),
    ),
    'InstrumentVector': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.osc_1_pos).with_name('Pos 1').if_parameter(InstrumentVector.osc_1_on).has_value('On').else_use(InstrumentVector.osc_2_pos).with_name('Pos 2').if_parameter(InstrumentVector.osc_2_on).has_value('On').else_use(InstrumentVector.sub_tone).if_parameter(InstrumentVector.sub_on).has_value('On').else_use(
                            '',
                        ),
                        use(InstrumentVector.flt_1_freq).with_name('Freq 1').if_parameter(InstrumentVector.flt_1_on).has_value('On').else_use(InstrumentVector.flt_2_freq).with_name('Freq 2').if_parameter(InstrumentVector.flt_2_on).has_value('On').else_use(InstrumentVector.osc_1_effect_1).with_name('FX 1').if_parameter(InstrumentVector.osc_1_on).has_value('On').else_use(InstrumentVector.osc_2_effect_1).with_name('FX 1').if_parameter(InstrumentVector.osc_2_on).has_value('On').else_use(InstrumentVector.osc_1_effect_1).with_name('Osc1 FX1').if_parameter(InstrumentVector.osc_1_on).has_value('Osc2 FX1').else_use(InstrumentVector.osc_2_effect_1).with_name('FX 1').if_parameter(InstrumentVector.osc_2_on).has_value('On').else_use(InstrumentVector.sub_transpose).if_parameter(InstrumentVector.sub_on).has_value('On').else_use(
                            '',
                        ),
                        use(InstrumentVector.flt_1_res).with_name('Res 1').if_parameter(InstrumentVector.flt_1_on).has_value('On').else_use(InstrumentVector.flt_2_res).with_name('Res 2').if_parameter(InstrumentVector.flt_2_on).has_value('On').else_use(InstrumentVector.osc_1_effect_2).with_name('FX 2').if_parameter(InstrumentVector.osc_1_on).has_value('On').else_use(InstrumentVector.osc_2_effect_2).with_name('FX 2').if_parameter(InstrumentVector.osc_2_on).has_value('On').else_use(InstrumentVector.amp_decay).with_name(
                            'Decay',
                        ),
                        use(InstrumentVector.amp_release).with_name('Release'),
                        InstrumentVector.unison_amount,
                        InstrumentVector.time,
                        InstrumentVector.global_mod_amount,
                        InstrumentVector.volume,
                    ),
                },
            ),
            (
                'Osc 1',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentVector.osc_1_on,
                        use(InstrumentVector.osc_1_pitch).with_name('Pitch'),
                        use(InstrumentVector.osc_1_category).with_name('Category'),
                        use(InstrumentVector.osc_1_table).with_name('Table'),
                        use(InstrumentVector.osc_1_pos).with_name('Position'),
                        use(InstrumentVector.osc_1_effect_type).with_name('Effect Type'),
                        use(InstrumentVector.osc_1_effect_1).with_name('FX 1'),
                        use(InstrumentVector.osc_1_effect_2).with_name('FX 2'),
                    ),
                },
            ),
            (
                'Osc 2',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentVector.osc_2_on,
                        use(InstrumentVector.osc_2_pitch).with_name('Pitch'),
                        use(InstrumentVector.osc_2_category).with_name('Category'),
                        use(InstrumentVector.osc_2_table).with_name('Table'),
                        use(InstrumentVector.osc_2_pos).with_name('Position'),
                        use(InstrumentVector.osc_2_effect_type).with_name('Effect Type'),
                        use(InstrumentVector.osc_2_effect_1).with_name('FX 1'),
                        use(InstrumentVector.osc_2_effect_2).with_name('FX 2'),
                    ),
                },
            ),
            (
                'Sub',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentVector.sub_on,
                        use(InstrumentVector.sub_transpose).with_name('Transp'),
                        use(InstrumentVector.sub_tone).with_name('Tone'),
                        '',
                        '',
                        '',
                        '',
                        use(InstrumentVector.sub_gain).with_name('Gain'),
                    ),
                },
            ),
            (
                'Mix',
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.osc_1_pitch).with_name('Pitch 1'),
                        use(InstrumentVector.osc_2_pitch).with_name('Pitch 2'),
                        use(InstrumentVector.sub_transpose).with_name('Octave Sub'),
                        use(InstrumentVector.osc_1_pan).with_name('Pan 1'),
                        use(InstrumentVector.osc_2_pan).with_name('Pan 2'),
                        use(InstrumentVector.osc_1_gain).with_name('Gain 1'),
                        use(InstrumentVector.osc_2_gain).with_name('Gain 2'),
                        use(InstrumentVector.sub_gain).with_name('Gain Sub'),
                    ),
                },
            ),
            (
                'Filter 1',
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.flt_1_on).with_name('F1 On'),
                        use(InstrumentVector.flt_1_type).with_name('Type'),
                        use(InstrumentVector.flt_1_lp_hp).with_name('Circuit').if_parameter(InstrumentVector.flt_1_type).has_value('Lowpass').or_parameter(InstrumentVector.flt_1_type).has_value('Highpass').else_use(InstrumentVector.flt_1_bp_no_mo).with_name('Circuit').if_parameter(InstrumentVector.flt_1_type).has_value('Bandpass').or_parameter(InstrumentVector.flt_1_type).has_value('Notch').or_parameter(InstrumentVector.flt_1_type).has_value('Morph').else_use(
                            '',
                        ),
                        use(InstrumentVector.flt_1_slope).with_name('Slope'),
                        use(InstrumentVector.flt_1_freq).with_name('Freq'),
                        use(InstrumentVector.flt_1_res).with_name('Res'),
                        use(InstrumentVector.flt_1_drive).with_name('Drive').if_parameter(InstrumentVector.flt_1_type).has_value('Lowpass').or_parameter(InstrumentVector.flt_1_type).has_value('Highpass').or_parameter(InstrumentVector.flt_1_type).has_value('Notch').or_parameter(InstrumentVector.flt_1_type).has_value('Bandpass').and_parameter(InstrumentVector.flt_1_lp_hp).does_not_have_value('Clean').else_use(InstrumentVector.flt_1_morph).with_name('Morph').if_parameter(InstrumentVector.flt_1_type).has_value('Morph').else_use(
                            '',
                        ),
                        '',
                    ),
                },
            ),
            (
                'Filter 2',
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.flt_2_on).with_name('F2 On'),
                        use(InstrumentVector.flt_2_type).with_name('Type'),
                        use(InstrumentVector.flt_2_lp_hp).with_name('Circuit').if_parameter(InstrumentVector.flt_2_type).has_value('Lowpass').or_parameter(InstrumentVector.flt_2_type).has_value('Highpass').else_use(InstrumentVector.flt_2_bp_no_mo).with_name('Circuit').if_parameter(InstrumentVector.flt_2_type).has_value('Bandpass').or_parameter(InstrumentVector.flt_2_type).has_value('Notch').or_parameter(InstrumentVector.flt_2_type).has_value('Morph').else_use(
                            '',
                        ),
                        use(InstrumentVector.flt_2_slope).with_name('Slope'),
                        use(InstrumentVector.flt_2_freq).with_name('Freq'),
                        use(InstrumentVector.flt_2_res).with_name('Res'),
                        use(InstrumentVector.flt_2_drive).with_name('Drive').if_parameter(InstrumentVector.flt_2_type).has_value('Lowpass').or_parameter(InstrumentVector.flt_2_type).has_value('Highpass').or_parameter(InstrumentVector.flt_2_type).has_value('Notch').or_parameter(InstrumentVector.flt_2_type).has_value('Bandpass').and_parameter(InstrumentVector.flt_2_lp_hp).does_not_have_value('Clean').else_use(InstrumentVector.flt_2_morph).with_name('Morph').if_parameter(InstrumentVector.flt_2_type).has_value('Morph').else_use(
                            '',
                        ),
                        '',
                    ),
                },
            ),
            (
                'Amp Env',
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.amp_attack).with_name('Attack'),
                        use(InstrumentVector.amp_decay).with_name('Decay'),
                        use(InstrumentVector.amp_sustain).with_name('Sustain'),
                        use(InstrumentVector.amp_release).with_name('Release'),
                        use(InstrumentVector.amp_a_slope).with_name('A Slope'),
                        use(InstrumentVector.amp_d_slope).with_name('D Slope'),
                        use(InstrumentVector.amp_r_slope).with_name('R Slope'),
                        use(InstrumentVector.amp_loop_mode).with_name('Mode'),
                    ),
                },
            ),
            (
                'Env 2',
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.env_2_attack).with_name('Attack'),
                        use(InstrumentVector.env_2_decay).with_name('Decay'),
                        use(InstrumentVector.env_2_sustain).with_name('Sustain'),
                        use(InstrumentVector.env_2_release).with_name('Release'),
                        use(InstrumentVector.env_2_a_slope).with_name('A Slope'),
                        use(InstrumentVector.env_2_d_slope).with_name('D Slope'),
                        use(InstrumentVector.env_2_r_slope).with_name('R Slope'),
                        use(InstrumentVector.env_2_loop_mode).with_name('Mode'),
                    ),
                },
            ),
            (
                'Env 3',
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.env_3_attack).with_name('Attack'),
                        use(InstrumentVector.env_3_decay).with_name('Decay'),
                        use(InstrumentVector.env_3_sustain).with_name('Sustain'),
                        use(InstrumentVector.env_3_release).with_name('Release'),
                        use(InstrumentVector.env_3_a_slope).with_name('A Slope'),
                        use(InstrumentVector.env_3_d_slope).with_name('D Slope'),
                        use(InstrumentVector.env_3_r_slope).with_name('R Slope'),
                        use(InstrumentVector.env_3_loop_mode).with_name('Mode'),
                    ),
                },
            ),
            (
                'LFO 1',
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.lfo_1_wave).with_name('Shape'),
                        use(InstrumentVector.lfo_1_sync).with_name('Sync'),
                        use(InstrumentVector.lfo_1_synced).with_name('SyncRate').if_parameter(InstrumentVector.lfo_1_sync).has_value('Tempo').else_use(InstrumentVector.lfo_1_freq).with_name(
                            'Rate',
                        ),
                        use(InstrumentVector.lfo_1_morph).with_name('Shape'),
                        use(InstrumentVector.lfo_1_attack).with_name('Attack'),
                        use(InstrumentVector.lfo_1_amount).with_name('Amount'),
                        use(InstrumentVector.lfo_1_offset).with_name('Phase'),
                        use(InstrumentVector.lfo_1_retrig_on).with_name('Retrigger'),
                    ),
                },
            ),
            (
                'LFO 2',
                {
                    BANK_PARAMETERS_KEY: (
                        use(InstrumentVector.lfo_2_wave).with_name('Shape'),
                        use(InstrumentVector.lfo_2_sync).with_name('Sync'),
                        use(InstrumentVector.lfo_2_synced).with_name('SyncRate').if_parameter(InstrumentVector.lfo_2_sync).has_value('Tempo').else_use(InstrumentVector.lfo_2_freq).with_name(
                            'Rate',
                        ),
                        use(InstrumentVector.lfo_2_morph).with_name('Shape'),
                        use(InstrumentVector.lfo_2_attack).with_name('Attack'),
                        use(InstrumentVector.lfo_2_amount).with_name('Amount'),
                        use(InstrumentVector.lfo_2_offset).with_name('Phase'),
                        use(InstrumentVector.lfo_2_retrig_on).with_name('Retrigger'),
                    ),
                },
            ),
            (
                'Global',
                {
                    BANK_PARAMETERS_KEY: (
                        InstrumentVector.time,
                        InstrumentVector.global_mod_amount,
                        InstrumentVector.unison_mode,
                        InstrumentVector.unison_amount,
                        InstrumentVector.mono_on,
                        InstrumentVector.glide,
                        InstrumentVector.transpose,
                        InstrumentVector.volume,
                    ),
                },
            ),
        ),
    ),
    'MidiArpeggiator': IndexedDict(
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
                        use(MidiArpeggiator.groove).if_parameter(MidiArpeggiator.sync_on).has_value(
                            'On',
                        ),
                        MidiArpeggiator.offset,
                        MidiArpeggiator.repeats,
                        MidiArpeggiator.gate,
                        MidiArpeggiator.retrigger_mode,
                        use(MidiArpeggiator.ret_interval).if_parameter(MidiArpeggiator.retrigger_mode).has_value(
                            'Beat',
                        ),
                    ),
                },
            ),
            (
                'Pitch/Vel.',
                {
                    BANK_PARAMETERS_KEY: (
                        MidiArpeggiator.tranpose_mode,
                        use('').if_parameter(MidiArpeggiator.tranpose_mode).has_value('Shift').else_use(
                            MidiArpeggiator.tranpose_key,
                        ),
                        use('').if_parameter(MidiArpeggiator.tranpose_mode).has_value('Shift').else_use(
                            MidiArpeggiator.transp_steps,
                        ),
                        use('').if_parameter(MidiArpeggiator.tranpose_mode).has_value('Shift').else_use(
                            MidiArpeggiator.transp_dist,
                        ),
                        MidiArpeggiator.velocity_on,
                        use(MidiArpeggiator.vel_retrigger).if_parameter(MidiArpeggiator.velocity_on).has_value(
                            'On',
                        ),
                        use(MidiArpeggiator.velocity_decay).if_parameter(MidiArpeggiator.velocity_on).has_value(
                            'On',
                        ),
                        use(MidiArpeggiator.velocity_target).if_parameter(MidiArpeggiator.velocity_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
        ),
    ),
    'MidiCcControl': IndexedDict(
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
    ),
    'MidiChord': IndexedDict(
        (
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
                'Velocity',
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
    ),
    'MidiNoteLength': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(MidiNoteLength.trigger_source).with_name('Trigger Src'),
                        use(MidiNoteLength.sync_on).if_parameter(MidiNoteLength.latch).has_value(
                            'Off',
                        ),
                        use(MidiNoteLength.synced_length).if_parameter(MidiNoteLength.sync_on).has_value('On').and_parameter(MidiNoteLength.latch).has_value('Off').else_use(MidiNoteLength.time_length).if_parameter(MidiNoteLength.latch).has_value(
                            'Off',
                        ),
                        use(MidiNoteLength.gate).if_parameter(MidiNoteLength.latch).has_value(
                            'Off',
                        ),
                        use(MidiNoteLength.release_velocity).with_name('Rel Vel').if_parameter(MidiNoteLength.trigger_source).has_value('On').and_parameter(MidiNoteLength.latch).has_value(
                            'Off',
                        ),
                        use(MidiNoteLength.decay_time).if_parameter(MidiNoteLength.trigger_source).has_value('On').and_parameter(MidiNoteLength.latch).has_value(
                            'Off',
                        ),
                        use(MidiNoteLength.decay_key_scale).if_parameter(MidiNoteLength.trigger_source).has_value('On').and_parameter(MidiNoteLength.latch).has_value(
                            'Off',
                        ),
                        MidiNoteLength.latch,
                    ),
                },
            ),
        ),
    ),
    'MidiPitcher': IndexedDict(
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
    ),
    'MidiRandom': IndexedDict(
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
    ),
    'MidiScale': IndexedDict(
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
    ),
    'MidiVelocity': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        MidiVelocity.mode,
                        use('').if_parameter(MidiVelocity.mode).has_value('Fixed').else_use(
                            MidiVelocity.drive,
                        ),
                        use('').if_parameter(MidiVelocity.mode).has_value('Fixed').else_use(
                            MidiVelocity.compand,
                        ),
                        MidiVelocity.out_hi,
                        use('').if_parameter(MidiVelocity.mode).has_value('Fixed').else_use(
                            MidiVelocity.out_low,
                        ),
                        use('').if_parameter(MidiVelocity.mode).has_value('Fixed').else_use(
                            MidiVelocity.range,
                        ),
                        use('').if_parameter(MidiVelocity.mode).has_value('Fixed').else_use(
                            MidiVelocity.lowest,
                        ),
                        MidiVelocity.random,
                    ),
                },
            ),
        ),
    ),
    'Amp': IndexedDict(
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
    ),
    'AutoFilter': IndexedDict(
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
                        use(AutoFilter.filter_circuit_lp_hp).if_parameter(AutoFilter.filter_type).has_value('Lowpass').else_use(AutoFilter.filter_circuit_lp_hp).if_parameter(AutoFilter.filter_type).has_value('Highpass').else_use(
                            AutoFilter.filter_circuit_bp_no_morph,
                        ),
                        use(AutoFilter.morph).if_parameter(AutoFilter.filter_type).has_value('Morph').else_use('').if_parameter(AutoFilter.filter_type).has_value('Lowpass').and_parameter(AutoFilter.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(AutoFilter.filter_type).has_value('Highpass').and_parameter(AutoFilter.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(AutoFilter.filter_type).has_value('Bandpass').and_parameter(AutoFilter.filter_circuit_bp_no_morph).has_value('Clean').else_use('').if_parameter(AutoFilter.filter_type).has_value('Notch').and_parameter(AutoFilter.filter_circuit_bp_no_morph).has_value('Clean').else_use(AutoFilter.drive).if_parameter(AutoFilter.drive).is_available(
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
                        use(AutoFilter.slope).if_parameter(AutoFilter.slope).is_available(True),
                        use(AutoFilter.morph).if_parameter(AutoFilter.filter_type).has_value('Morph').else_use('').if_parameter(AutoFilter.filter_type).has_value('Lowpass').and_parameter(AutoFilter.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(AutoFilter.filter_type).has_value('Highpass').and_parameter(AutoFilter.filter_circuit_lp_hp).has_value('Clean').else_use('').if_parameter(AutoFilter.filter_type).has_value('Bandpass').and_parameter(AutoFilter.filter_circuit_bp_no_morph).has_value('Clean').else_use('').if_parameter(AutoFilter.filter_type).has_value('Notch').and_parameter(AutoFilter.filter_circuit_bp_no_morph).has_value('Clean').else_use(AutoFilter.drive).if_parameter(AutoFilter.drive).is_available(
                            True,
                        ),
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
                        use('').if_parameter(AutoFilter.lfo_waveform).has_value('S&H Mono').else_use(AutoFilter.lfo_offset).if_parameter(AutoFilter.lfo_sync).has_value('Sync').else_use(
                            AutoFilter.lfo_stereo_mode,
                        ),
                        use('').if_parameter(AutoFilter.lfo_waveform).has_value('S&H Mono').else_use(AutoFilter.lfo_phase).if_parameter(AutoFilter.lfo_sync).has_value('Sync').else_use(AutoFilter.lfo_phase).if_parameter(AutoFilter.lfo_stereo_mode).has_value('Phase').else_use(
                            AutoFilter.lfo_spin,
                        ),
                        AutoFilter.lfo_quantize_on,
                        use(AutoFilter.lfo_quantize_rate).if_parameter(AutoFilter.lfo_quantize_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Sidechain',
                {
                    BANK_PARAMETERS_KEY: (
                        AutoFilter.s_c_on,
                        use(AutoFilter.s_c_mix).if_parameter(AutoFilter.s_c_on).has_value('On'),
                        use(AutoFilter.s_c_gain).if_parameter(AutoFilter.s_c_on).has_value('On'),
                        '',
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'AutoFilter2': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        AutoFilter2.filter_type,
                        use(AutoFilter2.control).if_parameter(AutoFilter2.type).has_value('DJ').else_use(AutoFilter2.pitch).if_parameter(AutoFilter2.type).has_value('Vowel').else_use(
                            AutoFilter2.frequency,
                        ),
                        use(AutoFilter2.formant).if_parameter(AutoFilter2.type).has_value('Vowel').else_use(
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
                        use(AutoFilter2.lfo_freq).if_parameter(AutoFilter2.lfo_mode).has_value('Rate').else_use(AutoFilter2.lfo_16th).if_parameter(AutoFilter2.lfo_mode).has_value('16th').else_use(AutoFilter2.lfo_time).if_parameter(AutoFilter2.lfo_mode).has_value('Time').else_use(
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
    ),
    'AutoPan': IndexedDict(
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
                        use('').if_parameter(AutoPan.waveform).has_value('S&H Width').else_use(AutoPan.stereo_mode).if_parameter(AutoPan.lfo_type).has_value('Frequency').else_use(
                            AutoPan.offset,
                        ),
                        use(AutoPan.width_random).if_parameter(AutoPan.waveform).has_value('S&H Width').else_use(AutoPan.phase).if_parameter(AutoPan.lfo_type).has_value('Beats').else_use(AutoPan.spin).if_parameter(AutoPan.stereo_mode).has_value('Spin').else_use(
                            AutoPan.phase,
                        ),
                    ),
                },
            ),
        ),
    ),
    'AutoPan2': IndexedDict(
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
    ),
    'BeatRepeat': IndexedDict(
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
                        use(BeatRepeat.filter_freq).if_parameter(BeatRepeat.filter_on).has_value(
                            'On',
                        ),
                        use(BeatRepeat.filter_width).if_parameter(BeatRepeat.filter_on).has_value(
                            'On',
                        ),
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
    ),
    'Cabinet': IndexedDict(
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
    ),
    'Chorus': IndexedDict(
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
                        use('').if_parameter(Chorus.delay_2_mode).has_value('Off').else_use(
                            Chorus.delay_2_time,
                        ),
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
    ),
    'Compressor2': IndexedDict(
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
                        use(Compressor2.release).if_parameter(Compressor2.auto_release_on_off).has_value('Off').else_use(Compressor2.makeup).if_parameter(Compressor2.s_c_on).has_value(
                            'Off',
                        ),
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
                        use(Compressor2.s_c_gain).if_parameter(Compressor2.s_c_on).has_value('On'),
                        use(Compressor2.s_c_mix).if_parameter(Compressor2.s_c_on).has_value('On'),
                        Compressor2.s_c_listen,
                        Compressor2.s_c_eq_on,
                        use(Compressor2.s_c_eq_type).if_parameter(Compressor2.s_c_eq_on).has_value(
                            'On',
                        ),
                        use(Compressor2.s_c_eq_freq).if_parameter(Compressor2.s_c_eq_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(Compressor2.s_c_eq_on).has_value('Off').else_use(Compressor2.s_c_eq_gain).if_parameter(Compressor2.s_c_eq_type).has_value('Low Shelf').else_use(Compressor2.s_c_eq_gain).if_parameter(Compressor2.s_c_eq_type).has_value('High Shelf').else_use(Compressor2.s_c_eq_gain).if_parameter(Compressor2.s_c_eq_type).has_value('Bell').else_use(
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
    ),
    'Corpus': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        Corpus.resonance_type,
                        use('').if_parameter(Corpus.resonance_type).has_value('Tube').else_use('').if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.brightness,
                        ),
                        Corpus.decay,
                        use(Corpus.radius).if_parameter(Corpus.resonance_type).has_value('Tube').else_use(Corpus.radius).if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.material,
                        ),
                        use('').if_parameter(Corpus.resonance_type).has_value('Tube').else_use(Corpus.opening).if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.inharmonics,
                        ),
                        use(Corpus.ratio).if_parameter(Corpus.resonance_type).has_value('Plate').else_use(Corpus.ratio).if_parameter(Corpus.resonance_type).has_value('Membrane').else_use(
                            '',
                        ),
                        use(Corpus.transpose).if_parameter(Corpus.midi_frequency).has_value('On').else_use(
                            Corpus.tune,
                        ),
                        Corpus.dry_wet,
                    ),
                },
            ),
            (
                'Body',
                {
                    BANK_PARAMETERS_KEY: (
                        Corpus.resonance_type,
                        use(Corpus.ratio).if_parameter(Corpus.resonance_type).has_value('Plate').else_use(Corpus.ratio).if_parameter(Corpus.resonance_type).has_value(
                            'Membrane',
                        ),
                        Corpus.decay,
                        use(Corpus.radius).if_parameter(Corpus.resonance_type).has_value('Tube').else_use(Corpus.radius).if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.material,
                        ),
                        use('').if_parameter(Corpus.resonance_type).has_value('Tube').else_use(Corpus.opening).if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.inharmonics,
                        ),
                        use('').if_parameter(Corpus.resonance_type).has_value('Tube').else_use('').if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.listening_l,
                        ),
                        use('').if_parameter(Corpus.resonance_type).has_value('Tube').else_use('').if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.listening_r,
                        ),
                        use('').if_parameter(Corpus.resonance_type).has_value('Tube').else_use('').if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.hit,
                        ),
                    ),
                },
            ),
            (
                'LFO',
                {
                    BANK_PARAMETERS_KEY: (
                        Corpus.lfo_on,
                        use(Corpus.lfo_wave).if_parameter(Corpus.lfo_on).has_value('On'),
                        use(Corpus.lfo_amount).if_parameter(Corpus.lfo_on).has_value('On'),
                        use(Corpus.lfo_sync).if_parameter(Corpus.lfo_on).has_value('On'),
                        use('').if_parameter(Corpus.lfo_on).has_value('Off').else_use(Corpus.lfo_freq).if_parameter(Corpus.lfo_sync).has_value('Free').else_use(
                            Corpus.lfo_synced,
                        ),
                        use('').if_parameter(Corpus.lfo_on).has_value('Off').else_use(Corpus.lfo_stereo_mode).if_parameter(Corpus.lfo_sync).has_value('Free').else_use(
                            Corpus.offset,
                        ),
                        use('').if_parameter(Corpus.lfo_on).has_value('Off').else_use(Corpus.phase).if_parameter(Corpus.lfo_sync).has_value('Sync').else_use(Corpus.spin).if_parameter(Corpus.lfo_stereo_mode).has_value(
                            'Spin',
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
                        use(Corpus.fine).if_parameter(Corpus.midi_frequency).has_value('On'),
                        Corpus.spread,
                        use('').if_parameter(Corpus.resonance_type).has_value('Tube').else_use('').if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.brightness,
                        ),
                        Corpus.note_off,
                        use(Corpus.off_decay).if_parameter(Corpus.note_off).has_value('On'),
                    ),
                },
            ),
            (
                'Filter & Mix',
                {
                    BANK_PARAMETERS_KEY: (
                        Corpus.filter_on_off,
                        use(Corpus.mid_freq).if_parameter(Corpus.filter_on_off).has_value('On'),
                        use(Corpus.width).if_parameter(Corpus.filter_on_off).has_value('On'),
                        use('').if_parameter(Corpus.resonance_type).has_value('Tube').else_use('').if_parameter(Corpus.resonance_type).has_value('Pipe').else_use(
                            Corpus.resonator_quality,
                        ),
                        Corpus.bleed,
                        Corpus.gain,
                        Corpus.dry_wet,
                        '',
                    ),
                },
            ),
        ),
    ),
    'Delay': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(Delay.l_sync_enum).with_name('DlayMd L'),
                        use(Delay.l_16th).with_name('Beat Delay').if_parameter(Delay.l_sync).has_value('On').else_use(Delay.l_time).with_name(
                            'Beat Delay',
                        ),
                        Delay.l_offset,
                        use(Delay.r_sync_enum).with_name('DlayMd R'),
                        use(Delay.r_16th).with_name('Beat Delay').if_parameter(Delay.r_sync).has_value('On').else_use(Delay.r_time).with_name(
                            'Beat Delay',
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
                        use(Delay.lfo_freq).with_name('Filter Mod Rate'),
                        Delay.lfo_filter,
                        Delay.lfo_delay,
                        Delay.feedback,
                        Delay.dry_wet,
                    ),
                },
            ),
        ),
    ),
    'DrumBuss': IndexedDict(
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
    ),
    'DrumCell': IndexedDict(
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
    ),
    'Tube': IndexedDict(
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
    ),
    'Echo': IndexedDict(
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
                        use(Echo.l_sync_mode).with_name('M Sync Mode').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync).has_value('On').else_use(Echo.l_sync_mode).if_parameter(Echo.l_sync).has_value(
                            'On',
                        ),
                        Echo.hp_freq,
                        Echo.lp_freq,
                        Echo.feedback,
                        Echo.input_gain,
                        Echo.dry_wet,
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
                        use(Echo.l_sync_mode).with_name('M Sync Mode').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync).has_value('On').else_use(Echo.l_sync_mode).if_parameter(Echo.l_sync).has_value(
                            'On',
                        ),
                        use(Echo.l_offset).with_name('M Offset').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                            Echo.l_offset,
                        ),
                        Echo.link,
                        Echo.feedback,
                        Echo.fb_invert,
                        Echo.dry_wet,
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
                        use(Echo.r_sync_mode).with_name('S Sync Mode').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.r_sync).has_value('On').and_parameter(Echo.link).has_value('Off').else_use(Echo.r_sync_mode).if_parameter(Echo.r_sync).has_value('On').and_parameter(Echo.link).has_value('Off').else_use(Echo.l_sync_mode).with_name('M Sync Mode').if_parameter(Echo.channel_mode).has_value('Mid/Side').and_parameter(Echo.l_sync).has_value('On').else_use(Echo.l_sync_mode).if_parameter(Echo.l_sync).has_value(
                            'On',
                        ),
                        use(Echo.r_offset).with_name('S Offset').if_parameter(Echo.channel_mode).has_value('Mid/Side').else_use(
                            Echo.r_offset,
                        ),
                        Echo.link,
                        Echo.feedback,
                        Echo.fb_invert,
                        Echo.dry_wet,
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
                        Echo.dry_wet,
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
                        Echo.dry_wet,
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
    ),
    'Eq8': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(Eq8._1_frequency_a).if_parameter(Eq8._1_filter_on_a).has_value('On'),
                        use('').if_parameter(Eq8._1_filter_on_a).has_value('Off').else_use(Eq8._1_gain_a).if_parameter(Eq8._1_filter_type_a).has_value('Low Shelf').else_use(Eq8._1_gain_a).if_parameter(Eq8._1_filter_type_a).has_value('Bell').else_use(Eq8._1_gain_a).if_parameter(Eq8._1_filter_type_a).has_value('High Shelf').else_use(
                            Eq8._1_q_a,
                        ),
                        use(Eq8._2_frequency_a).if_parameter(Eq8._2_filter_on_a).has_value('On'),
                        use('').if_parameter(Eq8._2_filter_on_a).has_value('Off').else_use(Eq8._2_gain_a).if_parameter(Eq8._2_filter_type_a).has_value('Low Shelf').else_use(Eq8._2_gain_a).if_parameter(Eq8._2_filter_type_a).has_value('Bell').else_use(Eq8._2_gain_a).if_parameter(Eq8._2_filter_type_a).has_value('High Shelf').else_use(
                            Eq8._2_q_a,
                        ),
                        use(Eq8._3_frequency_a).if_parameter(Eq8._3_filter_on_a).has_value('On'),
                        use('').if_parameter(Eq8._3_filter_on_a).has_value('Off').else_use(Eq8._3_gain_a).if_parameter(Eq8._3_filter_type_a).has_value('Low Shelf').else_use(Eq8._3_gain_a).if_parameter(Eq8._3_filter_type_a).has_value('Bell').else_use(Eq8._3_gain_a).if_parameter(Eq8._3_filter_type_a).has_value('High Shelf').else_use(
                            Eq8._3_q_a,
                        ),
                        use(Eq8._4_frequency_a).if_parameter(Eq8._4_filter_on_a).has_value('On'),
                        use('').if_parameter(Eq8._4_filter_on_a).has_value('Off').else_use(Eq8._4_gain_a).if_parameter(Eq8._4_filter_type_a).has_value('Low Shelf').else_use(Eq8._4_gain_a).if_parameter(Eq8._4_filter_type_a).has_value('Bell').else_use(Eq8._4_gain_a).if_parameter(Eq8._4_filter_type_a).has_value('High Shelf').else_use(
                            Eq8._4_q_a,
                        ),
                    ),
                },
            ),
            (
                'EQ Band 1',
                {
                    BANK_PARAMETERS_KEY: (
                        Eq8._1_filter_on_a,
                        use(Eq8._1_filter_type_a).if_parameter(Eq8._1_filter_on_a).has_value('On'),
                        use(Eq8._1_frequency_a).if_parameter(Eq8._1_filter_on_a).has_value('On'),
                        use(Eq8._1_gain_a).if_parameter(Eq8._1_filter_on_a).has_value('On'),
                        use(Eq8._1_q_a).if_parameter(Eq8._1_filter_on_a).has_value('On'),
                        Eq8.adaptive_q,
                        Eq8.scale,
                        Eq8.output,
                    ),
                },
            ),
            (
                'EQ Band 2',
                {
                    BANK_PARAMETERS_KEY: (
                        Eq8._2_filter_on_a,
                        use(Eq8._2_filter_type_a).if_parameter(Eq8._2_filter_on_a).has_value('On'),
                        use(Eq8._2_frequency_a).if_parameter(Eq8._2_filter_on_a).has_value('On'),
                        use(Eq8._2_gain_a).if_parameter(Eq8._2_filter_on_a).has_value('On'),
                        use(Eq8._2_q_a).if_parameter(Eq8._2_filter_on_a).has_value('On'),
                        Eq8.adaptive_q,
                        Eq8.scale,
                        Eq8.output,
                    ),
                },
            ),
            (
                'EQ Band 3',
                {
                    BANK_PARAMETERS_KEY: (
                        Eq8._3_filter_on_a,
                        use(Eq8._3_filter_type_a).if_parameter(Eq8._3_filter_on_a).has_value('On'),
                        use(Eq8._3_frequency_a).if_parameter(Eq8._3_filter_on_a).has_value('On'),
                        use(Eq8._3_gain_a).if_parameter(Eq8._3_filter_on_a).has_value('On'),
                        use(Eq8._3_q_a).if_parameter(Eq8._3_filter_on_a).has_value('On'),
                        Eq8.adaptive_q,
                        Eq8.scale,
                        Eq8.output,
                    ),
                },
            ),
            (
                'EQ Band 4',
                {
                    BANK_PARAMETERS_KEY: (
                        Eq8._4_filter_on_a,
                        use(Eq8._4_filter_type_a).if_parameter(Eq8._4_filter_on_a).has_value('On'),
                        use(Eq8._4_frequency_a).if_parameter(Eq8._4_filter_on_a).has_value('On'),
                        use(Eq8._4_gain_a).if_parameter(Eq8._4_filter_on_a).has_value('On'),
                        use(Eq8._4_q_a).if_parameter(Eq8._4_filter_on_a).has_value('On'),
                        Eq8.adaptive_q,
                        Eq8.scale,
                        Eq8.output,
                    ),
                },
            ),
            (
                'EQ Band 5',
                {
                    BANK_PARAMETERS_KEY: (
                        Eq8._5_filter_on_a,
                        use(Eq8._5_filter_type_a).if_parameter(Eq8._5_filter_on_a).has_value('On'),
                        use(Eq8._5_frequency_a).if_parameter(Eq8._5_filter_on_a).has_value('On'),
                        use(Eq8._5_gain_a).if_parameter(Eq8._5_filter_on_a).has_value('On'),
                        use(Eq8._5_q_a).if_parameter(Eq8._5_filter_on_a).has_value('On'),
                        Eq8.adaptive_q,
                        Eq8.scale,
                        Eq8.output,
                    ),
                },
            ),
            (
                'EQ Band 6',
                {
                    BANK_PARAMETERS_KEY: (
                        Eq8._6_filter_on_a,
                        use(Eq8._6_filter_type_a).if_parameter(Eq8._6_filter_on_a).has_value('On'),
                        use(Eq8._6_frequency_a).if_parameter(Eq8._6_filter_on_a).has_value('On'),
                        use(Eq8._6_gain_a).if_parameter(Eq8._6_filter_on_a).has_value('On'),
                        use(Eq8._6_q_a).if_parameter(Eq8._6_filter_on_a).has_value('On'),
                        Eq8.adaptive_q,
                        Eq8.scale,
                        Eq8.output,
                    ),
                },
            ),
            (
                'EQ Band 7',
                {
                    BANK_PARAMETERS_KEY: (
                        Eq8._7_filter_on_a,
                        use(Eq8._7_filter_type_a).if_parameter(Eq8._7_filter_on_a).has_value('On'),
                        use(Eq8._7_frequency_a).if_parameter(Eq8._7_filter_on_a).has_value('On'),
                        use(Eq8._7_gain_a).if_parameter(Eq8._7_filter_on_a).has_value('On'),
                        use(Eq8._7_q_a).if_parameter(Eq8._7_filter_on_a).has_value('On'),
                        Eq8.adaptive_q,
                        Eq8.scale,
                        Eq8.output,
                    ),
                },
            ),
            (
                'EQ Band 8',
                {
                    BANK_PARAMETERS_KEY: (
                        Eq8._8_filter_on_a,
                        use(Eq8._8_filter_type_a).if_parameter(Eq8._8_filter_on_a).has_value('On'),
                        use(Eq8._8_frequency_a).if_parameter(Eq8._8_filter_on_a).has_value('On'),
                        use(Eq8._8_gain_a).if_parameter(Eq8._8_filter_on_a).has_value('On'),
                        use(Eq8._8_q_a).if_parameter(Eq8._8_filter_on_a).has_value('On'),
                        Eq8.adaptive_q,
                        Eq8.scale,
                        Eq8.output,
                    ),
                },
            ),
            (
                '8 x Frequency',
                {
                    BANK_PARAMETERS_KEY: (
                        use(Eq8._1_frequency_a).if_parameter(Eq8._1_filter_on_a).has_value('On'),
                        use(Eq8._2_frequency_a).if_parameter(Eq8._2_filter_on_a).has_value('On'),
                        use(Eq8._3_frequency_a).if_parameter(Eq8._3_filter_on_a).has_value('On'),
                        use(Eq8._4_frequency_a).if_parameter(Eq8._4_filter_on_a).has_value('On'),
                        use(Eq8._5_frequency_a).if_parameter(Eq8._5_filter_on_a).has_value('On'),
                        use(Eq8._6_frequency_a).if_parameter(Eq8._6_filter_on_a).has_value('On'),
                        use(Eq8._7_frequency_a).if_parameter(Eq8._7_filter_on_a).has_value('On'),
                        use(Eq8._8_frequency_a).if_parameter(Eq8._8_filter_on_a).has_value('On'),
                    ),
                },
            ),
            (
                '8 x Gain',
                {
                    BANK_PARAMETERS_KEY: (
                        use('').if_parameter(Eq8._1_filter_on_a).has_value('Off').else_use(Eq8._1_gain_a).if_parameter(Eq8._1_filter_type_a).has_value('Low Shelf').else_use(Eq8._1_gain_a).if_parameter(Eq8._1_filter_type_a).has_value('Bell').else_use(Eq8._1_gain_a).if_parameter(Eq8._1_filter_type_a).has_value('High Shelf').else_use(
                            '',
                        ),
                        use('').if_parameter(Eq8._2_filter_on_a).has_value('Off').else_use(Eq8._2_gain_a).if_parameter(Eq8._2_filter_type_a).has_value('Low Shelf').else_use(Eq8._2_gain_a).if_parameter(Eq8._2_filter_type_a).has_value('Bell').else_use(Eq8._2_gain_a).if_parameter(Eq8._2_filter_type_a).has_value('High Shelf').else_use(
                            '',
                        ),
                        use('').if_parameter(Eq8._3_filter_on_a).has_value('Off').else_use(Eq8._3_gain_a).if_parameter(Eq8._3_filter_type_a).has_value('Low Shelf').else_use(Eq8._3_gain_a).if_parameter(Eq8._3_filter_type_a).has_value('Bell').else_use(Eq8._3_gain_a).if_parameter(Eq8._3_filter_type_a).has_value('High Shelf').else_use(
                            '',
                        ),
                        use('').if_parameter(Eq8._4_filter_on_a).has_value('Off').else_use(Eq8._4_gain_a).if_parameter(Eq8._4_filter_type_a).has_value('Low Shelf').else_use(Eq8._4_gain_a).if_parameter(Eq8._4_filter_type_a).has_value('Bell').else_use(Eq8._4_gain_a).if_parameter(Eq8._4_filter_type_a).has_value('High Shelf').else_use(
                            '',
                        ),
                        use('').if_parameter(Eq8._5_filter_on_a).has_value('Off').else_use(Eq8._5_gain_a).if_parameter(Eq8._5_filter_type_a).has_value('Low Shelf').else_use(Eq8._5_gain_a).if_parameter(Eq8._5_filter_type_a).has_value('Bell').else_use(Eq8._5_gain_a).if_parameter(Eq8._5_filter_type_a).has_value('High Shelf').else_use(
                            '',
                        ),
                        use('').if_parameter(Eq8._6_filter_on_a).has_value('Off').else_use(Eq8._6_gain_a).if_parameter(Eq8._6_filter_type_a).has_value('Low Shelf').else_use(Eq8._6_gain_a).if_parameter(Eq8._6_filter_type_a).has_value('Bell').else_use(Eq8._6_gain_a).if_parameter(Eq8._6_filter_type_a).has_value('High Shelf').else_use(
                            '',
                        ),
                        use('').if_parameter(Eq8._7_filter_on_a).has_value('Off').else_use(Eq8._7_gain_a).if_parameter(Eq8._7_filter_type_a).has_value('Low Shelf').else_use(Eq8._7_gain_a).if_parameter(Eq8._7_filter_type_a).has_value('Bell').else_use(Eq8._7_gain_a).if_parameter(Eq8._7_filter_type_a).has_value('High Shelf').else_use(
                            '',
                        ),
                        use('').if_parameter(Eq8._8_filter_on_a).has_value('Off').else_use(Eq8._8_gain_a).if_parameter(Eq8._8_filter_type_a).has_value('Low Shelf').else_use(Eq8._8_gain_a).if_parameter(Eq8._8_filter_type_a).has_value('Bell').else_use(Eq8._8_gain_a).if_parameter(Eq8._8_filter_type_a).has_value('High Shelf').else_use(
                            '',
                        ),
                    ),
                },
            ),
            (
                '8 x Resonance',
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
        ),
    ),
    'FilterEQ3': IndexedDict(
        (
            (
                'EQ',
                {
                    BANK_PARAMETERS_KEY: (
                        FilterEQ3.lowon,
                        FilterEQ3.midon,
                        FilterEQ3.highon,
                        use(FilterEQ3.gainlo).if_parameter(FilterEQ3.lowon).has_value('On'),
                        use(FilterEQ3.gainmid).if_parameter(FilterEQ3.midon).has_value('On'),
                        use(FilterEQ3.gainhi).if_parameter(FilterEQ3.highon).has_value('On'),
                        FilterEQ3.freqlo,
                        FilterEQ3.freqhi,
                    ),
                },
            ),
            ('Slope', {BANK_PARAMETERS_KEY: (FilterEQ3.slope, '', '', '', '', '', '', '')}),
        ),
    ),
    'Erosion': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        Erosion.mode,
                        Erosion.frequency,
                        use('').if_parameter(Erosion.mode).has_value('Sine').else_use(
                            Erosion.width,
                        ),
                        Erosion.amount,
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'ProxyAudioEffectDevice': IndexedDict(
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
    ),
    'FilterDelay': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(FilterDelay._2_filter_freq).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._2_filter_width).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._2_delay_mode).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(FilterDelay._2_input_on).has_value('Off').else_use(FilterDelay._2_time_delay).if_parameter(FilterDelay._2_delay_mode).has_value('Off').else_use(
                            FilterDelay._2_beat_delay,
                        ),
                        use(FilterDelay._2_feedback).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._1_volume).if_parameter(FilterDelay._1_input_on).has_value('On').else_use(
                            FilterDelay._2_pan,
                        ),
                        use(FilterDelay._2_volume).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._3_volume).if_parameter(FilterDelay._3_input_on).has_value('On').else_use(
                            FilterDelay.dry,
                        ),
                    ),
                },
            ),
            (
                'L Filter',
                {
                    BANK_PARAMETERS_KEY: (
                        FilterDelay._1_input_on,
                        use(FilterDelay._1_filter_freq).if_parameter(FilterDelay._1_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._1_filter_width).if_parameter(FilterDelay._1_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._1_feedback).if_parameter(FilterDelay._1_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._1_delay_mode).if_parameter(FilterDelay._1_input_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(FilterDelay._1_input_on).has_value('Off').else_use(FilterDelay._1_time_delay).if_parameter(FilterDelay._1_delay_mode).has_value('Off').else_use(
                            FilterDelay._1_beat_delay,
                        ),
                        use('').if_parameter(FilterDelay._1_input_on).has_value('Off').else_use(FilterDelay._1_beat_swing).if_parameter(FilterDelay._1_delay_mode).has_value('On').else_use(
                            '',
                        ),
                        use(FilterDelay._1_volume).if_parameter(FilterDelay._1_input_on).has_value(
                            'Off',
                        ),
                    ),
                },
            ),
            (
                'L+R Filter',
                {
                    BANK_PARAMETERS_KEY: (
                        FilterDelay._2_input_on,
                        use(FilterDelay._2_filter_freq).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._2_filter_width).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._2_feedback).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._2_delay_mode).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(FilterDelay._2_input_on).has_value('Off').else_use(FilterDelay._2_time_delay).if_parameter(FilterDelay._2_delay_mode).has_value('Off').else_use(
                            FilterDelay._2_beat_delay,
                        ),
                        use('').if_parameter(FilterDelay._2_input_on).has_value('Off').else_use(FilterDelay._2_beat_swing).if_parameter(FilterDelay._2_delay_mode).has_value('On').else_use(
                            '',
                        ),
                        use(FilterDelay._2_volume).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'R Filter',
                {
                    BANK_PARAMETERS_KEY: (
                        FilterDelay._3_input_on,
                        use(FilterDelay._3_filter_freq).if_parameter(FilterDelay._3_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._3_filter_width).if_parameter(FilterDelay._3_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._3_feedback).if_parameter(FilterDelay._3_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._3_delay_mode).if_parameter(FilterDelay._3_input_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(FilterDelay._3_input_on).has_value('Off').else_use(FilterDelay._3_time_delay).if_parameter(FilterDelay._3_delay_mode).has_value('Off').else_use(
                            FilterDelay._3_beat_delay,
                        ),
                        use('').if_parameter(FilterDelay._3_input_on).has_value('Off').else_use(FilterDelay._3_beat_swing).if_parameter(FilterDelay._3_delay_mode).has_value('On').else_use(
                            '',
                        ),
                        use(FilterDelay._3_volume).if_parameter(FilterDelay._3_input_on).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Mix',
                {
                    BANK_PARAMETERS_KEY: (
                        use(FilterDelay._1_pan).if_parameter(FilterDelay._1_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._2_pan).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._3_pan).if_parameter(FilterDelay._3_input_on).has_value(
                            'On',
                        ),
                        '',
                        use(FilterDelay._1_volume).if_parameter(FilterDelay._1_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._2_volume).if_parameter(FilterDelay._2_input_on).has_value(
                            'On',
                        ),
                        use(FilterDelay._3_volume).if_parameter(FilterDelay._3_input_on).has_value(
                            'On',
                        ),
                        FilterDelay.dry,
                    ),
                },
            ),
        ),
    ),
    'Flanger': IndexedDict(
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
                        use('').if_parameter(Flanger.lfo_waveform).has_value('S&H Width').else_use(Flanger.lfo_stereo_mode).if_parameter(Flanger.sync).has_value('Free').else_use(
                            Flanger.lfo_offset,
                        ),
                        use(Flanger.lfo_width_random).if_parameter(Flanger.lfo_waveform).has_value('S&H Width').else_use(Flanger.lfo_phase).if_parameter(Flanger.sync).has_value('Sync').else_use(Flanger.lfo_phase).if_parameter(Flanger.lfo_stereo_mode).has_value('Phase').else_use(
                            Flanger.lfo_spin,
                        ),
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'FrequencyShifter': IndexedDict(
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
                        use(FrequencyShifter.drive_on_off).if_parameter(FrequencyShifter.mode).has_value(
                            'Ring Modulation',
                        ),
                        use(FrequencyShifter.drive).if_parameter(FrequencyShifter.drive_on_off).has_value('On').and_parameter(FrequencyShifter.mode).has_value(
                            'Ring Modulation',
                        ),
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
                        use('').if_parameter(FrequencyShifter.lfo_waveform).has_value('S&H Width').else_use(FrequencyShifter.lfo_stereo_mode).if_parameter(FrequencyShifter.sync).has_value('Free').else_use(
                            FrequencyShifter.lfo_offset,
                        ),
                        use(FrequencyShifter.lfo_width_random).if_parameter(FrequencyShifter.lfo_waveform).has_value('S&H Width').else_use(FrequencyShifter.lfo_phase).if_parameter(FrequencyShifter.sync).has_value('Sync').else_use(FrequencyShifter.lfo_phase).if_parameter(FrequencyShifter.lfo_stereo_mode).has_value('Phase').else_use(
                            FrequencyShifter.lfo_spin,
                        ),
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'Gate': IndexedDict(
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
                        use(Gate.s_c_gain).if_parameter(Gate.s_c_on).has_value('On'),
                        use(Gate.s_c_mix).if_parameter(Gate.s_c_on).has_value('On'),
                        Gate.s_c_listen,
                        Gate.s_c_eq_on,
                        use(Gate.s_c_eq_type).if_parameter(Gate.s_c_eq_on).has_value('On'),
                        use(Gate.s_c_eq_freq).if_parameter(Gate.s_c_eq_on).has_value('On'),
                        use('').if_parameter(Gate.s_c_eq_on).has_value('Off').else_use(Gate.s_c_eq_gain).if_parameter(Gate.s_c_eq_type).has_value('Low Shelf').else_use(Gate.s_c_eq_gain).if_parameter(Gate.s_c_eq_type).has_value('High Shelf').else_use(Gate.s_c_eq_gain).if_parameter(Gate.s_c_eq_type).has_value('Bell').else_use(
                            Gate.s_c_eq_q,
                        ),
                    ),
                },
            ),
        ),
    ),
    'GlueCompressor': IndexedDict(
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
                        use(GlueCompressor.s_c_gain).if_parameter(GlueCompressor.s_c_on).has_value(
                            'On',
                        ),
                        use(GlueCompressor.s_c_mix).if_parameter(GlueCompressor.s_c_on).has_value(
                            'On',
                        ),
                        '',
                        GlueCompressor.s_c_eq_on,
                        use(GlueCompressor.s_c_eq_type).if_parameter(GlueCompressor.s_c_eq_on).has_value(
                            'On',
                        ),
                        use(GlueCompressor.s_c_eq_freq).if_parameter(GlueCompressor.s_c_eq_on).has_value(
                            'On',
                        ),
                        use('').if_parameter(GlueCompressor.s_c_eq_on).has_value('Off').else_use(GlueCompressor.s_c_eq_gain).if_parameter(GlueCompressor.s_c_eq_type).has_value('Low Shelf').else_use(GlueCompressor.s_c_eq_gain).if_parameter(GlueCompressor.s_c_eq_type).has_value('High Shelf').else_use(GlueCompressor.s_c_eq_gain).if_parameter(GlueCompressor.s_c_eq_type).has_value('Bell').else_use(
                            GlueCompressor.s_c_eq_q,
                        ),
                    ),
                },
            ),
        ),
    ),
    'GrainDelay': IndexedDict(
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
    ),
    'Hybrid': IndexedDict(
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
                        use(Hybrid.eq_hi_gain).with_name('High Gain').if_parameter(Hybrid.eq_hi_type).has_value('Shelf').else_use(Hybrid.eq_hi_slope).with_name(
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
    ),
    'Limiter': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        Limiter.input_gain,
                        use(Limiter.release).if_parameter(Limiter.auto).has_value('Off'),
                        Limiter.ceiling,
                        use(Limiter.link).if_parameter(Limiter.routing).has_value('L/R').else_use(
                            Limiter.m_s_link,
                        ),
                        Limiter.lookahead,
                        Limiter.mode,
                        Limiter.auto,
                        '',
                    ),
                },
            ),
        ),
    ),
    'Looper': IndexedDict(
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
    ),
    'MultibandDynamics': IndexedDict(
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
                        use(MultibandDynamics.input_gain_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                            'On',
                        ),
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
                        use(MultibandDynamics.attack_time_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                            'On',
                        ),
                        use(MultibandDynamics.release_time_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Mid Band',
                {
                    BANK_PARAMETERS_KEY: (
                        MultibandDynamics.band_activator_mid,
                        use(MultibandDynamics.input_gain_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                            'On',
                        ),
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
                        use(MultibandDynamics.attack_time_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                            'On',
                        ),
                        use(MultibandDynamics.release_time_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'High Band',
                {
                    BANK_PARAMETERS_KEY: (
                        MultibandDynamics.band_activator_high,
                        use(MultibandDynamics.input_gain_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                            'On',
                        ),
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
                        use(MultibandDynamics.attack_time_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                            'On',
                        ),
                        use(MultibandDynamics.release_time_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                            'On',
                        ),
                    ),
                },
            ),
            (
                'Mix & Split',
                {
                    BANK_PARAMETERS_KEY: (
                        use(MultibandDynamics.output_gain_low).if_parameter(MultibandDynamics.band_activator_low).has_value(
                            'On',
                        ),
                        MultibandDynamics.low_mid_crossover,
                        use(MultibandDynamics.output_gain_mid).if_parameter(MultibandDynamics.band_activator_mid).has_value(
                            'On',
                        ),
                        MultibandDynamics.mid_high_crossover,
                        use(MultibandDynamics.output_gain_high).if_parameter(MultibandDynamics.band_activator_high).has_value(
                            'On',
                        ),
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
                        use(MultibandDynamics.s_c_mix).if_parameter(MultibandDynamics.s_c_on).has_value(
                            'On',
                        ),
                        use(MultibandDynamics.s_c_gain).if_parameter(MultibandDynamics.s_c_on).has_value(
                            'On',
                        ),
                        '',
                        MultibandDynamics.time_scaling,
                        MultibandDynamics.soft_knee_on_off,
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'Overdrive': IndexedDict(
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
    ),
    'Pedal': IndexedDict(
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
    ),
    'Phaser': IndexedDict(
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
                        use('').if_parameter(Phaser.type).has_value('Space').else_use(Phaser.color),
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
                        use('').if_parameter(Phaser.lfo_waveform).has_value('S&H Width').else_use(Phaser.lfo_stereo_mode).if_parameter(Phaser.lfo_sync).has_value('Free').else_use(
                            Phaser.lfo_offset,
                        ),
                        use(Phaser.lfo_width_random).if_parameter(Phaser.lfo_waveform).has_value('S&H Width').else_use(Phaser.lfo_phase).if_parameter(Phaser.lfo_sync).has_value('Sync').else_use(Phaser.lfo_phase).if_parameter(Phaser.lfo_stereo_mode).has_value('Phase').else_use(
                            Phaser.lfo_spin,
                        ),
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'PhaserNew': IndexedDict(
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
    ),
    'Redux': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        Redux.bit_on,
                        use(Redux.bit_depth).if_parameter(Redux.bit_on).has_value('On'),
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
    ),
    'Redux2': IndexedDict(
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
    ),
    'Resonator': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        use(Resonator.frequency).if_parameter(Resonator.filter_on).has_value('On'),
                        Resonator.decay,
                        Resonator.color,
                        use(Resonator.i_gain).if_parameter(Resonator.i_on).has_value('On'),
                        use(Resonator.ii_gain).if_parameter(Resonator.ii_on).has_value('On'),
                        use(Resonator.iii_gain).if_parameter(Resonator.iii_on).has_value('On'),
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
                        use(Resonator.frequency).if_parameter(Resonator.filter_on).has_value('On'),
                        use(Resonator.filter_type).if_parameter(Resonator.filter_on).has_value(
                            'On',
                        ),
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
                        use(Resonator.i_note).if_parameter(Resonator.i_on).has_value('On'),
                        use(Resonator.i_tune).if_parameter(Resonator.i_on).has_value('On'),
                        use(Resonator.i_gain).if_parameter(Resonator.i_on).has_value('On'),
                        Resonator.ii_on,
                        use(Resonator.ii_pitch).if_parameter(Resonator.ii_on).has_value('On'),
                        use(Resonator.ii_tune).if_parameter(Resonator.ii_on).has_value('On'),
                        use(Resonator.ii_gain).if_parameter(Resonator.ii_on).has_value('On'),
                    ),
                },
            ),
            (
                'Mode III & IV',
                {
                    BANK_PARAMETERS_KEY: (
                        Resonator.iii_on,
                        use(Resonator.iii_pitch).if_parameter(Resonator.iii_on).has_value('On'),
                        use(Resonator.iii_tune).if_parameter(Resonator.iii_on).has_value('On'),
                        use(Resonator.iii_gain).if_parameter(Resonator.iii_on).has_value('On'),
                        Resonator.iv_on,
                        use(Resonator.iv_pitch).if_parameter(Resonator.iv_on).has_value('On'),
                        use(Resonator.iv_tune).if_parameter(Resonator.iv_on).has_value('On'),
                        use(Resonator.iv_gain).if_parameter(Resonator.iv_on).has_value('On'),
                    ),
                },
            ),
            (
                'Mode V',
                {
                    BANK_PARAMETERS_KEY: (
                        Resonator.v_on,
                        use(Resonator.v_pitch).if_parameter(Resonator.v_on).has_value('On'),
                        use(Resonator.v_tune).if_parameter(Resonator.v_on).has_value('On'),
                        use(Resonator.v_gain).if_parameter(Resonator.v_on).has_value('On'),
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
                        use(Resonator.i_gain).if_parameter(Resonator.i_on).has_value('On'),
                        use(Resonator.ii_gain).if_parameter(Resonator.ii_on).has_value('On'),
                        use(Resonator.iii_gain).if_parameter(Resonator.iii_on).has_value('On'),
                        use(Resonator.iv_gain).if_parameter(Resonator.iv_on).has_value('On'),
                        use(Resonator.v_gain).if_parameter(Resonator.v_on).has_value('On'),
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
                        use(Resonator.i_note).if_parameter(Resonator.i_on).has_value('On'),
                        use(Resonator.ii_pitch).if_parameter(Resonator.ii_on).has_value('On'),
                        use(Resonator.iii_pitch).if_parameter(Resonator.iii_on).has_value('On'),
                        use(Resonator.iv_pitch).if_parameter(Resonator.iv_on).has_value('On'),
                        use(Resonator.v_pitch).if_parameter(Resonator.v_on).has_value('On'),
                        '',
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'Reverb': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        Reverb.predelay,
                        use(Reverb.input_freq).if_parameter(Reverb.in_lo_cut_on).has_value('On').else_use(Reverb.er_shape).if_parameter(Reverb.in_hi_cut_on).has_value('Off').else_use(
                            Reverb.input_freq,
                        ),
                        use(Reverb.chorus_amount).if_parameter(Reverb.chorus_on).has_value('On').else_use(
                            Reverb.reflect_level,
                        ),
                        Reverb.stereo_image,
                        Reverb.room_size,
                        Reverb.decay_time,
                        use(Reverb.hishelf_gain).if_parameter(Reverb.diff_hi_on).has_value('On').else_use(
                            Reverb.diffuse_level,
                        ),
                        Reverb.dry_wet,
                    ),
                },
            ),
            (
                'Global',
                {
                    BANK_PARAMETERS_KEY: (
                        Reverb.chorus_on,
                        use(Reverb.chorus_rate).if_parameter(Reverb.chorus_on).has_value('On'),
                        use(Reverb.chorus_amount).if_parameter(Reverb.chorus_on).has_value('On'),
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
                        use(Reverb.diff_hi_freq).if_parameter(Reverb.diff_hi_on).has_value('On'),
                        use(Reverb.hishelf_gain).if_parameter(Reverb.diff_hi_on).has_value('On'),
                        Reverb.diff_lo_on,
                        use(Reverb.diff_lo_freq).if_parameter(Reverb.diff_lo_on).has_value('On'),
                        use(Reverb.lowshelf_gain).if_parameter(Reverb.diff_lo_on).has_value('On'),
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
                        use(Reverb.input_freq).if_parameter(Reverb.in_lo_cut_on).has_value('On').else_use('').if_parameter(Reverb.in_hi_cut_on).has_value('Off').else_use(
                            Reverb.input_freq,
                        ),
                        use(Reverb.input_width).if_parameter(Reverb.in_lo_cut_on).has_value('On').else_use('').if_parameter(Reverb.in_hi_cut_on).has_value('Off').else_use(
                            Reverb.input_width,
                        ),
                        Reverb.er_spin_on,
                        use(Reverb.er_spin_rate).if_parameter(Reverb.er_spin_on).has_value('On'),
                        use(Reverb.er_spin_amount).if_parameter(Reverb.er_spin_on).has_value('On'),
                        Reverb.er_shape,
                    ),
                },
            ),
        ),
    ),
    'Roar': IndexedDict(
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
    ),
    'Saturator': IndexedDict(
        (
            (
                BANK_MAIN_KEY,
                {
                    BANK_PARAMETERS_KEY: (
                        Saturator.drive,
                        Saturator.type,
                        Saturator.color_on,
                        use(Saturator.color_amt_low).if_parameter(Saturator.color_on).has_value(
                            'On',
                        ),
                        use(Saturator.color_freq).if_parameter(Saturator.color_on).has_value('On'),
                        use(Saturator.color_width).if_parameter(Saturator.color_on).has_value('On'),
                        use(Saturator.color_amt_hi).if_parameter(Saturator.color_on).has_value(
                            'On',
                        ),
                        Saturator.output,
                    ),
                },
            ),
            (
                'Waveshaper',
                {
                    BANK_PARAMETERS_KEY: (
                        Saturator.type,
                        use(Saturator.ws_drive).if_parameter(Saturator.type).has_value(
                            'Waveshaper',
                        ),
                        use(Saturator.ws_curve).if_parameter(Saturator.type).has_value(
                            'Waveshaper',
                        ),
                        use(Saturator.ws_depth).if_parameter(Saturator.type).has_value(
                            'Waveshaper',
                        ),
                        use(Saturator.ws_linearity).if_parameter(Saturator.type).has_value(
                            'Waveshaper',
                        ),
                        use(Saturator.ws_damp).if_parameter(Saturator.type).has_value('Waveshaper'),
                        use(Saturator.ws_period).if_parameter(Saturator.type).has_value(
                            'Waveshaper',
                        ),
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
    ),
    'Shifter': IndexedDict(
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
    ),
    'Transmute': IndexedDict(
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
    ),
    'Spectral': IndexedDict(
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
    ),
    'StereoGain': IndexedDict(
        (
            (
                'Utility',
                {
                    BANK_PARAMETERS_KEY: (
                        use('').if_parameter(StereoGain.channel_mode).has_value('Right').else_use(StereoGain.left_inv).if_parameter(StereoGain.mute).has_value(
                            'Off',
                        ),
                        use('').if_parameter(StereoGain.channel_mode).has_value('Left').else_use(StereoGain.right_inv).if_parameter(StereoGain.mute).has_value(
                            'Off',
                        ),
                        use(StereoGain.channel_mode).if_parameter(StereoGain.mute).has_value('Off'),
                        use('').if_parameter(StereoGain.mute).has_value('On').else_use('').if_parameter(StereoGain.channel_mode).has_value('Left').else_use('').if_parameter(StereoGain.channel_mode).has_value('Right').else_use('').if_parameter(StereoGain.mono).is_available(True).and_parameter(StereoGain.mono).has_value('On').else_use(StereoGain.stereo_width).if_parameter(StereoGain.stereo_width).is_available(True).else_use(
                            StereoGain.mid_side_balance,
                        ),
                        use('').if_parameter(StereoGain.mute).has_value('On').else_use('').if_parameter(StereoGain.channel_mode).has_value('Left').else_use('').if_parameter(StereoGain.channel_mode).has_value('Right').else_use(
                            StereoGain.mono,
                        ),
                        use(StereoGain.balance).if_parameter(StereoGain.mute).has_value('Off'),
                        use('').if_parameter(StereoGain.mute).has_value('On').else_use(StereoGain.output).if_parameter(StereoGain.output).is_available(True).else_use(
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
                        use('').if_parameter(StereoGain.mute).has_value('On').else_use('').if_parameter(StereoGain.channel_mode).has_value('Left').else_use('').if_parameter(StereoGain.channel_mode).has_value('Right').else_use('').if_parameter(StereoGain.mono).is_available(True).and_parameter(StereoGain.mono).has_value('On').else_use(StereoGain.bass_mono).if_parameter(StereoGain.bass_mono).is_available(
                            True,
                        ),
                        use('').if_parameter(StereoGain.mute).has_value('On').else_use('').if_parameter(StereoGain.channel_mode).has_value('Left').else_use('').if_parameter(StereoGain.channel_mode).has_value('Right').else_use('').if_parameter(StereoGain.mono).is_available(True).and_parameter(StereoGain.mono).has_value('On').else_use(StereoGain.bass_freq).if_parameter(StereoGain.bass_freq).is_available(
                            True,
                        ),
                        '',
                        use(StereoGain.dc_filter).if_parameter(StereoGain.mute).has_value('Off'),
                        '',
                        '',
                        '',
                        '',
                    ),
                },
            ),
        ),
    ),
    'Vinyl': IndexedDict(
        (
            (
                'Global',
                {
                    BANK_PARAMETERS_KEY: (
                        Vinyl.tracing_on,
                        use(Vinyl.tracing_drive).if_parameter(Vinyl.tracing_on).has_value('On'),
                        use(Vinyl.tracing_freq).if_parameter(Vinyl.tracing_on).has_value('On'),
                        use(Vinyl.tracing_width).if_parameter(Vinyl.tracing_on).has_value('On'),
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
                        use(Vinyl.pinch_soft_on).if_parameter(Vinyl.pinch_on).has_value('On'),
                        use(Vinyl.pinch_mono_on).if_parameter(Vinyl.pinch_on).has_value('On'),
                        use(Vinyl.pinch_width).if_parameter(Vinyl.pinch_on).has_value('On'),
                        use(Vinyl.pinch_drive).if_parameter(Vinyl.pinch_on).has_value('On'),
                        use(Vinyl.pinch_freq).if_parameter(Vinyl.pinch_on).has_value('On'),
                        Vinyl.crackle_density,
                        Vinyl.crackle_volume,
                    ),
                },
            ),
        ),
    ),
    'Vocoder': IndexedDict(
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
    ),
}
PARAMETERS_BLACKLIST_FOR_CPP_SANITY_CHECK = {
    'OriginalSimpler': (
        OriginalSimpler.start,
        OriginalSimpler.end,
        OriginalSimpler.sensitivity,
        OriginalSimpler.mode,
        OriginalSimpler.playback,
        OriginalSimpler.pad_slicing,
        OriginalSimpler.multi_sample,
        OriginalSimpler.warp,
        OriginalSimpler.warp_mode,
        OriginalSimpler.voices,
        OriginalSimpler.preserve,
        OriginalSimpler.loop_mode,
        OriginalSimpler.envelope,
        OriginalSimpler.grain_size_tones,
        OriginalSimpler.grain_size_texture,
        OriginalSimpler.flux,
        OriginalSimpler.formants,
        OriginalSimpler.envelope_complex_pro,
        OriginalSimpler.gain,
    ),
    'InstrumentVector': (
        InstrumentVector.osc_1_effect_type,
        InstrumentVector.osc_2_effect_type,
        InstrumentVector.osc_1_table,
        InstrumentVector.osc_2_table,
        InstrumentVector.osc_1_category,
        InstrumentVector.osc_2_category,
        InstrumentVector.osc_1_pitch,
        InstrumentVector.osc_2_pitch,
        InstrumentVector.unison_mode,
        InstrumentVector.mono_on,
    ),
    'Delay': (Delay.l_sync_enum, Delay.r_sync_enum),
    'Drift': (Drift.voice_mode, Drift.voice_count, Drift.lp_mod_src_1, Drift.lp_mod_src_2),
    'Roar': Roar.routing,
    'Transmute': (Transmute.hz_note_mode, Transmute.pitch_mode),
}
