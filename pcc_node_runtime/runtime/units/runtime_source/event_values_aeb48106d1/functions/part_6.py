# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63 = False
def fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63(state):
    "Generated function: fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63"
    global _linked_fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63, unit_232313f05355, unit_27fb40dbd33b, unit_51fda80c043a, unit_8bbb157562b1, unit_c5b759cbee62, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1 import types as unit_27fb40dbd33b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_1)
                        value_2 = _Cell(value_1)
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_2, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(False)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49(state, value_8, value_9, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l8737_6cfdc998f5_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l8737_6cfdc998f5_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(unit_27fb40dbd33b.Type_t2p_rt_event_values_ts_EventView_1443____937bed34fb("", value_13, value_14, "", "", value_15, value_21, False))
                        local_t2p_l8738_e747ce99f1_22 = _roots.bind(_Cell(value_22))
                    value_24 = _roots.keep(local_t2p_l8738_e747ce99f1_22)
                    value_25 = _roots.keep(value_24)
                _roots.operands[0].append(value_25)
                return value_25
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924(state, local_t2p_l8863_b532afab04_0, local_t2p_l8864_2f6146a932_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924, unit_2850828febfe, unit_8fb664fd1361, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924 = True
    with state._heap.frame(state, (local_t2p_l8863_b532afab04_0, local_t2p_l8864_2f6146a932_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8863_b532afab04_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8863_b532afab04_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("target")
                _roots.operands[-1].append(value_10)
                value_11 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9(state, local_t2p_l8871_f98436e6e1_0, local_t2p_l8872_27c61a065b_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9, unit_85937ab24578, unit_8fb664fd1361, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9 = True
    with state._heap.frame(state, (local_t2p_l8871_f98436e6e1_0, local_t2p_l8872_27c61a065b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8871_f98436e6e1_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8871_f98436e6e1_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("bubbles")
                _roots.operands[-1].append(value_10)
                value_11 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[11].get() if value_14._addressed & (1 << 11) else value_14._fields[11])
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_values_ts_emptyView_3763____05facbcccd(state):
    "Generated function: fn_t2p_rt_event_values_ts_emptyView_3763____05facbcccd"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_c30f59324c = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_c30f59324c(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_c30f59324c"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_c30f59324c, unit_85937ab24578
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_c30f59324c:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_c30f59324c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_85937ab24578.fn_t2p_rt_event_values_ts_slots_2808___init_aafcc21c55(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_23ebb0b769(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_23ebb0b769"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_values_ts_emptyView_3763____05facbcccd(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
