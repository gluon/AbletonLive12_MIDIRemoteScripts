
from ableton.v3.base import clamp, listens
from ableton.v3.control_surface.components import TransportComponent as TransportComponentBase
from ableton.v3.control_surface.controls import SendValueInputControl
TEN_NS_PER_MINUTE = 6000000000.0
FW_MIN_BPM = 1.0
LIVE_MIN_BPM = 20.0
MAX_BPM = 999.0


def bpm_as_ten_ns_per_beat(bpm):
    return int(TEN_NS_PER_MINUTE / clamp(bpm, FW_MIN_BPM, MAX_BPM))


def ten_ns_per_beat_as_bpm(ten_ns_per_beat):
    min_beat_duration = bpm_as_ten_ns_per_beat(MAX_BPM)
    max_beat_duration = bpm_as_ten_ns_per_beat(FW_MIN_BPM)
    return TEN_NS_PER_MINUTE / clamp(ten_ns_per_beat, min_beat_duration, max_beat_duration)


def bpm_from_array(array):
    result = 0
    for i, v in enumerate(array):
        result |= v << 7 * i
    return ten_ns_per_beat_as_bpm(result)


def bpm_to_array(bpm):
    duration = bpm_as_ten_ns_per_beat(bpm)
    return tuple((duration >> i & 127 for i in range(0, 35, 7)))


class TransportComponent(TransportComponentBase):
    pass
    tempo_control = SendValueInputControl()

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.set_position_encoders_use_bar_increments(True)
        self.__on_tempo_changed.subject = self.song
        self._send_tempo_array(self.song.tempo)

    @tempo_control.value
    def tempo_control(self, value, _):
        new_tempo = bpm_from_array(value)
        if new_tempo < LIVE_MIN_BPM:
            self._send_tempo_array(LIVE_MIN_BPM)
        else:
            if new_tempo > MAX_BPM:
                self._send_tempo_array(MAX_BPM)
            else:
                self.song.tempo = new_tempo

    def _send_tempo_array(self, bpm):
        self.tempo_control.value = bpm_to_array(bpm)

    @listens('tempo')
    def __on_tempo_changed(self):
        self._send_tempo_array(self.song.tempo)
