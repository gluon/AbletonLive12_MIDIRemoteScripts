
from dataclasses import dataclass
from enum import IntEnum
from itertools import zip_longest
from typing import List, Optional
from ableton.v3.base import as_ascii, flatten
from ableton.v3.control_surface.display import DisplaySpecification, view
from ableton.v3.control_surface.elements import adjust_string
from ableton.v3.live import display_name, is_parameter_bipolar, is_track_armed, liveobj_valid, song


class TrackType(IntEnum):
    pass
    none = 0
    default = 1
    master = 6


@dataclass
class TrackDetail:
    track_type: TrackType = TrackType.none
    selected: int = 0
    muted: int = 0
    soloed: int = 0
    muted_via_solo: int = 0
    armed: int = 0
    left_meter: int = 0
    right_meter: int = 0
    name: str = ''
    volume: str = ''
    pan: str = ''
    color: str = ''

    def set_track(self, track, is_selected, is_master):
        self.track_type = TrackType.master if is_master else TrackType.default
        self.name = track.name
        self.selected = int(is_selected)
        self.volume = str(track.mixer_device.volume)
        self.pan = str(track.mixer_device.panning)
        self.color = '#{:06X}'.format(track.color)
        if track.has_audio_output:
            self.left_meter = int(track.output_meter_left * 127)
            self.right_meter = int(track.output_meter_right * 127)
        if not is_master:
            self.muted = int(track.mute)
            self.soloed = int(track.solo)
            self.muted_via_solo = int(track.muted_via_solo)
            self.armed = int(is_track_armed(track))


class ParameterType(IntEnum):
    pass
    unipolar = 0
    bipolar = 1
    toggle = 2
    quantized = 3


@dataclass
class ParameterDetail:
    parameter_type: ParameterType = ParameterType.unipolar
    name: str = ''
    value: str = ''

    @classmethod
    def make_detail(cls, parameter):
        if not liveobj_valid(parameter):
            return cls()
        else:
            parameter_type = ParameterType.unipolar
            if is_parameter_bipolar(parameter):
                parameter_type = ParameterType.bipolar
            else:
                if parameter.is_quantized:
                    parameter_type = ParameterType.toggle if parameter.max - parameter.min == 1.0 else ParameterType.quantized
            return cls(parameter_type=parameter_type, name=display_name(parameter), value=str(parameter))


@dataclass
class Content:
    track_details: List[TrackDetail]
    device_parameter_details: List[ParameterDetail]


def create_root_view() -> view.View[Optional[Content]]:
    @view.View
    def main_view(state) -> Optional[Content]:
        track_details = [TrackDetail() for _ in range(8)]
        tracks = state.session_ring.tracks
        live_set = song()
        for detail, track in zip_longest(track_details, tracks):
            if liveobj_valid(track):
                detail.set_track(track, track == live_set.view.selected_track, track == live_set.master_track)
        return Content(track_details=track_details, device_parameter_details=[ParameterDetail.make_detail(e.mapped_object) for e in state.elements.device_encoders])
    return main_view


def protocol(elements):
    def default_text_format(text):
        return tuple(as_ascii(text))

    def volume_format(text):
        if 'dB' in text:
            text = '{} dB'.format(round(float(text.replace(' dB', '')), 1))
        return default_text_format(text)

    def name_format(text, length=30):
        return default_text_format(adjust_string(text, length=length).strip())

    def display(content: Content):
        if content:
            for i, detail in enumerate(content.track_details):
                elements.track_type_displays[i].send_value(detail.track_type)
                elements.track_select_displays[i].send_value(detail.selected)
                elements.track_mute_displays[i].send_value(detail.muted)
                elements.track_solo_displays[i].send_value(detail.soloed)
                elements.track_mute_via_solo_displays[i].send_value(detail.muted_via_solo)
                elements.track_arm_displays[i].send_value(detail.armed)
                elements.track_name_displays[i].send_value(name_format(detail.name))
                elements.track_volume_displays[i].send_value(volume_format(detail.volume))
                elements.track_pan_displays[i].send_value(default_text_format(detail.pan))
                elements.track_color_displays[i].send_value(default_text_format(detail.color))
            elements.track_meter_display.send_value(tuple(flatten([[d.left_meter, d.right_meter] for d in content.track_details])))
            for i, detail in enumerate(content.device_parameter_details):
                elements.device_parameter_name_displays[i].send_value(default_text_format(detail.name), detail.parameter_type)
                elements.device_parameter_value_displays[i].send_value(default_text_format(detail.value))
    return display
display_specification = DisplaySpecification(create_root_view=create_root_view, protocol=protocol)
