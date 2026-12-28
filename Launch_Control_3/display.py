
from dataclasses import dataclass
from typing import Optional, Tuple
from ableton.v3.base import flatten
from ableton.v3.control_surface.display import DefaultNotifications, DisplaySpecification, view
from ableton.v3.live import display_name, find_parent_track, liveobj_name, liveobj_valid
from Launch_Control_XL_3.display import Config, DisplayText, TargetContent


def make_encoder_mode_text(mode_name):
    return 'Controlling:\n{}\n- Volume -'.format(mode_name)


@dataclass
class DisplayContent:
    pass
    static: Optional[TargetContent] = None
    temp: Optional[TargetContent] = None
    encoders: Tuple[Optional[Tuple[TargetContent, TargetContent]], ...] = ()

    @classmethod
    def with_parameters(cls, state, **k):
        def parameter_header(element):
            if state.encoder_modes.selected_mode == 'daw_mixer' and liveobj_valid(element.mapped_object.canonical_parent):
                return liveobj_name(find_parent_track(element.mapped_object))
            else:
                return liveobj_name(state.target_track.target_track)

        def parameter_content(elements):
            return tuple((TargetContent(config=Config.three_line, lines=(parameter_header(element), display_name(element.mapped_object), str(element.mapped_object)) if liveobj_valid(element.mapped_object) else ('-', '-', '-')) for _, element in enumerate(elements)))
        return cls(encoders=parameter_content(list(flatten(state.elements.encoders))), **k)


class Notifications(DefaultNotifications):
    generic = DefaultNotifications.DefaultText()
    identify = DefaultNotifications.TransformDefaultText(lambda x: '\n{}'.format(x.replace('Connected', '')))

    class Device(DefaultNotifications.Device):
        bank = DefaultNotifications.DefaultText()

    class Modes(DefaultNotifications.Modes):
        select = lambda _, mode_name: 'mode:{}'.format(mode_name)


def render_mode_notification(state, mode):
    if mode in ['solo', 'arm', 'mute', 'track_select']:
        return DisplayContent(temp=TargetContent(lines=('Button Function', mode.replace('_', ' ').title())))
    else:
        if mode in ['pan', 'sends']:
            mode_name = 'Pan' if mode == 'pan' else state.send_index_control.send_name
            return DisplayContent(temp=TargetContent(config=Config.three_line, lines=tuple(make_encoder_mode_text(mode_name).split('\n'))))


def render_notification(state, notification_text):
    if notification_text.startswith('mode:'):
        return render_mode_notification(state, notification_text.replace('mode:', ''))
    else:
        if '\n' in notification_text:
            lines = tuple(notification_text.split('\n'))
            return DisplayContent(temp=TargetContent(config=Config.three_line if len(lines) == 3 else Config.two_line, lines=lines))
        else:
            return None


def create_root_view() -> view.View[Optional[DisplayContent]]:
    @view.View
    def main_view(state) -> Optional[DisplayContent]:
        return DisplayContent.with_parameters(state, static=TargetContent(config=Config.three_line, lines=(state.session_navigation.track_range_string, liveobj_name(state.target_track.target_track), liveobj_name(state.device.device) or '-')))
    return view.CompoundView(view.DisconnectedView(), view.NotificationView(render_notification, duration=0.1, supports_new_line=True), main_view)


def protocol(elements):
    def display(content: DisplayContent):
        if content:
            display_content('static', content.static, show_immediately=True)
            display_content('temp', content.temp, show_immediately=True)
            for i, encoder in enumerate(content.encoders):
                display_content('encoder_{}'.format(i), encoder)

    def display_content(name, content: TargetContent, show_immediately=False):
        if content and content.lines:
                command = getattr(elements, '{}_display_command'.format(name))
                command.send_data(content.config, tuple((DisplayText(line).as_ascii() for line in content.lines)), show_immediately=show_immediately, trigger=content.trigger)
    return display
display_specification = DisplaySpecification(create_root_view=create_root_view, protocol=protocol, notifications=Notifications)
