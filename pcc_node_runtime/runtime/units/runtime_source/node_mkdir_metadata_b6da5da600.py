# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_mkdir_metadata_ts_t2p_inert__86068f06d5(state) -> None:
    "Generated function: fn_t2p_rt_node_mkdir_metadata_ts_t2p_inert__86068f06d5"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_mkdir_metadata_ts_nodeMkdirT_abd86e2734(state) -> str:
    "Generated function: fn_t2p_rt_node_mkdir_metadata_ts_nodeMkdirT_abd86e2734"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "async function mkdir(path, options) {\n  if (typeof options === 'number' || typeof options === 'string') {\n    options = { mode: options };\n  }\n  const {\n    recursive = false,\n    mode = 0o777,\n  } = options || kEmptyObject;\n  path = getValidatedPath(path);\n  validateBoolean(recursive, 'options.recursive');\n\n  return await PromisePrototypeThen(\n    binding.mkdir(\n      path,\n      parseFileMode(mode, 'mode', 0o777),\n      recursive,\n      kUsePromises,\n    ),\n    undefined,\n    handleErrorFromBinding,\n  );\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_mkdir_metadata_ts_t2p_u74327_50843e6c9d(state) -> str:
    "Generated function: fn_t2p_rt_node_mkdir_metadata_ts_t2p_u74327_50843e6c9d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_mkdir_metadata_ts_nodeMkdirT_abd86e2734(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
