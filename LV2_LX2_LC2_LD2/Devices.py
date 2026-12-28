import Live
from _Generic.device_parameters import AutoFilter, AutoPan, BeatRepeat, Chorus, Compressor2, Eq8, Erosion, FilterDelay, FilterEQ3, Flanger, Gate, GrainDelay, InstrumentImpulse, LoungeLizard, MidiArpeggiator, MidiChord, MidiNoteLength, MidiPitcher, MidiRandom, MidiScale, MidiVelocity, MultiSampler, Operator, OriginalSimpler, Phaser, ProxyAudioEffectDevice, ProxyInstrumentDevice, RackDevice, Redux, Resonator, Reverb, Saturator, StereoGain, StringStudio, Tube, UltraAnalog, Vinyl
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
RCK_BANKS = RCK_BANK1
RCK_BOBS = RCK_BANK1
RCK_BNK_NAMES = 'Macros'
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
IMP_BOBS = IMP_BOB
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
    Operator.a_coarse,
    Operator.osc_b_level,
    Operator.b_coarse,
    Operator.b_fine,
    Operator.filter_freq,
    Operator.filter_res,
    Operator.time,
    Operator.tone,
)
OPR_BANKS = (OPR_BANK1, OPR_BANK2, OPR_BANK3, OPR_BANK4, OPR_BANK5, OPR_BANK6, OPR_BANK7, OPR_BANK8)
OPR_BOBS = OPR_BOB
OPR_BNK_NAMES = (
    'Oscillator A', 'Oscillator B', 'Oscillator C', 'Oscillator D', 'LFO', 'Filter',
    'Pitch Modulation', 'Routing',
)
TEN_BOB = (
    StringStudio.exciter_type,
    StringStudio.exc_forcemassprot,
    StringStudio.string_decay,
    StringStudio.str_damping,
    StringStudio.vib_amount,
    StringStudio.filter_freq,
    StringStudio.filter_reso,
    StringStudio.volume,
)
TEN_BOBS = TEN_BOB
ANA_BOB = (
    UltraAnalog.f1_freq,
    UltraAnalog.f1_resonance,
    UltraAnalog.osc1_octave,
    UltraAnalog.vib_on_off,
    UltraAnalog.aeg1_attack,
    UltraAnalog.aeg1_rel,
    UltraAnalog.unison_on_off,
    UltraAnalog.volume,
)
ANA_BOBS = ANA_BOB
ELEC_BOB = (
    LoungeLizard.m_stiffness,
    LoungeLizard.m_force,
    LoungeLizard.noise_amount,
    LoungeLizard.f_tine_vol,
    LoungeLizard.f_tone_vol,
    LoungeLizard.f_release,
    LoungeLizard.damp_amount,
    LoungeLizard.volume,
)
ELEC_BOBS = ELEC_BOB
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
    OriginalSimpler.s_start,
    OriginalSimpler.s_loop_length,
    OriginalSimpler.s_length,
    OriginalSimpler.ve_attack,
    OriginalSimpler.ve_decay,
    OriginalSimpler.ve_release,
    OriginalSimpler.filter_freq,
    OriginalSimpler.filter_res,
)
SIM_BANKS = (SIM_BANK1, SIM_BANK2, SIM_BANK3, SIM_BANK4)
SIM_BOBS = SIM_BOB
SIM_BNK_NAMES = ('Amplitude', 'Filter', 'LFO', 'Pitch Modifiers')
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
    MultiSampler.ve_attack,
    MultiSampler.ve_decay,
    MultiSampler.ve_release,
    MultiSampler.filter_freq,
    MultiSampler.filter_res,
    MultiSampler.filter_morph,
    MultiSampler.o_volume,
    MultiSampler.o_coarse,
)
SAM_BANKS = (SAM_BANK1, SAM_BANK2, SAM_BANK3, SAM_BANK4, SAM_BANK5, SAM_BANK6, SAM_BANK7, SAM_BANK8)
SAM_BOBS = SAM_BOB
SAM_BNK_NAMES = (
    'Volume', 'Filter', 'Filter Envelope', 'LFO 1', 'LFO 2', 'LFO 3', 'Oscillator', 'Pitch',
)
EXTINST_BOB = (ProxyInstrumentDevice.input_gain, '', '', '', '', '', '', '')
EXTINST_BOBS = EXTINST_BOB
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
ARP_BOBS = ARP_BOB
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
CRD_BOBS = CRD_BOB
CRD_BNK_NAMES = ('Shift', 'Shift %')
NTL_BANK1 = (
    MidiNoteLength.trigger_source,
    MidiNoteLength.time_length,
    MidiNoteLength.synced_length,
    MidiNoteLength.gate,
    MidiNoteLength.decay_time,
    MidiNoteLength.release_velocity,
    MidiNoteLength.decay_key_scale,
    '',
)
NTL_BANKS = NTL_BANK1
NTL_BOBS = NTL_BANK1
PIT_BANK1 = (MidiPitcher.pitch, MidiPitcher.range, MidiPitcher.lowest, '', '', '', '', '')
PIT_BANKS = PIT_BANK1
PIT_BOBS = PIT_BANK1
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
RND_BANKS = RND_BANK1
RND_BOBS = RND_BANK1
SCL_BANK1 = (MidiScale.base, MidiScale.transpose, MidiScale.range, MidiScale.lowest, '', '', '', '')
SCL_BANKS = SCL_BANK1
SCL_BOBS = SCL_BANK1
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
VEL_BANKS = VEL_BANK1
VEL_BOBS = VEL_BANK1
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
AFL_BANKS = AFL_BANK1
AFL_BOBS = AFL_BANK1
APN_BANK1 = (
    AutoPan.amount,
    AutoPan.frequency,
    AutoPan.phase,
    AutoPan.shape,
    AutoPan.waveform,
    AutoPan.sync_rate,
    AutoPan.offset,
    AutoPan.width_random,
)
APN_BANKS = APN_BANK1
APN_BOBS = APN_BANK1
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
    BeatRepeat.interval,
    BeatRepeat.offset,
    BeatRepeat.gate,
    BeatRepeat.chance,
    BeatRepeat.grid,
    BeatRepeat.variation,
    BeatRepeat.pitch,
    BeatRepeat.filter_freq,
)
BRP_BANKS = (BRP_BANK1, BRP_BANK2)
BRP_BOBS = BRP_BOB
BRP_BNK_NAMES = ('Repeat Rate', 'Gate/Pitch')
CHR_BANK1 = (
    Chorus.delay_1_time,
    Chorus.delay_2_time,
    Chorus.lfo_amount,
    Chorus.dry_wet,
    Chorus.delay_1_hipass,
    Chorus.delay_2_mode,
    Chorus.lfo_rate,
    Chorus.feedback,
)
CHR_BANKS = CHR_BANK1
CHR_BOBS = CHR_BANK1
CP2_BANK1 = (
    Compressor2.threshold,
    Compressor2.ratio,
    Compressor2.attack,
    Compressor2.release,
    Compressor2.s_c_gain,
    Compressor2.s_c_mix,
    Compressor2.s_c_eq_freq,
    Compressor2.output,
)
CP2_BANKS = CP2_BANK1
CP2_BOBS = CP2_BANK1
DTB_BANK1 = (
    Tube.drive,
    Tube.bias,
    Tube.tone,
    Tube.envelope,
    Tube.attack,
    Tube.release,
    Tube.dry_wet,
    Tube.output,
)
DTB_BANKS = DTB_BANK1
DTB_BOBS = DTB_BANK1
EQ8_BOB = (
    Eq8._3_frequency_a,
    Eq8._3_gain_a,
    Eq8._4_frequency_a,
    Eq8._4_gain_a,
    Eq8._5_frequency_a,
    Eq8._5_gain_a,
    Eq8._6_frequency_a,
    Eq8._6_gain_a,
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
EQ8_BANK6 = (Eq8.output, Eq8.scale, '', '', '', '', '', '')
EQ8_BANK7 = (
    Eq8._1_gain_a,
    Eq8._1_frequency_a,
    Eq8._1_q_a,
    Eq8._2_gain_a,
    Eq8._2_frequency_a,
    Eq8._2_q_a,
    Eq8._3_gain_a,
    Eq8._3_frequency_a,
)
EQ8_BANKS = (EQ8_BANK1, EQ8_BANK2, EQ8_BANK3, EQ8_BANK4, EQ8_BANK5, EQ8_BANK6, EQ8_BANK7)
EQ8_BOBS = EQ8_BOB
EQ8_BNK_NAMES = (
    'Band On/Off', 'Frequency', 'Gain', 'Resonance', 'Filter Type', 'General', 'EQs 1-3',
)
EQ3_BANK1 = (
    FilterEQ3.gainlo,
    FilterEQ3.gainmid,
    FilterEQ3.gainhi,
    '',
    FilterEQ3.freqlo,
    FilterEQ3.freqhi,
    FilterEQ3.slope,
    '',
)
EQ3_BANKS = EQ3_BANK1
EQ3_BOBS = EQ3_BANK1
ERO_BANK1 = (Erosion.frequency, Erosion.width, Erosion.amount, Erosion.mode, '', '', '', '')
ERO_BANKS = ERO_BANK1
ERO_BOBS = ERO_BANK1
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
    FilterDelay._1_filter_freq,
    FilterDelay._1_beat_delay,
    FilterDelay._1_feedback,
    FilterDelay._1_volume,
    FilterDelay._3_filter_freq,
    FilterDelay._3_beat_delay,
    FilterDelay._3_feedback,
    FilterDelay._3_volume,
)
FLD_BANKS = (FLD_BANK1, FLD_BANK2, FLD_BANK3)
FLD_BOBS = FLD_BOB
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
    Flanger.feedback,
    Flanger.lfo_amount,
    Flanger.frequency,
    Flanger.sync_rate,
    Flanger.env_modulation,
    Flanger.dry_wet,
)
FLG_BANKS = (FLG_BANK1, FLG_BANK2)
FLG_BOBS = FLG_BOB
FLG_BNK_NAMES = ('Frequency Controls', 'LFO / S&H')
GRD_BANK1 = (
    GrainDelay.spray,
    GrainDelay.frequency,
    GrainDelay.pitch,
    GrainDelay.random,
    GrainDelay.feedback,
    GrainDelay.drywet,
    GrainDelay.beat_swing,
    GrainDelay.time_delay,
)
GRD_BANKS = GRD_BANK1
GRD_BOBS = GRD_BANK1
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
    Phaser.poles,
    Phaser.color,
    Phaser.frequency,
    Phaser.feedback,
    Phaser.lfo_amount,
    Phaser.lfo_frequency,
    Phaser.env_modulation,
    Phaser.dry_wet,
)
PHS_BANKS = (PHS_BANK1, PHS_BANK2)
PHS_BOBS = PHS_BOB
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
RDX_BANKS = RDX_BANK1
RDX_BOBS = RDX_BANK1
EXTEFFECT_BOB = (
    ProxyAudioEffectDevice.dry_wet,
    ProxyAudioEffectDevice.output_gain,
    ProxyAudioEffectDevice.input_gain,
    '',
    '',
    '',
    '',
    '',
)
EXTEFFECT_BOBS = EXTEFFECT_BOB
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
    Saturator.color_amt_low,
    Saturator.color_freq,
    Saturator.color_amt_hi,
    Saturator.ws_curve,
    Saturator.ws_depth,
    Saturator.ws_period,
    Saturator.ws_damp,
)
SAT_BANKS = (SAT_BANK1, SAT_BANK2)
SAT_BOBS = SAT_BOB
SAT_BNK_NAMES = ('General Controls', 'Waveshaper Controls')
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
RSN_BOBS = RSN_BOB
RSN_BNK_NAMES = ('General / Mode I', 'Modes II-IV')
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
UTL_BANK_NAMES = ('General Controls', 'Low Frequency')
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
    Reverb.chorus_amount,
    Reverb.input_freq,
    Reverb.diff_hi_freq,
    Reverb.hishelf_gain,
    Reverb.stereo_image,
    Reverb.dry_wet,
)
RVB_BANKS = (RVB_BANK1, RVB_BANK2, RVB_BANK3)
RVB_BOBS = RVB_BOB
RVB_BNK_NAMES = ('Reflections', 'Diffusion Network', 'Global')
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
VDS_BANKS = VDS_BANK1
VDS_BOBS = VDS_BANK1
GTE_BANK1 = (Gate.threshold, Gate.floor, '', '', Gate.attack, Gate.hold, Gate.release, '')
GTE_BANKS = GTE_BANK1
GTE_BOBS = GTE_BANK1
DEVICE_DICT = {
    'AudioEffectGroupDevice': RCK_BANKS,
    'MidiEffectGroupDevice': RCK_BANKS,
    'DrumGroupDevice': RCK_BANKS,
    'InstrumentGroupDevice': RCK_BANKS,
    'InstrumentImpulse': IMP_BANKS,
    'Operator': OPR_BANKS,
    'OriginalSimpler': SIM_BANKS,
    'MultiSampler': SAM_BANKS,
    'MidiArpeggiator': ARP_BANKS,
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
    'Compressor2': CP2_BANKS,
    'Tube': DTB_BANKS,
    'Eq8': EQ8_BANKS,
    'FilterEQ3': EQ3_BANKS,
    'Erosion': ERO_BANKS,
    'FilterDelay': FLD_BANKS,
    'Flanger': FLG_BANKS,
    'GrainDelay': GRD_BANKS,
    'Phaser': PHS_BANKS,
    'Redux': RDX_BANKS,
    'Saturator': SAT_BANKS,
    'Resonator': RSN_BANKS,
    'StereoGain': UTL_BANKS,
    'Tube': DTB_BANKS,
    'Reverb': RVB_BANKS,
    'Vinyl': VDS_BANKS,
    'Gate': GTE_BANKS,
}
DEVICE_BOB_DICT = {
    'AudioEffectGroupDevice': RCK_BOBS,
    'MidiEffectGroupDevice': RCK_BOBS,
    'InstrumentGroupDevice': RCK_BOBS,
    'DrumGroupDevice': RCK_BOBS,
    'InstrumentImpulse': IMP_BOBS,
    'Operator': OPR_BOBS,
    'OriginalSimpler': SIM_BOBS,
    'MultiSampler': SAM_BOBS,
    'UltraAnalog': ANA_BOBS,
    'StringStudio': TEN_BOBS,
    'LoungeLizard': ELEC_BOBS,
    'ProxyInstrumentDevice': EXTINST_BOBS,
    'MidiArpeggiator': ARP_BOBS,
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
    'Compressor2': CP2_BOBS,
    'Tube': DTB_BOBS,
    'Eq8': EQ8_BOBS,
    'FilterEQ3': EQ3_BOBS,
    'Erosion': ERO_BOBS,
    'FilterDelay': FLD_BOBS,
    'Flanger': FLG_BOBS,
    'GrainDelay': GRD_BOBS,
    'Phaser': PHS_BOBS,
    'Redux': RDX_BOBS,
    'Saturator': SAT_BOBS,
    'ProxyAudioEffectDevice': EXTEFFECT_BOBS,
    'Resonator': RSN_BOBS,
    'StereoGain': UTL_BOBS,
    'Tube': DTB_BOBS,
    'Reverb': RVB_BOBS,
    'Vinyl': VDS_BOBS,
    'Gate': GTE_BOBS,
}
BANK_NAME_DICT = {
    'AudioEffectGroupDevice': RCK_BNK_NAMES,
    'MidiEffectGroupDevice': RCK_BNK_NAMES,
    'InstrumentGroupDevice': RCK_BNK_NAMES,
    'DrumGroupDevice': RCK_BNK_NAMES,
    'InstrumentImpulse': IMP_BNK_NAMES,
    'Operator': OPR_BNK_NAMES,
    'OriginalSimpler': SIM_BNK_NAMES,
    'MultiSampler': SAM_BNK_NAMES,
    'MidiArpeggiator': ARP_BNK_NAMES,
    'MidiChord': CRD_BNK_NAMES,
    'BeatRepeat': BRP_BNK_NAMES,
    'Eq8': EQ8_BNK_NAMES,
    'FilterDelay': FLD_BNK_NAMES,
    'Flanger': FLG_BNK_NAMES,
    'Phaser': PHS_BNK_NAMES,
    'Saturator': SAT_BNK_NAMES,
    'Resonator': RSN_BNK_NAMES,
    'Reverb': RVB_BNK_NAMES,
    'StereoGain': UTL_BANK_NAMES,
}
DEVICE_DICT = {
    'AudioEffectGroupDevice': RCK_BANKS,
    'MidiEffectGroupDevice': RCK_BANKS,
    'InstrumentGroupDevice': RCK_BANKS,
    'InstrumentImpulse': IMP_BANKS,
    'Operator': OPR_BANKS,
    'OriginalSimpler': SIM_BANKS,
    'MultiSampler': SAM_BANKS,
    'MidiArpeggiator': ARP_BANKS,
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
    'Compressor2': CP2_BANKS,
    'Tube': DTB_BANKS,
    'Eq8': EQ8_BANKS,
    'FilterEQ3': EQ3_BANKS,
    'Erosion': ERO_BANKS,
    'FilterDelay': FLD_BANKS,
    'Flanger': FLG_BANKS,
    'GrainDelay': GRD_BANKS,
    'Phaser': PHS_BANKS,
    'Redux': RDX_BANKS,
    'Saturator': SAT_BANKS,
    'Resonator': RSN_BANKS,
    'StereoGain': UTL_BANKS,
    'Tube': DTB_BANKS,
    'Reverb': RVB_BANKS,
    'Vinyl': VDS_BANKS,
    'Gate': GTE_BANKS,
}
FIVETOSIX_DICT = {
    'Auto Filter': 'AutoFilter',
    'Auto Pan': 'AutoPan',
    'Beat Repeat': 'BeatRepeat',
    'Chorus': 'Chorus',
    'Compressor I': 'Compressor',
    'Compressor II': 'Compressor2',
    'EQ Four': 'Eq8',
    'EQ Three': 'FilterEQ3',
    'Erosion': 'Erosion',
    'Filter Delay': 'FilterDelay',
    'Flanger': 'Flanger',
    'Gate': 'Gate',
    'Grain Delay': 'GrainDelay',
    'Phaser': 'Phaser',
    'Redux': 'Redux',
    'Resonators': 'Resonator',
    'Reverb': 'Reverb',
    'Saturator': 'Saturator',
    'Utility': 'StereoGain',
    'Vinyl Distortion': 'Vinyl',
    'Arpeggiator': 'MidiArpeggiator',
    'Chord': 'MidiChord',
    'Pitch': 'MidiPitcher',
    'Random': 'MidiRandom',
    'Scale': 'MidiScale',
    'Velocity': 'MidiVelocity',
    'Simpler': 'OriginalSimpler',
    'Impulse': 'InstrumentImpulse',
    'Operator': 'Operator',
}
INVERT_QUANT_PARAM = {
    'FilterDelay.1 Beat Delay': 1,
    'FilterDelay.2 Beat Delay': 1,
    'FilterDelay.3 Beat Delay': 1,
}
