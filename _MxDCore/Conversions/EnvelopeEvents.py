
import Live
from .Utils import data_dict_to_json
ENVELOPE_EVENT_SPEC_INCOMPLETE_ERROR = 'Both time and value need to be specified'


def event_vector_to_json(event_vector):
    return data_dict_to_json('events', [_envelope_event_to_dict(event) for event in event_vector])


def _envelope_event_to_dict(event):
    return {'time': event.time, 'value': event.value, 'control_coefficients': {'x1': event.control_coefficients.x1, 'y1': event.control_coefficients.y1, 'x2': event.control_coefficients.x2, 'y2': event.control_coefficients.y2}}


def dict_to_envelope_event(d):
    try:
        time = d['time']
        value = d['value']
    except KeyError:
        raise RuntimeError(ENVELOPE_EVENT_SPEC_INCOMPLETE_ERROR)
    event = Live.Envelope.EnvelopeEvent(time=time, value=value)
    curve_coeffs = d.get('curve_coefficients', None)
    if curve_coeffs is not None:
        event.control_coefficients = Live.Envelope.EnvelopeEventControlCoefficients(**curve_coeffs)
    return event
