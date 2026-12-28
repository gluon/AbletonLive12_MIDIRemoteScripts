from _Generic.device_parameters import Amp, AutoFilter, AutoPan, BeatRepeat, Collision, Corpus, Drift, DrumBuss, Echo, Eq8, Flanger, FrequencyShifter, GrainDelay, Hybrid, InstrumentImpulse, InstrumentVector, LoungeLizard, MidiArpeggiator, MidiNoteLength, MidiPitcher, MidiRandom, MidiScale, MultiSampler, Operator, OriginalSimpler, Phaser, PhaserNew, Resonator, StringStudio, UltraAnalog
from ableton.v2.base import liveobj_valid
from ableton.v2.control_surface import is_parameter_quantized
DEFAULT_SENSITIVITY_KEY = 'normal_sensitivity'
CONTINUOUS_MAPPING_SENSITIVITY = 1.0
QUANTIZED_MAPPING_SENSITIVITY = 0.2
PARAMETER_SENSITIVITIES = {
    'UltraAnalog': {
        UltraAnalog.osc1_octave: {DEFAULT_SENSITIVITY_KEY: QUANTIZED_MAPPING_SENSITIVITY},
        UltraAnalog.osc2_octave: {DEFAULT_SENSITIVITY_KEY: QUANTIZED_MAPPING_SENSITIVITY},
        UltraAnalog.osc1_semi: {DEFAULT_SENSITIVITY_KEY: QUANTIZED_MAPPING_SENSITIVITY},
        UltraAnalog.osc1_detune: {DEFAULT_SENSITIVITY_KEY: 0.5},
        UltraAnalog.osc2_semi: {DEFAULT_SENSITIVITY_KEY: QUANTIZED_MAPPING_SENSITIVITY},
        UltraAnalog.osc2_detune: {DEFAULT_SENSITIVITY_KEY: 0.5},
    },
    'LoungeLizard': {
        LoungeLizard.noise_pitch: {DEFAULT_SENSITIVITY_KEY: 0.5},
        LoungeLizard.damp_balance: {DEFAULT_SENSITIVITY_KEY: 0.5},
        LoungeLizard.p_amp_key: {DEFAULT_SENSITIVITY_KEY: 0.5},
        LoungeLizard.semitone: {DEFAULT_SENSITIVITY_KEY: 0.1},
        LoungeLizard.voices: {DEFAULT_SENSITIVITY_KEY: 0.25},
    },
    'Collision': {
        Collision.res_1_decay: {DEFAULT_SENSITIVITY_KEY: 0.5},
        Collision.lfo_1_sync_rate: {DEFAULT_SENSITIVITY_KEY: QUANTIZED_MAPPING_SENSITIVITY},
        Collision.lfo_2_sync_rate: {DEFAULT_SENSITIVITY_KEY: QUANTIZED_MAPPING_SENSITIVITY},
    },
    'InstrumentImpulse': {
        InstrumentImpulse._1_transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentImpulse._2_transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentImpulse._3_transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentImpulse._4_transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentImpulse._5_transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentImpulse._6_transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentImpulse._7_transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentImpulse._8_transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
    },
    'OriginalSimpler': {
        OriginalSimpler.mode: {DEFAULT_SENSITIVITY_KEY: 0.001},
        OriginalSimpler.playback: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.start: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.end: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.sensitivity: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.s_start: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.s_length: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.s_loop_length: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.transpose: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.detune: {DEFAULT_SENSITIVITY_KEY: 5.0},
        OriginalSimpler.gain: {DEFAULT_SENSITIVITY_KEY: 0.1},
        OriginalSimpler.env_type: {DEFAULT_SENSITIVITY_KEY: 0.1},
        OriginalSimpler.filter_freq: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.filt_vel: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.filt_key: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.filt_lfo: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.l_r_key: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.vol_lfo: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.pan_rnd: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.pan_lfo: {DEFAULT_SENSITIVITY_KEY: 0.5},
        OriginalSimpler.l_sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.25},
        OriginalSimpler.warp_mode: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.preserve: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.envelope: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.grain_size_tones: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.grain_size_texture: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.flux: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.formants: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.envelope_complex_pro: {DEFAULT_SENSITIVITY_KEY: 0.2},
        OriginalSimpler.l_retrig: {DEFAULT_SENSITIVITY_KEY: 0.25},
    },
    'Operator': {
        Operator.a_coarse: {DEFAULT_SENSITIVITY_KEY: 0.25},
        Operator.b_coarse: {DEFAULT_SENSITIVITY_KEY: 0.25},
        Operator.c_coarse: {DEFAULT_SENSITIVITY_KEY: 0.25},
        Operator.d_coarse: {DEFAULT_SENSITIVITY_KEY: 0.25},
        Operator.lfo_sync: {DEFAULT_SENSITIVITY_KEY: 0.25},
    },
    'MultiSampler': {
        MultiSampler.o_coarse: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MultiSampler.l_1_sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MultiSampler.l_2_sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MultiSampler.l_3_sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.25},
    },
    'StringStudio': {
        StringStudio.lfo_syncrate: {DEFAULT_SENSITIVITY_KEY: 0.2},
        StringStudio.octave: {DEFAULT_SENSITIVITY_KEY: 0.2},
        StringStudio.semitone: {DEFAULT_SENSITIVITY_KEY: 0.25},
        StringStudio.fine_tune: {DEFAULT_SENSITIVITY_KEY: 0.5},
    },
    'Drift': {
        Drift.osc_1_wave: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Drift.osc_2_wave: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Drift.lfo_wave: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Drift.lfo_mode: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Drift.cyc_env_mode: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'MidiArpeggiator': {
        MidiArpeggiator.style: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiArpeggiator.synced_rate: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiArpeggiator.offset: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiArpeggiator.transp_steps: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiArpeggiator.transp_dist: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiArpeggiator.repeats: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiArpeggiator.ret_interval: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiArpeggiator.groove: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiArpeggiator.retrigger_mode: {DEFAULT_SENSITIVITY_KEY: 0.25},
    },
    'MidiNoteLength': {MidiNoteLength.synced_length: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'MidiPitcher': {MidiPitcher.pitch: {DEFAULT_SENSITIVITY_KEY: 0.25}},
    'MidiRandom': {
        MidiRandom.choices: {DEFAULT_SENSITIVITY_KEY: 0.3},
        MidiRandom.interval: {DEFAULT_SENSITIVITY_KEY: 0.25},
    },
    'MidiScale': {
        MidiScale.base: {DEFAULT_SENSITIVITY_KEY: 0.2},
        MidiScale.transpose: {DEFAULT_SENSITIVITY_KEY: 0.25},
        MidiScale.range: {DEFAULT_SENSITIVITY_KEY: 0.1},
        MidiScale.lowest: {DEFAULT_SENSITIVITY_KEY: 0.25},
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
        BeatRepeat.grid: {DEFAULT_SENSITIVITY_KEY: 0.25},
        BeatRepeat.interval: {DEFAULT_SENSITIVITY_KEY: 0.25},
        BeatRepeat.offset: {DEFAULT_SENSITIVITY_KEY: 0.25},
        BeatRepeat.gate: {DEFAULT_SENSITIVITY_KEY: 0.25},
        BeatRepeat.pitch: {DEFAULT_SENSITIVITY_KEY: 0.25},
        BeatRepeat.variation: {DEFAULT_SENSITIVITY_KEY: 0.25},
        BeatRepeat.mix_type: {DEFAULT_SENSITIVITY_KEY: 0.25},
        BeatRepeat.variation_type: {DEFAULT_SENSITIVITY_KEY: 0.25},
    },
    'Corpus': {
        Corpus.lfo_synced: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Corpus.transpose: {DEFAULT_SENSITIVITY_KEY: 0.25},
        Corpus.fine: {DEFAULT_SENSITIVITY_KEY: 0.26},
    },
    'DrumBuss': {DrumBuss.drive_type: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'Echo': {Echo.lfo_synced: {DEFAULT_SENSITIVITY_KEY: 0.25}},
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
    'FrequencyShifter': {FrequencyShifter.sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.25}},
    'GrainDelay': {GrainDelay.pitch: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'Hybrid': {
        Hybrid.algo_type: {DEFAULT_SENSITIVITY_KEY: 0.1},
        Hybrid.routing: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'Phaser': {Phaser.lfo_sync_rate: {DEFAULT_SENSITIVITY_KEY: 0.1}},
    'PhaserNew': {
        PhaserNew.mode: {DEFAULT_SENSITIVITY_KEY: 0.1},
        PhaserNew.lfo_wave: {DEFAULT_SENSITIVITY_KEY: 0.1},
    },
    'Resonator': {
        Resonator.ii_pitch: {DEFAULT_SENSITIVITY_KEY: 0.25},
        Resonator.iii_pitch: {DEFAULT_SENSITIVITY_KEY: 0.25},
        Resonator.iv_pitch: {DEFAULT_SENSITIVITY_KEY: 0.25},
        Resonator.v_pitch: {DEFAULT_SENSITIVITY_KEY: 0.25},
    },
    'InstrumentVector': {
        InstrumentVector.osc_1_pitch: {DEFAULT_SENSITIVITY_KEY: 5.0},
        InstrumentVector.osc_2_pitch: {DEFAULT_SENSITIVITY_KEY: 5.0},
        InstrumentVector.osc_1_category: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentVector.osc_2_category: {DEFAULT_SENSITIVITY_KEY: 0.5},
        InstrumentVector.lfo_1_synced: {DEFAULT_SENSITIVITY_KEY: 0.25},
        InstrumentVector.lfo_2_synced: {DEFAULT_SENSITIVITY_KEY: 0.25},
        InstrumentVector.unison_mode: {DEFAULT_SENSITIVITY_KEY: 0.5},
    },
}


def sensitivity_mapping_for_parameter(parameter):
    is_quantized = is_parameter_quantized(parameter, parameter and parameter.canonical_parent)
    return QUANTIZED_MAPPING_SENSITIVITY if is_quantized else CONTINUOUS_MAPPING_SENSITIVITY


def parameter_mapping_sensitivity(parameter, device_class=None):
    parameter_name = parameter.name if liveobj_valid(parameter) else ""
    try:
        return PARAMETER_SENSITIVITIES[device_class][parameter_name][DEFAULT_SENSITIVITY_KEY]
    except KeyError:
        return sensitivity_mapping_for_parameter(parameter)
