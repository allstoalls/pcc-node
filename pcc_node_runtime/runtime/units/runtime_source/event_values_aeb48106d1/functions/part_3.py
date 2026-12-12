# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_isEvent_4587____8094834632 = False
def fn_t2p_rt_event_values_ts_isEvent_4587____8094834632(state, local_t2p_l8744_604ecafb06_0) -> bool:
    "Generated function: fn_t2p_rt_event_values_ts_isEvent_4587____8094834632"
    global _linked_fn_t2p_rt_event_values_ts_isEvent_4587____8094834632, unit_2850828febfe, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_values_ts_isEvent_4587____8094834632:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_values_ts_isEvent_4587____8094834632 = True
    with state._heap.frame(state, (local_t2p_l8744_604ecafb06_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8744_604ecafb06_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 1
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l8744_604ecafb06_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 0
                    value_5 = value_8
                if value_5:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l8744_604ecafb06_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("type")
                _roots.operands[-1].append(value_12)
                value_13 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_11, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = value_15.tag
                value_17 = value_16 == 4
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_method_6795____f701b55d87 = False
def fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, local_t2p_l8763_35bac3c1d2_0, local_t2p_l8764_4dc6049984_1):
    "Generated function: fn_t2p_rt_event_values_ts_method_6795____f701b55d87"
    global _linked_fn_t2p_rt_event_values_ts_method_6795____f701b55d87, unit_0c013d66158f, unit_8bbb157562b1, unit_e755a5ba5b90
    if not _linked_fn_t2p_rt_event_values_ts_method_6795____f701b55d87:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_7 as unit_e755a5ba5b90
        _linked_fn_t2p_rt_event_values_ts_method_6795____f701b55d87 = True
    with state._heap.frame(state, (local_t2p_l8763_35bac3c1d2_0, local_t2p_l8764_4dc6049984_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8763_35bac3c1d2_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_1faf5d81a2(state, value_4)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8763_35bac3c1d2_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_bb6bf533cf(state, value_8)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l8763_35bac3c1d2_0.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_c351b4b6ee(state, value_12)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(True)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l8764_4dc6049984_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_698_ec429aafb3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = value_20.clone() if value_20 is not None else None
                        value_22 = _Cell(value_21)
                        return value_19(value_22)
                    return _Function(unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_698_ec429aafb3, invoke, clone, state._function_code(unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_698_ec429aafb3), (state, capture0,))
                value_23 = _roots.keep(value_19(value_18))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_10, value_14, value_15, value_16, value_24)
                _roots.operands[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8(state, local_t2p_l8913_812451319c_0, local_t2p_l8914_2fa843f554_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8, unit_2850828febfe
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8 = True
    with state._heap.frame(state, (local_t2p_l8913_812451319c_0, local_t2p_l8914_2fa843f554_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8913_812451319c_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_2850828febfe.fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_values_ts_views_1988___init_f00cd6457f(state):
    "Generated function: fn_t2p_rt_event_values_ts_views_1988___init_f00cd6457f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _roots.keep(_WeakMap(state._heap))
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_330138aabc = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_330138aabc(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_330138aabc"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_330138aabc, unit_85937ab24578
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_330138aabc:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_330138aabc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_85937ab24578.fn_t2p_rt_event_values_ts_symbolDescription_c78f764ec7(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_51cdd23604 = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_51cdd23604(state) -> None:
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_51cdd23604"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_51cdd23604, unit_e755a5ba5b90
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_51cdd23604:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_7 as unit_e755a5ba5b90
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_51cdd23604 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_top_2122_done_84aed5f12c(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
