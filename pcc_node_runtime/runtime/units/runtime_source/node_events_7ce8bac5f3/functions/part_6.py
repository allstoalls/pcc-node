# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventState_6_6af83ee2ad = False
def fn_t2p_rt_node_events_ts_jsNodeEventState_6_6af83ee2ad(state, local_t2p_l8284_7ebb15881a_0):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventState_6_6af83ee2ad"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventState_6_6af83ee2ad, unit_54533631612d, unit_73e301235121, unit_d6ad5c721262
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventState_6_6af83ee2ad:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_events_7ce8bac5f3 as unit_d6ad5c721262
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventState_6_6af83ee2ad = True
    with state._heap.frame(state, (local_t2p_l8284_7ebb15881a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8284_7ebb15881a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = state.global_t2p_rt_node_events_ts_events_2557____a4d3817152.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = local_t2p_l8284_7ebb15881a_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _roots.operands[-1].append(value_8)
                    if not isinstance(value_6, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_6.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                    value_9 = id(value_8) in value_6.entries
                    value_5 = value_9
                if value_5:
                    with _roots.heap.statement_context:
                        value_10 = state.global_t2p_rt_node_events_ts_events_2557____a4d3817152.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l8284_7ebb15881a_0.get()
                        _roots.operands[-1].append(value_11)
                        if value_11.tag != 6:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_54533631612d.fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f(state)
                        _roots.operands[-1].append(value_13)
                        if not isinstance(value_10, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_10.check(state._heap, value_12, 1, "t2p: invalid weak-table handle")
                        value_14 = _roots.keep(value_10.entries.get(id(value_12)))
                        if value_14 is None:
                            value_15 = value_13
                        else:
                            value_15 = value_14[1]
                        value_16 = _roots.keep(value_15)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = _Cell("t2p: Event state needs a registered identity")
                _roots.operands[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_17)
                _roots.operands[-1].append(value_18)
            with _roots.heap.statement_context:
                value_19 = unit_54533631612d.fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f(state)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventStopImm_d4148d9776 = False
def fn_t2p_rt_node_events_ts_jsNodeEventStopImm_d4148d9776(state, local_t2p_l8287_05b8884359_0) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventStopImm_d4148d9776"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventStopImm_d4148d9776, unit_0a5539e10ed5
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventStopImm_d4148d9776:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_7 as unit_0a5539e10ed5
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventStopImm_d4148d9776 = True
    with state._heap.frame(state, (local_t2p_l8287_05b8884359_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l8287_05b8884359_0.get()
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
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8287_05b8884359_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_0a5539e10ed5.fn_t2p_rt_node_events_ts_jsNodeEventMarkImm_1f5966e433(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeDispatch_204_4b1f9b5fd0 = False
def fn_t2p_rt_node_events_ts_jsNodeDispatch_204_4b1f9b5fd0(state, local_t2p_l8451_45c8672b5a_0, local_t2p_l8452_91a314dcf4_1) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeDispatch_204_4b1f9b5fd0"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeDispatch_204_4b1f9b5fd0, unit_54533631612d, unit_62e7f3cd3e6b, unit_73e301235121, unit_a98702188f29
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeDispatch_204_4b1f9b5fd0:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_3 as unit_62e7f3cd3e6b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_b as unit_a98702188f29
        _linked_fn_t2p_rt_node_events_ts_jsNodeDispatch_204_4b1f9b5fd0 = True
    with state._heap.frame(state, (local_t2p_l8451_45c8672b5a_0, local_t2p_l8452_91a314dcf4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8452_91a314dcf4_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_54533631612d.fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9(state, value_4)
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: recursive Event dispatch needs its native error adapter")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8452_91a314dcf4_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_62e7f3cd3e6b.fn_t2p_rt_node_events_ts_jsNodeEventType_46_c687a2bda0(state, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l8453_42fec50b52_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8453_42fec50b52_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 != 4
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = _Cell("t2p: Event dispatch needs an original string type")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                        _roots.operands[-1].append(value_16)
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l8451_45c8672b5a_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l8453_42fec50b52_10.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l8452_91a314dcf4_1.get()
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l8452_91a314dcf4_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = unit_62e7f3cd3e6b.fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b(state, value_18, value_21, value_26, value_28, value_29)
            with _roots.heap.statement_context:
                value_31 = local_t2p_l8452_91a314dcf4_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventDefault_5fb903ac2f(state, value_32)
                value_34 = _roots.keep(not (value_33))
                return value_34
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_t2p_static_fn_1614_3899df120e(state, local_t2p_l8474_6870e16d1b_0, local_t2p_l8475_b3c04cb184_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_t2p_static_fn_1614_3899df120e"
    with state._heap.frame(state, (local_t2p_l8474_6870e16d1b_0, local_t2p_l8475_b3c04cb184_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8474_6870e16d1b_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8475_b3c04cb184_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
            return None
        except _Return as returned:
            return returned.value
