# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventPassive_6f035f536f = False
def fn_t2p_rt_node_events_ts_jsNodeEventPassive_6f035f536f(state, local_t2p_l8274_6089229ccd_0) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventPassive_6f035f536f"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventPassive_6f035f536f, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventPassive_6f035f536f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventPassive_6f035f536f = True
    with state._heap.frame(state, (local_t2p_l8274_6089229ccd_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l8274_6089229ccd_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _storage._copy_a23f0f416c0c47(value_4, False)
                local_t2p_l8275_32cb1273a0_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8275_32cb1273a0_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_a23f0f416c0c47(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 1
                if value_10:
                    value_12 = local_t2p_l8274_6089229ccd_0.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = local_t2p_l8275_32cb1273a0_5.get()
                    _roots.operands[-1].append(value_17)
                    if value_17.tag != 1:
                        raise PortableFault(1, None)
                    value_18 = value_17.cells[3].get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_16, value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_22)
                    value_11 = value_23
                else:
                    value_24 = local_t2p_l8274_6089229ccd_0.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
                    value_11 = value_26
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_jsNodeEventStop_73_5bb2fe2f50(state, local_t2p_l8286_d980418465_0) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventStop_73_5bb2fe2f50"
    with state._heap.frame(state, (local_t2p_l8286_d980418465_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l8286_d980418465_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(8).value = True
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f = False
def fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f(state, local_t2p_l8309_9565f4f5bf_0, local_t2p_l8310_df95cc3835_1):
    "Generated function: fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f"
    global _linked_fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f, unit_9f1977b686e8
    if not _linked_fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_8 as unit_9f1977b686e8
        _linked_fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f = True
    with state._heap.frame(state, (local_t2p_l8309_9565f4f5bf_0, local_t2p_l8310_df95cc3835_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8310_df95cc3835_1.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l8309_9565f4f5bf_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = unit_9f1977b686e8.fn_t2p_rt_node_events_ts_jsNodeEvent_2998___cc2ba1694c(state, value_4, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426 = False
def fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426(state, local_t2p_l8470_4aee142214_0, local_t2p_l8471_658c7ebe61_1, local_t2p_l8472_2c9f4f64ba_2):
    "Generated function: fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426"
    global _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426 = True
    with state._heap.frame(state, (local_t2p_l8470_4aee142214_0, local_t2p_l8471_658c7ebe61_1, local_t2p_l8472_2c9f4f64ba_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8470_4aee142214_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("handler")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                value_12 = _roots.keep(not (value_11))
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8470_4aee142214_0.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("handler")
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l8473_4c57588af4_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l8473_4c57588af4_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_23)
                value_25 = _roots.keep(not (value_24))
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = _Cell("t2p: event handler ReflectApply diagnostics need native callable formatting")
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l8473_4c57588af4_19.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l8471_658c7ebe61_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l8472_2c9f4f64ba_2.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_30, value_33, value_35)
                _roots.operands[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
