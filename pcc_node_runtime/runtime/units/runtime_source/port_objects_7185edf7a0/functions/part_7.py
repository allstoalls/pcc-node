# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f(state, local_t2p_l9676_962fca6f0a_0, local_t2p_l9677_781eab052d_1, local_t2p_l9678_36e807c093_2):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f, unit_8bbb157562b1, unit_978244ecfe9e, unit_acdea7d4861c, unit_d967e2834616
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_6 as unit_acdea7d4861c
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f = True
    with state._heap.frame(state, (local_t2p_l9676_962fca6f0a_0, local_t2p_l9677_781eab052d_1, local_t2p_l9678_36e807c093_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9678_36e807c093_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l9679_e5ce4b2083_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l9679_e5ce4b2083_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 4
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l9679_e5ce4b2083_7.get()
                    _roots.operands[-1].append(value_13)
                    if value_13.tag != 4:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    value_15 = value_14 == "message"
                    value_12 = value_15
                if value_12:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l9676_962fca6f0a_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l9676_962fca6f0a_0.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell("listenerCount")
                        _roots.operands[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l9679_e5ce4b2083_7.get()
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                value_25 = _Cell(value_24)
                                value_26 = _Vector([value_25], 1)
                                local_t2p_l9680_baa2c24bad_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l9680_baa2c24bad_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("eventEmitter")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_21, value_22, value_30, value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_acdea7d4861c.fn_t2p_rt_port_objects_ts_stopForListener_8_6b64268dbe(state, value_18, value_33)
                else:
                    pass
            with _roots.heap.statement_context:
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2(state, local_t2p_l9692_d5fd143175_0, local_t2p_l9693_351ad3ab2c_1) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2, unit_8b49204a12b0
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_e as unit_8b49204a12b0
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2 = True
    with state._heap.frame(state, (local_t2p_l9692_d5fd143175_0, local_t2p_l9693_351ad3ab2c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9692_d5fd143175_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9693_351ad3ab2c_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("message")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_emit_10422____9221cfd52f(state, value_5, value_8, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64(state, local_t2p_l9696_b7e6ac0d8c_0) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64, unit_486070e8a68f
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64 = True
    with state._heap.frame(state, (local_t2p_l9696_b7e6ac0d8c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9696_b7e6ac0d8c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("port_close")
                _roots.operands[-1].append(value_5)
                value_6 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l9697_229bc46a09_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9697_229bc46a09_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9696_b7e6ac0d8c_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l9698_d01a0ed497_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l9698_d01a0ed497_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("MessagePort close hook is not a function")
                _roots.operands[-1].append(value_19)
                value_20 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe(state, value_10, value_13, value_18, value_19)
                _roots.operands[-1].append(value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_closePrototype_23_16f827e116 = False
def fn_t2p_rt_port_objects_ts_closePrototype_23_16f827e116(state):
    "Generated function: fn_t2p_rt_port_objects_ts_closePrototype_23_16f827e116"
    global _linked_fn_t2p_rt_port_objects_ts_closePrototype_23_16f827e116, unit_3a9701d466b8, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_port_objects_ts_closePrototype_23_16f827e116:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_port_objects_ts_closePrototype_23_16f827e116 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa(state)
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

_linked_fn_t2p_rt_port_objects_ts_channelConstructo_c6e3ba1bb9 = False
def fn_t2p_rt_port_objects_ts_channelConstructo_c6e3ba1bb9(state):
    "Generated function: fn_t2p_rt_port_objects_ts_channelConstructo_c6e3ba1bb9"
    global _linked_fn_t2p_rt_port_objects_ts_channelConstructo_c6e3ba1bb9, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_port_objects_ts_channelConstructo_c6e3ba1bb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_port_objects_ts_channelConstructo_c6e3ba1bb9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_3aeff50998(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_3aeff50998"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_port_objects_ts_closePrototype_23_16f827e116(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
