# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6(state, local_t2p_l9694_d7cd46d49f_0, local_t2p_l9695_aab024753f_1) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6, unit_8b49204a12b0
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_e as unit_8b49204a12b0
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6 = True
    with state._heap.frame(state, (local_t2p_l9694_d7cd46d49f_0, local_t2p_l9695_aab024753f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9694_d7cd46d49f_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9695_aab024753f_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("messageerror")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_emit_10422____9221cfd52f(state, value_5, value_8, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270(state, local_t2p_l9708_659ef8ce7c_0, local_t2p_l9709_58fc0a4ad9_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270, unit_72718de1863b, unit_8927ce87390f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270 = True
    with state._heap.frame(state, (local_t2p_l9708_659ef8ce7c_0, local_t2p_l9709_58fc0a4ad9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9708_659ef8ce7c_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(0.0)
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_10 = value_7.cells[value_9].get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710(state, value_11)
            with _roots.heap.statement_context:
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_15df64181d = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_15df64181d(state) -> float:
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_15df64181d"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_15df64181d, unit_425c72173048
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_15df64181d:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_15df64181d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_425c72173048.fn_t2p_rt_port_objects_ts_outstanding_2550__4005c8abdd(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
