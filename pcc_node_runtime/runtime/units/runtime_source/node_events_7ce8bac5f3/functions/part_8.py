# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEvent_2998___cc2ba1694c = False
def fn_t2p_rt_node_events_ts_jsNodeEvent_2998___cc2ba1694c(state, local_t2p_l8241_6d55c73cdc_0, local_t2p_l8242_8bbb69ed67_1, local_t2p_l8243_22a4b76303_2):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEvent_2998___cc2ba1694c"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEvent_2998___cc2ba1694c, unit_51fda80c043a, unit_c5b759cbee62
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEvent_2998___cc2ba1694c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        _linked_fn_t2p_rt_node_events_ts_jsNodeEvent_2998___cc2ba1694c = True
    with state._heap.frame(state, (local_t2p_l8241_6d55c73cdc_0, local_t2p_l8242_8bbb69ed67_1, local_t2p_l8243_22a4b76303_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("uninstalled Event view")
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l8244_b5b0add65a_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l8244_b5b0add65a_7)
                    value_10 = _roots.keep(value_9)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_5, value_6, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l8241_6d55c73cdc_0.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l8242_8bbb69ed67_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l8243_22a4b76303_2.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49(state, value_14, value_16, value_19, value_21)
                _roots.operands[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventPrevent_9e81df53d8 = False
def fn_t2p_rt_node_events_ts_jsNodeEventPrevent_9e81df53d8(state, local_t2p_l8285_a4008fbf36_0) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventPrevent_9e81df53d8"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventPrevent_9e81df53d8, unit_2f696e277df8
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventPrevent_9e81df53d8:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_2 as unit_2f696e277df8
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventPrevent_9e81df53d8 = True
    with state._heap.frame(state, (local_t2p_l8285_a4008fbf36_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8285_a4008fbf36_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[9].get() if value_3._addressed & (1 << 9) else value_3._fields[9])
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l8285_a4008fbf36_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _roots.operands[-1].append(value_7)
                    value_8 = unit_2f696e277df8.fn_t2p_rt_node_events_ts_jsNodeEventPassive_6f035f536f(state, value_7)
                    value_9 = _roots.keep(not (value_8))
                    value_5 = value_9
                if value_5:
                    try:
                        value_10 = None
                        try:
                            value_12 = local_t2p_l8285_a4008fbf36_0.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_11 = value_13
                        except PortableFault as value_14:
                            value_10 = value_14
                            value_11 = None
                        if value_10 is not None:
                            raise value_10
                        value_11._cell(10).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEmit_20240___575087be47 = False
def fn_t2p_rt_node_events_ts_jsNodeEmit_20240___575087be47(state, local_t2p_l8447_cfc8d45eab_0, local_t2p_l8448_7c010cded7_1, local_t2p_l8449_4cb3a90cc4_2) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEmit_20240___575087be47"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEmit_20240___575087be47, unit_54533631612d, unit_62e7f3cd3e6b, unit_98e4eb1ed938, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEmit_20240___575087be47:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_3 as unit_62e7f3cd3e6b
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node_events_ts_jsNodeEmit_20240___575087be47 = True
    with state._heap.frame(state, (local_t2p_l8447_cfc8d45eab_0, local_t2p_l8448_7c010cded7_1, local_t2p_l8449_4cb3a90cc4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8447_cfc8d45eab_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8448_7c010cded7_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b(state, value_5, value_7)
                value_9 = value_8 > 0.0
                local_t2p_l8450_2009477abd_9 = value_9
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8447_cfc8d45eab_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l8448_7c010cded7_1.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l8449_4cb3a90cc4_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_54533631612d.fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f(state)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(False)
                _roots.operands[-1].append(value_22)
                value_23 = unit_62e7f3cd3e6b.fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b(state, value_12, value_16, value_19, value_21, value_22)
            try:
                value_24 = local_t2p_l8450_2009477abd_9
                return value_24
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
