
from ableton.v3.control_surface.capabilities import AUTO_LOAD_KEY, CONTROLLER_ID_KEY, NOTES_CC, PORTS_KEY, SCRIPT, SYNC, controller_id, inport, outport
from MPK_mini_IV import MPK_mini_CommonControlSurface, create_mpk_specification
from .elements import Elements
from .mappings import create_mappings
from .transport import TransportComponent


def get_capabilities():
    return {CONTROLLER_ID_KEY: controller_id(vendor_id=2536, product_ids=[3], model_name=['MPK mini Plus II']), PORTS_KEY: [inport(props=[]), inport(props=[SCRIPT, NOTES_CC]), outport(props=[]), outport(props=[SCRIPT, NOTES_CC, SYNC])], AUTO_LOAD_KEY: True}


def create_instance(c_instance):
    return MPK_mini_Plus_II(specification=create_mpk_specification(elements=Elements, mappings_fn=create_mappings, product_id=3, additional_components={'Transport': TransportComponent}), c_instance=c_instance)


class MPK_mini_Plus_II(MPK_mini_CommonControlSurface):
    pass
