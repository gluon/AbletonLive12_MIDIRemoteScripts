# Ableton Live 12 MIDI Remote Scripts

Unofficial repository for Ableton Live 12.4.16 MIDI Remote Scripts Python sources, by Julien Bayle / Structure Void.

## Sources for the other versions of Live

| Live version | Repository |
| --- | --- |
| Live 12 | this repository |
| Live 11 | [AbletonLive11_MIDIRemoteScripts](https://github.com/gluon/AbletonLive11_MIDIRemoteScripts) |
| Live 10.1 | [AbletonLive10.1_MIDIRemoteScripts](https://github.com/gluon/AbletonLive10.1_MIDIRemoteScripts) |
| Live 9.6 | [AbletonLive9_RemoteScripts](https://github.com/gluon/AbletonLive9_RemoteScripts) |

## Documentation

The unofficial documentation these scripts never had: [midiremotescripts.structure-void.com](https://midiremotescripts.structure-void.com?utm_source=github&utm_medium=readme&utm_campaign=live12)

It covers the full Live Object Model from Live 9 to Live 12 side by side, plus guides on the framework itself (ControlSurface lifecycle, components, layers and modes, MIDI message flow, `_Framework` and `ableton.v3`) and a walkthrough from an idea to a working script.

## State of the sources

These are the sources of the MIDI Remote Scripts of Live 12.4.16 (build 2026-10-30), rebuilt in December 2026 and checked against the bytecode that Live ships. They replace the earlier Live 12 sources of this repository, where some function bodies were partial.

The judge is the bytecode, never a decompiler. A function is called proven only when its source, compiled with Python 3.11, the version Live 12.4 uses, gives exactly the same instructions as the original `.pyc` file, jump targets and exception handlers included.

| | Proven | Total | |
| --- | --- | --- | --- |
| Functions | 16410 | 16410 | 100 % |
| Class bodies | 2779 | 2779 | 100 % |
| Module-level code | 1376 | 1376 | 100 % |

- All 1376 compiled scripts of Live 12.4.16 have their source file here, and no other Python file is left: 109 files are new, and 4 files that this version no longer has were removed (`APC64/mixer.py`, `Push2/spectral.py`, `_MxDCore/MxDUtils.py`, `ableton/v3/control_surface/components/simple_device_navigation.py`).
- Every file compiles with Python 3.11, and the 9007 imports between the scripts resolve.
- No function is left unverified in this version. A function that could not be proven would carry the comment `# unverified: does not match the original bytecode` above it.
- A second comparison, written apart from the first and decoding the instructions by hand, gives the same result on the 1376 scripts.

### Method

No decompiler gets Python 3.11 right on its own, so the sources were assembled function by function from several candidates, each function accepted only on an exact bytecode match:

- the earlier sources of this repository;
- the proven sources of [Live 11.3.43](https://github.com/gluon/AbletonLive11_MIDIRemoteScripts) and of Live 12.0.25, both rebuilt the same way with uncompyle6 3.9.1 and decompyle3 3.9.1. The Live 11 sources include the fixes of [hdavid](https://github.com/hdavid) from [pull request #19](https://github.com/gluon/AbletonLive11_MIDIRemoteScripts/pull/19) of that repository;
- [pycdc](https://github.com/zrax/pycdc) (Decompyle++), whose functions were kept even from files that did not compile as a whole;
- the public sources of [chiakibeats/AbletonLive12.1_MIDIRemoteScripts](https://github.com/chiakibeats/AbletonLive12.1_MIDIRemoteScripts) (Live 12.1.11, decompiled with PyLingual), which gave 86 functions that no candidate above had right;
- [PyLingual](https://github.com/syssec-utd/pylingual), run locally on the 155 scripts that still had something unproven, which gave 419 more functions.

Automatic repairs of known decompiler errors followed, each one again accepted only on a bytecode match. What was still unproven was then written from the instructions themselves: 29 units of straight-line code, mostly large tables, were written back mechanically, and about 30 functions, class bodies and modules were written by hand from the disassembly, under the same judge.

### Limits

- A proof is about compiled instructions. It is not a test inside Live: these sources have not been run in Live. Keep a copy of your original `MIDI Remote Scripts` folder if you try them.
- Comments and docstrings are not in the compiled scripts and cannot be recovered. `assert` statements, if the original sources had any, are lost in the same way.
- Local names are those of the bytecode. Layout, line breaks and the choice between two forms that compile to the same instructions are not Ableton's.
- Fourteen `else: pass` blocks stand for a statement that the compiler removed and left a trace of, most likely an `assert`. What it said is not known. They are in `_Axiom/Encoders.py` (5), `_UserScript/__init__.py` (2), `RemoteSL/MixerController.py`, `RemoteSL/EffectController.py`, `RemoteSL_Classic/MixerController.py`, `RemoteSL_Classic/EffectController.py`, `MackieControl/ChannelStripController.py`, `MackieControl_Classic/ChannelStripController.py` and `Tranzport/Tranzport.py`.
- Three functions are proven, yet the original lists names that none of its instructions use, the trace of code the compiler removed and that is not recovered:
  - `FaderfoxHelper.trigger_track_clip` in `LV2_LX2_LC2_LD2/FaderfoxHelper.py`: `scenes`, `selected_scene`, `view`;
  - `SpectralTimeDeviceDecorator.options` in `Push2/spectraltime.py`: `_additional_parameters`, `register_disconnectable`;
  - `raise_type_error_for_liveobj` in `ableton/v3/live/util.py`: `LiveObjectTypeError`, `format`, `type`. As compiled in Live, this function only returns its second argument.
- The files that are not Python (`Preset.syx`, `Setup.syx`, the texts in `_Tools`, the Push 2 firmware) were not updated and are not those of Live 12.4.16.
- The check was run on macOS (Apple Silicon) with CPython 3.11.14.

## Formations en français

Formations finançables, à Marseille ou en ligne : [Ableton Live Suite](https://structure-void.com/formations/ableton-live) et [Max for Live](https://structure-void.com/formations/max-for-live).

## Support

No support is given, only source files. Please don't contact Ableton about this repository.
