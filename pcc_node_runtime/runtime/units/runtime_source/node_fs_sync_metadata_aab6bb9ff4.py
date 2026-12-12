# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_fs_sync_metadata_ts_t2p_iner_c455b1a004(state) -> None:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_t2p_iner_c455b1a004"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_metadata_ts_nodeOpen_f8ec6efb89(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_nodeOpen_f8ec6efb89"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function openSync(path, flags, mode) {\n  return binding.open(\n    getValidatedPath(path),\n    stringToFlags(flags),\n    parseFileMode(mode, 'mode', 0o666),\n  );\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fs_sync_metadata_ts_nodeClos_2267d3b3d2(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_nodeClos_2267d3b3d2"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function closeSync(fd) {\n  binding.close(fd);\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fs_sync_metadata_ts_nodeRmSy_85c35a757d(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_nodeRmSy_85c35a757d"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function rmSync(path, options) {\n  lazyLoadRimraf();\n  return rimrafSync(\n    getValidatedPath(path),\n    validateRmOptionsSync(path, options, false),\n  );\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fs_sync_metadata_ts_electron_8a62b1ee60(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_electron_8a62b1ee60"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function(...t){const e=t[r],s=splitPath(e);if(!s.isAsar)return n.apply(this,t);const{asarPath:i,filePath:a}=s,o=getOrCreateArchive(i);if(!o)throw createError(\"INVALID_ARCHIVE\",{asarPath:i});const c=o.copyFileOut(a);if(!c)throw createError(\"NOT_FOUND\",{asarPath:i,filePath:a});return t[r]=c,n.apply(this,t)}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fs_sync_metadata_ts_electron_b989cfbea4(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_electron_b989cfbea4"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function rmSync(path, options) {\n  const opts = validateRmOptionsSync(path, options, false);\n  return binding.rmSync(getValidatedPath(path), opts.maxRetries, opts.recursive, opts.retryDelay);\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_169112718c(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_169112718c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_metadata_ts_nodeOpen_f8ec6efb89(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_350da02744(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_350da02744"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_metadata_ts_nodeClos_2267d3b3d2(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_0dddb25d13(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_0dddb25d13"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_metadata_ts_nodeRmSy_85c35a757d(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_5b03a80d84(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_5b03a80d84"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_metadata_ts_electron_8a62b1ee60(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_4d5ff2e391(state) -> str:
    "Generated function: fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_4d5ff2e391"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_metadata_ts_electron_b989cfbea4(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
