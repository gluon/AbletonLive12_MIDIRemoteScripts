
from functools import partial
from ableton.v3.base import listens
from ableton.v3.control_surface import ControlSurface, ControlSurfaceSpecification, create_skin
from ableton.v3.control_surface.capabilities import AUTO_LOAD_KEY, CONTROLLER_ID_KEY, NOTES_CC, PORTS_KEY, SCRIPT, SYNC, controller_id, inport, outport
from ableton.v3.control_surface.components import DEFAULT_DRUM_TRANSLATION_CHANNEL, MixerComponent
from . import midi
from .colors import Rgb
from .display import display_specification
from .display_status import DisplayStatusComponent
from .elements import CONTINUOUS_PARAMETER_SENSITIVITY, Elements
from .legacy import LegacyComponent
from .mappings import create_mappings
from .session import SessionComponent
from .skin import Skin


def get_capabilities():
    return {CONTROLLER_ID_KEY: controller_id(vendor_id=2536, product_ids=[93], model_name=['MPK mini IV']), PORTS_KEY: [inport(props=[]), inport(props=[SCRIPT, NOTES_CC]), outport(props=[]), outport(props=[SCRIPT, NOTES_CC, SYNC])], AUTO_LOAD_KEY: True}


def create_instance(c_instance):
    return MPK_mini_IV(specification=create_mpk_specification(), c_instance=c_instance)


def create_mpk_specification(elements=Elements, mappings_fn=create_mappings, product_id=93, additional_components=None):
    make_message = midi.make_message_factory(product_id)
    component_map = {'Display_Status': DisplayStatusComponent, 'Legacy': LegacyComponent, 'Mixer_2': MixerComponent, 'Session_2': SessionComponent}
    if additional_components:
        component_map.update(additional_components)
    return ControlSurfaceSpecification(make_message=make_message, elements_type=partial(elements, make_message=make_message), control_surface_skin=create_skin(skin=Skin, colors=Rgb), identity_response_id_bytes=(71, product_id, 0, 25), hello_messages=(make_message(midi.MAIN_MODE_MESSAGE_ID),), goodbye_messages=(make_message(midi.PADS_TO_PORT_1_MESSAGE_ID, 0),), create_mappings_function=mappings_fn, display_specification=display_specification, num_tracks=4, num_scenes=4, link_session_ring_to_track_selection=True, link_session_ring_to_scene_selection=True, include_auto_arming=True, continuous_parameter_sensitivity=CONTINUOUS_PARAMETER_SENSITIVITY, quantized_parameter_sensitivity=0.2, feedback_channels=[DEFAULT_DRUM_TRANSLATION_CHANNEL], playing_feedback_velocity=Rgb.GREEN.midi_value, recording_feedback_velocity=Rgb.RED.midi_value, component_map=component_map)


class MPK_mini_CommonControlSurface(ControlSurface):
    def setup(self):
        super().setup()
        self.__on_firmware_mode_changed.subject = self.elements.main_mode_element
        self.__on_pad_modes_changed.subject = self.component_map['Pad_Modes']
        self.__on_pad_modes_changed(self.component_map['Pad_Modes'].selected_mode)
        self.set_can_auto_arm(True)

    @listens('selected_mode')
    def __on_pad_modes_changed(self, mode):
        self.set_can_update_controlled_track(mode == 'drum')

    @listens('value')
    def __on_firmware_mode_changed(self, value):
        in_daw = value[(-1)] == 0
        self._send_midi(self.specification.make_message(midi.PADS_TO_PORT_1_MESSAGE_ID, int(in_daw)))
        if in_daw:
            self.refresh_state()


class MPK_mini_IV(MPK_mini_CommonControlSurface):
    pass
