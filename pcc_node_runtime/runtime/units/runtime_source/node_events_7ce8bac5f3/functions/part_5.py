# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_events_ts_ignoreAdded_8366___f015b520c5(state, local_t2p_l8298_3deb5fa819_0, local_t2p_l8299_56a9932a2b_1, local_t2p_l8300_abd0db6430_2, local_t2p_l8301_1857a8a9d8_3, local_t2p_l8302_a046979d51_4, local_t2p_l8303_cd9c20319f_5, local_t2p_l8304_d892cfca38_6) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_ignoreAdded_8366___f015b520c5"
    with state._heap.frame(state, (local_t2p_l8298_3deb5fa819_0, local_t2p_l8299_56a9932a2b_1, local_t2p_l8300_abd0db6430_2, local_t2p_l8301_1857a8a9d8_3, local_t2p_l8302_a046979d51_4, local_t2p_l8303_cd9c20319f_5, local_t2p_l8304_d892cfca38_6,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e = False
def fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e(state, local_t2p_l8311_475b65d8dc_0):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e, unit_2f696e277df8, unit_49c1a88cceb2, unit_7daeed7bac6d, unit_98e4eb1ed938, unit_c5b759cbee62, unit_d0d8ed127708
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_2 as unit_2f696e277df8
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3 import types as unit_49c1a88cceb2
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_4 as unit_7daeed7bac6d
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_c as unit_d0d8ed127708
        _linked_fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e = True
    with state._heap.frame(state, (local_t2p_l8311_475b65d8dc_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l8311_475b65d8dc_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        _roots.operands[-1].append(value_3)
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l8312_526d0d90c0_4 = _roots.bind(_Cell(value_4))
                            finally:
                                _roots.heap.poll()
                            value_6 = _roots.keep(local_t2p_l8312_526d0d90c0_4)
                            value_7 = _roots.keep(value_6)
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l8313_9011533cc8_8 = _roots.bind(_Cell(value_8))
                            finally:
                                _roots.heap.poll()
                            value_10 = _roots.keep(local_t2p_l8313_9011533cc8_8)
                            value_11 = _roots.keep(value_10)
                        def value_12():
                            def invoke(argument0, argument1):
                                return unit_2f696e277df8.fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_12()
                            return _Function(unit_2f696e277df8.fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f, invoke, clone, state._function_code(unit_2f696e277df8.fn_t2p_rt_node_events_ts_defaultEvent_8606__316d2d940f), (state, ))
                        value_13 = _roots.keep(value_12())
                        def value_14():
                            def invoke(argument0, argument1, argument2, argument3, argument4, argument5, argument6):
                                return fn_t2p_rt_node_events_ts_ignoreAdded_8366___f015b520c5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                return value_14()
                            return _Function(fn_t2p_rt_node_events_ts_ignoreAdded_8366___f015b520c5, invoke, clone, state._function_code(fn_t2p_rt_node_events_ts_ignoreAdded_8366___f015b520c5), (state, ))
                        value_15 = _roots.keep(value_14())
                        def value_16():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_ignoreRemoved_8509_b5dba091aa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_16()
                            return _Function(unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_ignoreRemoved_8509_b5dba091aa, invoke, clone, state._function_code(unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_ignoreRemoved_8509_b5dba091aa), (state, ))
                        value_17 = _roots.keep(value_16())
                        def value_18():
                            def invoke(argument0):
                                return unit_7daeed7bac6d.fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4(state, _Cell(argument0))
                            def clone():
                                return value_18()
                            return _Function(unit_7daeed7bac6d.fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4, invoke, clone, state._function_code(unit_7daeed7bac6d.fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4), (state, ))
                        value_19 = _roots.keep(value_18())
                        def value_20():
                            def invoke(argument0, argument1):
                                return unit_c5b759cbee62.fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_20()
                            return _Function(unit_c5b759cbee62.fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76, invoke, clone, state._function_code(unit_c5b759cbee62.fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76), (state, ))
                        value_21 = _roots.keep(value_20())
                        value_22 = _roots.keep(unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_JsNodeTarget_1684__7ec7e8bcaa(value_3, value_7, value_11, 10.0, False, value_13, value_15, value_17, value_19, value_21))
                        local_t2p_l8314_ee1e66aaf8_22 = _roots.bind(_Cell(value_22))
                    value_24 = _roots.keep(local_t2p_l8314_ee1e66aaf8_22)
                    value_25 = _roots.keep(value_24)
                local_t2p_l8315_2e0ca524cc_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = _roots.keep(None)
                try:
                    value_29 = local_t2p_l8315_2e0ca524cc_25.get()
                    _roots.operands[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _roots.operands[-1].append(value_30)
                    value_28 = value_30
                except PortableFault as value_31:
                    value_27 = value_31
                    value_28 = None
                value_32 = local_t2p_l8315_2e0ca524cc_25.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2, argument3, argument4, argument5, argument6, argument7):
                        return unit_d0d8ed127708.fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(unit_d0d8ed127708.fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6, invoke, clone, state._function_code(unit_d0d8ed127708.fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                if value_27 is not None:
                    raise value_27
                value_28._cell(6).value = value_37
            try:
                value_38 = local_t2p_l8315_2e0ca524cc_25.get()
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, local_t2p_l8316_e6b32c2352_0, local_t2p_l8317_8179a996fd_1) -> float:
    "Generated function: fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59"
    with state._heap.frame(state, (local_t2p_l8316_e6b32c2352_0, local_t2p_l8317_8179a996fd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8318_3f1bd9017e_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l8318_3f1bd9017e_2
                            value_5 = local_t2p_l8316_e6b32c2352_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l8316_e6b32c2352_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l8318_3f1bd9017e_2
                                value_19 = _roots.keep(value_18)
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l8317_8179a996fd_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l8318_3f1bd9017e_2
                                        return value_26
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l8318_3f1bd9017e_2
                                value_28 = value_27 + 1.0
                                local_t2p_l8318_3f1bd9017e_2 = value_28
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_29 = -(1.0)
                return value_29
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad = False
def fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad(state, local_t2p_l8333_cab675d962_0, local_t2p_l8334_f317212472_1, local_t2p_l8335_1966417e4e_2, local_t2p_l8336_59c0c9c4c9_3, local_t2p_l8337_23e0a4a90e_4, local_t2p_l8338_c47464cb9a_5, local_t2p_l8339_21f571f301_6, local_t2p_l8340_bbf218c1f8_7) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad, unit_0a5539e10ed5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_7 as unit_0a5539e10ed5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad = True
    with state._heap.frame(state, (local_t2p_l8333_cab675d962_0, local_t2p_l8334_f317212472_1, local_t2p_l8335_1966417e4e_2, local_t2p_l8336_59c0c9c4c9_3, local_t2p_l8337_23e0a4a90e_4, local_t2p_l8338_c47464cb9a_5, local_t2p_l8339_21f571f301_6, local_t2p_l8340_bbf218c1f8_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l8333_cab675d962_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l8334_f317212472_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l8335_1966417e4e_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l8336_59c0c9c4c9_3.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l8337_23e0a4a90e_4.get()
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l8338_c47464cb9a_5.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l8339_21f571f301_6.get()
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l8340_bbf218c1f8_7.get()
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(False)
                _roots.operands[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_0a5539e10ed5.fn_t2p_rt_node_events_ts_jsNodeAddWithWeak__840669b42d(state, value_10, value_12, value_15, value_17, value_19, value_21, value_23, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_unlink_12004____f4828478e9(state, local_t2p_l8358_05cc65efe3_0) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_unlink_12004____f4828478e9"
    with state._heap.frame(state, (local_t2p_l8358_05cc65efe3_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l8358_05cc65efe3_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _storage._copy_9539da2b88e4f3(value_4, False)
                local_t2p_l8359_739e637201_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            try:
                value_7 = local_t2p_l8358_05cc65efe3_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _storage._copy_9539da2b88e4f3(value_9, False)
                local_t2p_l8360_2384f4814a_10 = _roots.bind(_Cell(value_10))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8359_739e637201_5.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_9539da2b88e4f3(value_12, _roots.operands[-1])
                value_14 = value_13 == 1
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l8359_739e637201_5.get()
                            if value_17.tag != 1:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_16 = value_19
                        except PortableFault as value_20:
                            value_15 = value_20
                            value_16 = None
                        value_21 = local_t2p_l8360_2384f4814a_10.get()
                        value_22 = _storage._copy_9539da2b88e4f3(value_21, False)
                        if value_15 is not None:
                            raise value_15
                        value_16._cell(1).value = _storage._store_9539da2b88e4f3(value_16._cell(1).value, value_22)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l8360_2384f4814a_10.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._read_tag_9539da2b88e4f3(value_23, _roots.operands[-1])
                value_25 = value_24 == 1
                if value_25:
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l8360_2384f4814a_10.get()
                            if value_28.tag != 1:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_27 = value_30
                        except PortableFault as value_31:
                            value_26 = value_31
                            value_27 = None
                        value_32 = local_t2p_l8359_739e637201_5.get()
                        value_33 = _storage._copy_9539da2b88e4f3(value_32, False)
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(0).value = _storage._store_9539da2b88e4f3(value_27._cell(0).value, value_33)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_34 = None
                try:
                    value_36 = local_t2p_l8358_05cc65efe3_0.get()
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    value_35 = value_37
                except PortableFault as value_38:
                    value_34 = value_38
                    value_35 = None
                if value_34 is not None:
                    raise value_34
                value_35._cell(3).value = True
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_handlerIndex_13410_f3b2dc4746(state, local_t2p_l8379_ded0de934d_0, local_t2p_l8380_ca2d90a2a3_1) -> float:
    "Generated function: fn_t2p_rt_node_events_ts_handlerIndex_13410_f3b2dc4746"
    with state._heap.frame(state, (local_t2p_l8379_ded0de934d_0, local_t2p_l8380_ca2d90a2a3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8381_b9bb0d1dd1_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l8381_b9bb0d1dd1_2
                            value_5 = local_t2p_l8379_ded0de934d_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l8379_ded0de934d_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l8381_b9bb0d1dd1_2
                                value_19 = _roots.keep(value_18)
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l8380_ca2d90a2a3_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l8381_b9bb0d1dd1_2
                                        return value_26
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l8381_b9bb0d1dd1_2
                                value_28 = value_27 + 1.0
                                local_t2p_l8381_b9bb0d1dd1_2 = value_28
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_29 = -(1.0)
                return value_29
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
