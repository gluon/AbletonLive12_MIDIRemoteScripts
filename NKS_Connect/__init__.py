
from ableton.v3.control_surface.capabilities import AUTO_LOAD_KEY, NOTES_CC, PORTS_KEY, SCRIPT, SUGGESTED_PORT_NAMES_KEY, inport, outport
from ableton.v3.control_surface.display import DisplaySpecification
from Komplete_Kontrol_S_Mk3 import Komplete_Kontrol_S_Mk3
from Komplete_Kontrol_S_Mk3 import Specification as SpecificationBase


def get_capabilities():
    return {SUGGESTED_PORT_NAMES_KEY: ['NKS Connect'], PORTS_KEY: [inport(props=[NOTES_CC, SCRIPT]), outport(props=[NOTES_CC, SCRIPT])], AUTO_LOAD_KEY: True}


def create_instance(c_instance):
    return NKS_Connect(c_instance=c_instance, specification=Specification)


class Specification(SpecificationBase):
    display_specification = DisplaySpecification()


class NKS_Connect(Komplete_Kontrol_S_Mk3):
    pass
