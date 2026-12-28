
from dataclasses import dataclass
from typing import Optional, Tuple
from ableton.v3.control_surface.display import DisplaySpecification, view
from ableton.v3.live import liveobj_name, song


def volume_format(parameter):
    p_str = str(parameter)
    if 'dB' in p_str:
        return str(round(float(p_str.replace(' dB', '')), 1))
    else:
        return p_str


def pan_format(parameter):
    p_str = str(parameter)
    return '{} {}'.format(p_str[:(-1)], p_str[(-1)]) if p_str[(-1)] in 'LR' else p_str


@dataclass
class TrackDetail:
    name: str
    volume: str
    pan: str
    send_a: str = ''
    send_b: str = ''

    @classmethod
    def make_detail(cls, track):
        num_sends = 0 if track == song().master_track else len(track.mixer_device.sends)
        return cls(name=liveobj_name(track), volume=volume_format(track.mixer_device.volume), pan=pan_format(track.mixer_device.panning), send_a=volume_format(track.mixer_device.sends[0]) if num_sends else '', send_b=volume_format(track.mixer_device.sends[1]) if num_sends > 1 else '')


@dataclass
class Content:
    track_detail: TrackDetail
    device_name: str
    device_parameters: Tuple[Tuple[str, str], ...]
    tempo: str


def create_root_view() -> view.View[Optional[Content]]:
    @view.View
    def main_view(state) -> Optional[Content]:
        return Content(track_detail=TrackDetail.make_detail(state.target_track.target_track), device_name=liveobj_name(state.device.device) or '', device_parameters=tuple(((encoder.parameter_name or '', encoder.parameter_value) for encoder in state.elements.device_encoders)), tempo='{} bpm'.format(int(song().tempo)))
    return view.CompoundView(view.DisconnectedView(), main_view)


def protocol(elements):
    def display(content: Content):
        if content:
            if content.tempo:
                elements.tempo_display.display_message(content.tempo)
            if content.track_detail:
                elements.track_name_display.display_message(content.track_detail.name)
                elements.track_volume_display.display_message(content.track_detail.volume)
                elements.track_pan_display.display_message(content.track_detail.pan)
                elements.track_send_a_display.display_message(content.track_detail.send_a)
                elements.track_send_b_display.display_message(content.track_detail.send_b)
            if content.device_name is not None:
                elements.device_name_display.display_message(content.device_name)
            display_device_parameters(content.device_parameters)

    def display_device_parameters(device_parameters):
        def get_element(header, index):
            return getattr(elements, 'device_parameter_{}_display_{}'.format(header, index))
        if device_parameters:
            for i, p in enumerate(device_parameters):
                get_element('name', i).display_message(p[0])
                get_element('value', i).display_message(p[1])
    return display
display_specification = DisplaySpecification(create_root_view=create_root_view, protocol=protocol)
