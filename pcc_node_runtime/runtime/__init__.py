from ._program import Program
from ._support import PortableFault, _default_context
_default_program = None
__version__ = "0.1.0a0"

def _initialize_default():
    global _default_program
    with _default_context._lock:
        if _default_program is None:
            _default_program = Program(_default_context)
        return _default_program

def posixBasename(arg0, arg1):
    return _initialize_default().call("posixBasename", arg0, arg1)

def posixDirname(arg0):
    return _initialize_default().call("posixDirname", arg0)

def posixExtname(arg0):
    return _initialize_default().call("posixExtname", arg0)

def posixIsAbsolute(arg0):
    return _initialize_default().call("posixIsAbsolute", arg0)

def posixNormalize(arg0):
    return _initialize_default().call("posixNormalize", arg0)

def posixResolvedPath(arg0):
    return _initialize_default().call("posixResolvedPath", arg0)
