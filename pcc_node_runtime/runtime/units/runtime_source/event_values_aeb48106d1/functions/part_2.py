# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_jsEventNativeKey__015022e180 = False
def fn_t2p_rt_event_values_ts_jsEventNativeKey__015022e180(state, local_t2p_l8736_df3ac8bea4_0):
    "Generated function: fn_t2p_rt_event_values_ts_jsEventNativeKey__015022e180"
    global _linked_fn_t2p_rt_event_values_ts_jsEventNativeKey__015022e180, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_jsEventNativeKey__015022e180:
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_jsEventNativeKey__015022e180 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = state.global_t2p_rt_event_values_ts_symbolValues_2045_7111d644ce.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = local_t2p_l8736_df3ac8bea4_0.get()
            value_5 = value_4
            if math.isnan(value_5):
                value_5 = 0
            elif math.isinf(value_5):
                value_5 = ((1 << 64) - 1) if value_5 > 0 else 0
            else:
                value_5 = int(value_5)
            value_6 = int(value_5) & ((1 << 64) - 1)
            if value_6 < 0 or value_6 >= len(value_3.cells):
                raise PortableFault(1, None)
            value_7 = value_3.cells[value_6].get()
            value_8 = _storage._copy_37f69ecb266d05(value_7, False)
            _leaf_result = value_8
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8736_df3ac8bea4_0, _leaf_result))

