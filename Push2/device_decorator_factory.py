
from ableton.v2.control_surface import DeviceDecoratorFactory as DeviceDecoratorFactoryBase
from .amp import AmpDeviceDecorator
from .analog import AnalogDeviceDecorator
from .auto_filter import AutoFilterDeviceDecorator
from .beatrepeat import BeatRepeatDeviceDecorator
from .cccontrol import CcControlDeviceDecorator
from .chorus2 import Chorus2DeviceDecorator
from .collision import CollisionDeviceDecorator
from .compressor import CompressorDeviceDecorator
from .corpus import CorpusDeviceDecorator
from .delay import DelayDeviceDecorator
from .device_decoration import DrumBussDeviceDecorator, PedalDeviceDecorator, SamplerDeviceDecorator, UtilityDeviceDecorator
from .drift import DriftDeviceDecorator
from .drumcell import DrumCellDeviceDecorator
from .echo import EchoDeviceDecorator
from .eq3 import EqThreeDeviceDecorator
from .eq8 import Eq8DeviceDecorator
from .filterdelay import FilterDelayDeviceDecorator
from .graindelay import GrainDelayDeviceDecorator
from .hybrid_reverb import HybridReverbDeviceDecorator
from .meld import MeldDeviceDecorator
from .operator import OperatorDeviceDecorator
from .phasernew import PhaserNewDeviceDecorator
from .redux2 import Redux2DeviceDecorator
from .resonator import ResonatorDeviceDecorator
from .reverb import ReverbDeviceDecorator
from .roar import RoarDeviceDecorator
from .saturator import SaturatorDeviceDecorator
from .shifter import ShifterDeviceDecorator
from .simpler import SimplerDeviceDecorator
from .spectraltime import SpectralTimeDeviceDecorator
from .tension import TensionDeviceDecorator
from .transmute import TransmuteDeviceDecorator
from .velocity import VelocityDeviceDecorator
from .vinyl import VinylDistortionDecorator
from .wavetable import WavetableDeviceDecorator


class DeviceDecoratorFactory(DeviceDecoratorFactoryBase):
    DECORATOR_CLASSES = {
        'Amp': AmpDeviceDecorator,
        'AutoFilter': AutoFilterDeviceDecorator,
        'BeatRepeat': BeatRepeatDeviceDecorator,
        'Chorus2': Chorus2DeviceDecorator,
        'Collision': CollisionDeviceDecorator,
        'Compressor2': CompressorDeviceDecorator,
        'Corpus': CorpusDeviceDecorator,
        'Delay': DelayDeviceDecorator,
        'Drift': DriftDeviceDecorator,
        'DrumBuss': DrumBussDeviceDecorator,
        'DrumCell': DrumCellDeviceDecorator,
        'Echo': EchoDeviceDecorator,
        'Eq8': Eq8DeviceDecorator,
        'FilterDelay': FilterDelayDeviceDecorator,
        'FilterEQ3': EqThreeDeviceDecorator,
        'GrainDelay': GrainDelayDeviceDecorator,
        'Hybrid': HybridReverbDeviceDecorator,
        'InstrumentVector': WavetableDeviceDecorator,
        'InstrumentMeld': MeldDeviceDecorator,
        'MidiCcControl': CcControlDeviceDecorator,
        'MultiSampler': SamplerDeviceDecorator,
        'OriginalSimpler': SimplerDeviceDecorator,
        'Operator': OperatorDeviceDecorator,
        'Pedal': PedalDeviceDecorator,
        'PhaserNew': PhaserNewDeviceDecorator,
        'Redux2': Redux2DeviceDecorator,
        'Resonator': ResonatorDeviceDecorator,
        'Reverb': ReverbDeviceDecorator,
        'Roar': RoarDeviceDecorator,
        'Saturator': SaturatorDeviceDecorator,
        'Spectral': SpectralTimeDeviceDecorator,
        'StereoGain': UtilityDeviceDecorator,
        'StringStudio': TensionDeviceDecorator,
        'Shifter': ShifterDeviceDecorator,
        'Transmute': TransmuteDeviceDecorator,
        'UltraAnalog': AnalogDeviceDecorator,
        'MidiVelocity': VelocityDeviceDecorator,
        'Vinyl': VinylDistortionDecorator,
    }
