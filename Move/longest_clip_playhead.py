
from ableton.v3.base import EventObject, listenable_property, listens, listens_group
from ableton.v3.live import get_bar_length, liveobj_changed, liveobj_valid, playing_clips


def is_valid_playhead_clip(clip):
    if not liveobj_valid(clip):
        return False
    else:
        if not clip.looping:
            return False
        else:
            if not (clip.length / get_bar_length()).is_integer():
                return False
            else:
                return True


class LongestClipPlayhead(EventObject):
    pass
    position = listenable_property.managed((-1.0))

    def __init__(self, song=None, *a, **k):
        super().__init__(*a, **k)
        self._all_playing_clips = []
        self._playhead_clip = None
        self.song = song
        self.register_slot(song, self._setup_listeners, 'tracks')
        self.register_slot(song, self._setup_playhead_clip, 'signature_numerator')
        self.register_slot(song, self._setup_playhead_clip, 'signature_denominator')
        self._setup_listeners()

    @property
    def clip(self):
        return self._playhead_clip

    def _setup_playhead_clip(self):
        candidate_clip = None
        for clip in self._all_playing_clips:
            if not is_valid_playhead_clip(clip):
                continue
            else:
                if not candidate_clip or clip.length > candidate_clip.length:
                    candidate_clip = clip
        if liveobj_changed(self._playhead_clip, candidate_clip):
            self.position = (-1.0)
            self._playhead_clip = candidate_clip
            self.__on_playing_position_changed.subject = self._playhead_clip

    def _setup_listeners(self):
        self._all_playing_clips = playing_clips(self.song.tracks)
        self.__on_looping_changed.replace_subjects(self._all_playing_clips)
        self.__on_loop_start_changed.replace_subjects(self._all_playing_clips)
        self.__on_loop_end_changed.replace_subjects(self._all_playing_clips)
        self.__on_playing_clips_changed.replace_subjects(self.song.tracks)
        self._setup_playhead_clip()

    @listens('playing_position')
    def __on_playing_position_changed(self):
        self.position = (self._playhead_clip.playing_position - self._playhead_clip.loop_start) / self._playhead_clip.length

    @listens_group('playing_slot_index')
    def __on_playing_clips_changed(self, _):
        self._setup_listeners()

    @listens_group('looping')
    def __on_looping_changed(self, _):
        self._setup_playhead_clip()

    @listens_group('loop_end')
    def __on_loop_end_changed(self, _):
        self._setup_playhead_clip()

    @listens_group('loop_start')
    def __on_loop_start_changed(self, _):
        self._setup_playhead_clip()
