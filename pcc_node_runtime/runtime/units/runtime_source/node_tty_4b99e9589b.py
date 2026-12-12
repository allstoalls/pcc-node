# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_tty_ts_jsNodeTtyDefaultColor_990ad83c78 = False
def fn_t2p_rt_node_tty_ts_jsNodeTtyDefaultColor_990ad83c78(state):
    "Generated function: fn_t2p_rt_node_tty_ts_jsNodeTtyDefaultColor_990ad83c78"
    global _linked_fn_t2p_rt_node_tty_ts_jsNodeTtyDefaultColor_990ad83c78, unit_a7f968ac3c00, unit_f1dcc79a71db, unit_f65b274fe43f
    if not _linked_fn_t2p_rt_node_tty_ts_jsNodeTtyDefaultColor_990ad83c78:
        from pcc_node_runtime.runtime.units.runtime_source import node_os_a549db95c3 as unit_a7f968ac3c00
        from pcc_node_runtime.runtime.units.runtime_source import node_tty_colors_441a862e85 as unit_f1dcc79a71db
        from pcc_node_runtime.runtime.units.runtime_source import node_process_b9b1ec8d20 as unit_f65b274fe43f
        _linked_fn_t2p_rt_node_tty_ts_jsNodeTtyDefaultColor_990ad83c78 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_tty_ts_colors_208____5a2124f0cd.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.statement_context:
                        def value_4():
                            def invoke():
                                return unit_f65b274fe43f.fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c(state)
                            def clone():
                                return value_4()
                            return _Function(unit_f65b274fe43f.fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c, invoke, clone, state._function_code(unit_f65b274fe43f.fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c), (state, ))
                        value_5 = _roots.keep(value_4())
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        def value_7():
                            def invoke():
                                return unit_a7f968ac3c00.fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e(state)
                            def clone():
                                return value_7()
                            return _Function(unit_a7f968ac3c00.fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e, invoke, clone, state._function_code(unit_a7f968ac3c00.fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_f1dcc79a71db.fn_t2p_rt_node_tty_colors_ts_jsNodeTtyColor_cf07069344(state, value_6, value_9)
                        _roots.operands[-1].append(value_10)
                        state.global_t2p_rt_node_tty_ts_colors_208____5a2124f0cd.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_tty_ts_colors_208____5a2124f0cd.value, value_10)
                else:
                    pass
            try:
                value_11 = state.global_t2p_rt_node_tty_ts_colors_208____5a2124f0cd.get()
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_ts_colors_208___initiali_ac055fe816 = False
def fn_t2p_rt_node_tty_ts_colors_208___initiali_ac055fe816(state):
    "Generated function: fn_t2p_rt_node_tty_ts_colors_208___initiali_ac055fe816"
    global _linked_fn_t2p_rt_node_tty_ts_colors_208___initiali_ac055fe816, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_tty_ts_colors_208___initiali_ac055fe816:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_tty_ts_colors_208___initiali_ac055fe816 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tty_ts_t2p_u7432705f72745f6e_624542cab5(state):
    "Generated function: fn_t2p_rt_node_tty_ts_t2p_u7432705f72745f6e_624542cab5"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tty_ts_colors_208___initiali_ac055fe816(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
