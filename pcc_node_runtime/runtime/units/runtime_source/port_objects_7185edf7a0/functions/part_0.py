# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_jsNodeMessagePort_f16bf6544f = False
def fn_t2p_rt_port_objects_ts_jsNodeMessagePort_f16bf6544f(state):
    "Generated function: fn_t2p_rt_port_objects_ts_jsNodeMessagePort_f16bf6544f"
    global _linked_fn_t2p_rt_port_objects_ts_jsNodeMessagePort_f16bf6544f, unit_6f99ff2b8ed8, unit_d5333ca14ca6
    if not _linked_fn_t2p_rt_port_objects_ts_jsNodeMessagePort_f16bf6544f:
        from pcc_node_runtime.runtime.units.runtime_source import node_session_f4c2cc06d6 as unit_6f99ff2b8ed8
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_d as unit_d5333ca14ca6
        _linked_fn_t2p_rt_port_objects_ts_jsNodeMessagePort_f16bf6544f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4(state)
            with _roots.heap.statement_context:
                value_2 = unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_jsMessagePortClas_f54e97e127(state)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714(state, local_t2p_l9720_56f23eb6d1_0, local_t2p_l9721_3536af5863_1, local_t2p_l9722_7fc1bc3de0_2):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714, unit_425c72173048, unit_cd8d29bd7b3f
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_f as unit_cd8d29bd7b3f
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714 = True
    with state._heap.frame(state, (local_t2p_l9720_56f23eb6d1_0, local_t2p_l9721_3536af5863_1, local_t2p_l9722_7fc1bc3de0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9721_3536af5863_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_425c72173048.fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9720_56f23eb6d1_0.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_cd8d29bd7b3f.fn_t2p_rt_node_events_ts_jsNodeGetHandler_1_e541fa910e(state, value_8, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_539e54b285 = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_539e54b285(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_539e54b285"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_539e54b285, unit_a8e4c996daa3
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_539e54b285:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_2 as unit_a8e4c996daa3
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_539e54b285 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_a8e4c996daa3.fn_t2p_rt_port_objects_ts_portPrototype_216_3effe712ea(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
