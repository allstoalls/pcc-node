# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node24_events_ts_t2p_static_fn_60_af8c286131(state, local_t2p_l10606_a1a486dd28_0):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_60_af8c286131"
    with state._heap.frame(state, (local_t2p_l10606_a1a486dd28_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l10606_a1a486dd28_0.get()
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l10607_c8963137c3_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l10607_c8963137c3_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c91f3948b9 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c91f3948b9(state, local_t2p_l10661_dfa2512101_0, local_t2p_l10662_10f2c566ef_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c91f3948b9"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c91f3948b9, unit_47baa0ffc110, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c91f3948b9:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_0 as unit_47baa0ffc110
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c91f3948b9 = True
    with state._heap.frame(state, (local_t2p_l10661_dfa2512101_0, local_t2p_l10662_10f2c566ef_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10662_10f2c566ef_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l10663_ca28015f18_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = _Cell("setMaxListeners")
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10663_ca28015f18_6.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_47baa0ffc110.fn_t2p_rt_node24_events_ts_limit_2643____d7c14b26c5(state, value_8, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l10661_dfa2512101_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("_maxListeners")
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l10663_ca28015f18_6.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_15, value_16, value_19)
            try:
                value_21 = local_t2p_l10661_dfa2512101_0.get()
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
