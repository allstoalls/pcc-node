# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee = False
def fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee(state, local_t2p_l10462_3c7054bb9a_0, local_t2p_l10463_65522fabb4_1, local_t2p_l10464_6d1fe83d8b_2):
    "Generated function: fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee"
    global _linked_fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee = True
    with state._heap.frame(state, (local_t2p_l10462_3c7054bb9a_0, local_t2p_l10463_65522fabb4_1, local_t2p_l10464_6d1fe83d8b_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("ERR_INVALID_ARG_TYPE")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10462_3c7054bb9a_0.get()
                value_8 = "The \"" + value_7
                value_9 = value_8 + "\" argument must be of type "
                value_10 = local_t2p_l10463_65522fabb4_1.get()
                value_11 = value_9 + value_10
                value_12 = value_11 + ". Received "
                value_13 = local_t2p_l10464_6d1fe83d8b_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_15)
                value_17 = value_12 + value_16
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_5, value_6, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_20)
                _roots.operands[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a = False
def fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a(state, local_t2p_l10465_4c76654747_0) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a"
    global _linked_fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a = True
    with state._heap.frame(state, (local_t2p_l10465_4c76654747_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l10465_4c76654747_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_4)
                value_6 = value_5 != "function"
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("listener")
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("function")
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l10465_4c76654747_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee(state, value_7, value_8, value_11)
                        _roots.operands[-1].append(value_12)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_21_9ec7b99a4f(state, local_t2p_l10597_08a24e4dbf_0, local_t2p_l10598_5503d6b1b7_1, local_t2p_l10599_07ec046996_2, local_t2p_l10600_94b004109e_3, local_t2p_l10601_7311d58d9a_4):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_21_9ec7b99a4f"
    with state._heap.frame(state, (local_t2p_l10597_08a24e4dbf_0, local_t2p_l10598_5503d6b1b7_1, local_t2p_l10599_07ec046996_2, local_t2p_l10600_94b004109e_3, local_t2p_l10601_7311d58d9a_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10597_08a24e4dbf_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10600_94b004109e_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10601_7311d58d9a_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_83_2f69b5e530(state, local_t2p_l10628_e4050ead76_0, local_t2p_l10629_0a8974f4a3_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_83_2f69b5e530"
    with state._heap.frame(state, (local_t2p_l10628_e4050ead76_0, local_t2p_l10629_0a8974f4a3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l10628_e4050ead76_0.get()
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        value_5 = _Cell(value_4)
                        value_6 = local_t2p_l10629_0a8974f4a3_1.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_5, value_8], 2)
                        local_t2p_l10630_099890dc2e_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l10630_099890dc2e_9)
                    value_12 = _roots.keep(value_11)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_11_d49644693e(state, local_t2p_l10646_049085c9a3_0, local_t2p_l10647_c68bcc7de6_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_11_d49644693e"
    with state._heap.frame(state, (local_t2p_l10646_049085c9a3_0, local_t2p_l10647_c68bcc7de6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l10646_049085c9a3_0.get()
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        value_5 = _Cell(value_4)
                        value_6 = local_t2p_l10647_c68bcc7de6_1.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_5, value_8], 2)
                        local_t2p_l10648_197e86f4ca_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l10648_197e86f4ca_9)
                    value_12 = _roots.keep(value_11)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value