_linked_fn_t2p_rt_event_values_ts_install_14615____044c96d7c4 = False
def fn_t2p_rt_event_values_ts_install_14615____044c96d7c4(state) -> None:
    "Generated function: fn_t2p_rt_event_values_ts_install_14615____044c96d7c4"
    global _linked_fn_t2p_rt_event_values_ts_install_14615____044c96d7c4, unit_096e290c9461, unit_2850828febfe, unit_4594cbb4be20, unit_49f9072a3d15, unit_6a3c49a34b26, unit_6cb9d543971e, unit_706d868a4c67, unit_85937ab24578, unit_8bbb157562b1, unit_8fb664fd1361, unit_978244ecfe9e, unit_97bdf51e12f3, unit_bf9e4591bfd5, unit_e755a5ba5b90, unit_ea26b4595e7f, unit_f16e77630568, unit_f644a50f4ecd
    if not _linked_fn_t2p_rt_event_values_ts_install_14615____044c96d7c4:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_6 as unit_096e290c9461
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_8 as unit_4594cbb4be20
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_3 as unit_49f9072a3d15
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_a as unit_706d868a4c67
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_e as unit_97bdf51e12f3
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_c as unit_bf9e4591bfd5
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_7 as unit_e755a5ba5b90
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_4 as unit_ea26b4595e7f
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_d as unit_f644a50f4ecd
        _linked_fn_t2p_rt_event_values_ts_install_14615____044c96d7c4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_event_values_ts_installed_3468____02c414a9a3.get()
                if value_1:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                state.global_t2p_rt_event_values_ts_installed_3468____02c414a9a3.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_2 = _Cell("Event")
                _roots.operands[-1].append(value_2)
                value_3 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381, invoke, clone, state._function_code(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_97bdf51e12f3.fn_t2p_rt_event_values_ts_constructor_13310_027b82122b(state, value_2, value_4, value_6, value_9)
                _roots.operands[-1].append(value_10)
                state.global_t2p_rt_event_values_ts_eventConstructor__21ab92bf53.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_event_values_ts_eventConstructor__21ab92bf53.value, value_10)
            with _roots.heap.statement_context:
                value_11 = _Cell("CustomEvent")
                _roots.operands[-1].append(value_11)
                value_12 = state.global_t2p_rt_event_values_ts_customPrototype_3_d37f40539e.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = state.global_t2p_rt_event_values_ts_eventConstructor__21ab92bf53.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17():
                    def invoke(argument0, argument1):
                        return unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_17()
                    return _Function(unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97, invoke, clone, state._function_code(unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_97bdf51e12f3.fn_t2p_rt_event_values_ts_constructor_13310_027b82122b(state, value_11, value_13, value_16, value_19)
                _roots.operands[-1].append(value_20)
                state.global_t2p_rt_event_values_ts_customConstructor_979d825701.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_event_values_ts_customConstructor_979d825701.value, value_20)
            with _roots.heap.statement_context:
                value_21 = _Cell("MessageEvent")
                _roots.operands[-1].append(value_21)
                value_22 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = state.global_t2p_rt_event_values_ts_eventConstructor__21ab92bf53.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27():
                    def invoke(argument0, argument1):
                        return unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_27()
                    return _Function(unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771, invoke, clone, state._function_code(unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771), (state, ))
                value_28 = _roots.keep(value_27())
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_97bdf51e12f3.fn_t2p_rt_event_values_ts_constructor_13310_027b82122b(state, value_21, value_23, value_26, value_29)
                _roots.operands[-1].append(value_30)
                state.global_t2p_rt_event_values_ts_messageConstructo_f5be086b71.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_event_values_ts_messageConstructo_f5be086b71.value, value_30)
            try:
                local_t2p_l8834_9296554949_30 = "Event.prototype"
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_32 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l8834_9296554949_30
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell("type")
                _roots.operands[-1].append(value_36)
                def value_37():
                    def invoke(argument0, argument1):
                        return unit_97bdf51e12f3.fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_37()
                    return _Function(unit_97bdf51e12f3.fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f, invoke, clone, state._function_code(unit_97bdf51e12f3.fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f), (state, ))
                value_38 = _roots.keep(value_37())
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_33, value_35, value_36, value_39, value_41)
            with _roots.heap.statement_context:
                value_43 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l8834_9296554949_30
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell("target")
                _roots.operands[-1].append(value_47)
                def value_48():
                    def invoke(argument0, argument1):
                        return unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_48()
                    return _Function(unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884, invoke, clone, state._function_code(unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884), (state, ))
                value_49 = _roots.keep(value_48())
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_44, value_46, value_47, value_50, value_52)
            with _roots.heap.statement_context:
                value_54 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l8834_9296554949_30
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell("srcElement")
                _roots.operands[-1].append(value_58)
                def value_59():
                    def invoke(argument0, argument1):
                        return unit_096e290c9461.fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_59()
                    return _Function(unit_096e290c9461.fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924, invoke, clone, state._function_code(unit_096e290c9461.fn_t2p_rt_event_values_ts_t2p_static_fn_155_04462ef924), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_55, value_57, value_58, value_61, value_63)
            with _roots.heap.statement_context:
                value_65 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l8834_9296554949_30
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell("currentTarget")
                _roots.operands[-1].append(value_69)
                def value_70():
                    def invoke(argument0, argument1):
                        return unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_70()
                    return _Function(unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495, invoke, clone, state._function_code(unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495), (state, ))
                value_71 = _roots.keep(value_70())
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_66, value_68, value_69, value_72, value_74)
            with _roots.heap.statement_context:
                value_76 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = local_t2p_l8834_9296554949_30
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell("eventPhase")
                _roots.operands[-1].append(value_80)
                def value_81():
                    def invoke(argument0, argument1):
                        return unit_6cb9d543971e.fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_81()
                    return _Function(unit_6cb9d543971e.fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d, invoke, clone, state._function_code(unit_6cb9d543971e.fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d), (state, ))
                value_82 = _roots.keep(value_81())
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_77, value_79, value_80, value_83, value_85)
            with _roots.heap.statement_context:
                value_87 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = local_t2p_l8834_9296554949_30
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell("cancelable")
                _roots.operands[-1].append(value_91)
                def value_92():
                    def invoke(argument0, argument1):
                        return unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_92()
                    return _Function(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8, invoke, clone, state._function_code(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8), (state, ))
                value_93 = _roots.keep(value_92())
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_88, value_90, value_91, value_94, value_96)
            with _roots.heap.statement_context:
                value_98 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = local_t2p_l8834_9296554949_30
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell("bubbles")
                _roots.operands[-1].append(value_102)
                def value_103():
                    def invoke(argument0, argument1):
                        return unit_096e290c9461.fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_103()
                    return _Function(unit_096e290c9461.fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9, invoke, clone, state._function_code(unit_096e290c9461.fn_t2p_rt_event_values_ts_t2p_static_fn_164_445c2a4bf9), (state, ))
                value_104 = _roots.keep(value_103())
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_99, value_101, value_102, value_105, value_107)
            with _roots.heap.statement_context:
                value_109 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_109)
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = local_t2p_l8834_9296554949_30
                value_112 = _Cell(value_111)
                _roots.operands[-1].append(value_112)
                value_113 = _Cell("composed")
                _roots.operands[-1].append(value_113)
                def value_114():
                    def invoke(argument0, argument1):
                        return unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_114()
                    return _Function(unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656, invoke, clone, state._function_code(unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656), (state, ))
                value_115 = _roots.keep(value_114())
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_117)
                value_118 = _Cell(value_117)
                _roots.operands[-1].append(value_118)
                value_119 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_110, value_112, value_113, value_116, value_118)
            with _roots.heap.statement_context:
                value_120 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = local_t2p_l8834_9296554949_30
                value_123 = _Cell(value_122)
                _roots.operands[-1].append(value_123)
                value_124 = _Cell("defaultPrevented")
                _roots.operands[-1].append(value_124)
                def value_125():
                    def invoke(argument0, argument1):
                        return unit_85937ab24578.fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_125()
                    return _Function(unit_85937ab24578.fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491, invoke, clone, state._function_code(unit_85937ab24578.fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491), (state, ))
                value_126 = _roots.keep(value_125())
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_128)
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
                value_130 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_121, value_123, value_124, value_127, value_129)
            with _roots.heap.statement_context:
                value_131 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_131)
                value_132 = _Cell(value_131)
                _roots.operands[-1].append(value_132)
                value_133 = local_t2p_l8834_9296554949_30
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = _Cell("isTrusted")
                _roots.operands[-1].append(value_135)
                def value_136():
                    def invoke(argument0, argument1):
                        return unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_136()
                    return _Function(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c, invoke, clone, state._function_code(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c), (state, ))
                value_137 = _roots.keep(value_136())
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_139)
                value_140 = _Cell(value_139)
                _roots.operands[-1].append(value_140)
                value_141 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_132, value_134, value_135, value_138, value_140)
            with _roots.heap.statement_context:
                value_142 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_142)
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = local_t2p_l8834_9296554949_30
                value_145 = _Cell(value_144)
                _roots.operands[-1].append(value_145)
                value_146 = _Cell("timeStamp")
                _roots.operands[-1].append(value_146)
                def value_147():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_147()
                    return _Function(fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430, invoke, clone, state._function_code(fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430), (state, ))
                value_148 = _roots.keep(value_147())
                value_149 = _Cell(value_148)
                _roots.operands[-1].append(value_149)
                value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(value_150)
                _roots.operands[-1].append(value_151)
                value_152 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_143, value_145, value_146, value_149, value_151)
            with _roots.heap.statement_context:
                value_153 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_153)
                value_154 = _Cell(value_153)
                _roots.operands[-1].append(value_154)
                value_155 = local_t2p_l8834_9296554949_30
                value_156 = _Cell(value_155)
                _roots.operands[-1].append(value_156)
                value_157 = _Cell("returnValue")
                _roots.operands[-1].append(value_157)
                def value_158():
                    def invoke(argument0, argument1):
                        return unit_2850828febfe.fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_158()
                    return _Function(unit_2850828febfe.fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83, invoke, clone, state._function_code(unit_2850828febfe.fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83), (state, ))
                value_159 = _roots.keep(value_158())
                value_160 = _Cell(value_159)
                _roots.operands[-1].append(value_160)
                value_161 = local_t2p_l8834_9296554949_30
                value_162 = value_161 + ".returnValue:set"
                value_163 = _Cell(value_162)
                _roots.operands[-1].append(value_163)
                def value_164():
                    def invoke(argument0, argument1):
                        return unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_164()
                    return _Function(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960, invoke, clone, state._function_code(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960), (state, ))
                value_165 = _roots.keep(value_164())
                value_166 = _Cell(value_165)
                _roots.operands[-1].append(value_166)
                value_167 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_163, value_166)
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(value_167)
                _roots.operands[-1].append(value_168)
                value_169 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_154, value_156, value_157, value_160, value_168)
            with _roots.heap.statement_context:
                value_170 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_170)
                value_171 = _Cell(value_170)
                _roots.operands[-1].append(value_171)
                value_172 = local_t2p_l8834_9296554949_30
                value_173 = _Cell(value_172)
                _roots.operands[-1].append(value_173)
                value_174 = _Cell("cancelBubble")
                _roots.operands[-1].append(value_174)
                def value_175():
                    def invoke(argument0, argument1):
                        return unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_175()
                    return _Function(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60, invoke, clone, state._function_code(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60), (state, ))
                value_176 = _roots.keep(value_175())
                value_177 = _Cell(value_176)
                _roots.operands[-1].append(value_177)
                value_178 = local_t2p_l8834_9296554949_30
                value_179 = value_178 + ".cancelBubble:set"
                value_180 = _Cell(value_179)
                _roots.operands[-1].append(value_180)
                def value_181():
                    def invoke(argument0, argument1):
                        return unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_181()
                    return _Function(unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460, invoke, clone, state._function_code(unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460), (state, ))
                value_182 = _roots.keep(value_181())
                value_183 = _Cell(value_182)
                _roots.operands[-1].append(value_183)
                value_184 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_180, value_183)
                _roots.operands[-1].append(value_184)
                value_185 = _Cell(value_184)
                _roots.operands[-1].append(value_185)
                value_186 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_171, value_173, value_174, value_177, value_185)
            with _roots.heap.statement_context:
                value_187 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_187)
                value_188 = _Cell(value_187)
                _roots.operands[-1].append(value_188)
                value_189 = _Cell("preventDefault")
                _roots.operands[-1].append(value_189)
                value_190 = local_t2p_l8834_9296554949_30
                value_191 = value_190 + ".preventDefault"
                value_192 = _Cell(value_191)
                _roots.operands[-1].append(value_192)
                def value_193():
                    def invoke(argument0, argument1):
                        return unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_193()
                    return _Function(unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106, invoke, clone, state._function_code(unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106), (state, ))
                value_194 = _roots.keep(value_193())
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                value_196 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_192, value_195)
                _roots.operands[-1].append(value_196)
                value_197 = _Cell(value_196)
                _roots.operands[-1].append(value_197)
                value_198 = _Cell(True)
                _roots.operands[-1].append(value_198)
                value_199 = _Cell(True)
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(True)
                _roots.operands[-1].append(value_200)
                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_188, value_189, value_197, value_198, value_199, value_200)
            with _roots.heap.statement_context:
                value_202 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_202)
                value_203 = _Cell(value_202)
                _roots.operands[-1].append(value_203)
                value_204 = _Cell("stopPropagation")
                _roots.operands[-1].append(value_204)
                value_205 = local_t2p_l8834_9296554949_30
                value_206 = value_205 + ".stopPropagation"
                value_207 = _Cell(value_206)
                _roots.operands[-1].append(value_207)
                def value_208():
                    def invoke(argument0, argument1):
                        return unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_208()
                    return _Function(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887, invoke, clone, state._function_code(unit_8fb664fd1361.fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887), (state, ))
                value_209 = _roots.keep(value_208())
                value_210 = _Cell(value_209)
                _roots.operands[-1].append(value_210)
                value_211 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_207, value_210)
                _roots.operands[-1].append(value_211)
                value_212 = _Cell(value_211)
                _roots.operands[-1].append(value_212)
                value_213 = _Cell(True)
                _roots.operands[-1].append(value_213)
                value_214 = _Cell(True)
                _roots.operands[-1].append(value_214)
                value_215 = _Cell(True)
                _roots.operands[-1].append(value_215)
                value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_203, value_204, value_212, value_213, value_214, value_215)
            with _roots.heap.statement_context:
                value_217 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_217)
                value_218 = _Cell(value_217)
                _roots.operands[-1].append(value_218)
                value_219 = _Cell("stopImmediatePropagation")
                _roots.operands[-1].append(value_219)
                value_220 = local_t2p_l8834_9296554949_30
                value_221 = value_220 + ".stopImmediatePropagation"
                value_222 = _Cell(value_221)
                _roots.operands[-1].append(value_222)
                def value_223():
                    def invoke(argument0, argument1):
                        return unit_706d868a4c67.fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_223()
                    return _Function(unit_706d868a4c67.fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e, invoke, clone, state._function_code(unit_706d868a4c67.fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e), (state, ))
                value_224 = _roots.keep(value_223())
                value_225 = _Cell(value_224)
                _roots.operands[-1].append(value_225)
                value_226 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_222, value_225)
                _roots.operands[-1].append(value_226)
                value_227 = _Cell(value_226)
                _roots.operands[-1].append(value_227)
                value_228 = _Cell(True)
                _roots.operands[-1].append(value_228)
                value_229 = _Cell(True)
                _roots.operands[-1].append(value_229)
                value_230 = _Cell(True)
                _roots.operands[-1].append(value_230)
                value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_218, value_219, value_227, value_228, value_229, value_230)
            with _roots.heap.statement_context:
                value_232 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_232)
                value_233 = _Cell(value_232)
                _roots.operands[-1].append(value_233)
                value_234 = _Cell("composedPath")
                _roots.operands[-1].append(value_234)
                value_235 = local_t2p_l8834_9296554949_30
                value_236 = value_235 + ".composedPath"
                value_237 = _Cell(value_236)
                _roots.operands[-1].append(value_237)
                def value_238():
                    def invoke(argument0, argument1):
                        return unit_85937ab24578.fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_238()
                    return _Function(unit_85937ab24578.fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b, invoke, clone, state._function_code(unit_85937ab24578.fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b), (state, ))
                value_239 = _roots.keep(value_238())
                value_240 = _Cell(value_239)
                _roots.operands[-1].append(value_240)
                value_241 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_237, value_240)
                _roots.operands[-1].append(value_241)
                value_242 = _Cell(value_241)
                _roots.operands[-1].append(value_242)
                value_243 = _Cell(True)
                _roots.operands[-1].append(value_243)
                value_244 = _Cell(True)
                _roots.operands[-1].append(value_244)
                value_245 = _Cell(True)
                _roots.operands[-1].append(value_245)
                value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_233, value_234, value_242, value_243, value_244, value_245)
            with _roots.heap.statement_context:
                value_247 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_247)
                value_248 = _Cell(value_247)
                _roots.operands[-1].append(value_248)
                value_249 = _Cell("initEvent")
                _roots.operands[-1].append(value_249)
                value_250 = local_t2p_l8834_9296554949_30
                value_251 = value_250 + ".initEvent"
                value_252 = _Cell(value_251)
                _roots.operands[-1].append(value_252)
                def value_253():
                    def invoke(argument0, argument1):
                        return unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_253()
                    return _Function(unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb, invoke, clone, state._function_code(unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb), (state, ))
                value_254 = _roots.keep(value_253())
                value_255 = _Cell(value_254)
                _roots.operands[-1].append(value_255)
                value_256 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_252, value_255)
                _roots.operands[-1].append(value_256)
                value_257 = _Cell(value_256)
                _roots.operands[-1].append(value_257)
                value_258 = _Cell(True)
                _roots.operands[-1].append(value_258)
                value_259 = _Cell(True)
                _roots.operands[-1].append(value_259)
                value_260 = _Cell(True)
                _roots.operands[-1].append(value_260)
                value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_248, value_249, value_257, value_258, value_259, value_260)
            with _roots.heap.statement_context:
                value_262 = state.global_t2p_rt_event_values_ts_customPrototype_3_d37f40539e.get()
                _roots.operands[-1].append(value_262)
                value_263 = _Cell(value_262)
                _roots.operands[-1].append(value_263)
                value_264 = _Cell("CustomEvent.prototype")
                _roots.operands[-1].append(value_264)
                value_265 = _Cell("detail")
                _roots.operands[-1].append(value_265)
                def value_266():
                    def invoke(argument0, argument1):
                        return unit_6cb9d543971e.fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_266()
                    return _Function(unit_6cb9d543971e.fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b, invoke, clone, state._function_code(unit_6cb9d543971e.fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b), (state, ))
                value_267 = _roots.keep(value_266())
                value_268 = _Cell(value_267)
                _roots.operands[-1].append(value_268)
                value_269 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_269)
                value_270 = _Cell(value_269)
                _roots.operands[-1].append(value_270)
                value_271 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_263, value_264, value_265, value_268, value_270)
            with _roots.heap.statement_context:
                value_272 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_272)
                value_273 = _Cell(value_272)
                _roots.operands[-1].append(value_273)
                value_274 = _Cell("MessageEvent.prototype")
                _roots.operands[-1].append(value_274)
                value_275 = _Cell("data")
                _roots.operands[-1].append(value_275)
                def value_276():
                    def invoke(argument0, argument1):
                        return unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_276()
                    return _Function(unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72, invoke, clone, state._function_code(unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72), (state, ))
                value_277 = _roots.keep(value_276())
                value_278 = _Cell(value_277)
                _roots.operands[-1].append(value_278)
                value_279 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_279)
                value_280 = _Cell(value_279)
                _roots.operands[-1].append(value_280)
                value_281 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_273, value_274, value_275, value_278, value_280)
            with _roots.heap.statement_context:
                value_282 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_282)
                value_283 = _Cell(value_282)
                _roots.operands[-1].append(value_283)
                value_284 = _Cell("MessageEvent.prototype")
                _roots.operands[-1].append(value_284)
                value_285 = _Cell("origin")
                _roots.operands[-1].append(value_285)
                def value_286():
                    def invoke(argument0, argument1):
                        return unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_286()
                    return _Function(unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb, invoke, clone, state._function_code(unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb), (state, ))
                value_287 = _roots.keep(value_286())
                value_288 = _Cell(value_287)
                _roots.operands[-1].append(value_288)
                value_289 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_289)
                value_290 = _Cell(value_289)
                _roots.operands[-1].append(value_290)
                value_291 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_283, value_284, value_285, value_288, value_290)
            with _roots.heap.statement_context:
                value_292 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_292)
                value_293 = _Cell(value_292)
                _roots.operands[-1].append(value_293)
                value_294 = _Cell("MessageEvent.prototype")
                _roots.operands[-1].append(value_294)
                value_295 = _Cell("lastEventId")
                _roots.operands[-1].append(value_295)
                def value_296():
                    def invoke(argument0, argument1):
                        return unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_296()
                    return _Function(unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac, invoke, clone, state._function_code(unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac), (state, ))
                value_297 = _roots.keep(value_296())
                value_298 = _Cell(value_297)
                _roots.operands[-1].append(value_298)
                value_299 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_299)
                value_300 = _Cell(value_299)
                _roots.operands[-1].append(value_300)
                value_301 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_293, value_294, value_295, value_298, value_300)
            with _roots.heap.statement_context:
                value_302 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_302)
                value_303 = _Cell(value_302)
                _roots.operands[-1].append(value_303)
                value_304 = _Cell("MessageEvent.prototype")
                _roots.operands[-1].append(value_304)
                value_305 = _Cell("source")
                _roots.operands[-1].append(value_305)
                def value_306():
                    def invoke(argument0, argument1):
                        return unit_49f9072a3d15.fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_306()
                    return _Function(unit_49f9072a3d15.fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8, invoke, clone, state._function_code(unit_49f9072a3d15.fn_t2p_rt_event_values_ts_t2p_static_fn_206_54c679dcb8), (state, ))
                value_307 = _roots.keep(value_306())
                value_308 = _Cell(value_307)
                _roots.operands[-1].append(value_308)
                value_309 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_309)
                value_310 = _Cell(value_309)
                _roots.operands[-1].append(value_310)
                value_311 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_303, value_304, value_305, value_308, value_310)
            with _roots.heap.statement_context:
                value_312 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_312)
                value_313 = _Cell(value_312)
                _roots.operands[-1].append(value_313)
                value_314 = _Cell("MessageEvent.prototype")
                _roots.operands[-1].append(value_314)
                value_315 = _Cell("ports")
                _roots.operands[-1].append(value_315)
                def value_316():
                    def invoke(argument0, argument1):
                        return unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_316()
                    return _Function(unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9, invoke, clone, state._function_code(unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9), (state, ))
                value_317 = _roots.keep(value_316())
                value_318 = _Cell(value_317)
                _roots.operands[-1].append(value_318)
                value_319 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_319)
                value_320 = _Cell(value_319)
                _roots.operands[-1].append(value_320)
                value_321 = unit_bf9e4591bfd5.fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, value_313, value_314, value_315, value_318, value_320)
            with _roots.heap.statement_context:
                value_322 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_322)
                value_323 = _Cell(value_322)
                _roots.operands[-1].append(value_323)
                value_324 = _Cell("initMessageEvent")
                _roots.operands[-1].append(value_324)
                value_325 = _Cell("MessageEvent.prototype.initMessageEvent")
                _roots.operands[-1].append(value_325)
                def value_326():
                    def invoke(argument0, argument1):
                        return unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_326()
                    return _Function(unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af, invoke, clone, state._function_code(unit_4594cbb4be20.fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af), (state, ))
                value_327 = _roots.keep(value_326())
                value_328 = _Cell(value_327)
                _roots.operands[-1].append(value_328)
                value_329 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_325, value_328)
                _roots.operands[-1].append(value_329)
                value_330 = _Cell(value_329)
                _roots.operands[-1].append(value_330)
                value_331 = _Cell(True)
                _roots.operands[-1].append(value_331)
                value_332 = _Cell(True)
                _roots.operands[-1].append(value_332)
                value_333 = _Cell(True)
                _roots.operands[-1].append(value_333)
                value_334 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_323, value_324, value_330, value_331, value_332, value_333)
            with _roots.heap.statement_context:
                value_335 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_335)
                value_336 = _Cell(value_335)
                _roots.operands[-1].append(value_336)
                value_337 = _Cell("Event.prototype")
                _roots.operands[-1].append(value_337)
                value_338 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_installInventory__6165930c3d(state, value_336, value_337)
            with _roots.heap.statement_context:
                value_339 = state.global_t2p_rt_event_values_ts_customPrototype_3_d37f40539e.get()
                _roots.operands[-1].append(value_339)
                value_340 = _Cell(value_339)
                _roots.operands[-1].append(value_340)
                value_341 = _Cell("CustomEvent.prototype")
                _roots.operands[-1].append(value_341)
                value_342 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_installInventory__6165930c3d(state, value_340, value_341)
            with _roots.heap.statement_context:
                value_343 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_343)
                value_344 = _Cell(value_343)
                _roots.operands[-1].append(value_344)
                value_345 = _Cell("MessageEvent.prototype")
                _roots.operands[-1].append(value_345)
                value_346 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_installInventory__6165930c3d(state, value_344, value_345)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa = False
def fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa(state):
    "Generated function: fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa"
    global _linked_fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa:
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_values_ts_install_14615____044c96d7c4(state)
            try:
                value_2 = state.global_t2p_rt_event_values_ts_eventConstructor__21ab92bf53.get()
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430(state, local_t2p_l8879_ca41693f34_0, local_t2p_l8880_ea963a0e60_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430, unit_73e301235121, unit_85937ab24578, unit_8fb664fd1361
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_171_841ea10430 = True
    with state._heap.frame(state, (local_t2p_l8879_ca41693f34_0, local_t2p_l8880_ea963a0e60_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8879_ca41693f34_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8879_ca41693f34_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("timestamp")
                _roots.operands[-1].append(value_10)
                value_11 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
            with _roots.heap.statement_context:
                value_12 = _Cell("t2p: Event timestamps need the source monotonic clock")
                _roots.operands[-1].append(value_12)
                value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_customPrototype_3_febbe26bd8 = False
def fn_t2p_rt_event_values_ts_customPrototype_3_febbe26bd8(state):
    "Generated function: fn_t2p_rt_event_values_ts_customPrototype_3_febbe26bd8"
    global _linked_fn_t2p_rt_event_values_ts_customPrototype_3_febbe26bd8, unit_232313f05355, unit_d79bc5f7d0bd, unit_f16e77630568, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_values_ts_customPrototype_3_febbe26bd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_values_ts_customPrototype_3_febbe26bd8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value
