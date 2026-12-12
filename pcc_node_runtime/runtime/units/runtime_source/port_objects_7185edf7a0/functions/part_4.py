# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_init_8384____111e3accf6 = False
def fn_t2p_rt_port_objects_ts_init_8384____111e3accf6(state, local_t2p_l9624_9d201b5a8d_0, local_t2p_l9625_748040d0b9_1):
    "Generated function: fn_t2p_rt_port_objects_ts_init_8384____111e3accf6"
    global _linked_fn_t2p_rt_port_objects_ts_init_8384____111e3accf6, unit_4594cbb4be20, unit_486070e8a68f, unit_73e301235121, unit_8bbb157562b1, unit_a0fc78906119, unit_a298ed1acb5f, unit_a3f5c78ce292, unit_acdea7d4861c, unit_c5fed1039dd5, unit_d967e2834616, unit_ecda88bc8b37
    if not _linked_fn_t2p_rt_port_objects_ts_init_8384____111e3accf6:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_8 as unit_4594cbb4be20
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_c as unit_a0fc78906119
        from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_6 as unit_acdea7d4861c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_7 as unit_ecda88bc8b37
        _linked_fn_t2p_rt_port_objects_ts_init_8384____111e3accf6 = True
    with state._heap.frame(state, (local_t2p_l9624_9d201b5a8d_0, local_t2p_l9625_748040d0b9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsEventTargetInit_1fe0670abc(state, value_5)
                _roots.operands[-1].append(value_6)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("unref")
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l9626_bee3119224_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    value_13 = _roots.keep(local_t2p_l9626_bee3119224_11)
                    value_14 = _roots.keep(value_13)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("port")
                _roots.operands[-1].append(value_16)
                value_17 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_9, value_10, value_15, value_16)
                _roots.operands[-1].append(value_17)
            with _roots.heap.statement_context:
                value_18 = _Cell("MessagePort.compat.newListener")
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                def value_22(capture0):
                    def invoke(argument1, argument2):
                        return unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_37f69ecb266d05(value_23, True)
                        value_25 = _Cell(value_24)
                        return value_22(value_25)
                    return _Function(unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d, invoke, clone, state._function_code(unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d), (state, capture0,))
                value_26 = _roots.keep(value_22(value_21))
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_18, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l9627_2aa0577c4e_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("on")
                _roots.operands[-1].append(value_33)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_34 = _Cell("newListener")
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = local_t2p_l9627_2aa0577c4e_28.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _roots.keep(_Vector([value_36, value_39], 2))
                        local_t2p_l9628_3dd930438a_40 = _roots.bind(_Cell(value_40))
                    value_42 = _roots.keep(local_t2p_l9628_3dd930438a_40)
                    value_43 = _roots.keep(value_42)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("eventEmitter")
                _roots.operands[-1].append(value_45)
                value_46 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_32, value_33, value_44, value_45)
                _roots.operands[-1].append(value_46)
            with _roots.heap.statement_context:
                value_47 = _Cell("MessagePort.compat.removeListener")
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51(capture0):
                    def invoke(argument1, argument2):
                        return unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _storage._copy_37f69ecb266d05(value_52, True)
                        value_54 = _Cell(value_53)
                        return value_51(value_54)
                    return _Function(unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f, invoke, clone, state._function_code(unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_895_9f2c77602f), (state, capture0,))
                value_55 = _roots.keep(value_51(value_50))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_47, value_56)
                _roots.operands[-1].append(value_57)
                local_t2p_l9629_1bbfb3f060_57 = _roots.bind(_Cell(value_57))
            with _roots.heap.statement_context:
                value_59 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_59)
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell("on")
                _roots.operands[-1].append(value_62)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_63 = _Cell("removeListener")
                        _roots.operands[-1].append(value_63)
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = local_t2p_l9629_1bbfb3f060_57.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = _roots.keep(_Vector([value_65, value_68], 2))
                        local_t2p_l9630_ac9e543b57_69 = _roots.bind(_Cell(value_69))
                    value_71 = _roots.keep(local_t2p_l9630_ac9e543b57_69)
                    value_72 = _roots.keep(value_71)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell("eventEmitter")
                _roots.operands[-1].append(value_74)
                value_75 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_61, value_62, value_73, value_74)
                _roots.operands[-1].append(value_75)
            with _roots.heap.statement_context:
                value_76 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_76)
                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell("target_new")
                _roots.operands[-1].append(value_79)
                value_80 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_78, value_79)
                _roots.operands[-1].append(value_80)
                local_t2p_l9631_d7c5533369_80 = _roots.bind(_Cell(value_80))
            with _roots.heap.statement_context:
                value_82 = _Cell("MessagePort.instance.kNewListener")
                _roots.operands[-1].append(value_82)
                value_83 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_83)
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l9631_d7c5533369_80.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                def value_89(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_90 = capture0.get()
                        value_91 = _storage._copy_37f69ecb266d05(value_90, True)
                        value_92 = _Cell(value_91)
                        value_93 = capture1.get()
                        value_94 = _storage._copy_37f69ecb266d05(value_93, True)
                        value_95 = _Cell(value_94)
                        return value_89(value_92, value_95)
                    return _Function(unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022, invoke, clone, state._function_code(unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022), (state, capture0, capture1,))
                value_96 = _roots.keep(value_89(value_85, value_88))
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_82, value_97)
                _roots.operands[-1].append(value_98)
                local_t2p_l9632_023c3fc4eb_98 = _roots.bind(_Cell(value_98))
            with _roots.heap.statement_context:
                value_100 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_100)
                value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = _Cell("target_remove")
                _roots.operands[-1].append(value_103)
                value_104 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_102, value_103)
                _roots.operands[-1].append(value_104)
                local_t2p_l9633_fdd54e6d53_104 = _roots.bind(_Cell(value_104))
            with _roots.heap.statement_context:
                value_106 = _Cell("MessagePort.instance.kRemoveListener")
                _roots.operands[-1].append(value_106)
                value_107 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_107)
                value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(value_108)
                _roots.operands[-1].append(value_109)
                value_110 = local_t2p_l9633_fdd54e6d53_104.get()
                _roots.operands[-1].append(value_110)
                value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                _roots.operands[-1].append(value_111)
                value_112 = _Cell(value_111)
                _roots.operands[-1].append(value_112)
                def value_113(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_acdea7d4861c.fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_114 = capture0.get()
                        value_115 = _storage._copy_37f69ecb266d05(value_114, True)
                        value_116 = _Cell(value_115)
                        value_117 = capture1.get()
                        value_118 = _storage._copy_37f69ecb266d05(value_117, True)
                        value_119 = _Cell(value_118)
                        return value_113(value_116, value_119)
                    return _Function(unit_acdea7d4861c.fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05, invoke, clone, state._function_code(unit_acdea7d4861c.fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05), (state, capture0, capture1,))
                value_120 = _roots.keep(value_113(value_109, value_112))
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_106, value_121)
                _roots.operands[-1].append(value_122)
                local_t2p_l9634_44db9991a8_122 = _roots.bind(_Cell(value_122))
            with _roots.heap.statement_context:
                value_124 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_124)
                value_125 = _storage._read_tag_37f69ecb266d05(value_124, _roots.operands[-1])
                value_126 = value_125 != 6
                if value_126:
                    with _roots.heap.statement_context:
                        value_127 = _Cell("t2p: missing MessagePort receiver")
                        _roots.operands[-1].append(value_127)
                        value_128 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_127)
                        _roots.operands[-1].append(value_128)
                        _roots.operands[0].append(value_128)
                        return value_128
                else:
                    pass
            with _roots.heap.statement_context:
                value_129 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_129)
                if value_129.tag != 6:
                    raise PortableFault(1, None)
                value_130 = value_129._read(0)
                _roots.operands[-1].append(value_130)
                value_131 = _Cell(value_130)
                _roots.operands[-1].append(value_131)
                value_132 = _Cell("target_new")
                _roots.operands[-1].append(value_132)
                value_133 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_key_2594____c094259267(state, value_132)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = local_t2p_l9632_023c3fc4eb_98.get()
                _roots.operands[-1].append(value_135)
                value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                _roots.operands[-1].append(value_136)
                value_137 = _Cell(value_136)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell(True)
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(True)
                _roots.operands[-1].append(value_139)
                value_140 = _Cell(True)
                _roots.operands[-1].append(value_140)
                value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_131, value_134, value_137, value_138, value_139, value_140)
            with _roots.heap.statement_context:
                value_142 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_142)
                if value_142.tag != 6:
                    raise PortableFault(1, None)
                value_143 = value_142._read(0)
                _roots.operands[-1].append(value_143)
                value_144 = _Cell(value_143)
                _roots.operands[-1].append(value_144)
                value_145 = _Cell("target_remove")
                _roots.operands[-1].append(value_145)
                value_146 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_key_2594____c094259267(state, value_145)
                _roots.operands[-1].append(value_146)
                value_147 = _Cell(value_146)
                _roots.operands[-1].append(value_147)
                value_148 = local_t2p_l9634_44db9991a8_122.get()
                _roots.operands[-1].append(value_148)
                value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(True)
                _roots.operands[-1].append(value_151)
                value_152 = _Cell(True)
                _roots.operands[-1].append(value_152)
                value_153 = _Cell(True)
                _roots.operands[-1].append(value_153)
                value_154 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_144, value_147, value_150, value_151, value_152, value_153)
            with _roots.heap.statement_context:
                value_155 = local_t2p_l9624_9d201b5a8d_0.get()
                _roots.operands[-1].append(value_155)
                value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                _roots.operands[-1].append(value_156)
                value_157 = _Cell(value_156)
                _roots.operands[-1].append(value_157)
                value_158 = _Cell("port_receiving")
                _roots.operands[-1].append(value_158)
                value_159 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_159)
                value_160 = _Cell(value_159)
                _roots.operands[-1].append(value_160)
                value_161 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_put_2753____f9986b190c(state, value_157, value_158, value_160)
            with _roots.heap.statement_context:
                value_162 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_162)
                _roots.operands[0].append(value_162)
                return value_162
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1 = False
def fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1(state, local_t2p_l9658_8aa9122ae8_0, local_t2p_l9659_5f854d3999_1) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1"
    global _linked_fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1, unit_4594cbb4be20, unit_978244ecfe9e, unit_a812dd484344
    if not _linked_fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_8 as unit_4594cbb4be20
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        _linked_fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1 = True
    with state._heap.frame(state, (local_t2p_l9658_8aa9122ae8_0, local_t2p_l9659_5f854d3999_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l9658_8aa9122ae8_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9658_8aa9122ae8_0.get()
                value_8 = "MessagePort.prototype." + value_7
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l9659_5f854d3999_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_9, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(True)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(True)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(True)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_4, value_6, value_13, value_14, value_15, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979(state, local_t2p_l9667_7406981690_0, local_t2p_l9668_81415c4a10_1, local_t2p_l9669_1f5f2171b8_2):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979 = True
    with state._heap.frame(state, (local_t2p_l9667_7406981690_0, local_t2p_l9668_81415c4a10_1, local_t2p_l9669_1f5f2171b8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9667_7406981690_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("handler")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                value_12 = _roots.keep(not (value_11))
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l9667_7406981690_0.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("handler")
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l9670_075c78e0de_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l9670_075c78e0de_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_23)
                value_25 = _roots.keep(not (value_24))
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = _Cell("t2p: MessagePort handler ReflectApply diagnostics need native formatting")
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l9670_075c78e0de_19.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l9668_81415c4a10_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l9669_1f5f2171b8_2.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_30, value_33, value_35)
                _roots.operands[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36(state, local_t2p_l9710_0e8eb1da1c_0, local_t2p_l9711_8d8e62898b_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36, unit_72718de1863b, unit_8927ce87390f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36 = True
    with state._heap.frame(state, (local_t2p_l9710_0e8eb1da1c_0, local_t2p_l9711_8d8e62898b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9710_0e8eb1da1c_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(0.0)
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_10 = value_7.cells[value_9].get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42(state, value_11, value_12)
            with _roots.heap.statement_context:
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_e84fd6fc6b = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_e84fd6fc6b(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_e84fd6fc6b"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_e84fd6fc6b, unit_a8e4c996daa3
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_e84fd6fc6b:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_2 as unit_a8e4c996daa3
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_e84fd6fc6b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_a8e4c996daa3.fn_t2p_rt_port_objects_ts_ports_1951___init_5faab41203(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
