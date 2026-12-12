# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_fileapi_metadata_ts_t2p_iner_2313600533(state) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_t2p_iner_2313600533"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fileapi_metadata_ts_nodeRead_599d3bd2bf(state) -> str:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_nodeRead_599d3bd2bf"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "async function readFile(path, options) {\n  options = getOptions(options, { flag: 'r' });\n  const flag = options.flag || 'r';\n\n  if (path instanceof FileHandle)\n    return readFileHandle(path, options);\n\n  checkAborted(options.signal);\n\n  const fd = await open(path, flag, 0o666);\n  return handleFdClose(readFileHandle(fd, options), fd.close);\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fileapi_metadata_ts_nodeWrit_5ba8e172e2(state) -> str:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_nodeWrit_5ba8e172e2"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "async function writeFile(path, data, options) {\n  options = getOptions(options, {\n    encoding: 'utf8',\n    mode: 0o666,\n    flag: 'w',\n    flush: false,\n  });\n  const flag = options.flag || 'w';\n  const flush = options.flush ?? false;\n\n  validateBoolean(flush, 'options.flush');\n\n  if (!isArrayBufferView(data) && !isCustomIterable(data)) {\n    validateStringAfterArrayBufferView(data, 'data');\n    data = Buffer.from(data, options.encoding || 'utf8');\n  }\n\n  validateAbortSignal(options.signal);\n  if (path instanceof FileHandle)\n    return writeFileHandle(path, data, options.signal, options.encoding);\n\n  checkAborted(options.signal);\n\n  const fd = await open(path, flag, options.mode);\n  let writeOp = writeFileHandle(fd, data, options.signal, options.encoding);\n\n  if (flush) {\n    writeOp = handleFdSync(writeOp, fd);\n  }\n\n  return handleFdClose(writeOp, fd.close);\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fileapi_metadata_ts_electron_a252ab635e(state) -> str:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_electron_a252ab635e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function(t,e){if(!splitPath(t).isAsar)return R.apply(this,arguments);return a.promisify(fsReadFileAsar)(t,e)}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fileapi_metadata_ts_electron_e0fdf7e61e(state) -> str:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_electron_e0fdf7e61e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "async function writeFile(path, data, options) {\n  options = getOptions(options, {\n    encoding: 'utf8',\n    mode: 0o666,\n    flag: 'w',\n    flush: false,\n  });\n  const flag = options.flag || 'w';\n  const flush = options.flush ?? false;\n\n  validateBoolean(flush, 'options.flush');\n\n  if (!isArrayBufferView(data) && !isCustomIterable(data)) {\n    validateStringAfterArrayBufferView(data, 'data');\n    data = Buffer.from(data, options.encoding || 'utf8');\n  }\n\n  validateAbortSignal(options.signal);\n  if (path instanceof FileHandle)\n    return writeFileHandle(path, data, options.signal, options.encoding);\n\n  checkAborted(options.signal);\n\n  const fd = await open(path, flag, options.mode);\n  let writeOp = writeFileHandle(fd, data, options.signal, options.encoding);\n\n  if (flush) {\n    writeOp = handleFdSync(writeOp, fd);\n  }\n\n  return handleFdClose(writeOp, fd.close);\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_16ea44b316(state) -> str:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_16ea44b316"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fileapi_metadata_ts_nodeRead_599d3bd2bf(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_50d85006c9(state) -> str:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_50d85006c9"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fileapi_metadata_ts_nodeWrit_5ba8e172e2(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_e143f64787(state) -> str:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_e143f64787"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fileapi_metadata_ts_electron_a252ab635e(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_b79422d911(state) -> str:
    "Generated function: fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_b79422d911"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fileapi_metadata_ts_electron_e0fdf7e61e(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
