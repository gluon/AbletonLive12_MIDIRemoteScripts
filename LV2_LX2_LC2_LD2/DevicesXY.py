
import Live
from _Generic.device_parameters import AutoFilter, BeatRepeat, Chorus, Erosion, FilterDelay, Flanger, GrainDelay, Phaser, Reverb, Vinyl
XY_DEVICE_DICT = {
    'AutoFilter': [
        [
            AutoFilter.frequency,
            AutoFilter.resonance]],
    'BeatRepeat': [
        [
            BeatRepeat.filter_freq,
            BeatRepeat.filter_width]],
    'Chorus': [
        [
            Chorus.lfo_rate,
            Chorus.lfo_amount]],
    'Erosion': [
        [
            Erosion.frequency,
            Erosion.width]],
    'FilterDelay': [
        [
            FilterDelay._2_filter_freq,
            FilterDelay._2_filter_width]],
    'Flanger': [
        [
            Flanger.delay_time,
            Flanger.feedback]],
    'GrainDelay': [
        [
            GrainDelay.pitch,
            GrainDelay.frequency]],
    'Phaser': [
        [
            Phaser.frequency,
            Phaser.feedback]],
    'Reverb': [
        [
            Reverb.input_freq,
            Reverb.input_width],
        [
            Reverb.er_spin_rate,
            Reverb.er_spin_amount]],
    'Vinyl': [
        [
            Vinyl.tracing_freq,
            Vinyl.tracing_drive],
        [
            Vinyl.pinch_freq,
            Vinyl.pinch_drive]] }
