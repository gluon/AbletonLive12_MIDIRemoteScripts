
from .Utils import data_dict_to_json


def warp_markers_to_json(obj):
    warp_markers = getattr(obj, 'warp_markers')
    return data_dict_to_json('warp_markers', tuple([_warp_marker_to_dict(w) for w in warp_markers]))


def _warp_marker_to_dict(warp_marker):
    return {'sample_time': warp_marker.sample_time, 'beat_time': warp_marker.beat_time}
