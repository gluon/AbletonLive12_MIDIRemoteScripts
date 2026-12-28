
from sys import maxsize
from ableton.v3.base import depends
from ableton.v3.control_surface import RelativeInternalParameter
from ableton.v3.control_surface.components.bar_based_sequence import NoteEditorComponent as NoteEditorComponentBase
from ableton.v3.control_surface.components.note_editor import get_notes
from ableton.v3.live import liveobj_valid
from .audio_clip import is_audio_clip
from .step_color_manager import StepColorManager
DEFAULT_STEP_COUNT = 16


class NoteEditorComponent(NoteEditorComponentBase):
    pass

    @depends(volume_parameters=None)
    def __init__(self, volume_parameters=None, *a, **k):
        super().__init__(*a, **k)
        self._step_start_times = []
        self._step_color_manager = self.register_disconnectable(StepColorManager(update_method=self._update_editor_matrix))
        self._step_color_manager.set_clip(self._clip)
        self._volume_parameters = volume_parameters
        self._velocity_offset_parameter = self.register_disconnectable(RelativeInternalParameter(name='Velocity', display_value_conversion=lambda _: self.get_velocity_range_string()))
        self.register_slot(self._velocity_offset_parameter, lambda x: self.set_velocity_offset(x * 50), 'delta')

    @property
    def step_color_manager(self):
        return self._step_color_manager

    @property
    def step_start_times(self):
        return self._step_start_times

    def get_durations_from_step(self, step):
        notes = self._time_step(step[0]).filter_notes(self._clip_notes)
        return [note.duration for note in notes]

    def get_duration_range_string(self):
        return self._get_property_range_string('duration', lambda value_range: (v / self.step_length for v in value_range), str_fmt='{:.1f}'.format)

    def show_duration_of_active_steps(self):
        colors = {}
        step_length = self.step_length
        visible_steps = list(self._visible_steps().keys())

        def set_step_color(step_index, color):
            if step_index in range(len(visible_steps)):
                colors[visible_steps[step_index]] = color
        for step, step_obj in zip(self.active_steps, self._active_steps):
            durations = self.get_durations_from_step(step)
            if not durations:
                continue
            else:
                num_steps = max(durations) / step_length
                step_index = step_obj.y * 4 + step_obj.x
                colors[step_index] = 'NoteEditor.StepTied' if num_steps > 1 else 'NoteEditor.StepPartiallyTied'
                visible_step_index = visible_steps.index(step_index)
                for i in range(int(num_steps - 1)):
                    set_step_color(visible_step_index + 1 + i, 'NoteEditor.StepTied')
                if num_steps > 1 and num_steps % 1.0:
                        set_step_color(visible_step_index + int(num_steps), 'NoteEditor.StepPartiallyTied')
        self._step_color_manager.show_colors(colors)

    def set_clip(self, clip):
        if is_audio_clip(clip):
            clip.get_notes_extended = lambda **_: []
        super().set_clip(clip)
        if hasattr(self, '_step_color_manager'):
            self._step_color_manager.set_clip(self._clip)

    def notify_clip_notes(self):
        if liveobj_valid(self._clip) and self._pitches:
                notes = get_notes(self._clip, self._pitches, 0.0, maxsize, self._pitch_provider.is_polyphonic)
                self._step_start_times = sorted(list({n.start_time for n in notes}))
        super().notify_clip_notes()

    def _on_pad_pressed(self, pad):
        if is_audio_clip(self._clip):
            return
        else:
            super()._on_pad_pressed(pad)
            self._volume_parameters.add_parameter(pad, self._velocity_offset_parameter)

    def _on_pad_released(self, pad, *a, **k):
        if is_audio_clip(self._clip):
            return
        else:
            super()._on_pad_released(pad, *a, **k)
            self._volume_parameters.remove_parameter(pad, force=True)

    def _adjust_duration_of_last_held_step_notes(self, destination_step):
        result = super()._adjust_duration_of_last_held_step_notes(destination_step)
        if result:
            self.show_duration_of_active_steps()
            self._step_color_manager.revert_colors()
        return result

    @staticmethod
    def _modify_duration(time_step, duration_offset, note):
        note.duration = max(time_step.length * 0.1, note.duration + duration_offset)

    def _get_alternate_color_for_step(self, index, visible_steps):
        return self._step_color_manager.get_color_for_step(index, visible_steps)
