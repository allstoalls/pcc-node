# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_timers_metadata_ts_t2p_inert_763d1cb203(state) -> None:
    "Generated function: fn_t2p_rt_node_timers_metadata_ts_t2p_inert_763d1cb203"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_metadata_ts_nodeTimer_8f34677b70(state) -> str:
    "Generated function: fn_t2p_rt_node_timers_metadata_ts_nodeTimer_8f34677b70"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function setTimeout(after, value, options = kEmptyObject) {\n  try {\n    if (typeof after !== 'undefined') {\n      validateNumber(after, 'delay');\n    }\n\n    validateObject(options, 'options');\n\n    if (typeof options?.signal !== 'undefined') {\n      validateAbortSignal(options.signal, 'options.signal');\n    }\n\n    if (typeof options?.ref !== 'undefined') {\n      validateBoolean(options.ref, 'options.ref');\n    }\n  } catch (err) {\n    return PromiseReject(err);\n  }\n\n  const { signal, ref = true } = options;\n\n  if (signal?.aborted) {\n    return PromiseReject(new AbortError(undefined, { cause: signal.reason }));\n  }\n\n  let oncancel;\n  const { promise, resolve, reject } = PromiseWithResolvers();\n  const timeout = new Timeout(resolve, after, [value], false, ref);\n  insert(timeout, timeout._idleTimeout);\n  if (signal) {\n    oncancel = FunctionPrototypeBind(cancelListenerHandler,\n                                     timeout, clearTimeout, reject, signal);\n    kResistStopPropagation ??= require('internal/event_target').kResistStopPropagation;\n    signal.addEventListener('abort', oncancel, { __proto__: null, [kResistStopPropagation]: true });\n  }\n  return oncancel !== undefined ?\n    SafePromisePrototypeFinally(\n      promise,\n      () => signal.removeEventListener('abort', oncancel)) : promise;\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_timers_metadata_ts_t2p_u7432_a1cc9638e3(state) -> str:
    "Generated function: fn_t2p_rt_node_timers_metadata_ts_t2p_u7432_a1cc9638e3"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_timers_metadata_ts_nodeTimer_8f34677b70(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
