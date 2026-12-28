from past.utils import old_div
from functools import partial
from _Generic.device_parameters import Amp, AutoFilter, AutoPan, BeatRepeat, Cabinet, Chorus, Collision, Compressor2, Corpus, DrumBuss, Echo, Eq8, Erosion, FilterDelay, FilterEQ3, Flanger, FrequencyShifter, Gate, GlueCompressor, GrainDelay, InstrumentImpulse, InstrumentVector, Looper, LoungeLizard, MidiArpeggiator, MidiChord, MidiNoteLength, MidiPitcher, MidiRandom, MidiScale, MidiVelocity, MultibandDynamics, MultiSampler, Operator, OriginalSimpler, Overdrive, Pedal, Phaser, RackDevice, Redux, Resonator, Reverb, Saturator, StereoGain, StringStudio, Tube, UltraAnalog, Vinyl, Vocoder
from _Framework.Util import group
RCK_BANK1 = (
    RackDevice.macro_1,
    RackDevice.macro_2,
    RackDevice.macro_3,
    RackDevice.macro_4,
    RackDevice.macro_5,
    RackDevice.macro_6,
    RackDevice.macro_7,
    RackDevice.macro_8,
)
RCK_BANK2 = (
    RackDevice.macro_9,
    RackDevice.macro_10,
    RackDevice.macro_11,
    RackDevice.macro_12,
    RackDevice.macro_13,
    RackDevice.macro_14,
    RackDevice.macro_15,
    RackDevice.macro_16,
)
RCK_BANKS = (RCK_BANK1, RCK_BANK2)
RCK_BOBS = (RCK_BANK1,)
RCK_BNK_NAMES = ('Macros', 'Macros 2')
ALG_BANK1 = (
    UltraAnalog.osc1_level,
    UltraAnalog.osc1_octave,
    UltraAnalog.osc1_semi,
    UltraAnalog.osc1_shape,
    UltraAnalog.osc2_level,
    UltraAnalog.osc2_octave,
    UltraAnalog.osc2_semi,
    UltraAnalog.osc2_shape,
)
ALG_BANK2 = (
    UltraAnalog.osc1_balance,
    UltraAnalog.f1_freq,
    UltraAnalog.f1_resonance,
    UltraAnalog.f1_type,
    UltraAnalog.osc2_balance,
    UltraAnalog.f2_freq,
    UltraAnalog.f2_resonance,
    UltraAnalog.f2_type,
)
ALG_BANK3 = (
    UltraAnalog.feg1_attack,
    UltraAnalog.feg1_decay,
    UltraAnalog.feg1_sustain,
    UltraAnalog.feg1_rel,
    UltraAnalog.feg2_attack,
    UltraAnalog.feg2_decay,
    UltraAnalog.feg2_sustain,
    UltraAnalog.feg2_rel,
)
ALG_BANK4 = (
    UltraAnalog.f1_on_off,
    UltraAnalog.f1_freq_lfo,
    UltraAnalog.f1_freq_env,
    UltraAnalog.f1_res_lfo,
    UltraAnalog.f2_on_off,
    UltraAnalog.f2_freq_lfo,
    UltraAnalog.f2_freq_env,
    UltraAnalog.f2_res_lfo,
)
ALG_BANK5 = (
    UltraAnalog.aeg1_attack,
    UltraAnalog.aeg1_decay,
    UltraAnalog.aeg1_sustain,
    UltraAnalog.aeg1_rel,
    UltraAnalog.aeg2_attack,
    UltraAnalog.aeg2_decay,
    UltraAnalog.aeg2_sustain,
    UltraAnalog.aeg2_rel,
)
ALG_BANK6 = (
    UltraAnalog.amp1_level,
    UltraAnalog.amp1_pan,
    UltraAnalog.lfo1_shape,
    UltraAnalog.lfo1_speed,
    UltraAnalog.amp2_level,
    UltraAnalog.amp2_pan,
    UltraAnalog.lfo2_shape,
    UltraAnalog.lfo2_speed,
)
ALG_BANK7 = (
    UltraAnalog.volume,
    UltraAnalog.noise_on_off,
    UltraAnalog.noise_level,
    UltraAnalog.noise_color,
    UltraAnalog.unison_on_off,
    UltraAnalog.unison_detune,
    UltraAnalog.vib_on_off,
    UltraAnalog.vib_amount,
)
ALG_BOB = (
    UltraAnalog.f1_freq,
    UltraAnalog.f1_resonance,
    UltraAnalog.osc1_shape,
    UltraAnalog.osc1_octave,
    UltraAnalog.osc2_shape,
    UltraAnalog.osc2_octave,
    UltraAnalog.osc2_detune,
    UltraAnalog.volume,
)
ALG_BANKS = (ALG_BANK1, ALG_BANK2, ALG_BANK3, ALG_BANK4, ALG_BANK5, ALG_BANK6, ALG_BANK7)
ALG_BOBS = (ALG_BOB,)
ALG_BNK_NAMES = (
    'Oscillators', 'Filters', 'Filter Envelopes', 'Filter Modulation', 'Volume Envelopes', 'Mix',
    'Output',
)
COL_BANK1 = (
    Collision.mallet_on_off,
    Collision.mallet_volume,
    Collision.mallet_noise_amount,
    Collision.mallet_stiffness,
    Collision.mallet_noise_color,
    '',
    '',
    '',
)
COL_BANK2 = (
    Collision.noise_volume,
    Collision.noise_filter_type,
    Collision.noise_filter_freq,
    Collision.noise_filter_q,
    Collision.noise_attack,
    Collision.noise_decay,
    Collision.noise_sustain,
    Collision.noise_release,
)
COL_BANK3 = (
    Collision.res_1_decay,
    Collision.res_1_material,
    Collision.res_1_type,
    Collision.res_1_quality,
    Collision.res_1_tune,
    Collision.res_1_fine_tune,
    Collision.res_1_pitch_env,
    Collision.res_1_pitch_env_time,
)
COL_BANK4 = (
    Collision.res_1_listening_l,
    Collision.res_1_listening_r,
    Collision.res_1_hit,
    Collision.res_1_brightness,
    Collision.res_1_inharmonics,
    Collision.res_1_radius,
    Collision.res_1_opening,
    Collision.res_1_ratio,
)
COL_BANK5 = (
    Collision.res_2_decay,
    Collision.res_2_material,
    Collision.res_2_type,
    Collision.res_2_quality,
    Collision.res_2_tune,
    Collision.res_2_fine_tune,
    Collision.res_2_pitch_env,
    Collision.res_2_pitch_env_time,
)
COL_BANK6 = (
    Collision.res_2_listening_l,
    Collision.res_2_listening_r,
    Collision.res_2_hit,
    Collision.res_2_brightness,
    Collision.res_2_inharmonics,
    Collision.res_2_radius,
    Collision.res_2_opening,
    Collision.res_2_ratio,
)
COL_BOB = (
    Collision.res_1_brightness,
    Collision.res_1_type,
    Collision.mallet_stiffness,
    Collision.mallet_noise_amount,
    Collision.res_1_inharmonics,
    Collision.res_1_decay,
    Collision.res_1_tune,
    Collision.volume,
)
COL_BANKS = (COL_BANK1, COL_BANK2, COL_BANK3, COL_BANK4, COL_BANK5, COL_BANK6)
COL_BOBS = (COL_BOB,)
COL_BNK_NAMES = (
    'Mallet', 'Noise', 'Resonator 1, Set A', 'Resonator 1, Set B', 'Resonator 2, Set A',
    'Resonator 2, Set B',
)
ELC_BANK1 = (
    LoungeLizard.m_stiffness,
    LoungeLizard.m_force,
    LoungeLizard.noise_pitch,
    LoungeLizard.noise_decay,
    LoungeLizard.noise_amount,
    LoungeLizard.f_tine_color,
    LoungeLizard.f_tine_decay,
    LoungeLizard.f_tine_vol,
)
ELC_BANK2 = (
    LoungeLizard.f_tone_decay,
    LoungeLizard.f_tone_vol,
    LoungeLizard.f_release,
    LoungeLizard.damp_tone,
    LoungeLizard.damp_balance,
    LoungeLizard.damp_amount,
    '',
    '',
)
ELC_BANK3 = (
    LoungeLizard.p_symmetry,
    LoungeLizard.p_distance,
    LoungeLizard.p_amp_in,
    LoungeLizard.p_amp_out,
    LoungeLizard.pickup_model,
    '',
    '',
    '',
)
ELC_BANK4 = (
    LoungeLizard.m_stiff_vel,
    LoungeLizard.m_stiff_key,
    LoungeLizard.m_force_vel,
    LoungeLizard.m_force_key,
    LoungeLizard.noise_key,
    LoungeLizard.f_tine_key,
    LoungeLizard.p_amp_key,
    '',
)
ELC_BANK5 = (
    LoungeLizard.volume,
    LoungeLizard.voices,
    LoungeLizard.semitone,
    LoungeLizard.detune,
    LoungeLizard.kb_stretch,
    LoungeLizard.pb_range,
    LoungeLizard.note_pb_range,
    '',
)
ELC_BOB = (
    LoungeLizard.m_stiffness,
    LoungeLizard.m_force,
    LoungeLizard.noise_amount,
    LoungeLizard.f_tine_vol,
    LoungeLizard.f_tone_vol,
    LoungeLizard.f_release,
    LoungeLizard.p_symmetry,
    LoungeLizard.volume,
)
ELC_BANKS = (ELC_BANK1, ELC_BANK2, ELC_BANK3, ELC_BANK4, ELC_BANK5)
ELC_BOBS = (ELC_BOB,)
ELC_BNK_NAMES = ('Mallet and Tine', 'Tone and Damper', 'Pickup', 'Modulation', 'Global')
IMP_BANK1 = (
    InstrumentImpulse._1_start,
    InstrumentImpulse._1_transpose,
    InstrumentImpulse._1_stretch_factor,
    InstrumentImpulse._1_saturator_drive,
    InstrumentImpulse._1_filter_freq,
    InstrumentImpulse._1_filter_res,
    InstrumentImpulse._1_pan,
    InstrumentImpulse._1_volume,
)
IMP_BANK2 = (
    InstrumentImpulse._2_start,
    InstrumentImpulse._2_transpose,
    InstrumentImpulse._2_stretch_factor,
    InstrumentImpulse._2_saturator_drive,
    InstrumentImpulse._2_filter_freq,
    InstrumentImpulse._2_filter_res,
    InstrumentImpulse._2_pan,
    InstrumentImpulse._2_volume,
)
IMP_BANK3 = (
    InstrumentImpulse._3_start,
    InstrumentImpulse._3_transpose,
    InstrumentImpulse._3_stretch_factor,
    InstrumentImpulse._3_saturator_drive,
    InstrumentImpulse._3_filter_freq,
    InstrumentImpulse._3_filter_res,
    InstrumentImpulse._3_pan,
    InstrumentImpulse._3_volume,
)
IMP_BANK4 = (
    InstrumentImpulse._4_start,
    InstrumentImpulse._4_transpose,
    InstrumentImpulse._4_stretch_factor,
    InstrumentImpulse._4_saturator_drive,
    InstrumentImpulse._4_filter_freq,
    InstrumentImpulse._4_filter_res,
    InstrumentImpulse._4_pan,
    InstrumentImpulse._4_volume,
)
IMP_BANK5 = (
    InstrumentImpulse._5_start,
    InstrumentImpulse._5_transpose,
    InstrumentImpulse._5_stretch_factor,
    InstrumentImpulse._5_saturator_drive,
    InstrumentImpulse._5_filter_freq,
    InstrumentImpulse._5_filter_res,
    InstrumentImpulse._5_pan,
    InstrumentImpulse._5_volume,
)
IMP_BANK6 = (
    InstrumentImpulse._6_start,
    InstrumentImpulse._6_transpose,
    InstrumentImpulse._6_stretch_factor,
    InstrumentImpulse._6_saturator_drive,
    InstrumentImpulse._6_filter_freq,
    InstrumentImpulse._6_filter_res,
    InstrumentImpulse._6_pan,
    InstrumentImpulse._6_volume,
)
IMP_BANK7 = (
    InstrumentImpulse._7_start,
    InstrumentImpulse._7_transpose,
    InstrumentImpulse._7_stretch_factor,
    InstrumentImpulse._7_saturator_drive,
    InstrumentImpulse._7_filter_freq,
    InstrumentImpulse._7_filter_res,
    InstrumentImpulse._7_pan,
    InstrumentImpulse._7_volume,
)
IMP_BANK8 = (
    InstrumentImpulse._8_start,
    InstrumentImpulse._8_transpose,
    InstrumentImpulse._8_stretch_factor,
    InstrumentImpulse._8_saturator_drive,
    InstrumentImpulse._8_filter_freq,
    InstrumentImpulse._8_filter_res,
    InstrumentImpulse._8_pan,
    InstrumentImpulse._8_volume,
)
IMP_BOB = (
    InstrumentImpulse.global_time,
    InstrumentImpulse.global_transpose,
    InstrumentImpulse._1_transpose,
    InstrumentImpulse._2_transpose,
    InstrumentImpulse._3_transpose,
    InstrumentImpulse._4_transpose,
    InstrumentImpulse._5_transpose,
    InstrumentImpulse._6_transpose,
)
IMP_BANKS = (IMP_BANK1, IMP_BANK2, IMP_BANK3, IMP_BANK4, IMP_BANK5, IMP_BANK6, IMP_BANK7, IMP_BANK8)
IMP_BOBS = (IMP_BOB,)
IMP_BNK_NAMES = ('Pad 1', 'Pad 2', 'Pad 3', 'Pad 4', 'Pad 5', 'Pad 6', 'Pad 7', 'Pad 8')
OPR_BANK1 = (
    Operator.ae_attack,
    Operator.ae_decay,
    Operator.ae_sustain,
    Operator.ae_release,
    Operator.a_coarse,
    Operator.a_fine,
    Operator.osc_a_lev_vel,
    Operator.osc_a_level,
)
OPR_BANK2 = (
    Operator.be_attack,
    Operator.be_decay,
    Operator.be_sustain,
    Operator.be_release,
    Operator.b_coarse,
    Operator.b_fine,
    Operator.osc_b_lev_vel,
    Operator.osc_b_level,
)
OPR_BANK3 = (
    Operator.ce_attack,
    Operator.ce_decay,
    Operator.ce_sustain,
    Operator.ce_release,
    Operator.c_coarse,
    Operator.c_fine,
    Operator.osc_c_lev_vel,
    Operator.osc_c_level,
)
OPR_BANK4 = (
    Operator.de_attack,
    Operator.de_decay,
    Operator.de_sustain,
    Operator.de_release,
    Operator.d_coarse,
    Operator.d_fine,
    Operator.osc_d_lev_vel,
    Operator.osc_d_level,
)
OPR_BANK5 = (
    Operator.le_attack,
    Operator.le_decay,
    Operator.le_sustain,
    Operator.le_release,
    Operator.lfo_rate,
    Operator.lfo_amt,
    Operator.lfo_type,
    Operator.lfo_r_k,
)
OPR_BANK6 = (
    Operator.fe_attack,
    Operator.fe_decay,
    Operator.fe_sustain,
    Operator.fe_release,
    Operator.filter_freq,
    Operator.filter_res,
    Operator.fe_r_vel,
    Operator.fe_amount,
)
OPR_BANK7 = (
    Operator.pe_attack,
    Operator.pe_decay,
    Operator.pe_sustain,
    Operator.pe_release,
    Operator.pe_init,
    Operator.glide_time,
    Operator.pe_amount,
    Operator.spread,
)
OPR_BANK8 = (
    Operator.time_key,
    Operator.panorama,
    Operator.pan_key,
    Operator.pan_rnd,
    Operator.algorithm,
    Operator.time,
    Operator.tone,
    Operator.volume,
)
OPR_BOB = (
    Operator.filter_freq,
    Operator.filter_res,
    Operator.a_coarse,
    Operator.a_fine,
    Operator.b_coarse,
    Operator.b_fine,
    Operator.osc_b_level,
    Operator.volume,
)
OPR_BANKS = (OPR_BANK1, OPR_BANK2, OPR_BANK3, OPR_BANK4, OPR_BANK5, OPR_BANK6, OPR_BANK7, OPR_BANK8)
OPR_BOBS = (OPR_BOB,)
OPR_BNK_NAMES = (
    'Oscillator A', 'Oscillator B', 'Oscillator C', 'Oscillator D', 'LFO', 'Filter',
    'Pitch Modulation', 'Routing',
)
SAM_BANK1 = (
    MultiSampler.volume,
    MultiSampler.ve_attack,
    MultiSampler.ve_decay,
    MultiSampler.ve_sustain,
    MultiSampler.ve_release,
    MultiSampler.vol_vel,
    MultiSampler.ve_r_vel,
    MultiSampler.time,
)
SAM_BANK2 = (
    MultiSampler.filter_type,
    MultiSampler.filter_morph,
    MultiSampler.filter_freq,
    MultiSampler.filter_res,
    MultiSampler.filt_vel,
    MultiSampler.filt_key,
    MultiSampler.fe_env,
    MultiSampler.shaper_amt,
)
SAM_BANK3 = (
    MultiSampler.fe_attack,
    MultiSampler.fe_decay,
    MultiSampler.fe_sustain,
    MultiSampler.fe_release,
    MultiSampler.fe_end,
    MultiSampler.fe_mode,
    MultiSampler.fe_loop,
    MultiSampler.fe_retrig,
)
SAM_BANK4 = (
    MultiSampler.l_1_wave,
    MultiSampler.l_1_sync,
    MultiSampler.l_1_sync_rate,
    MultiSampler.l_1_rate,
    MultiSampler.vol_lfo,
    MultiSampler.filt_lfo,
    MultiSampler.pan_lfo,
    MultiSampler.pitch_lfo,
)
SAM_BANK5 = (
    MultiSampler.l_2_wave,
    MultiSampler.l_2_sync,
    MultiSampler.l_2_sync_rate,
    MultiSampler.l_2_rate,
    MultiSampler.l_2_r_key,
    MultiSampler.l_2_st_mode,
    MultiSampler.l_2_spin,
    MultiSampler.l_2_phase,
)
SAM_BANK6 = (
    MultiSampler.l_3_wave,
    MultiSampler.l_3_sync,
    MultiSampler.l_3_sync_rate,
    MultiSampler.l_3_rate,
    MultiSampler.l_3_r_key,
    MultiSampler.l_3_st_mode,
    MultiSampler.l_3_spin,
    MultiSampler.l_3_phase,
)
SAM_BANK7 = (
    MultiSampler.o_mode,
    MultiSampler.o_volume,
    MultiSampler.o_coarse,
    MultiSampler.o_fine,
    MultiSampler.oe_attack,
    MultiSampler.oe_decay,
    MultiSampler.oe_sustain,
    MultiSampler.oe_release,
)
SAM_BANK8 = (
    MultiSampler.transpose,
    MultiSampler.spread,
    MultiSampler.pe_env,
    MultiSampler.pe_attack,
    MultiSampler.pe_peak,
    MultiSampler.pe_decay,
    MultiSampler.pe_sustain,
    MultiSampler.pe_release,
)
SAM_BOB = (
    MultiSampler.filter_freq,
    MultiSampler.filter_res,
    MultiSampler.fe_env,
    MultiSampler.fe_decay,
    MultiSampler.ve_attack,
    MultiSampler.ve_release,
    MultiSampler.transpose,
    MultiSampler.volume,
)
SAM_BANKS = (SAM_BANK1, SAM_BANK2, SAM_BANK3, SAM_BANK4, SAM_BANK5, SAM_BANK6, SAM_BANK7, SAM_BANK8)
SAM_BOBS = (SAM_BOB,)
SAM_BNK_NAMES = (
    'Volume', 'Filter', 'Filter Envelope', 'LFO 1', 'LFO 2', 'LFO 3', 'Oscillator', 'Pitch',
)
SIM_BANK1 = (
    OriginalSimpler.ve_attack,
    OriginalSimpler.ve_decay,
    OriginalSimpler.ve_sustain,
    OriginalSimpler.ve_release,
    OriginalSimpler.s_start,
    OriginalSimpler.s_loop_length,
    OriginalSimpler.s_length,
    OriginalSimpler.s_loop_fade,
)
SIM_BANK2 = (
    OriginalSimpler.fe_attack,
    OriginalSimpler.fe_decay,
    OriginalSimpler.fe_sustain,
    OriginalSimpler.fe_release,
    OriginalSimpler.filter_freq,
    OriginalSimpler.filter_res,
    OriginalSimpler.filt_vel,
    OriginalSimpler.fe_env,
)
SIM_BANK3 = (
    OriginalSimpler.l_attack,
    OriginalSimpler.l_rate,
    OriginalSimpler.l_r_key,
    OriginalSimpler.l_wave,
    OriginalSimpler.vol_lfo,
    OriginalSimpler.filt_lfo,
    OriginalSimpler.pitch_lfo,
    OriginalSimpler.pan_lfo,
)
SIM_BANK4 = (
    OriginalSimpler.pe_attack,
    OriginalSimpler.pe_decay,
    OriginalSimpler.pe_sustain,
    OriginalSimpler.pe_release,
    OriginalSimpler.glide_time,
    OriginalSimpler.spread,
    OriginalSimpler.pan,
    OriginalSimpler.volume,
)
SIM_BOB = (
    OriginalSimpler.filter_freq,
    OriginalSimpler.filter_res,
    OriginalSimpler.s_start,
    OriginalSimpler.s_length,
    OriginalSimpler.ve_attack,
    OriginalSimpler.ve_release,
    OriginalSimpler.transpose,
    OriginalSimpler.volume,
)
SIM_BANKS = (SIM_BANK1, SIM_BANK2, SIM_BANK3, SIM_BANK4)
SIM_BOBS = (SIM_BOB,)
SIM_BNK_NAMES = ('Amplitude', 'Filter', 'LFO', 'Pitch Modifiers')
TNS_BANK1 = (
    StringStudio.exciter_type,
    StringStudio.string_decay,
    StringStudio.str_inharmon,
    StringStudio.str_damping,
    StringStudio.exc_forcemassprot,
    StringStudio.exc_fricstiff,
    StringStudio.exc_velocity,
    StringStudio.e_pos,
)
TNS_BANK2 = (
    StringStudio.damper_on,
    StringStudio.damper_mass,
    StringStudio.d_stiffness,
    StringStudio.d_velocity,
    StringStudio.damp_pos,
    StringStudio.d_damping,
    StringStudio.d_pos_vel,
    StringStudio.d_pos_abs,
)
TNS_BANK3 = (
    StringStudio.term_on_off,
    StringStudio.term_mass,
    StringStudio.term_fng_stiff,
    StringStudio.term_fret_stiff,
    StringStudio.pickup_on_off,
    StringStudio.pickup_pos,
    StringStudio.t_mass_vel,
    StringStudio.t_mass_key,
)
TNS_BANK4 = (
    StringStudio.body_on_off,
    StringStudio.body_type,
    StringStudio.body_size,
    StringStudio.body_decay,
    StringStudio.body_low_cut,
    StringStudio.body_high_cut,
    StringStudio.body_mix,
    StringStudio.volume,
)
TNS_BANK5 = (
    StringStudio.vibrato_on_off,
    StringStudio.vib_delay,
    StringStudio.vib_fade_in,
    StringStudio.vib_speed,
    StringStudio.vib_amount,
    StringStudio.vib_modwh,
    StringStudio.vib_error,
    StringStudio.volume,
)
TNS_BANK6 = (
    StringStudio.filter_on_off,
    StringStudio.filter_type,
    StringStudio.filter_freq,
    StringStudio.filter_reso,
    StringStudio.freq_env,
    StringStudio.freq_lfo,
    StringStudio.reso_env,
    StringStudio.reso_lfo,
)
TNS_BANK7 = (
    StringStudio.feg_on_off,
    StringStudio.feg_attack,
    StringStudio.feg_decay,
    StringStudio.feg_sustain,
    StringStudio.feg_release,
    StringStudio.lfo_on_off,
    StringStudio.lfo_shape,
    StringStudio.lfo_speed,
)
TNS_BANK8 = (
    StringStudio.unison_on_off,
    StringStudio.uni_detune,
    StringStudio.porta_on_off,
    StringStudio.porta_time,
    StringStudio.voices,
    StringStudio.octave,
    StringStudio.semitone,
    StringStudio.volume,
)
TNS_BOB = (
    StringStudio.filter_freq,
    StringStudio.filter_reso,
    StringStudio.filter_type,
    StringStudio.exciter_type,
    StringStudio.e_pos,
    StringStudio.string_decay,
    StringStudio.str_damping,
    StringStudio.volume,
)
TNS_BANKS = (TNS_BANK1, TNS_BANK2, TNS_BANK3, TNS_BANK4, TNS_BANK5, TNS_BANK6, TNS_BANK7, TNS_BANK8)
TNS_BOBS = (TNS_BOB,)
TNS_BNK_NAMES = (
    'Exciter and String', 'Damper', 'Termination and Pickup', 'Body', 'Vibrato', 'Filter',
    'Envelope and LFO', 'Global',
)
WVT_BANK1 = (
    InstrumentVector.osc_1_transp,
    InstrumentVector.osc_1_detune,
    InstrumentVector.osc_1_pos,
    InstrumentVector.osc_1_effect_1,
    InstrumentVector.osc_1_effect_2,
    InstrumentVector.osc_1_pan,
    InstrumentVector.osc_1_gain,
    InstrumentVector.osc_1_on,
)
WVT_BANK2 = (
    InstrumentVector.osc_2_transp,
    InstrumentVector.osc_2_detune,
    InstrumentVector.osc_2_pos,
    InstrumentVector.osc_2_effect_1,
    InstrumentVector.osc_2_effect_2,
    InstrumentVector.osc_2_pan,
    InstrumentVector.osc_2_gain,
    InstrumentVector.osc_2_on,
)
WVT_BANK3 = (
    InstrumentVector.flt_1_on,
    InstrumentVector.flt_1_freq,
    InstrumentVector.flt_1_res,
    InstrumentVector.flt_1_drive,
    InstrumentVector.flt_1_type,
    InstrumentVector.flt_1_slope,
    InstrumentVector.flt_1_lp_hp,
    InstrumentVector.flt_1_bp_no_mo,
)
WVT_BANK4 = (
    InstrumentVector.flt_2_on,
    InstrumentVector.flt_2_freq,
    InstrumentVector.flt_2_res,
    InstrumentVector.flt_2_drive,
    InstrumentVector.flt_2_type,
    InstrumentVector.flt_2_slope,
    InstrumentVector.flt_2_lp_hp,
    InstrumentVector.flt_2_bp_no_mo,
)
WVT_BANK5 = (
    InstrumentVector.amp_attack,
    InstrumentVector.amp_decay,
    InstrumentVector.amp_sustain,
    InstrumentVector.amp_release,
    InstrumentVector.amp_a_slope,
    InstrumentVector.amp_d_slope,
    InstrumentVector.amp_r_slope,
    InstrumentVector.amp_loop_mode,
)
WVT_BANK6 = (
    InstrumentVector.env_2_attack,
    InstrumentVector.env_2_decay,
    InstrumentVector.env_2_sustain,
    InstrumentVector.env_2_release,
    InstrumentVector.env_3_attack,
    InstrumentVector.env_3_decay,
    InstrumentVector.env_3_sustain,
    InstrumentVector.env_3_release,
)
WVT_BANK7 = (
    InstrumentVector.lfo_1_amount,
    InstrumentVector.lfo_1_freq,
    InstrumentVector.lfo_1_synced,
    InstrumentVector.lfo_1_sync,
    InstrumentVector.lfo_2_amount,
    InstrumentVector.lfo_2_freq,
    InstrumentVector.lfo_2_synced,
    InstrumentVector.lfo_2_sync,
)
WVT_BANK8 = (
    InstrumentVector.time,
    InstrumentVector.global_mod_amount,
    InstrumentVector.unison_amount,
    InstrumentVector.transpose,
    InstrumentVector.glide,
    InstrumentVector.sub_gain,
    InstrumentVector.sub_transpose,
    InstrumentVector.volume,
)
WVT_BOB = (
    InstrumentVector.osc_1_pos,
    InstrumentVector.osc_1_transp,
    InstrumentVector.osc_2_pos,
    InstrumentVector.osc_2_transp,
    InstrumentVector.flt_1_freq,
    InstrumentVector.flt_1_res,
    InstrumentVector.global_mod_amount,
    InstrumentVector.volume,
)
WVT_BANKS = (WVT_BANK1, WVT_BANK2, WVT_BANK3, WVT_BANK4, WVT_BANK5, WVT_BANK6, WVT_BANK7, WVT_BANK8)
WVT_BOBS = (WVT_BOB,)
WVT_BANK_NAMES = (
    'Oscillator 1', 'Oscillator 2', 'Filter 1', 'Filter 2', 'Amp Envelope', 'Envelope 2/3',
    'LFO 1/2', 'Global',
)
ARP_BANK1 = (
    MidiArpeggiator.style,
    MidiArpeggiator.groove,
    MidiArpeggiator.offset,
    MidiArpeggiator.synced_rate,
    MidiArpeggiator.retrigger_mode,
    MidiArpeggiator.ret_interval,
    MidiArpeggiator.repeats,
    MidiArpeggiator.gate,
)
ARP_BANK2 = (
    MidiArpeggiator.tranpose_mode,
    MidiArpeggiator.tranpose_key,
    MidiArpeggiator.transp_steps,
    MidiArpeggiator.transp_dist,
    MidiArpeggiator.velocity_decay,
    MidiArpeggiator.velocity_target,
    MidiArpeggiator.velocity_on,
    MidiArpeggiator.vel_retrigger,
)
ARP_BOB = (
    MidiArpeggiator.synced_rate,
    MidiArpeggiator.free_rate,
    MidiArpeggiator.transp_steps,
    MidiArpeggiator.transp_dist,
    MidiArpeggiator.gate,
    MidiArpeggiator.tranpose_key,
    MidiArpeggiator.velocity_decay,
    MidiArpeggiator.velocity_target,
)
ARP_BANKS = (ARP_BANK1, ARP_BANK2)
ARP_BOBS = (ARP_BOB,)
ARP_BNK_NAMES = ('Style', 'Pitch/Velocity')
CRD_BANK1 = (
    MidiChord.shift1,
    MidiChord.shift2,
    MidiChord.shift3,
    MidiChord.shift4,
    MidiChord.shift5,
    MidiChord.shift6,
    '',
    '',
)
CRD_BANK2 = (
    MidiChord.velocity1,
    MidiChord.velocity2,
    MidiChord.velocity3,
    MidiChord.velocity4,
    MidiChord.velocity5,
    MidiChord.velocity6,
    '',
    '',
)
CRD_BOB = (
    MidiChord.shift1,
    MidiChord.shift2,
    MidiChord.shift3,
    MidiChord.shift4,
    MidiChord.shift5,
    MidiChord.velocity5,
    MidiChord.shift6,
    MidiChord.velocity6,
)
CRD_BANKS = (CRD_BANK1, CRD_BANK2)
CRD_BOBS = (CRD_BOB,)
CRD_BNK_NAMES = ('Shift', 'Shift %')
NTL_BANK1 = (
    MidiNoteLength.sync_on,
    MidiNoteLength.time_length,
    MidiNoteLength.synced_length,
    MidiNoteLength.gate,
    MidiNoteLength.release_velocity,
    MidiNoteLength.decay_time,
    MidiNoteLength.decay_key_scale,
    MidiNoteLength.latch,
)
NTL_BANKS = (NTL_BANK1,)
NTL_BOBS = (NTL_BANK1,)
PIT_BANK1 = (MidiPitcher.pitch, MidiPitcher.range, MidiPitcher.lowest, '', '', '', '', '')
PIT_BANKS = (PIT_BANK1,)
PIT_BOBS = (PIT_BANK1,)
RND_BANK1 = (
    MidiRandom.chance,
    MidiRandom.choices,
    MidiRandom.interval,
    MidiRandom.sign,
    '',
    '',
    '',
    '',
)
RND_BANKS = (RND_BANK1,)
RND_BOBS = (RND_BANK1,)
SCL_BANK1 = (MidiScale.base, MidiScale.transpose, MidiScale.range, MidiScale.lowest, '', '', '', '')
SCL_BANKS = (SCL_BANK1,)
SCL_BOBS = (SCL_BANK1,)
VEL_BANK1 = (
    MidiVelocity.drive,
    MidiVelocity.compand,
    MidiVelocity.random,
    MidiVelocity.mode,
    MidiVelocity.out_hi,
    MidiVelocity.out_low,
    MidiVelocity.range,
    MidiVelocity.lowest,
)
VEL_BANKS = (VEL_BANK1,)
VEL_BOBS = (VEL_BANK1,)
AMP_BANK1 = (
    Amp.amp_type,
    Amp.bass,
    Amp.middle,
    Amp.treble,
    Amp.presence,
    Amp.input_gain,
    Amp.volume,
    Amp.dry_wet,
)
AMP_BANK2 = (Amp.dual_mono, '', '', '', '', '', '', '')
AMP_BANKS = (AMP_BANK1, AMP_BANK2)
AMP_BOBS = (AMP_BANK1,)
AMP_BNK_NAMES = ('Global', 'Dual Mono')
AFL_BANK1 = (
    AutoFilter.frequency,
    AutoFilter.resonance,
    AutoFilter.env_attack,
    AutoFilter.env_release,
    AutoFilter.env_modulation,
    AutoFilter.lfo_amount,
    AutoFilter.lfo_frequency,
    AutoFilter.lfo_phase,
)
AFL_BANK2 = (
    AutoFilter.filter_type,
    AutoFilter.lfo_quantize_on,
    AutoFilter.lfo_quantize_rate,
    AutoFilter.lfo_stereo_mode,
    AutoFilter.lfo_spin,
    AutoFilter.lfo_sync,
    AutoFilter.lfo_sync_rate,
    AutoFilter.lfo_offset,
)
AFL_BANK3 = ('', '', '', '', '', AutoFilter.s_c_on, AutoFilter.s_c_mix, AutoFilter.s_c_gain)
AFL_BOB = (
    AutoFilter.frequency,
    AutoFilter.resonance,
    AutoFilter.filter_type,
    AutoFilter.env_modulation,
    AutoFilter.lfo_amount,
    AutoFilter.lfo_waveform,
    AutoFilter.lfo_frequency,
    AutoFilter.lfo_phase,
)
AFL_BANKS = (AFL_BANK1, AFL_BANK2, AFL_BANK3)
AFL_BOBS = (AFL_BOB,)
AFL_BNK_NAMES = ('Filter', 'Filter Extra', 'Side Chain')
APN_BANK1 = (
    AutoPan.frequency,
    AutoPan.phase,
    AutoPan.shape,
    AutoPan.waveform,
    AutoPan.sync_rate,
    AutoPan.offset,
    AutoPan.width_random,
    AutoPan.amount,
)
APN_BANKS = (APN_BANK1,)
APN_BOBS = (APN_BANK1,)
BRP_BANK1 = (
    BeatRepeat.interval,
    BeatRepeat.offset,
    BeatRepeat.grid,
    BeatRepeat.variation,
    BeatRepeat.filter_freq,
    BeatRepeat.filter_width,
    BeatRepeat.volume,
    BeatRepeat.decay,
)
BRP_BANK2 = (
    BeatRepeat.chance,
    BeatRepeat.gate,
    BeatRepeat.pitch,
    BeatRepeat.pitch_decay,
    BeatRepeat.filter_freq,
    BeatRepeat.filter_width,
    BeatRepeat.volume,
    BeatRepeat.decay,
)
BRP_BOB = (
    BeatRepeat.grid,
    BeatRepeat.interval,
    BeatRepeat.offset,
    BeatRepeat.gate,
    BeatRepeat.pitch,
    BeatRepeat.pitch_decay,
    BeatRepeat.variation,
    BeatRepeat.chance,
)
BRP_BANKS = (BRP_BANK1, BRP_BANK2)
BRP_BOBS = (BRP_BOB,)
BRP_BNK_NAMES = ('Repeat Rate', 'Gate/Pitch')
CAB_BANK1 = (
    Cabinet.cabinet_type,
    Cabinet.microphone_position,
    Cabinet.microphone_type,
    Cabinet.dual_mono,
    '',
    '',
    '',
    Cabinet.dry_wet,
)
CAB_BANKS = (CAB_BANK1,)
CAB_BOBS = (CAB_BANK1,)
CHR_BANK1 = (
    Chorus.lfo_amount,
    Chorus.lfo_rate,
    Chorus.delay_1_time,
    Chorus.delay_1_hipass,
    Chorus.delay_2_time,
    Chorus.delay_2_mode,
    Chorus.feedback,
    Chorus.dry_wet,
)
CHR_BANKS = (CHR_BANK1,)
CHR_BOBS = (CHR_BANK1,)
CP3_BANK1 = (
    Compressor2.threshold,
    Compressor2.ratio,
    Compressor2.attack,
    Compressor2.release,
    Compressor2.auto_release_on_off,
    Compressor2.env_mode,
    Compressor2.knee,
    Compressor2.model,
)
CP3_BANK2 = (
    Compressor2.threshold,
    Compressor2.expansion_ratio,
    Compressor2.lookahead,
    Compressor2.s_c_listen,
    Compressor2.s_c_gain,
    Compressor2.makeup,
    Compressor2.dry_wet,
    Compressor2.output,
)
CP3_BANK3 = (
    Compressor2.s_c_eq_on,
    Compressor2.s_c_eq_type,
    Compressor2.s_c_eq_freq,
    Compressor2.s_c_eq_q,
    Compressor2.s_c_eq_gain,
    Compressor2.s_c_on,
    Compressor2.s_c_mix,
    Compressor2.s_c_gain,
)
CP3_BOB = (
    Compressor2.threshold,
    Compressor2.ratio,
    Compressor2.attack,
    Compressor2.release,
    Compressor2.model,
    Compressor2.knee,
    Compressor2.dry_wet,
    Compressor2.output,
)
CP3_BANKS = (CP3_BANK1, CP3_BANK2, CP3_BANK3)
CP3_BOBS = (CP3_BOB,)
CP3_BNK_NAMES = ('Compression', 'Output', 'Side Chain')
CRP_BANK1 = (
    Corpus.decay,
    Corpus.material,
    Corpus.mid_freq,
    Corpus.width,
    Corpus.bleed,
    Corpus.resonance_type,
    Corpus.gain,
    Corpus.dry_wet,
)
CRP_BANK2 = (
    Corpus.listening_l,
    Corpus.listening_r,
    Corpus.hit,
    Corpus.brightness,
    Corpus.inharmonics,
    Corpus.radius,
    Corpus.opening,
    Corpus.ratio,
)
CRP_BANK3 = (
    Corpus.resonance_type,
    Corpus.tune,
    Corpus.transpose,
    Corpus.fine,
    Corpus.spread,
    Corpus.resonator_quality,
    Corpus.note_off,
    Corpus.off_decay,
)
CRP_BOB = (
    Corpus.brightness,
    Corpus.resonance_type,
    Corpus.material,
    Corpus.inharmonics,
    Corpus.decay,
    Corpus.ratio,
    Corpus.tune,
    Corpus.dry_wet,
)
CRP_BANKS = (CRP_BANK1, CRP_BANK2, CRP_BANK3)
CRP_BOBS = (CRP_BOB,)
CRP_BNK_NAMES = ('Amount', 'Body', 'Tune')
DRB_BANK1 = (
    DrumBuss.drive,
    DrumBuss.drive_type,
    DrumBuss.transients,
    DrumBuss.crunch,
    DrumBuss.boom_freq,
    DrumBuss.boom_amt,
    DrumBuss.boom_decay,
    DrumBuss.boom_audition,
)
DRB_BANK2 = (
    DrumBuss.trim,
    DrumBuss.output,
    DrumBuss.dry_wet,
    DrumBuss.compressor_on,
    DrumBuss.damping_freq,
    '',
    '',
    '',
)
DRB_BOB = (
    DrumBuss.drive,
    DrumBuss.drive_type,
    DrumBuss.crunch,
    DrumBuss.boom_amt,
    DrumBuss.trim,
    DrumBuss.damping_freq,
    DrumBuss.output,
    DrumBuss.dry_wet,
)
DRB_BANKS = (DRB_BANK1, DRB_BANK2)
DRB_BOBS = (DRB_BOB,)
DRB_BANK_NAMES = ('Drive', 'Gain')
DTB_BANK1 = (
    Tube.drive,
    Tube.bias,
    Tube.envelope,
    Tube.tone,
    Tube.attack,
    Tube.release,
    Tube.output,
    Tube.dry_wet,
)
DTB_BANKS = (DTB_BANK1,)
DTB_BOBS = (DTB_BANK1,)
ECH_BANK1 = (
    Echo.l_synced,
    Echo.r_synced,
    Echo.l_sync_mode,
    Echo.r_sync_mode,
    Echo.l_16th,
    Echo.r_16th,
    Echo.l_sync,
    Echo.r_sync,
)
ECH_BANK2 = (
    Echo.l_time,
    Echo.r_time,
    Echo.l_offset,
    Echo.r_offset,
    Echo.link,
    Echo.channel_mode,
    '',
    '',
)
ECH_BANK3 = (
    Echo.gate_on,
    Echo.gate_thr,
    Echo.gate_release,
    Echo.duck_on,
    Echo.duck_thr,
    Echo.duck_release,
    Echo.env_mix,
    '',
)
ECH_BANK4 = (
    Echo.noise_on,
    Echo.noise_amt,
    Echo.noise_mrph,
    Echo.wobble_on,
    Echo.wobble_amt,
    Echo.wobble_mrph,
    Echo.repitch,
    '',
)
ECH_BANK5 = (
    Echo.feedback,
    Echo.fb_invert,
    Echo.input_gain,
    Echo.output,
    Echo.clip_dry,
    Echo.dry_wet,
    '',
    '',
)
ECH_BANK6 = (Echo.filter_on, Echo.hp_freq, Echo.hp_res, Echo.lp_freq, Echo.lp_res, '', '', '')
ECH_BANK7 = (
    Echo.reverb_level,
    Echo.reverb_decay,
    Echo.reverb_loc,
    Echo.stereo_width,
    '',
    '',
    '',
    '',
)
ECH_BANK8 = (
    Echo.lfo_wave,
    Echo.lfo_sync,
    Echo.lfo_synced,
    Echo.lfo_freq,
    Echo.lfo_phase,
    Echo.dly_mod,
    Echo.flt_mod,
    Echo.lfo_mod_x4,
)
ECH_BOB = (
    Echo.l_synced,
    Echo.r_synced,
    Echo.l_time,
    Echo.r_time,
    Echo.input_gain,
    Echo.feedback,
    Echo.stereo_width,
    Echo.dry_wet,
)
ECH_BANKS = (ECH_BANK1, ECH_BANK2, ECH_BANK3, ECH_BANK4, ECH_BANK5, ECH_BANK6, ECH_BANK7, ECH_BANK8)
ECH_BOBS = (ECH_BOB,)
ECH_BANK_NAMES = (
    'Sync', 'Time', 'Gate/Ducking', 'Noise/Wobble', 'Gain', 'Filter', 'Reverb', 'Modulation',
)
EQ8_BANK1 = (
    Eq8._1_filter_on_a,
    Eq8._2_filter_on_a,
    Eq8._3_filter_on_a,
    Eq8._4_filter_on_a,
    Eq8._5_filter_on_a,
    Eq8._6_filter_on_a,
    Eq8._7_filter_on_a,
    Eq8._8_filter_on_a,
)
EQ8_BANK2 = (
    Eq8._1_frequency_a,
    Eq8._2_frequency_a,
    Eq8._3_frequency_a,
    Eq8._4_frequency_a,
    Eq8._5_frequency_a,
    Eq8._6_frequency_a,
    Eq8._7_frequency_a,
    Eq8._8_frequency_a,
)
EQ8_BANK3 = (
    Eq8._1_gain_a,
    Eq8._2_gain_a,
    Eq8._3_gain_a,
    Eq8._4_gain_a,
    Eq8._5_gain_a,
    Eq8._6_gain_a,
    Eq8._7_gain_a,
    Eq8._8_gain_a,
)
EQ8_BANK4 = (
    Eq8._1_q_a,
    Eq8._2_q_a,
    Eq8._3_q_a,
    Eq8._4_q_a,
    Eq8._5_q_a,
    Eq8._6_q_a,
    Eq8._7_q_a,
    Eq8._8_q_a,
)
EQ8_BANK5 = (
    Eq8._1_filter_type_a,
    Eq8._2_filter_type_a,
    Eq8._3_filter_type_a,
    Eq8._4_filter_type_a,
    Eq8._5_filter_type_a,
    Eq8._6_filter_type_a,
    Eq8._7_filter_type_a,
    Eq8._8_filter_type_a,
)
EQ8_BANK6 = (Eq8.adaptive_q, '', '', '', '', '', Eq8.scale, Eq8.output)
EQ8_BANK7 = (
    Eq8._3_gain_a,
    Eq8._3_frequency_a,
    Eq8._3_q_a,
    Eq8._4_gain_a,
    Eq8._4_frequency_a,
    Eq8._4_q_a,
    Eq8._5_gain_a,
    Eq8._5_frequency_a,
)
EQ8_BOB = (
    Eq8._1_frequency_a,
    Eq8._1_gain_a,
    Eq8._2_frequency_a,
    Eq8._2_gain_a,
    Eq8._3_frequency_a,
    Eq8._3_gain_a,
    Eq8._4_frequency_a,
    Eq8._4_gain_a,
)
EQ8_BANKS = (EQ8_BANK1, EQ8_BANK2, EQ8_BANK3, EQ8_BANK4, EQ8_BANK5, EQ8_BANK6, EQ8_BANK7)
EQ8_BOBS = (EQ8_BOB,)
EQ8_BNK_NAMES = (
    'Band On/Off', 'Frequency', 'Gain', 'Resonance', 'Filter Type', 'Output', 'EQs 3-5',
)
EQ3_BANK1 = (
    FilterEQ3.gainlo,
    FilterEQ3.gainmid,
    FilterEQ3.gainhi,
    FilterEQ3.freqlo,
    FilterEQ3.lowon,
    FilterEQ3.midon,
    FilterEQ3.highon,
    FilterEQ3.freqhi,
)
EQ3_BANKS = (EQ3_BANK1,)
EQ3_BOBS = (EQ3_BANK1,)
ERO_BANK1 = (Erosion.frequency, Erosion.width, Erosion.mode, Erosion.amount, '', '', '', '')
ERO_BANKS = (ERO_BANK1,)
ERO_BOBS = (ERO_BANK1,)
FLD_BANK1 = (
    FilterDelay._1_filter_freq,
    FilterDelay._1_filter_width,
    FilterDelay._1_beat_delay,
    FilterDelay._1_beat_swing,
    FilterDelay._1_feedback,
    FilterDelay._1_pan,
    FilterDelay._1_volume,
    FilterDelay.dry,
)
FLD_BANK2 = (
    FilterDelay._2_filter_freq,
    FilterDelay._2_filter_width,
    FilterDelay._2_beat_delay,
    FilterDelay._2_beat_swing,
    FilterDelay._2_feedback,
    FilterDelay._2_pan,
    FilterDelay._2_volume,
    FilterDelay.dry,
)
FLD_BANK3 = (
    FilterDelay._3_filter_freq,
    FilterDelay._3_filter_width,
    FilterDelay._3_beat_delay,
    FilterDelay._3_beat_swing,
    FilterDelay._3_feedback,
    FilterDelay._3_pan,
    FilterDelay._3_volume,
    FilterDelay.dry,
)
FLD_BOB = (
    FilterDelay._2_filter_freq,
    FilterDelay._2_filter_width,
    FilterDelay._2_beat_delay,
    FilterDelay._2_feedback,
    FilterDelay._1_volume,
    FilterDelay._3_volume,
    FilterDelay._2_volume,
    FilterDelay.dry,
)
FLD_BANKS = (FLD_BANK1, FLD_BANK2, FLD_BANK3)
FLD_BOBS = (FLD_BOB,)
FLD_BNK_NAMES = ('Input L Filter', 'Input L+R Filter', 'Input R Filter')
FLG_BANK1 = (
    Flanger.hi_pass,
    Flanger.dry_wet,
    Flanger.delay_time,
    Flanger.feedback,
    Flanger.env_modulation,
    Flanger.env_attack,
    Flanger.env_release,
    '',
)
FLG_BANK2 = (
    Flanger.lfo_amount,
    Flanger.frequency,
    Flanger.lfo_phase,
    Flanger.sync,
    Flanger.lfo_offset,
    Flanger.sync_rate,
    Flanger.lfo_width_random,
    Flanger.lfo_waveform,
)
FLG_BOB = (
    Flanger.hi_pass,
    Flanger.delay_time,
    Flanger.frequency,
    Flanger.sync_rate,
    Flanger.lfo_amount,
    Flanger.env_modulation,
    Flanger.feedback,
    Flanger.dry_wet,
)
FLG_BANKS = (FLG_BANK1, FLG_BANK2)
FLG_BOBS = (FLG_BOB,)
FLG_BNK_NAMES = ('Frequency Controls', 'LFO / S&H')
FRS_BANK1 = (
    FrequencyShifter.coarse,
    FrequencyShifter.fine,
    FrequencyShifter.mode,
    FrequencyShifter.ring_mod_frequency,
    FrequencyShifter.drive_on_off,
    FrequencyShifter.drive,
    FrequencyShifter.wide,
    FrequencyShifter.dry_wet,
)
FRS_BANKS = (FRS_BANK1,)
FRS_BOBS = (FRS_BANK1,)
GTE_BANK1 = (
    Gate.threshold,
    Gate._return,
    Gate.flipmode,
    Gate.lookahead,
    Gate.attack,
    Gate.hold,
    Gate.release,
    Gate.floor,
)
GTE_BANK2 = (
    Gate.s_c_eq_on,
    Gate.s_c_eq_type,
    Gate.s_c_eq_freq,
    Gate.s_c_eq_q,
    Gate.s_c_eq_gain,
    Gate.s_c_on,
    Gate.s_c_mix,
    Gate.s_c_gain,
)
GTE_BANKS = (GTE_BANK1, GTE_BANK2)
GTE_BOBS = (GTE_BANK1,)
GTE_BNK_NAMES = ('Gate', 'Side Chain')
GLU_BANK1 = (
    GlueCompressor.threshold,
    GlueCompressor.ratio,
    GlueCompressor.attack,
    GlueCompressor.release,
    GlueCompressor.peak_clip_in,
    GlueCompressor.range,
    GlueCompressor.dry_wet,
    GlueCompressor.output,
)
GLU_BANK2 = (
    GlueCompressor.s_c_eq_on,
    GlueCompressor.s_c_eq_type,
    GlueCompressor.s_c_eq_freq,
    GlueCompressor.s_c_eq_q,
    GlueCompressor.s_c_eq_gain,
    GlueCompressor.s_c_on,
    GlueCompressor.s_c_mix,
    GlueCompressor.s_c_gain,
)
GLU_BOB = (
    GlueCompressor.threshold,
    GlueCompressor.ratio,
    GlueCompressor.attack,
    GlueCompressor.release,
    GlueCompressor.peak_clip_in,
    GlueCompressor.range,
    GlueCompressor.output,
    GlueCompressor.dry_wet,
)
GLU_BANKS = (GLU_BANK1, GLU_BANK2)
GLU_BOBS = (GLU_BOB,)
GLU_BNK_NAMES = ('Compression', 'Side Chain')
GRD_BANK1 = (
    GrainDelay.frequency,
    GrainDelay.pitch,
    GrainDelay.time_delay,
    GrainDelay.beat_swing,
    GrainDelay.random,
    GrainDelay.spray,
    GrainDelay.feedback,
    GrainDelay.drywet,
)
GRD_BANKS = (GRD_BANK1,)
GRD_BOBS = (GRD_BANK1,)
LPR_BANK1 = (
    Looper.state,
    Looper.speed,
    Looper.reverse,
    Looper.quantization,
    Looper.monitor,
    Looper.song_control,
    Looper.tempo_control,
    Looper.feedback,
)
LPR_BANKS = (LPR_BANK1,)
LPR_BOBS = (LPR_BANK1,)
MBD_BANK1 = (
    MultibandDynamics.output,
    MultibandDynamics.amount,
    MultibandDynamics.time_scaling,
    MultibandDynamics.soft_knee_on_off,
    MultibandDynamics.peak_rms_mode,
    MultibandDynamics.band_activator_high,
    MultibandDynamics.band_activator_mid,
    MultibandDynamics.band_activator_low,
)
MBD_BANK2 = (
    MultibandDynamics.input_gain_low,
    MultibandDynamics.below_threshold_low,
    MultibandDynamics.below_ratio_low,
    MultibandDynamics.above_threshold_low,
    MultibandDynamics.above_ratio_low,
    MultibandDynamics.attack_time_low,
    MultibandDynamics.release_time_low,
    MultibandDynamics.output_gain_low,
)
MBD_BANK3 = (
    MultibandDynamics.input_gain_mid,
    MultibandDynamics.below_threshold_mid,
    MultibandDynamics.below_ratio_mid,
    MultibandDynamics.above_threshold_mid,
    MultibandDynamics.above_ratio_mid,
    MultibandDynamics.attack_time_mid,
    MultibandDynamics.release_time_mid,
    MultibandDynamics.output_gain_mid,
)
MBD_BANK4 = (
    MultibandDynamics.input_gain_high,
    MultibandDynamics.below_threshold_high,
    MultibandDynamics.below_ratio_high,
    MultibandDynamics.above_threshold_high,
    MultibandDynamics.above_ratio_high,
    MultibandDynamics.attack_time_high,
    MultibandDynamics.release_time_high,
    MultibandDynamics.output_gain_high,
)
MBD_BANK5 = (
    MultibandDynamics.low_mid_crossover,
    MultibandDynamics.mid_high_crossover,
    '',
    '',
    '',
    '',
    '',
    '',
)
MBD_BANK6 = (
    '',
    '',
    '',
    '',
    '',
    MultibandDynamics.s_c_on,
    MultibandDynamics.s_c_mix,
    MultibandDynamics.s_c_gain,
)
MBD_BOB = (
    MultibandDynamics.above_threshold_low,
    MultibandDynamics.above_ratio_low,
    MultibandDynamics.above_threshold_mid,
    MultibandDynamics.above_ratio_mid,
    MultibandDynamics.above_threshold_high,
    MultibandDynamics.above_ratio_high,
    MultibandDynamics.output,
    MultibandDynamics.amount,
)
MBD_BANKS = (MBD_BANK1, MBD_BANK2, MBD_BANK3, MBD_BANK4, MBD_BANK5, MBD_BANK6)
MBD_BOBS = (MBD_BOB,)
MBD_BNK_NAMES = ('Global', 'Low Band', 'Mid Band', 'High Band', 'Split Frequencies', 'Side Chain')
OVR_BANK1 = (
    Overdrive.filter_freq,
    Overdrive.filter_width,
    Overdrive.drive,
    Overdrive.tone,
    Overdrive.preserve_dynamics,
    '',
    '',
    Overdrive.dry_wet,
)
OVR_BANKS = (OVR_BANK1,)
OVR_BOBS = (OVR_BANK1,)
PDL_BANK1 = (
    Pedal.type,
    Pedal.drive,
    Pedal.output,
    Pedal.bass,
    Pedal.mid,
    Pedal.treble,
    Pedal.sub,
    Pedal.dry_wet,
)
PDL_BANK2 = (Pedal.mid_freq, '', '', '', '', '', '', '')
PDL_BANKS = (PDL_BANK1, PDL_BANK2)
PDL_BOBS = (PDL_BANK1,)
PDL_BANK_NAMES = ('General', 'Eq')
PHS_BANK1 = (
    Phaser.poles,
    Phaser.color,
    Phaser.dry_wet,
    Phaser.frequency,
    Phaser.env_modulation,
    Phaser.env_attack,
    Phaser.env_release,
    Phaser.feedback,
)
PHS_BANK2 = (
    Phaser.lfo_amount,
    Phaser.lfo_frequency,
    Phaser.lfo_phase,
    Phaser.lfo_sync,
    Phaser.lfo_offset,
    Phaser.lfo_sync_rate,
    Phaser.lfo_spin,
    Phaser.lfo_waveform,
)
PHS_BOB = (
    Phaser.frequency,
    Phaser.feedback,
    Phaser.poles,
    Phaser.env_modulation,
    Phaser.color,
    Phaser.lfo_amount,
    Phaser.lfo_frequency,
    Phaser.dry_wet,
)
PHS_BANKS = (PHS_BANK1, PHS_BANK2)
PHS_BOBS = (PHS_BOB,)
PHS_BNK_NAMES = ('Frequency Controls', 'LFO / S&H')
RDX_BANK1 = (
    Redux.bit_depth,
    Redux.sample_mode,
    Redux.sample_hard,
    Redux.sample_soft,
    Redux.bit_on,
    '',
    '',
    '',
)
RDX_BANKS = (RDX_BANK1,)
RDX_BOBS = (RDX_BANK1,)
RSN_BANK1 = (
    Resonator.frequency,
    Resonator.width,
    Resonator.output,
    Resonator.dry_wet,
    Resonator.decay,
    Resonator.i_note,
    Resonator.color,
    Resonator.i_gain,
)
RSN_BANK2 = (
    Resonator.ii_gain,
    Resonator.iii_gain,
    Resonator.iv_gain,
    Resonator.v_gain,
    Resonator.ii_pitch,
    Resonator.iii_pitch,
    Resonator.iv_pitch,
    Resonator.v_pitch,
)
RSN_BOB = (
    Resonator.decay,
    Resonator.i_note,
    Resonator.ii_pitch,
    Resonator.iii_pitch,
    Resonator.iv_pitch,
    Resonator.v_pitch,
    Resonator.output,
    Resonator.dry_wet,
)
RSN_BANKS = (RSN_BANK1, RSN_BANK2)
RSN_BOBS = (RSN_BOB,)
RSN_BNK_NAMES = ('General / Mode I', 'Modes II-IV')
RVB_BANK1 = (
    Reverb.input_freq,
    Reverb.input_width,
    Reverb.predelay,
    Reverb.er_spin_on,
    Reverb.er_spin_rate,
    Reverb.er_spin_amount,
    Reverb.er_shape,
    Reverb.decay_time,
)
RVB_BANK2 = (
    Reverb.diff_hi_freq,
    Reverb.diff_lo_freq,
    Reverb.chorus_rate,
    Reverb.diffusion,
    Reverb.hishelf_gain,
    Reverb.lowshelf_gain,
    Reverb.chorus_amount,
    Reverb.scale,
)
RVB_BANK3 = (
    Reverb.decay_time,
    Reverb.freeze_on,
    Reverb.room_size,
    Reverb.stereo_image,
    Reverb.reflect_level,
    Reverb.diffuse_level,
    Reverb.dry_wet,
    Reverb.density,
)
RVB_BOB = (
    Reverb.decay_time,
    Reverb.room_size,
    Reverb.predelay,
    Reverb.input_freq,
    Reverb.reflect_level,
    Reverb.diffuse_level,
    Reverb.stereo_image,
    Reverb.dry_wet,
)
RVB_BANKS = (RVB_BANK1, RVB_BANK2, RVB_BANK3)
RVB_BOBS = (RVB_BOB,)
RVB_BNK_NAMES = ('Reflections', 'Diffusion Network', 'Global')
SAT_BANK1 = (
    Saturator.drive,
    Saturator.color_amt_low,
    Saturator.color_freq,
    Saturator.color_width,
    Saturator.color_amt_hi,
    Saturator.output,
    Saturator.dry_wet,
    Saturator.type,
)
SAT_BANK2 = (
    Saturator.ws_drive,
    Saturator.ws_linearity,
    Saturator.ws_curve,
    Saturator.ws_damp,
    Saturator.ws_depth,
    Saturator.ws_period,
    Saturator.dry_wet,
    '',
)
SAT_BOB = (
    Saturator.drive,
    Saturator.type,
    Saturator.color_amt_low,
    Saturator.color_freq,
    Saturator.color_width,
    Saturator.color_amt_hi,
    Saturator.output,
    Saturator.dry_wet,
)
SAT_BANKS = (SAT_BANK1, SAT_BANK2)
SAT_BOBS = (SAT_BOB,)
SAT_BNK_NAMES = ('General Controls', 'Waveshaper Controls')
UTL_BANK1 = (
    StereoGain.left_inv,
    StereoGain.right_inv,
    StereoGain.channel_mode,
    StereoGain.stereo_width,
    StereoGain.mono,
    StereoGain.balance,
    StereoGain.output,
    StereoGain.mute,
)
UTL_BANK2 = (StereoGain.bass_mono, StereoGain.bass_freq, StereoGain.dc_filter, '', '', '', '', '')
UTL_BANKS = (UTL_BANK1, UTL_BANK2)
UTL_BOBS = (UTL_BANK1,)
UTL_BNK_NAMES = ('General Controls', 'Low Frequency')
VDS_BANK1 = (
    Vinyl.tracing_freq,
    Vinyl.tracing_width,
    Vinyl.tracing_drive,
    Vinyl.crackle_density,
    Vinyl.pinch_freq,
    Vinyl.pinch_width,
    Vinyl.pinch_drive,
    Vinyl.crackle_volume,
)
VDS_BANKS = (VDS_BANK1,)
VDS_BOBS = (VDS_BANK1,)
VOC_BANK1 = (
    Vocoder.formant_shift,
    Vocoder.attack_time,
    Vocoder.release_time,
    Vocoder.mono_stereo,
    Vocoder.output,
    Vocoder.gate_threshold,
    Vocoder.envelope_depth,
    Vocoder.dry_wet,
)
VOC_BANK2 = (
    Vocoder.filter_width,
    Vocoder.upper_filter_band,
    Vocoder.lower_filter_band,
    Vocoder.precise_retro,
    Vocoder.unvoiced_level,
    Vocoder.unvoiced_sensitivity,
    Vocoder.unvoiced_speed,
    Vocoder.enhance,
)
VOC_BANK3 = (
    Vocoder.noise_rate,
    Vocoder.noise_crackle,
    Vocoder.upper_pitch_detection,
    Vocoder.lower_pitch_detection,
    Vocoder.oscillator_pitch,
    Vocoder.oscillator_waveform,
    Vocoder.ext_in_gain,
    '',
)
VOC_BOB = (
    Vocoder.formant_shift,
    Vocoder.attack_time,
    Vocoder.release_time,
    Vocoder.unvoiced_level,
    Vocoder.gate_threshold,
    Vocoder.filter_width,
    Vocoder.envelope_depth,
    Vocoder.dry_wet,
)
VOC_BANKS = (VOC_BANK1, VOC_BANK2, VOC_BANK3)
VOC_BOBS = (VOC_BOB,)
VOC_BNK_NAMES = ('Global', 'Filters/Voicing', 'Carrier')
DEVICE_DICT = {
    'AudioEffectGroupDevice': RCK_BANKS,
    'MidiEffectGroupDevice': RCK_BANKS,
    'InstrumentGroupDevice': RCK_BANKS,
    'DrumGroupDevice': RCK_BANKS,
    'InstrumentImpulse': IMP_BANKS,
    'Operator': OPR_BANKS,
    'UltraAnalog': ALG_BANKS,
    'OriginalSimpler': SIM_BANKS,
    'MultiSampler': SAM_BANKS,
    'MidiArpeggiator': ARP_BANKS,
    'LoungeLizard': ELC_BANKS,
    'StringStudio': TNS_BANKS,
    'Collision': COL_BANKS,
    'MidiChord': CRD_BANKS,
    'MidiNoteLength': NTL_BANKS,
    'MidiPitcher': PIT_BANKS,
    'MidiRandom': RND_BANKS,
    'MidiScale': SCL_BANKS,
    'MidiVelocity': VEL_BANKS,
    'AutoFilter': AFL_BANKS,
    'AutoPan': APN_BANKS,
    'BeatRepeat': BRP_BANKS,
    'Chorus': CHR_BANKS,
    'Compressor2': CP3_BANKS,
    'Corpus': CRP_BANKS,
    'Eq8': EQ8_BANKS,
    'FilterEQ3': EQ3_BANKS,
    'Erosion': ERO_BANKS,
    'FilterDelay': FLD_BANKS,
    'Flanger': FLG_BANKS,
    'FrequencyShifter': FRS_BANKS,
    'GrainDelay': GRD_BANKS,
    'Looper': LPR_BANKS,
    'MultibandDynamics': MBD_BANKS,
    'Overdrive': OVR_BANKS,
    'Phaser': PHS_BANKS,
    'Redux': RDX_BANKS,
    'Saturator': SAT_BANKS,
    'Resonator': RSN_BANKS,
    'StereoGain': UTL_BANKS,
    'Tube': DTB_BANKS,
    'Reverb': RVB_BANKS,
    'Vinyl': VDS_BANKS,
    'Gate': GTE_BANKS,
    'Vocoder': VOC_BANKS,
    'Amp': AMP_BANKS,
    'Cabinet': CAB_BANKS,
    'GlueCompressor': GLU_BANKS,
    'Pedal': PDL_BANKS,
    'DrumBuss': DRB_BANKS,
    'Echo': ECH_BANKS,
    'InstrumentVector': WVT_BANKS,
}
DEVICE_BOB_DICT = {
    'AudioEffectGroupDevice': RCK_BOBS,
    'MidiEffectGroupDevice': RCK_BOBS,
    'InstrumentGroupDevice': RCK_BOBS,
    'DrumGroupDevice': RCK_BOBS,
    'InstrumentImpulse': IMP_BOBS,
    'Operator': OPR_BOBS,
    'UltraAnalog': ALG_BOBS,
    'OriginalSimpler': SIM_BOBS,
    'MultiSampler': SAM_BOBS,
    'MidiArpeggiator': ARP_BOBS,
    'LoungeLizard': ELC_BOBS,
    'StringStudio': TNS_BOBS,
    'Collision': COL_BOBS,
    'MidiChord': CRD_BOBS,
    'MidiNoteLength': NTL_BOBS,
    'MidiPitcher': PIT_BOBS,
    'MidiRandom': RND_BOBS,
    'MidiScale': SCL_BOBS,
    'MidiVelocity': VEL_BOBS,
    'AutoFilter': AFL_BOBS,
    'AutoPan': APN_BOBS,
    'BeatRepeat': BRP_BOBS,
    'Chorus': CHR_BOBS,
    'Compressor2': CP3_BOBS,
    'Corpus': CRP_BOBS,
    'Eq8': EQ8_BOBS,
    'FilterEQ3': EQ3_BOBS,
    'Erosion': ERO_BOBS,
    'FilterDelay': FLD_BOBS,
    'Flanger': FLG_BOBS,
    'FrequencyShifter': FRS_BOBS,
    'GrainDelay': GRD_BOBS,
    'Looper': LPR_BOBS,
    'MultibandDynamics': MBD_BOBS,
    'Overdrive': OVR_BOBS,
    'Phaser': PHS_BOBS,
    'Redux': RDX_BOBS,
    'Saturator': SAT_BOBS,
    'Resonator': RSN_BOBS,
    'StereoGain': UTL_BOBS,
    'Tube': DTB_BOBS,
    'Reverb': RVB_BOBS,
    'Vinyl': VDS_BOBS,
    'Gate': GTE_BOBS,
    'Vocoder': VOC_BOBS,
    'Amp': AMP_BOBS,
    'Cabinet': CAB_BOBS,
    'GlueCompressor': GLU_BOBS,
    'Pedal': PDL_BOBS,
    'DrumBuss': DRB_BOBS,
    'Echo': ECH_BOBS,
    'InstrumentVector': WVT_BOBS,
}
BANK_NAME_DICT = {
    'AudioEffectGroupDevice': RCK_BNK_NAMES,
    'MidiEffectGroupDevice': RCK_BNK_NAMES,
    'InstrumentGroupDevice': RCK_BNK_NAMES,
    'DrumGroupDevice': RCK_BNK_NAMES,
    'InstrumentImpulse': IMP_BNK_NAMES,
    'Operator': OPR_BNK_NAMES,
    'UltraAnalog': ALG_BNK_NAMES,
    'OriginalSimpler': SIM_BNK_NAMES,
    'MultiSampler': SAM_BNK_NAMES,
    'MidiArpeggiator': ARP_BNK_NAMES,
    'LoungeLizard': ELC_BNK_NAMES,
    'StringStudio': TNS_BNK_NAMES,
    'Collision': COL_BNK_NAMES,
    'MidiChord': CRD_BNK_NAMES,
    'BeatRepeat': BRP_BNK_NAMES,
    'Compressor2': CP3_BNK_NAMES,
    'Corpus': CRP_BNK_NAMES,
    'Eq8': EQ8_BNK_NAMES,
    'FilterDelay': FLD_BNK_NAMES,
    'Flanger': FLG_BNK_NAMES,
    'Gate': GTE_BNK_NAMES,
    'MultibandDynamics': MBD_BNK_NAMES,
    'Phaser': PHS_BNK_NAMES,
    'Saturator': SAT_BNK_NAMES,
    'Resonator': RSN_BNK_NAMES,
    'Reverb': RVB_BNK_NAMES,
    'Vocoder': VOC_BNK_NAMES,
    'Amp': AMP_BNK_NAMES,
    'GlueCompressor': GLU_BNK_NAMES,
    'AutoFilter': AFL_BNK_NAMES,
    'StereoGain': UTL_BNK_NAMES,
    'DrumBuss': DRB_BANK_NAMES,
    'Echo': ECH_BANK_NAMES,
    'Pedal': PDL_BANK_NAMES,
    'InstrumentVector': WVT_BANK_NAMES,
}
MAX_DEVICES = ('MxDeviceInstrument', 'MxDeviceAudioEffect', 'MxDeviceMidiEffect')


