# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventSetPass_93fb50f1ad = False
def fn_t2p_rt_node_events_ts_jsNodeEventSetPass_93fb50f1ad(state, local_t2p_l8276_d536732219_0, local_t2p_l8277_89e88540da_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventSetPass_93fb50f1ad"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetPass_93fb50f1ad, unit_c5b759cbee62, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetPass_93fb50f1ad:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetPass_93fb50f1ad = True
    with state._heap.frame(state, (local_t2p_l8276_d536732219_0, local_t2p_l8277_89e88540da_1,)) as _roots:
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l8276_d536732219_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l8277_89e88540da_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(6).value = value_8
            finally:
                _roots.heap.poll()
            try:
                value_9 = local_t2p_l8276_d536732219_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _storage._copy_a23f0f416c0c47(value_11, False)
                local_t2p_l8278_9b2d7b0963_12 = _roots.bind(_Cell(value_12))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8278_9b2d7b0963_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_a23f0f416c0c47(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = value_15.tag
                value_17 = value_16 == 1
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l8276_d536732219_0.get()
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
                        value_23 = local_t2p_l8278_9b2d7b0963_12.get()
                        _roots.operands[-1].append(value_23)
                        if value_23.tag != 1:
                            raise PortableFault(1, None)
                        value_24 = value_23.cells[3].get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l8277_89e88540da_1.get()
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_22, value_26, value_30)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeRemoveAll_13_fcc1cdb539 = False
def fn_t2p_rt_node_events_ts_jsNodeRemoveAll_13_fcc1cdb539(state, local_t2p_l8374_2e548c28da_0, local_t2p_l8375_bdfe39ec03_1, local_t2p_l8376_1eae9992d0_2) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeRemoveAll_13_fcc1cdb539"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeRemoveAll_13_fcc1cdb539, unit_5b21311afb88, unit_98e4eb1ed938
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeRemoveAll_13_fcc1cdb539:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        _linked_fn_t2p_rt_node_events_ts_jsNodeRemoveAll_13_fcc1cdb539 = True
    with state._heap.frame(state, (local_t2p_l8374_2e548c28da_0, local_t2p_l8375_bdfe39ec03_1, local_t2p_l8376_1eae9992d0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8376_1eae9992d0_2.get()
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = _roots.keep(None)
                        try:
                            value_7 = local_t2p_l8374_2e548c28da_0.get()
                            _roots.operands[-1].append(value_7)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            _roots.operands[-1].append(value_8)
                            value_6 = value_8
                        except PortableFault as value_9:
                            value_5 = value_9
                            value_6 = None
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l8377_b0fe22a6df_10 = _roots.bind(_Cell(value_10))
                            finally:
                                _roots.heap.poll()
                            value_12 = _roots.keep(local_t2p_l8377_b0fe22a6df_10)
                            value_13 = _roots.keep(value_12)
                        if value_5 is not None:
                            raise value_5
                        value_6._cell(1).value = value_13
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8374_2e548c28da_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l8375_bdfe39ec03_1.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, value_15, value_17)
                local_t2p_l8378_2585b3ca20_18 = value_18
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8378_2585b3ca20_18
                value_21 = value_20 >= 0.0
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l8374_2e548c28da_0.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l8374_2e548c28da_0.get()
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                        _roots.operands[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l8378_2585b3ca20_18
                        value_29 = _roots.keep(value_28)
                        if math.isnan(value_29):
                            value_29 = 0
                        elif math.isinf(value_29):
                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                        else:
                            value_29 = int(value_29)
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        if value_30 < 0 or value_30 >= len(value_27.cells):
                            raise PortableFault(1, None)
                        value_31 = value_27.cells[value_30].get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_removeRoot_12319___f62b2bee8b(state, value_23, value_32)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeSetHandler_1_e911bfa806 = False
def fn_t2p_rt_node_events_ts_jsNodeSetHandler_1_e911bfa806(state, local_t2p_l8405_a3486102ae_0, local_t2p_l8406_b71e0cbc1a_1, local_t2p_l8407_f2a352882f_2) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeSetHandler_1_e911bfa806"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeSetHandler_1_e911bfa806, unit_2f696e277df8, unit_51fda80c043a, unit_5b21311afb88, unit_8bbb157562b1, unit_98e4eb1ed938, unit_c5b759cbee62, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeSetHandler_1_e911bfa806:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_2 as unit_2f696e277df8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_events_ts_jsNodeSetHandler_1_e911bfa806 = True
    with state._heap.frame(state, (local_t2p_l8405_a3486102ae_0, local_t2p_l8406_b71e0cbc1a_1, local_t2p_l8407_f2a352882f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8405_a3486102ae_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8406_b71e0cbc1a_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_handlerIndex_13410_f3b2dc4746(state, value_5, value_7)
                local_t2p_l8408_f2f13fd12a_8 = value_8
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8408_f2f13fd12a_8
                value_11 = value_10 >= 0.0
                if value_11:
                    with _roots.heap.scope_context:
                        try:
                            value_12 = local_t2p_l8405_a3486102ae_0.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = local_t2p_l8408_f2f13fd12a_8
                            value_17 = value_16
                            if math.isnan(value_17):
                                value_17 = 0
                            elif math.isinf(value_17):
                                value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                            else:
                                value_17 = int(value_17)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            if value_18 < 0 or value_18 >= len(value_15.cells):
                                raise PortableFault(1, None)
                            value_19 = value_15.cells[value_18].get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            local_t2p_l8409_7c66114584_22 = _roots.bind(_Cell(value_22))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_24 = local_t2p_l8409_7c66114584_22.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell("handler")
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_26, value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_29)
                            if value_30:
                                with _roots.heap.statement_context:
                                    value_31 = local_t2p_l8405_a3486102ae_0.get()
                                    _roots.operands[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _roots.operands[-1].append(value_32)
                                    value_33 = local_t2p_l8406_b71e0cbc1a_1.get()
                                    value_34 = _Cell(value_33)
                                    _roots.operands[-1].append(value_34)
                                    value_35 = local_t2p_l8409_7c66114584_22.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _Cell("handler")
                                    _roots.operands[-1].append(value_38)
                                    value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = _Cell(False)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_handlerCount_14577_e0410ebb27(state, value_32, value_34, value_40, value_41)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_43 = local_t2p_l8409_7c66114584_22.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell("handler")
                            _roots.operands[-1].append(value_46)
                            value_47 = local_t2p_l8407_f2a352882f_2.get()
                            _roots.operands[-1].append(value_47)
                            value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_45, value_46, value_49)
                        with _roots.heap.statement_context:
                            value_51 = local_t2p_l8409_7c66114584_22.get()
                            _roots.operands[-1].append(value_51)
                            value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                            _roots.operands[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell("handler")
                            _roots.operands[-1].append(value_54)
                            value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_53, value_54)
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_56)
                            if value_57:
                                with _roots.heap.statement_context:
                                    value_58 = local_t2p_l8405_a3486102ae_0.get()
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = local_t2p_l8406_b71e0cbc1a_1.get()
                                    value_61 = _Cell(value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = local_t2p_l8407_f2a352882f_2.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(True)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_handlerCount_14577_e0410ebb27(state, value_59, value_61, value_64, value_65)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_67 = local_t2p_l8405_a3486102ae_0.get()
                            _roots.operands[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _roots.operands[-1].append(value_68)
                            value_69 = local_t2p_l8406_b71e0cbc1a_1.get()
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            value_71 = local_t2p_l8409_7c66114584_22.get()
                            _roots.operands[-1].append(value_71)
                            value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                            _roots.operands[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _roots.operands[-1].append(value_73)
                            value_74 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc(state, value_68, value_70, value_73)
                        try:
                            return None
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_75 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_75)
                local_t2p_l8410_93144b851f_75 = _roots.bind(_Cell(value_75))
            with _roots.heap.statement_context:
                value_77 = _Cell("eventHandler")
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(0.0)
                _roots.operands[-1].append(value_78)
                value_79 = _roots.keep(local_t2p_l8410_93144b851f_75)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                def value_81(capture0):
                    def invoke(argument1, argument2):
                        return unit_2f696e277df8.fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _Cell(value_82)
                        return value_81(value_83)
                    return _Function(unit_2f696e277df8.fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426, invoke, clone, state._function_code(unit_2f696e277df8.fn_t2p_rt_node_events_ts_t2p_static_fn_1559_7aa44f7426), (state, capture0,))
                value_84 = _roots.keep(value_81(value_80))
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_77, value_78, value_85)
                _roots.operands[-1].append(value_86)
                local_t2p_l8410_93144b851f_75.value = _storage._store_37f69ecb266d05(local_t2p_l8410_93144b851f_75.value, value_86)
            with _roots.heap.statement_context:
                value_87 = local_t2p_l8410_93144b851f_75.get()
                _roots.operands[-1].append(value_87)
                value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell("handler")
                _roots.operands[-1].append(value_90)
                value_91 = local_t2p_l8407_f2a352882f_2.get()
                _roots.operands[-1].append(value_91)
                value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_89, value_90, value_93)
            with _roots.heap.statement_context:
                value_95 = local_t2p_l8405_a3486102ae_0.get()
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = local_t2p_l8406_b71e0cbc1a_1.get()
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = local_t2p_l8410_93144b851f_75.get()
                _roots.operands[-1].append(value_99)
                value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(False)
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(False)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(False)
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(False)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(False)
                _roots.operands[-1].append(value_106)
                value_107 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad(state, value_96, value_98, value_101, value_102, value_103, value_104, value_105, value_106)
            with _roots.heap.statement_context:
                value_108 = local_t2p_l8405_a3486102ae_0.get()
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(value_108)
                _roots.operands[-1].append(value_109)
                value_110 = local_t2p_l8406_b71e0cbc1a_1.get()
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = local_t2p_l8410_93144b851f_75.get()
                _roots.operands[-1].append(value_112)
                value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                _roots.operands[-1].append(value_113)
                value_114 = _Cell(value_113)
                _roots.operands[-1].append(value_114)
                value_115 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc(state, value_109, value_111, value_114)
            return None
        except _Return as returned:
            return returned.value
