import sys
import warnings
from ableton.v2.base import old_hasattr
from .MxDCore import MxDCore as MxDCoreCls

def set_manager(manager):
    MxDCoreCls.instance = MxDCoreCls()
    MxDCoreCls.instance.set_manager(manager)

def disconnect():
    MxDCoreCls.instance.disconnect()
    del MxDCoreCls.instance

def execute_command(device_id, object_id, command, arguments):
    if old_hasattr(MxDCoreCls.instance, command):
        try:
            with warnings.catch_warnings(record=True) as caught_warnings:
                MxDCoreCls.instance.update_device_context(device_id, object_id)
                function = getattr(MxDCoreCls.instance, command)
                function(device_id, object_id, arguments)
                for warning in caught_warnings:
                    MxDCoreCls.instance._print_warning(device_id, object_id, str(warning.message))
        except:
            if sys.exc_info()[0].__name__ == 'RuntimeError':
                assert_reason = str(sys.exc_info()[1])
            else:
                assert_reason = 'Invalid syntax'
            MxDCoreCls.instance._print_error(device_id, object_id, assert_reason)
    else:
        MxDCoreCls.instance._print_error(device_id, object_id, 'Unknown command: ' + command)
