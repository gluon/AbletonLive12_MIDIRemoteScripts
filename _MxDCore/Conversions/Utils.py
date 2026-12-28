
import ast
import json
SORT_KEYS = False

def data_dict_to_json(property_name, data_dict):
    return json.dumps({
        property_name: data_dict }, ensure_ascii = True, sort_keys = SORT_KEYS)


def json_to_data_dict(property_name, json_dict):
    data_dict = ast.literal_eval(json_dict)
    return data_dict.get(property_name, data_dict)
