from past.utils import old_div
from _Generic.device_parameters import Amp, AutoFilter, AutoPan, BeatRepeat, Collision, Corpus, Eq8, Flanger, GrainDelay, InstrumentImpulse, InstrumentVector, LoungeLizard, MidiArpeggiator, MidiNoteLength, MidiScale, Operator, OriginalSimpler, Phaser, PhaserNew, Resonator, StringStudio, UltraAnalog
from ableton.v2.base import liveobj_valid
from ableton.v2.control_surface import is_parameter_quantized
DEFAULT_SENSITIVITY_KEY = 'normal_sensitivity'
FINE_GRAINED_SENSITIVITY_KEY = 'fine_grained_sensitivity'
CONTINUOUS_MAPPING_SENSITIVITY = 2.0
FINE_GRAINED_CONTINUOUS_MAPPING_SENSITIVITY = 0.01
QUANTIZED_MAPPING_SENSITIVITY = old_div(1.0, 15.0)
PARAMETER_SENSITIVITIES = {
    'UltraAnalog': {
        UltraAnalog.osc1_octave: {DEFAULT_SENSITIVITY_KEY: 0.05},
        UltraAnalog.osc2_octave: {DEFAULT_SENSITIVITY_KEY: 0.05},
        UltraAnalog.osc1_semi: {DEFAULT_SENSITIVITY_KEY: 0.05},
        UltraAnalog.osc1_detune: {DEFAULT_SENSITIVITY_KEY: 0.5},
        UltraAnalog.osc2_semi: {DEFAULT_SENSITIVITY_KEY: 0.05},
        UltraAnalog.osc2_detune: {DEFAULT_SENSITIVITY_KEY: 0.5},
    },
    'LoungeLizard': {
        LoungeLizard.noise_pitch: {DEFAULT_SENSITIVITY_KEY: 0.5},
        LoungeLizard.damp_balance: {DEFAULT_SENSITIVITY_KEY: 0.5},
        LoungeLizard.p_amp_key: {DEFAULT_SENSITIVITY_KEY: 0.5},
        LoungeLizard.semitone: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'Collision': {Collision.res_1_decay: {DEFAULT_SENSITIVITY_KEY: 0.5}},
    'InstrumentImpulse': {
        InstrumentImpulse._1_transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
        InstrumentImpulse._2_transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
        InstrumentImpulse._3_transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
        InstrumentImpulse._4_transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
        InstrumentImpulse._5_transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
        InstrumentImpulse._6_transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
        InstrumentImpulse._7_transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
        InstrumentImpulse._8_transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'OriginalSimpler': {
        OriginalSimpler.mode: {DEFAULT_SENSITIVITY_KEY: 0.1},
        OriginalSimpler.playback: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.start: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.end: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.sensitivity: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.s_start: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.s_length: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.s_loop_length: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
        OriginalSimpler.detune: {DEFAULT_SENSITIVITY_KEY: 0.1},
        OriginalSimpler.gain: {DEFAULT_SENSITIVITY_KEY: 0.1},
        OriginalSimpler.env_type: {DEFAULT_SENSITIVITY_KEY: 0.1},
        OriginalSimpler.filter_freq: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.filt_vel: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.filt_key: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.filt_lfo: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.fe_env: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.l_r_key: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.vol_lfo: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.pan_rnd: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.pan_lfo: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.l_sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.5},
    },
    'Operator': {
        Operator.a_coarse: {DEFAULT_SENSITIVITY_KEY: 0.05},
        Operator.b_coarse: {DEFAULT_SENSITIVITY_KEY: 0.05},
        Operator.c_coarse: {DEFAULT_SENSITIVITY_KEY: 0.05},
        Operator.d_coarse: {DEFAULT_SENSITIVITY_KEY: 0.05},
        Operator.lfo_sync: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'MidiArpeggiator': {
        MidiArpeggiator.style: {DEFAULT_SENSITIVITY_KEY: 0.1},
        MidiArpeggiator.synced_rate: {DEFAULT_SENSITIVITY_KEY: 0.05},
        MidiArpeggiator.offset: {DEFAULT_SENSITIVITY_KEY: 0.1},
        MidiArpeggiator.transp_steps: {DEFAULT_SENSITIVITY_KEY: 0.1},
        MidiArpeggiator.transp_dist: {DEFAULT_SENSITIVITY_KEY: 0.1},
        MidiArpeggiator.repeats: {DEFAULT_SENSITIVITY_KEY: 0.1},
        MidiArpeggiator.ret_interval: {DEFAULT_SENSITIVITY_KEY: 0.1},
        MidiArpeggiator.groove: {DEFAULT_SENSITIVITY_KEY: 0.1},
        MidiArpeggiator.retrigger_mode: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'MidiNoteLength': {MidiNoteLength.synced_length: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'MidiScale': {
        MidiScale.base: {DEFAULT_SENSITIVITY_KEY: 0.05},
        MidiScale.transpose: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'Amp': {
        Amp.bass: {DEFAULT_SENSITIVITY_KEY: 0.5},
        Amp.middle: {DEFAULT_SENSITIVITY_KEY: 0.5},
        Amp.treble: {DEFAULT_SENSITIVITY_KEY: 0.5},
        Amp.presence: {DEFAULT_SENSITIVITY_KEY: 0.5},
        Amp.volume: {DEFAULT_SENSITIVITY_KEY: 0.5},
        Amp.dry_wet: {DEFAULT_SENSITIVITY_KEY: 0.5},
    },
    'AutoFilter': {
        AutoFilter.frequency: {DEFAULT_SENSITIVITY_KEY: 1},
        AutoFilter.env_modulation: {DEFAULT_SENSITIVITY_KEY: 0.5},
        AutoFilter.lfo_sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.1},
        AutoFilter.lfo_phase: {DEFAULT_SENSITIVITY_KEY: 0.5},
        AutoFilter.lfo_offset: {DEFAULT_SENSITIVITY_KEY: 0.5},
    },
    'AutoPan': {AutoPan.sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'BeatRepeat': {
        BeatRepeat.grid: {DEFAULT_SENSITIVITY_KEY: 0.1},
        BeatRepeat.interval: {DEFAULT_SENSITIVITY_KEY: 0.1},
        BeatRepeat.offset: {DEFAULT_SENSITIVITY_KEY: 0.1},
        BeatRepeat.gate: {DEFAULT_SENSITIVITY_KEY: 0.1},
        BeatRepeat.pitch: {DEFAULT_SENSITIVITY_KEY: 0.1},
        BeatRepeat.variation: {DEFAULT_SENSITIVITY_KEY: 0.1},
        BeatRepeat.mix_type: {DEFAULT_SENSITIVITY_KEY: 0.1},
        BeatRepeat.variation_type: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'Corpus': {Corpus.lfo_synced: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'Eq8': {
        Eq8.band: {DEFAULT_SENSITIVITY_KEY: 0.5},
        Eq8._1_frequency_a: {DEFAULT_SENSITIVITY_KEY: 0.4},
        Eq8._2_frequency_a: {DEFAULT_SENSITIVITY_KEY: 0.4},
        Eq8._3_frequency_a: {DEFAULT_SENSITIVITY_KEY: 0.4},
        Eq8._4_frequency_a: {DEFAULT_SENSITIVITY_KEY: 0.4},
        Eq8._5_frequency_a: {DEFAULT_SENSITIVITY_KEY: 0.4},
        Eq8._6_frequency_a: {DEFAULT_SENSITIVITY_KEY: 0.4},
        Eq8._7_frequency_a: {DEFAULT_SENSITIVITY_KEY: 0.4},
        Eq8._8_frequency_a: {DEFAULT_SENSITIVITY_KEY: 0.4},
    },
    'Flanger': {Flanger.sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'GrainDelay': {GrainDelay.pitch: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'Phaser': {Phaser.lfo_sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'PhaserNew': {PhaserNew.mode: {DEFAULT_SENSITIVITY_KEY: 0.02}},
    'Resonator': {
        Resonator.ii_pitch: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Resonator.iii_pitch: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Resonator.iv_pitch: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Resonator.v_pitch: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'StringStudio': {
        StringStudio.octave: {DEFAULT_SENSITIVITY_KEY: 0.05},
        StringStudio.semitone: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'InstrumentVector': {
        InstrumentVector.osc_1_pitch: {
            DEFAULT_SENSITIVITY_KEY: 5.0,
            FINE_GRAINED_SENSITIVITY_KEY: 0.4,
        },
        InstrumentVector.osc_2_pitch: {
            DEFAULT_SENSITIVITY_KEY: 5.0,
            FINE_GRAINED_SENSITIVITY_KEY: 0.4,
        },
    },
}


def sensitivity_mapping_for_parameter(parameter, fine_grain=False):
    is_quantized = is_parameter_quantized(parameter, parameter and parameter.canonical_parent)
    return QUANTIZED_MAPPING_SENSITIVITY if is_quantized else FINE_GRAINED_CONTINUOUS_MAPPING_SENSITIVITY if fine_grain else CONTINUOUS_MAPPING_SENSITIVITY


def parameter_mapping_sensitivity(parameter, device_class=None):
    parameter_name = parameter.name if liveobj_valid(parameter) else ""
    try:
        return PARAMETER_SENSITIVITIES[device_class][parameter_name][DEFAULT_SENSITIVITY_KEY]
    except KeyError:
        return sensitivity_mapping_for_parameter(parameter)


def fine_grain_parameter_mapping_sensitivity(parameter, device_class=None):
    parameter_name = parameter.name if liveobj_valid(parameter) else ""
    try:
        return PARAMETER_SENSITIVITIES[device_class][parameter_name][FINE_GRAINED_SENSITIVITY_KEY]
    except KeyError:
        return sensitivity_mapping_for_parameter(parameter, fine_grain=True)