def device_parameters_to_map(device):
    return tuple(device.parameters[1:])


def parameter_bank_names(device, bank_name_dict=BANK_NAME_DICT):
    if device != None:
        if device.class_name in list(bank_name_dict.keys()):
            return bank_name_dict[device.class_name]
        else:
            banks = number_of_parameter_banks(device)

            def _default_bank_name(bank_index):
                return 'Bank ' + str(bank_index + 1)
            if device.class_name in MAX_DEVICES and banks != 0:
                def _is_ascii(c):
                    return ord(c) < 128

                def _bank_name(bank_index):
                    try:
                        name = device.get_bank_name(bank_index)
                    except:
                        name = None
                    if name:
                        return ''.join(filter(_is_ascii, name))
                    else:
                        return _default_bank_name(bank_index)
                return list(map(_bank_name, list(range(0, banks))))
            else:
                return list(map(_default_bank_name, list(range(0, banks))))
    else:
        return []


def parameter_banks(device, device_dict=DEVICE_DICT):
    if device != None:
        if device.class_name in list(device_dict.keys()):
            def names_to_params(bank):
                return list(map(partial(get_parameter_by_name, device), bank))
            return list(map(names_to_params, device_dict[device.class_name]))
        else:
            if device.class_name in MAX_DEVICES:
                try:
                    banks = device.get_bank_count()
                except:
                    banks = 0
                if banks != 0:
                    def _bank_parameters(bank_index):
                        try:
                            parameter_indices = device.get_bank_parameters(bank_index)
                        except:
                            parameter_indices = []
                        if len(parameter_indices) != 8:
                            return [None for i in range(0, 8)]
                        else:
                            return [device.parameters[i] if i != (-1) else None for i in parameter_indices]
                    return list(map(_bank_parameters, list(range(0, banks))))
            return group(device_parameters_to_map(device), 8)
    else:
        return []


def best_of_parameter_bank(device, device_bob_dict=DEVICE_BOB_DICT):
    if device and device.class_name in device_bob_dict:
        bobs = device_bob_dict[device.class_name]
        return list(map(partial(get_parameter_by_name, device), bobs[0]))
    else:
        if device.class_name in MAX_DEVICES:
            try:
                parameter_indices = device.get_bank_parameters((-1))
                return [device.parameters[i] if i != (-1) else None for i in parameter_indices]
            except:
                return []
        else:
            return device.parameters[1:9]


def number_of_parameter_banks(device, device_dict=DEVICE_DICT):
    if device != None:
        if device.class_name in list(device_dict.keys()):
            device_bank = device_dict[device.class_name]
            return len(device_bank)
        else:
            if device.class_name in MAX_DEVICES:
                try:
                    banks = device.get_bank_count()
                except:
                    banks = 0
                if banks != 0:
                    return banks
            param_count = len(device.parameters[1:])
            return old_div(param_count, 8) + (1 if param_count % 8 else 0)
    else:
        return 0


def get_parameter_by_name(device, name):
    for i in device.parameters:
        if i.original_name == name:
            return i
