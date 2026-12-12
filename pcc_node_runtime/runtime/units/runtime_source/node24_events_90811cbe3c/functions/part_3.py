# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_symbol_1434____8a8e209272 = False
def fn_t2p_rt_node24_events_ts_symbol_1434____8a8e209272(state, local_t2p_l10449_a454857ba6_0):
    "Generated function: fn_t2p_rt_node24_events_ts_symbol_1434____8a8e209272"
    global _linked_fn_t2p_rt_node24_events_ts_symbol_1434____8a8e209272, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node24_events_ts_symbol_1434____8a8e209272:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node24_events_ts_symbol_1434____8a8e209272 = True
    with state._heap.frame(state, (local_t2p_l10449_a454857ba6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l10449_a454857ba6_0.get()
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l10450_13c8517661_10 = _roots.bind(_Cell(value_10))
                    value_12 = _roots.keep(local_t2p_l10450_13c8517661_10)
                    value_13 = _roots.keep(value_12)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_3, value_5, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_8194c8d415 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_15_8194c8d415(state, local_t2p_l10685_0ea0e08e12_0, local_t2p_l10686_57a2b9c1fc_1, local_t2p_l10687_ec0ba5828f_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_15_8194c8d415"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_8194c8d415, unit_c8d80d90f60d
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_8194c8d415:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_c as unit_c8d80d90f60d
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_8194c8d415 = True
    with state._heap.frame(state, (local_t2p_l10685_0ea0e08e12_0, local_t2p_l10686_57a2b9c1fc_1, local_t2p_l10687_ec0ba5828f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10685_0ea0e08e12_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10686_57a2b9c1fc_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10687_ec0ba5828f_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_c8d80d90f60d.fn_t2p_rt_node24_events_ts_removeAll_10481__b48de15fa8(state, value_5, value_8, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd(state, local_t2p_l10696_8a4ea89fb0_0, local_t2p_l10697_c492f8c835_1, local_t2p_l10698_94800eb19a_2) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd, unit_de618a50001c
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd = True
    with state._heap.frame(state, (local_t2p_l10696_8a4ea89fb0_0, local_t2p_l10697_c492f8c835_1, local_t2p_l10698_94800eb19a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10696_8a4ea89fb0_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10698_94800eb19a_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = value_10.tag
                value_12 = value_11 != 0
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l10697_c492f8c835_1.get()
                        _roots.operands[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l10698_94800eb19a_2.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _roots.keep(value_14.capacity)
                        try:
                            value_14.cells.append(_Cell(value_16))
                            value_18 = _roots.keep(len(value_14.cells))
                            value_14.capacity = value_17 if value_18 <= value_17 else max(value_18, max(1, value_17 * 2))
                            if value_14.capacity != value_17:
                                value_14.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_16_96f04403dc(state, local_t2p_l10710_2e621346cb_0, local_t2p_l10711_4a1df73622_1, local_t2p_l10712_bd4b707af9_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_16_96f04403dc"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l10710_2e621346cb_0.get()
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = (value_5._fields[7].get() if value_5._addressed & (1 << 7) else value_5._fields[7])
            value_7 = _storage._copy_37f69ecb266d05(value_6, False)
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l10710_2e621346cb_0, local_t2p_l10711_4a1df73622_1, local_t2p_l10712_bd4b707af9_2, _leaf_result))
