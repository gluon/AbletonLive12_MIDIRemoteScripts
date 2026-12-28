
from _Generic.device_parameters import BeatRepeat, Drift, GrainDelay, InstrumentImpulse, LoungeLizard, MidiArpeggiator, MidiScale, MultiSampler, Operator, OriginalSimpler, Resonator, StringStudio, UltraAnalog
from ..live import is_parameter_quantized, liveobj_valid
DEFAULT_CONTINUOUS_PARAMETER_SENSITIVITY = 1.0
DEFAULT_QUANTIZED_PARAMETER_SENSITIVITY = 0.1
FINE_GRAIN_SENSITIVITY_FACTOR = 0.1
QUANTIZED_SENSITIVITY_FACTOR = 8


def get_base_quantized_sensitivity(parameter):
    v_range = parameter.max - parameter.min
    is_on_off_parameter = v_range == 1.0
    if is_on_off_parameter:
        return 1.0
    else:
        return v_range / QUANTIZED_SENSITIVITY_FACTOR


def parameter_mapping_sensitivities(continuous_parameter_sensitivity=DEFAULT_CONTINUOUS_PARAMETER_SENSITIVITY, quantized_parameter_sensitivity=DEFAULT_QUANTIZED_PARAMETER_SENSITIVITY):
    described_sensitivities = create_sensitivities(quantized_parameter_sensitivity)

    def inner(parameter, device):
        default = continuous_parameter_sensitivity
        is_quantized = False
        if liveobj_valid(parameter):
            is_quantized = is_parameter_quantized(parameter, device)
            try:
                default = described_sensitivities[device.class_name][parameter.name]
            except KeyError:
                if is_quantized:
                    default = get_base_quantized_sensitivity(parameter) * quantized_parameter_sensitivity
        return (default, default if is_quantized else default * FINE_GRAIN_SENSITIVITY_FACTOR)
    return inner


def create_sensitivities(quantized_parameter_sensitivity):
    q_min = quantized_parameter_sensitivity / 2
    q_default = quantized_parameter_sensitivity
    q_median = quantized_parameter_sensitivity * 3
    q_max = quantized_parameter_sensitivity * 6
    return {
        'BeatRepeat': {BeatRepeat.pitch: q_default},
        'Drift': {
            Drift.lfo_mod_src: q_median,
            Drift.lp_mod_src_1: q_median,
            Drift.lp_mod_src_2: q_median,
            Drift.mod_dest_1: q_median,
            Drift.mod_dest_2: q_median,
            Drift.mod_dest_3: q_median,
            Drift.mod_source_1: q_median,
            Drift.mod_source_2: q_median,
            Drift.mod_source_3: q_median,
            Drift.pitch_mod_src_1: q_median,
            Drift.pitch_mod_src_2: q_median,
            Drift.shape_mod_src: q_median,
            Drift.voice_count: q_median,
            Drift.voice_mode: q_median,
        },
        'GrainDelay': {GrainDelay.pitch: q_median},
        'InstrumentImpulse': {
            InstrumentImpulse._1_transpose: q_median,
            InstrumentImpulse._2_transpose: q_median,
            InstrumentImpulse._3_transpose: q_median,
            InstrumentImpulse._4_transpose: q_median,
            InstrumentImpulse._5_transpose: q_median,
            InstrumentImpulse._6_transpose: q_median,
            InstrumentImpulse._7_transpose: q_median,
            InstrumentImpulse._8_transpose: q_median,
            InstrumentImpulse.global_transpose: q_median,
        },
        'LoungeLizard': {LoungeLizard.semitone: q_default},
        'MidiArpeggiator': {MidiArpeggiator.transp_dist: q_median},
        'MidiScale': {MidiScale.transpose: q_median},
        'MultiSampler': {MultiSampler.o_coarse: q_median},
        'Operator': {
            Operator.a_coarse: q_median,
            Operator.b_coarse: q_median,
            Operator.c_coarse: q_median,
            Operator.d_coarse: q_median,
        },
        'OriginalSimpler': {
            OriginalSimpler.transpose: q_median,
            OriginalSimpler.detune: q_median,
            OriginalSimpler.start: q_median,
            OriginalSimpler.end: q_median,
            OriginalSimpler.nudge: q_median,
            OriginalSimpler.slice_by: q_median,
            OriginalSimpler.playback: q_median,
            OriginalSimpler.sensitivity: q_max,
            OriginalSimpler.division: q_median,
            OriginalSimpler.regions: q_max,
        },
        'Resonator': {
            Resonator.i_note: q_median,
            Resonator.ii_pitch: q_median,
            Resonator.iii_pitch: q_median,
            Resonator.iv_pitch: q_median,
            Resonator.v_pitch: q_median,
        },
        'StringStudio': {StringStudio.octave: q_min, StringStudio.semitone: q_default},
        'UltraAnalog': {
            UltraAnalog.osc1_octave: q_min,
            UltraAnalog.osc1_semi: q_default,
            UltraAnalog.osc2_octave: q_min,
            UltraAnalog.osc2_semi: q_default,
        },
    }
