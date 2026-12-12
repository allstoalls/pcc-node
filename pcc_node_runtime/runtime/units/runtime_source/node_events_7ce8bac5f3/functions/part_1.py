# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventAssignT_dace901997 = False
def fn_t2p_rt_node_events_ts_jsNodeEventAssignT_dace901997(state, local_t2p_l8261_b8cf099be3_0, local_t2p_l8262_f8cf887da0_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventAssignT_dace901997"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventAssignT_dace901997, unit_a3f5c78ce292, unit_c5b759cbee62
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventAssignT_dace901997:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventAssignT_dace901997 = True
    with state._heap.frame(state, (local_t2p_l8261_b8cf099be3_0, local_t2p_l8262_f8cf887da0_1,)) as _roots:
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l8261_b8cf099be3_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l8262_f8cf887da0_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(2).value = value_8
            finally:
                _roots.heap.poll()
            try:
                value_9 = local_t2p_l8261_b8cf099be3_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _storage._copy_a23f0f416c0c47(value_11, False)
                local_t2p_l8263_62901985b7_12 = _roots.bind(_Cell(value_12))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8263_62901985b7_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_a23f0f416c0c47(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = value_15.tag
                value_17 = value_16 == 1
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l8261_b8cf099be3_0.get()
                        _roots.operands[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l8263_62901985b7_12.get()
                        _roots.operands[-1].append(value_23)
                        if value_23.tag != 1:
                            raise PortableFault(1, None)
                        value_24 = value_23.cells[0].get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l8262_f8cf887da0_1.get()
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_22, value_26, value_30)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3 = False
def fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3(state, local_t2p_l8483_46c639416f_0, local_t2p_l8484_8f9e1104d1_1, local_t2p_l8485_293ddac7e4_2):
    "Generated function: fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3"
    global _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3 = True
    with state._heap.frame(state, (local_t2p_l8483_46c639416f_0, local_t2p_l8484_8f9e1104d1_1, local_t2p_l8485_293ddac7e4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8483_46c639416f_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l8485_293ddac7e4_2.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(0.0)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l8486_032807d4e6_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l8486_032807d4e6_16)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_8, value_10, value_20)
                _roots.operands[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            return None
        except _Return as returned:
            return returned.value
