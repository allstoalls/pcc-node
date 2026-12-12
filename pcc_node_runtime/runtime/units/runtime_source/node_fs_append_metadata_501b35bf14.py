# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_fs_append_metadata_ts_t2p_in_cf1380610b(state) -> None:
    "Generated function: fn_t2p_rt_node_fs_append_metadata_ts_t2p_in_cf1380610b"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_append_metadata_ts_nodeAp_4ebcb802a4(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_append_metadata_ts_nodeAp_4ebcb802a4"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function appendFileSync(path, data, options) {\n  options = getOptions(options, { encoding: 'utf8', mode: 0o666, flag: 'a' });\n\n  // Don't make changes directly on options object\n  options = copyObject(options);\n\n  // Force append behavior when using a supplied file descriptor\n  if (!options.flag || isFd(path))\n    options.flag = 'a';\n\n  fs.writeFileSync(path, data, options);\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fs_append_metadata_ts_t2p_u7_02dd23f828(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_append_metadata_ts_t2p_u7_02dd23f828"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_append_metadata_ts_nodeAp_4ebcb802a4(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
