
from ableton.v3.control_surface.capabilities import AUTO_LOAD_KEY, CONTROLLER_ID_KEY, NOTES_CC, PORTS_KEY, SCRIPT, controller_id, inport, outport
from MiniLab_3 import MiniLabCommonControlSurface, create_minilab_specification
PAD_ID_TO_SYSEX_ID = {36: 56, 37: 57, 38: 58, 39: 59, 40: 52, 41: 53, 42: 54, 43: 55, 44: 72, 45: 73, 46: 74, 47: 75, 48: 68, 49: 69, 50: 70, 51: 71, 105: 87, 106: 88, 107: 89, 108: 90, 109: 91}


def get_capabilities():
    return {CONTROLLER_ID_KEY: controller_id(vendor_id=7285, product_ids=[525], model_name=['Minilab37']), PORTS_KEY: [inport(props=[NOTES_CC]), inport(props=[NOTES_CC, SCRIPT]), outport(props=[NOTES_CC]), outport(props=[NOTES_CC, SCRIPT])], AUTO_LOAD_KEY: True}


def create_instance(c_instance):
    return MiniLab_37(specification=create_minilab_specification(num_tracks=4, num_scenes=2, pad_id_table=PAD_ID_TO_SYSEX_ID), c_instance=c_instance)


class MiniLab_37(MiniLabCommonControlSurface):
    pass
