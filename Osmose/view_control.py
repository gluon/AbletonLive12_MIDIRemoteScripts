
from ableton.v3.control_surface.components import ViewControlComponent as ViewControlComponentBase
from ableton.v3.control_surface.controls import ButtonControl
from ableton.v3.live import liveobj_valid


class ViewControlComponent(ViewControlComponentBase):
    pass
    clip_launch_button = ButtonControl(color=None)

    @clip_launch_button.pressed
    def clip_launch_button(self, _):
        slot = self.song.view.highlighted_clip_slot
        if liveobj_valid(slot):
            slot.fire()
