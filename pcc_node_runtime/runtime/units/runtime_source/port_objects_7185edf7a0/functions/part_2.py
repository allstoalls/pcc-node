# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_port_objects_ts_ports_1951___init_5faab41203(state):
    "Generated function: fn_t2p_rt_port_objects_ts_ports_1951___init_5faab41203"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _roots.keep(_WeakMap(state._heap))
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_portPrototype_216_3effe712ea = False
def fn_t2p_rt_port_objects_ts_portPrototype_216_3effe712ea(state):
    "Generated function: fn_t2p_rt_port_objects_ts_portPrototype_216_3effe712ea"
    global _linked_fn_t2p_rt_port_objects_ts_portPrototype_216_3effe712ea, unit_8bbb157562b1, unit_a298ed1acb5f, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_port_objects_ts_portPrototype_216_3effe712ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_port_objects_ts_portPrototype_216_3effe712ea = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsNodeEventTarget_98fe74360f(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("prototype")
                _roots.operands[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_2, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_fba649dd7a = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_fba649dd7a(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_fba649dd7a"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_fba649dd7a, unit_d5333ca14ca6
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_fba649dd7a:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_d as unit_d5333ca14ca6
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_fba649dd7a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_portConstructor_2_9740ed63b4(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
