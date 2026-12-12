from pcc_js._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Context, _LinkedValue, _default_context
from pcc_js._support import _DIRECT_ABI
if _DIRECT_ABI != "892fa862e13e5240e3cb56f2bdff144f869ca714ae82bfe4e879766f8fbb01af":
    raise ImportError('incompatible direct package ABI; install the matching composition')
