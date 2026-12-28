
import json
import Live


def lowest_note_to_json(obj):
    lowest_note = getattr(obj, 'lowest_note')
    return json.dumps({'index_in_octave': lowest_note.index_in_octave, 'octave': lowest_note.octave})


def highest_note_to_json(obj):
    highest_note = getattr(obj, 'highest_note')
    return json.dumps({'index_in_octave': highest_note.index_in_octave, 'octave': highest_note.octave})


def json_to_reference_pitch(obj, json_dict):
    reference_pitch_dict = json.loads(json_dict)
    return Live.TuningSystem.ReferencePitch(reference_pitch_dict['index_in_octave'], reference_pitch_dict['octave'], reference_pitch_dict['frequency'])


def _reference_pitch_to_dict(reference_pitch):
    return {'index_in_octave': reference_pitch.index_in_octave, 'octave': reference_pitch.octave, 'frequency': reference_pitch.frequency}


def reference_pitch_to_json(obj):
    reference_pitch = getattr(obj, 'reference_pitch')
    reference_pitch_dict = _reference_pitch_to_dict(reference_pitch)
    return json.dumps(reference_pitch_dict)


def json_to_note(obj, json_dict):
    note_dict = json.loads(json_dict)
    return Live.TuningSystem.PitchClassAndOctave(note_dict['index_in_octave'], note_dict['octave'])


def note_tunings_to_json(obj):
    note_tunings_vector = getattr(obj, 'note_tunings')
    return json.dumps({'note_tunings': [frequency for frequency in note_tunings_vector]}, ensure_ascii=True)


def json_to_note_tunings(obj, json_dict):
    note_tunings_dict = json.loads(json_dict)
    return tuple(note_tunings_dict['note_tunings'])
