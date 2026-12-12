# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_rm_metadata_ts_t2p_inert_sta_2775fb74e3(state) -> None:
    "Generated function: fn_t2p_rt_node_rm_metadata_ts_t2p_inert_sta_2775fb74e3"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rm_metadata_ts_nodeRmText_99_d9b4c11370(state) -> str:
    "Generated function: fn_t2p_rt_node_rm_metadata_ts_nodeRmText_99_d9b4c11370"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "async function rm(path, options) {\n  path = getValidatedPath(path);\n  options = await validateRmOptionsPromise(path, options, false);\n  return lazyRimRaf()(path, options);\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_0e381572c8(state) -> float:
    "Generated function: fn_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_0e381572c8"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 21.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_rm_metadata_ts_t2p_u7432705f_d00baabd7f(state) -> str:
    "Generated function: fn_t2p_rt_node_rm_metadata_ts_t2p_u7432705f_d00baabd7f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_rm_metadata_ts_nodeRmText_99_d9b4c11370(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rm_metadata_ts_t2p_u7432705f_fdad429220(state) -> float:
    "Generated function: fn_t2p_rt_node_rm_metadata_ts_t2p_u7432705f_fdad429220"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_0e381572c8(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
