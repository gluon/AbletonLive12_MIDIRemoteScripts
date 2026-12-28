
import Live
from .Utils import data_dict_to_json, json_to_data_dict


def _verify_routings_available_for_object(obj, prop_name):
    if isinstance(obj, Live.Track.Track):
        error_format = '\'%s\' not available on %s'
        song = obj.canonical_parent
        if obj == song.master_track:
            raise RuntimeError(error_format % (prop_name, 'master track'))
        else:
            if 'input' in prop_name:
                if obj.is_foldable:
                    raise RuntimeError(error_format % (prop_name, 'group tracks'))
                else:
                    if obj in song.return_tracks:
                        raise RuntimeError(error_format % (prop_name, 'return tracks'))


def routing_object_to_dict(routing_type):
    return {'display_name': routing_type.display_name, 'identifier': hash(routing_type)}


def available_routing_objects_to_json(obj, property_name):
    _verify_routings_available_for_object(obj, property_name)
    property_value = getattr(obj, property_name)
    return data_dict_to_json(property_name, tuple([routing_object_to_dict(t) for t in property_value]))


def available_routing_input_types_to_json(obj):
    return available_routing_objects_to_json(obj, 'available_input_routing_types')


def available_routing_output_types_to_json(obj):
    return available_routing_objects_to_json(obj, 'available_output_routing_types')


def available_routing_input_channels_to_json(obj):
    return available_routing_objects_to_json(obj, 'available_input_routing_channels')


def available_routing_output_channels_to_json(obj):
    return available_routing_objects_to_json(obj, 'available_output_routing_channels')


def available_routing_types_to_json(device):
    return available_routing_objects_to_json(device, 'available_routing_types')


def available_routing_channels_to_json(device):
    return available_routing_objects_to_json(device, 'available_routing_channels')


def routing_object_to_json(obj, property_name):
    _verify_routings_available_for_object(obj, property_name)
    property_value = getattr(obj, property_name)
    return data_dict_to_json(property_name, routing_object_to_dict(property_value))


def routing_input_type_to_json(obj):
    return routing_object_to_json(obj, 'input_routing_type')


def routing_output_type_to_json(obj):
    return routing_object_to_json(obj, 'output_routing_type')


def routing_input_channel_to_json(obj):
    return routing_object_to_json(obj, 'input_routing_channel')


def routing_output_channel_to_json(obj):
    return routing_object_to_json(obj, 'output_routing_channel')


def routing_type_to_json(device):
    return routing_object_to_json(device, 'routing_type')


def routing_channel_to_json(device):
    return routing_object_to_json(device, 'routing_channel')


def json_to_routing_object(obj, property_name, json_dict):
    _verify_routings_available_for_object(obj, property_name)
    objects = getattr(obj, 'available_%ss' % property_name, [])
    identifier = json_to_data_dict(property_name, json_dict)['identifier']
    for routing_object in objects:
        if hash(routing_object) == identifier:
            return routing_object


def json_to_input_routing_type(obj, json_dict):
    return json_to_routing_object(obj, 'input_routing_type', json_dict)


def json_to_output_routing_type(obj, json_dict):
    return json_to_routing_object(obj, 'output_routing_type', json_dict)


def json_to_input_routing_channel(obj, json_dict):
    return json_to_routing_object(obj, 'input_routing_channel', json_dict)


def json_to_output_routing_channel(obj, json_dict):
    return json_to_routing_object(obj, 'output_routing_channel', json_dict)


def json_to_routing_type(device, json_dict):
    return json_to_routing_object(device, 'routing_type', json_dict)


def json_to_routing_channel(device, json_dict):
    return json_to_routing_object(device, 'routing_channel', json_dict)
