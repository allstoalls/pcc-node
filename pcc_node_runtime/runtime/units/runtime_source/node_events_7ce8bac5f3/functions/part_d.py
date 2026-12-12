# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f = False
def fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f(state):
    "Generated function: fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f"
    global _linked_fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f, unit_49c1a88cceb2, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3 import types as unit_49c1a88cceb2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_JsNodeEventSlots_6_1c13b583f4(0, [])
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_4)
                        value_5 = _roots.keep(unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_JsNodeEvent_966____986d98086e(value_1, value_2, "", value_3, value_4, False, False, False, False, False, False, False, False))
                        local_t2p_l8240_abd4555eb9_5 = _roots.bind(_Cell(value_5))
                    value_7 = _roots.keep(local_t2p_l8240_abd4555eb9_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9 = False
def fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9(state, local_t2p_l8269_acc55aca3c_0) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9 = True
    with state._heap.frame(state, (local_t2p_l8269_acc55aca3c_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l8269_acc55aca3c_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _storage._copy_a23f0f416c0c47(value_4, False)
                local_t2p_l8270_93f8590b5b_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8270_93f8590b5b_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_a23f0f416c0c47(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 1
                if value_10:
                    value_12 = local_t2p_l8269_acc55aca3c_0.get()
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
                    value_17 = local_t2p_l8270_93f8590b5b_5.get()
                    _roots.operands[-1].append(value_17)
                    if value_17.tag != 1:
                        raise PortableFault(1, None)
                    value_18 = value_17.cells[2].get()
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
                    value_24 = local_t2p_l8269_acc55aca3c_0.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                    value_11 = value_26
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventInit_75_23674bb744 = False
def fn_t2p_rt_node_events_ts_jsNodeEventInit_75_23674bb744(state, local_t2p_l8288_c93310814b_0, local_t2p_l8289_b65e82293f_1, local_t2p_l8290_0888aa4213_2, local_t2p_l8291_450948a8a1_3) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventInit_75_23674bb744"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventInit_75_23674bb744, unit_7b56a4c5dd84
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventInit_75_23674bb744:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_1 as unit_7b56a4c5dd84
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventInit_75_23674bb744 = True
    with state._heap.frame(state, (local_t2p_l8288_c93310814b_0, local_t2p_l8289_b65e82293f_1, local_t2p_l8290_0888aa4213_2, local_t2p_l8291_450948a8a1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8288_c93310814b_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9(state, value_6)
                if value_7:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8288_c93310814b_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l8289_b65e82293f_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_7b56a4c5dd84.fn_t2p_rt_node_events_ts_jsNodeEventAssignT_dace901997(state, value_9, value_11)
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l8288_c93310814b_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l8290_0888aa4213_2.get()
                if value_13 is not None:
                    raise value_13
                value_14._cell(11).value = value_18
            finally:
                _roots.heap.poll()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l8288_c93310814b_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l8291_450948a8a1_3.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(9).value = value_24
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_jsNodeEventNames_9_c87bb30406(state, local_t2p_l8322_c4242f5c74_0):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventNames_9_c87bb30406"
    with state._heap.frame(state, (local_t2p_l8322_c4242f5c74_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l8323_c2eaa1a26d_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l8323_c2eaa1a26d_2)
                    value_5 = _roots.keep(value_4)
                local_t2p_l8324_b434c91e5a_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8325_4ac856f758_6 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l8325_4ac856f758_6
                            value_9 = local_t2p_l8322_c4242f5c74_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_8 < value_15
                            value_17 = value_16
                        finally:
                            _roots.heap.poll()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_18 = local_t2p_l8324_b434c91e5a_5.get()
                                _roots.operands[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = local_t2p_l8322_c4242f5c74_0.get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                _roots.operands[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = local_t2p_l8325_4ac856f758_6
                                value_25 = _roots.keep(value_24)
                                if math.isnan(value_25):
                                    value_25 = 0
                                elif math.isinf(value_25):
                                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                else:
                                    value_25 = int(value_25)
                                value_26 = int(value_25) & ((1 << 64) - 1)
                                if value_26 < 0 or value_26 >= len(value_23.cells):
                                    raise PortableFault(1, None)
                                value_27 = value_23.cells[value_26].get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                value_30 = _roots.keep(value_19.capacity)
                                try:
                                    value_19.cells.append(_Cell(value_29))
                                    value_31 = _roots.keep(len(value_19.cells))
                                    value_19.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                                    if value_19.capacity != value_30:
                                        value_19.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_32 = local_t2p_l8325_4ac856f758_6
                                value_33 = value_32 + 1.0
                                local_t2p_l8325_4ac856f758_6 = value_33
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_34 = local_t2p_l8324_b434c91e5a_5.get()
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2 = False
def fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2(state, local_t2p_l8476_657c73fe76_0, local_t2p_l8477_5a453b852b_1, local_t2p_l8478_ea71bd7024_2):
    "Generated function: fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2"
    global _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5b759cbee62
    if not _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2 = True
    with state._heap.frame(state, (local_t2p_l8476_657c73fe76_0, local_t2p_l8477_5a453b852b_1, local_t2p_l8478_ea71bd7024_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8476_657c73fe76_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8478_ea71bd7024_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_report_16080____d7bcab9242(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
