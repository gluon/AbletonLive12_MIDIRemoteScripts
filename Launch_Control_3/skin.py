
from Launch_Control_XL_3.colors import Rgb, make_color_for_liveobj

class Skin:
    
    class ViewControl:
        TrackPressed = Rgb.WHITE
        Track = Rgb.WHITE_HALF

    
    class Session:
        NavigationPressed = Rgb.WHITE
        Navigation = Rgb.WHITE_HALF

    
    class Device:
        NavigationPressed = Rgb.WHITE
        Navigation = Rgb.WHITE_HALF
        
        class Bank:
            NavigationPressed = Rgb.WHITE
            Navigation = Rgb.WHITE_HALF


    
    class Mixer:
        ArmOn = Rgb.RED
        ArmOff = Rgb.RED_HALF
        MuteOn = Rgb.ORANGE_HALF
        MuteOff = Rgb.ORANGE
        SoloOn = Rgb.BLUE
        SoloOff = Rgb.BLUE_HALF
        Selected = Rgb.WHITE
        NotSelected = make_color_for_liveobj
        ScrollSendIndexPressed = Rgb.WHITE
        ScrollSendIndex = Rgb.WHITE_HALF

    
    class DawButtonModes:
        
        class Solo:
            On = Rgb.BLUE

        
        class Arm:
            On = Rgb.RED

        
        class Mute:
            On = Rgb.ORANGE

        
        class TrackSelect:
            On = Rgb.WHITE


    
    class EncoderMixerModes:
        
        class Pan:
            On = Rgb.OFF
            Off = Rgb.WHITE_HALF

        
        class Sends:
            On = Rgb.OFF
            Off = Rgb.WHITE_HALF
