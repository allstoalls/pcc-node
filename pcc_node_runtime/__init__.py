from ._program import Program
from ._support import PortableFault, _default_context
_default_program = Program(_default_context)
__version__ = "0.1.0a0"

def posixBasename(arg0, arg1):
    return _default_program.call("posixBasename", arg0, arg1)

def posixDirname(arg0):
    return _default_program.call("posixDirname", arg0)

def posixExtname(arg0):
    return _default_program.call("posixExtname", arg0)

def posixIsAbsolute(arg0):
    return _default_program.call("posixIsAbsolute", arg0)

def posixNormalize(arg0):
    return _default_program.call("posixNormalize", arg0)

def posixResolvedPath(arg0):
    return _default_program.call("posixResolvedPath", arg0)
