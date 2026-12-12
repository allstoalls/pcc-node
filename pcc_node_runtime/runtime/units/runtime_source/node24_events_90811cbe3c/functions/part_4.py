# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_13_d53e35e0e2 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_13_d53e35e0e2(state):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_13_d53e35e0e2"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_13_d53e35e0e2, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_13_d53e35e0e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_13_d53e35e0e2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("nodejs.rejection")
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_1)
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _roots.keep(_Vector([value_3], 1))
                        local_t2p_l10653_8e16ec9502_4 = _roots.bind(_Cell(value_4))
                    value_6 = _roots.keep(local_t2p_l10653_8e16ec9502_4)
                    value_7 = _roots.keep(value_6)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_ec48dfa700 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_17_ec48dfa700(state, local_t2p_l10717_c2aa2715da_0, local_t2p_l10718_327fb672df_1, local_t2p_l10719_efc64fdde8_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_17_ec48dfa700"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_ec48dfa700, unit_3f738d404a83, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_ec48dfa700:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_ec48dfa700 = True
    with state._heap.frame(state, (local_t2p_l10717_c2aa2715da_0, local_t2p_l10718_327fb672df_1, local_t2p_l10719_efc64fdde8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l10717_c2aa2715da_0.get()
                        _roots.operands[-1].append(value_4)
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("defaultMaxListeners")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Cell("get")
                                value_13 = _Cell("set")
                                value_14 = _Cell("enumerable")
                                value_15 = _Vector([value_12, value_13, value_14], 3)
                                local_t2p_l10720_ff874afdc9_15 = _roots.bind(_Cell(value_15))
                            finally:
                                _roots.heap.poll()
                            value_17 = _roots.keep(local_t2p_l10720_ff874afdc9_15)
                            value_18 = _roots.keep(value_17)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l10718_327fb672df_1.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l10719_efc64fdde8_2.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(True)
                                _roots.operands[-1].append(value_26)
                                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = _roots.keep(_Vector([value_22, value_25, value_28], 3))
                                local_t2p_l10721_9577d5270c_29 = _roots.bind(_Cell(value_29))
                            value_31 = _roots.keep(local_t2p_l10721_9577d5270c_29)
                            value_32 = _roots.keep(value_31)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_property_1535____8aa0ef77ba(state, value_19, value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_8, value_11, value_35], 3))
                        local_t2p_l10722_879122d4cf_36 = _roots.bind(_Cell(value_36))
                    value_38 = _roots.keep(local_t2p_l10722_879122d4cf_36)
                    value_39 = _roots.keep(value_38)
                _roots.operands[0].append(value_39)
                return value_39
            return None
        except _Return as returned:
            return returned.value
