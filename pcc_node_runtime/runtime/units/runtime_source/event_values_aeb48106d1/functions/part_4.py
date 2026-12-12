# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_invalidThis_4428__7710f9a617 = False
def fn_t2p_rt_event_values_ts_invalidThis_4428__7710f9a617(state, local_t2p_l8743_54dff6cfb7_0):
    "Generated function: fn_t2p_rt_event_values_ts_invalidThis_4428__7710f9a617"
    global _linked_fn_t2p_rt_event_values_ts_invalidThis_4428__7710f9a617, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_values_ts_invalidThis_4428__7710f9a617:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_values_ts_invalidThis_4428__7710f9a617 = True
    with state._heap.frame(state, (local_t2p_l8743_54dff6cfb7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("ERR_INVALID_THIS")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l8743_54dff6cfb7_0.get()
                value_6 = "Value of \"this\" must be of type " + value_5
                value_7 = value_6 + ""
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_3, value_4, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771 = False
def fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771(state, local_t2p_l8798_9186709a1b_0, local_t2p_l8799_bcd6668580_1):
    "Generated function: fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771"
    global _linked_fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771, unit_2850828febfe, unit_51fda80c043a, unit_6cb9d543971e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_event_values_ts_messageConstruct__17cc1d1771 = True
    with state._heap.frame(state, (local_t2p_l8798_9186709a1b_0, local_t2p_l8799_bcd6668580_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8799_bcd6668580_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = _roots.keep(len(value_4.cells))
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 == 0.0
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("MessageEvent constructor: 1 argument required, but 0 found.")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_9)
                        _roots.operands[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8799_bcd6668580_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(0.0)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("type")
                _roots.operands[-1].append(value_16)
                value_17 = unit_2850828febfe.fn_t2p_rt_event_values_ts_domString_9750____4c98a4989c(state, value_15, value_16)
                local_t2p_l8800_7d9328ca8a_17 = value_17
            with _roots.heap.statement_context:
                value_19 = local_t2p_l8799_bcd6668580_1.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(1.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l8801_229c13ec08_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l8801_229c13ec08_22.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                value_26 = value_25 != 1
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                    value_30 = value_29 != 0
                    value_27 = value_30
                value_31 = value_27
                if value_27:
                    value_32 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._read_tag_37f69ecb266d05(value_32, _roots.operands[-1])
                    value_34 = value_33 != 6
                    value_31 = value_34
                if value_31:
                    with _roots.heap.statement_context:
                        value_35 = local_t2p_l8801_229c13ec08_22.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_37)
                        value_39 = "MessageEvent constructor: Expected " + value_38
                        value_40 = value_39 + " to be one of: Null, Undefined, Object."
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_41)
                        _roots.operands[-1].append(value_42)
                        _roots.operands[0].append(value_42)
                        return value_42
                else:
                    pass
            try:
                value_43 = local_t2p_l8801_229c13ec08_22.get()
                value_44 = _storage._read_tag_37f69ecb266d05(value_43, None)
                value_45 = value_44 == 6
                local_t2p_l8802_e8e7fe7646_45 = value_45
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_47 = local_t2p_l8802_e8e7fe7646_45
                value_48 = value_47
                if value_47:
                    value_49 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_49)
                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                    _roots.operands[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell("bubbles")
                    _roots.operands[-1].append(value_52)
                    value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                    _roots.operands[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _roots.operands[-1].append(value_54)
                    value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_54)
                    value_48 = value_55
                local_t2p_l8803_67797f4d96_55 = value_48
            with _roots.heap.statement_context:
                value_57 = local_t2p_l8802_e8e7fe7646_45
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_59)
                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                    _roots.operands[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _roots.operands[-1].append(value_61)
                    value_62 = _Cell("cancelable")
                    _roots.operands[-1].append(value_62)
                    value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                    _roots.operands[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_64)
                    value_58 = value_65
                local_t2p_l8804_53f21061d2_65 = value_58
            with _roots.heap.statement_context:
                value_67 = local_t2p_l8802_e8e7fe7646_45
                value_68 = value_67
                if value_67:
                    value_69 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_69)
                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                    _roots.operands[-1].append(value_70)
                    value_71 = _Cell(value_70)
                    _roots.operands[-1].append(value_71)
                    value_72 = _Cell("composed")
                    _roots.operands[-1].append(value_72)
                    value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_71, value_72)
                    _roots.operands[-1].append(value_73)
                    value_74 = _Cell(value_73)
                    _roots.operands[-1].append(value_74)
                    value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_74)
                    value_68 = value_75
                local_t2p_l8805_851105a60a_75 = value_68
            with _roots.heap.statement_context:
                value_77 = local_t2p_l8802_e8e7fe7646_45
                if value_77:
                    value_79 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_79)
                    value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                    _roots.operands[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _roots.operands[-1].append(value_81)
                    value_82 = _Cell("data")
                    _roots.operands[-1].append(value_82)
                    value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_81, value_82)
                    _roots.operands[-1].append(value_83)
                    value_78 = value_83
                else:
                    value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_84)
                    value_78 = value_84
                local_t2p_l8806_4100db5c43_84 = _roots.bind(_Cell(value_78))
            with _roots.heap.statement_context:
                value_86 = local_t2p_l8806_4100db5c43_84.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._read_tag_37f69ecb266d05(value_86, _roots.operands[-1])
                value_88 = value_87 == 0
                if value_88:
                    with _roots.heap.statement_context:
                        value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_89)
                        local_t2p_l8806_4100db5c43_84.value = _storage._store_37f69ecb266d05(local_t2p_l8806_4100db5c43_84.value, value_89)
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l8802_e8e7fe7646_45
                if value_90:
                    value_92 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_92)
                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                    _roots.operands[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _roots.operands[-1].append(value_94)
                    value_95 = _Cell("origin")
                    _roots.operands[-1].append(value_95)
                    value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_94, value_95)
                    _roots.operands[-1].append(value_96)
                    value_91 = value_96
                else:
                    value_97 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_97)
                    value_91 = value_97
                local_t2p_l8807_ed7bde560c_97 = _roots.bind(_Cell(value_91))
            with _roots.heap.statement_context:
                value_99 = local_t2p_l8807_ed7bde560c_97.get()
                _roots.operands[-1].append(value_99)
                value_100 = _storage._read_tag_37f69ecb266d05(value_99, _roots.operands[-1])
                value_101 = value_100 == 0
                if value_101:
                    value_102 = ""
                else:
                    value_103 = local_t2p_l8807_ed7bde560c_97.get()
                    _roots.operands[-1].append(value_103)
                    value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                    _roots.operands[-1].append(value_104)
                    value_105 = _Cell(value_104)
                    _roots.operands[-1].append(value_105)
                    value_106 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_105)
                    value_102 = value_106
                local_t2p_l8808_ae61562688_106 = value_102
            with _roots.heap.statement_context:
                value_108 = local_t2p_l8802_e8e7fe7646_45
                if value_108:
                    value_110 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_110)
                    value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                    _roots.operands[-1].append(value_111)
                    value_112 = _Cell(value_111)
                    _roots.operands[-1].append(value_112)
                    value_113 = _Cell("lastEventId")
                    _roots.operands[-1].append(value_113)
                    value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_112, value_113)
                    _roots.operands[-1].append(value_114)
                    value_109 = value_114
                else:
                    value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_115)
                    value_109 = value_115
                local_t2p_l8809_78daeacd9c_115 = _roots.bind(_Cell(value_109))
            with _roots.heap.statement_context:
                value_117 = local_t2p_l8809_78daeacd9c_115.get()
                _roots.operands[-1].append(value_117)
                value_118 = _storage._read_tag_37f69ecb266d05(value_117, _roots.operands[-1])
                value_119 = value_118 == 0
                if value_119:
                    value_120 = ""
                else:
                    value_121 = local_t2p_l8809_78daeacd9c_115.get()
                    _roots.operands[-1].append(value_121)
                    value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                    _roots.operands[-1].append(value_122)
                    value_123 = _Cell(value_122)
                    _roots.operands[-1].append(value_123)
                    value_124 = _Cell("eventInitDict.lastEventId")
                    _roots.operands[-1].append(value_124)
                    value_125 = unit_2850828febfe.fn_t2p_rt_event_values_ts_domString_9750____4c98a4989c(state, value_123, value_124)
                    value_120 = value_125
                local_t2p_l8810_51ad1517bd_125 = value_120
            with _roots.heap.statement_context:
                value_127 = local_t2p_l8802_e8e7fe7646_45
                if value_127:
                    value_129 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_129)
                    value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                    _roots.operands[-1].append(value_130)
                    value_131 = _Cell(value_130)
                    _roots.operands[-1].append(value_131)
                    value_132 = _Cell("source")
                    _roots.operands[-1].append(value_132)
                    value_133 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_131, value_132)
                    _roots.operands[-1].append(value_133)
                    value_128 = value_133
                else:
                    value_134 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_134)
                    value_128 = value_134
                local_t2p_l8811_d32ccb03a7_134 = _roots.bind(_Cell(value_128))
            with _roots.heap.statement_context:
                value_136 = local_t2p_l8811_d32ccb03a7_134.get()
                _roots.operands[-1].append(value_136)
                value_137 = _storage._read_tag_37f69ecb266d05(value_136, _roots.operands[-1])
                value_138 = value_137 != 0
                value_139 = value_138
                if value_138:
                    value_140 = local_t2p_l8811_d32ccb03a7_134.get()
                    _roots.operands[-1].append(value_140)
                    value_141 = _storage._read_tag_37f69ecb266d05(value_140, _roots.operands[-1])
                    value_142 = value_141 != 1
                    value_139 = value_142
                if value_139:
                    with _roots.heap.statement_context:
                        value_143 = _Cell("t2p: MessageEvent source conversion needs original MessagePort bindings")
                        _roots.operands[-1].append(value_143)
                        value_144 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_143)
                        _roots.operands[-1].append(value_144)
                        _roots.operands[0].append(value_144)
                        return value_144
                else:
                    pass
            with _roots.heap.statement_context:
                value_145 = local_t2p_l8802_e8e7fe7646_45
                if value_145:
                    value_147 = local_t2p_l8801_229c13ec08_22.get()
                    _roots.operands[-1].append(value_147)
                    value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                    _roots.operands[-1].append(value_148)
                    value_149 = _Cell(value_148)
                    _roots.operands[-1].append(value_149)
                    value_150 = _Cell("ports")
                    _roots.operands[-1].append(value_150)
                    value_151 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_149, value_150)
                    _roots.operands[-1].append(value_151)
                    value_146 = value_151
                else:
                    value_152 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_152)
                    value_146 = value_152
                local_t2p_l8812_a373608bb4_152 = _roots.bind(_Cell(value_146))
            with _roots.heap.statement_context:
                value_154 = local_t2p_l8812_a373608bb4_152.get()
                _roots.operands[-1].append(value_154)
                value_155 = _storage._read_tag_37f69ecb266d05(value_154, _roots.operands[-1])
                value_156 = value_155 != 0
                if value_156:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_157 = local_t2p_l8812_a373608bb4_152.get()
                            _roots.operands[-1].append(value_157)
                            value_158 = _storage._read_tag_37f69ecb266d05(value_157, _roots.operands[-1])
                            value_159 = value_158 != 6
                            if value_159:
                                try:
                                    local_t2p_l8813_f7f146b334_159 = ""
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_161 = local_t2p_l8812_a373608bb4_152.get()
                                    _roots.operands[-1].append(value_161)
                                    value_162 = _storage._read_tag_37f69ecb266d05(value_161, _roots.operands[-1])
                                    value_163 = value_162 == 4
                                    if value_163:
                                        def value_164():
                                            nonlocal local_t2p_l8800_7d9328ca8a_17, local_t2p_l8802_e8e7fe7646_45, local_t2p_l8803_67797f4d96_55, local_t2p_l8804_53f21061d2_65, local_t2p_l8805_851105a60a_75, local_t2p_l8808_ae61562688_106, local_t2p_l8810_51ad1517bd_125, local_t2p_l8813_f7f146b334_159
                                            try:
                                                value_165 = local_t2p_l8812_a373608bb4_152.get()
                                                if value_165.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_166 = value_165._read(0)
                                                value_167 = "\"" + value_166
                                                value_168 = value_167 + "\""
                                                local_t2p_l8813_f7f146b334_159 = value_168
                                            finally:
                                                _roots.heap.poll()
                                        value_164()
                                    else:
                                        def value_169():
                                            nonlocal local_t2p_l8800_7d9328ca8a_17, local_t2p_l8802_e8e7fe7646_45, local_t2p_l8803_67797f4d96_55, local_t2p_l8804_53f21061d2_65, local_t2p_l8805_851105a60a_75, local_t2p_l8808_ae61562688_106, local_t2p_l8810_51ad1517bd_125, local_t2p_l8813_f7f146b334_159
                                            with _roots.heap.statement_context:
                                                value_170 = local_t2p_l8812_a373608bb4_152.get()
                                                _roots.operands[-1].append(value_170)
                                                value_171 = _storage._read_tag_37f69ecb266d05(value_170, _roots.operands[-1])
                                                value_172 = value_171 == 5
                                                if value_172:
                                                    with _roots.heap.statement_context:
                                                        value_173 = local_t2p_l8812_a373608bb4_152.get()
                                                        _roots.operands[-1].append(value_173)
                                                        if value_173.tag != 5:
                                                            raise PortableFault(1, None)
                                                        value_174 = value_173._read(0)
                                                        _roots.operands[-1].append(value_174)
                                                        if value_174 is None:
                                                            raise PortableFault(1, None)
                                                        value_175 = value_174.get()
                                                        _roots.operands[-1].append(value_175)
                                                        value_176 = (value_175._fields[0].get() if value_175._addressed & (1 << 0) else value_175._fields[0])
                                                        if value_176:
                                                            value_178 = local_t2p_l8812_a373608bb4_152.get()
                                                            _roots.operands[-1].append(value_178)
                                                            if value_178.tag != 5:
                                                                raise PortableFault(1, None)
                                                            value_179 = value_178._read(0)
                                                            _roots.operands[-1].append(value_179)
                                                            if value_179 is None:
                                                                raise PortableFault(1, None)
                                                            value_180 = value_179.get()
                                                            _roots.operands[-1].append(value_180)
                                                            value_181 = (value_180._fields[1].get() if value_180._addressed & (1 << 1) else value_180._fields[1])
                                                            value_177 = value_181
                                                        else:
                                                            value_177 = "undefined"
                                                        value_182 = "Symbol(" + value_177
                                                        value_183 = value_182 + ")"
                                                        local_t2p_l8813_f7f146b334_159 = value_183
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_184 = local_t2p_l8812_a373608bb4_152.get()
                                                        _roots.operands[-1].append(value_184)
                                                        value_185 = _storage._copy_37f69ecb266d05(value_184, False)
                                                        _roots.operands[-1].append(value_185)
                                                        value_186 = _Cell(value_185)
                                                        _roots.operands[-1].append(value_186)
                                                        value_187 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_186)
                                                        local_t2p_l8813_f7f146b334_159 = value_187
                                        value_169()
                                with _roots.heap.statement_context:
                                    value_188 = local_t2p_l8813_f7f146b334_159
                                    value_189 = "MessageEvent constructor: eventInitDict.ports (" + value_188
                                    value_190 = value_189 + ") is not iterable."
                                    value_191 = _Cell(value_190)
                                    _roots.operands[-1].append(value_191)
                                    value_192 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_191)
                                    _roots.operands[-1].append(value_192)
                                    _roots.operands[0].append(value_192)
                                    return value_192
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_193 = local_t2p_l8812_a373608bb4_152.get()
                            _roots.operands[-1].append(value_193)
                            value_194 = _storage._copy_37f69ecb266d05(value_193, False)
                            _roots.operands[-1].append(value_194)
                            value_195 = _Cell(value_194)
                            _roots.operands[-1].append(value_195)
                            value_196 = _Cell("iterator")
                            _roots.operands[-1].append(value_196)
                            value_197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_196)
                            _roots.operands[-1].append(value_197)
                            value_198 = _Cell(value_197)
                            _roots.operands[-1].append(value_198)
                            value_199 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_195, value_198)
                            _roots.operands[-1].append(value_199)
                            local_t2p_l8814_53fe1313c1_199 = _roots.bind(_Cell(value_199))
                        with _roots.heap.statement_context:
                            value_201 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_201)
                            local_t2p_l8815_ebfdd867ef_201 = _roots.bind(_Cell(value_201))
                        with _roots.heap.statement_context:
                            value_203 = local_t2p_l8814_53fe1313c1_199.get()
                            _roots.operands[-1].append(value_203)
                            value_204 = _storage._read_tag_37f69ecb266d05(value_203, _roots.operands[-1])
                            value_205 = value_204 != 0
                            value_206 = value_205
                            if value_205:
                                value_207 = local_t2p_l8814_53fe1313c1_199.get()
                                _roots.operands[-1].append(value_207)
                                value_208 = _storage._read_tag_37f69ecb266d05(value_207, _roots.operands[-1])
                                value_209 = value_208 != 1
                                value_206 = value_209
                            if value_206:
                                with _roots.heap.statement_context:
                                    value_210 = local_t2p_l8814_53fe1313c1_199.get()
                                    _roots.operands[-1].append(value_210)
                                    value_211 = _storage._copy_37f69ecb266d05(value_210, False)
                                    _roots.operands[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _roots.operands[-1].append(value_212)
                                    value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_212)
                                    value_214 = _roots.keep(not (value_213))
                                    if value_214:
                                        def value_215():
                                            nonlocal local_t2p_l8800_7d9328ca8a_17, local_t2p_l8802_e8e7fe7646_45, local_t2p_l8803_67797f4d96_55, local_t2p_l8804_53f21061d2_65, local_t2p_l8805_851105a60a_75, local_t2p_l8808_ae61562688_106, local_t2p_l8810_51ad1517bd_125
                                            with _roots.heap.statement_context:
                                                value_216 = _Cell("V?.[Symbol.iterator] is not a function")
                                                _roots.operands[-1].append(value_216)
                                                value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_216)
                                                _roots.operands[-1].append(value_217)
                                                raise _Return(value_217)
                                        value_215()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_218 = local_t2p_l8814_53fe1313c1_199.get()
                                    _roots.operands[-1].append(value_218)
                                    value_219 = _storage._copy_37f69ecb266d05(value_218, False)
                                    _roots.operands[-1].append(value_219)
                                    value_220 = _Cell(value_219)
                                    _roots.operands[-1].append(value_220)
                                    value_221 = local_t2p_l8812_a373608bb4_152.get()
                                    _roots.operands[-1].append(value_221)
                                    value_222 = _storage._copy_37f69ecb266d05(value_221, False)
                                    _roots.operands[-1].append(value_222)
                                    value_223 = _Cell(value_222)
                                    _roots.operands[-1].append(value_223)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_224 = _Vector([], 0)
                                            local_t2p_l8816_195b384d57_224 = _roots.bind(_Cell(value_224))
                                        finally:
                                            _roots.heap.poll()
                                        value_226 = _roots.keep(local_t2p_l8816_195b384d57_224)
                                        value_227 = _roots.keep(value_226)
                                    value_228 = _Cell(value_227)
                                    _roots.operands[-1].append(value_228)
                                    value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_220, value_223, value_228)
                                    _roots.operands[-1].append(value_229)
                                    local_t2p_l8815_ebfdd867ef_201.value = _storage._store_37f69ecb266d05(local_t2p_l8815_ebfdd867ef_201.value, value_229)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_230 = local_t2p_l8815_ebfdd867ef_201.get()
                            _roots.operands[-1].append(value_230)
                            value_231 = _storage._read_tag_37f69ecb266d05(value_230, _roots.operands[-1])
                            value_232 = value_231 == 0
                            value_233 = value_232
                            if not value_232:
                                value_234 = local_t2p_l8815_ebfdd867ef_201.get()
                                _roots.operands[-1].append(value_234)
                                value_235 = _storage._copy_37f69ecb266d05(value_234, False)
                                _roots.operands[-1].append(value_235)
                                value_236 = _Cell(value_235)
                                _roots.operands[-1].append(value_236)
                                value_237 = _Cell("next")
                                _roots.operands[-1].append(value_237)
                                value_238 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_236, value_237)
                                _roots.operands[-1].append(value_238)
                                value_239 = _Cell(value_238)
                                _roots.operands[-1].append(value_239)
                                value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_239)
                                value_241 = _roots.keep(not (value_240))
                                value_233 = value_241
                            if value_233:
                                with _roots.heap.statement_context:
                                    value_242 = _Cell("MessageEvent constructor: eventInitDict.ports is not iterable.")
                                    _roots.operands[-1].append(value_242)
                                    value_243 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_242)
                                    _roots.operands[-1].append(value_243)
                                    _roots.operands[0].append(value_243)
                                    return value_243
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_244 = local_t2p_l8815_ebfdd867ef_201.get()
                            _roots.operands[-1].append(value_244)
                            value_245 = _storage._copy_37f69ecb266d05(value_244, False)
                            _roots.operands[-1].append(value_245)
                            value_246 = _Cell(value_245)
                            _roots.operands[-1].append(value_246)
                            value_247 = _Cell("next")
                            _roots.operands[-1].append(value_247)
                            value_248 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_246, value_247)
                            _roots.operands[-1].append(value_248)
                            local_t2p_l8817_883b093bbc_248 = _roots.bind(_Cell(value_248))
                        with _roots.heap.statement_context:
                            value_250 = local_t2p_l8817_883b093bbc_248.get()
                            _roots.operands[-1].append(value_250)
                            value_251 = _storage._copy_37f69ecb266d05(value_250, False)
                            _roots.operands[-1].append(value_251)
                            value_252 = _Cell(value_251)
                            _roots.operands[-1].append(value_252)
                            value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_252)
                            value_254 = _roots.keep(not (value_253))
                            if value_254:
                                with _roots.heap.statement_context:
                                    value_255 = _Cell("method.next is not a function")
                                    _roots.operands[-1].append(value_255)
                                    value_256 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_255)
                                    _roots.operands[-1].append(value_256)
                                    _roots.operands[0].append(value_256)
                                    return value_256
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_257 = local_t2p_l8817_883b093bbc_248.get()
                            _roots.operands[-1].append(value_257)
                            value_258 = _storage._copy_37f69ecb266d05(value_257, False)
                            _roots.operands[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _roots.operands[-1].append(value_259)
                            value_260 = local_t2p_l8815_ebfdd867ef_201.get()
                            _roots.operands[-1].append(value_260)
                            value_261 = _storage._copy_37f69ecb266d05(value_260, False)
                            _roots.operands[-1].append(value_261)
                            value_262 = _Cell(value_261)
                            _roots.operands[-1].append(value_262)
                            with _roots.heap.scope_context:
                                try:
                                    value_263 = _Vector([], 0)
                                    local_t2p_l8818_4569c5a5f5_263 = _roots.bind(_Cell(value_263))
                                finally:
                                    _roots.heap.poll()
                                value_265 = _roots.keep(local_t2p_l8818_4569c5a5f5_263)
                                value_266 = _roots.keep(value_265)
                            value_267 = _Cell(value_266)
                            _roots.operands[-1].append(value_267)
                            value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_259, value_262, value_267)
                            _roots.operands[-1].append(value_268)
                            local_t2p_l8819_be0f670f50_268 = _roots.bind(_Cell(value_268))
                        with _roots.heap.statement_context:
                            value_270 = local_t2p_l8819_be0f670f50_268.get()
                            _roots.operands[-1].append(value_270)
                            value_271 = _storage._read_tag_37f69ecb266d05(value_270, _roots.operands[-1])
                            value_272 = value_271 != 6
                            if value_272:
                                with _roots.heap.statement_context:
                                    value_273 = _Cell("t2p: MessageEvent iterator results need the original destructuring diagnostic")
                                    _roots.operands[-1].append(value_273)
                                    value_274 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_273)
                                    _roots.operands[-1].append(value_274)
                                    _roots.operands[0].append(value_274)
                                    return value_274
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_275 = local_t2p_l8819_be0f670f50_268.get()
                            _roots.operands[-1].append(value_275)
                            value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                            _roots.operands[-1].append(value_276)
                            value_277 = _Cell(value_276)
                            _roots.operands[-1].append(value_277)
                            value_278 = _Cell("done")
                            _roots.operands[-1].append(value_278)
                            value_279 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_277, value_278)
                            _roots.operands[-1].append(value_279)
                            local_t2p_l8820_bec377c6b3_279 = _roots.bind(_Cell(value_279))
                        with _roots.heap.statement_context:
                            value_281 = local_t2p_l8819_be0f670f50_268.get()
                            _roots.operands[-1].append(value_281)
                            value_282 = _storage._copy_37f69ecb266d05(value_281, False)
                            _roots.operands[-1].append(value_282)
                            value_283 = _Cell(value_282)
                            _roots.operands[-1].append(value_283)
                            value_284 = _Cell("value")
                            _roots.operands[-1].append(value_284)
                            value_285 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_283, value_284)
                            _roots.operands[-1].append(value_285)
                        with _roots.heap.statement_context:
                            value_286 = local_t2p_l8820_bec377c6b3_279.get()
                            _roots.operands[-1].append(value_286)
                            value_287 = _storage._copy_37f69ecb266d05(value_286, False)
                            _roots.operands[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _roots.operands[-1].append(value_288)
                            value_289 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_288)
                            value_290 = _roots.keep(not (value_289))
                            if value_290:
                                with _roots.heap.statement_context:
                                    value_291 = _Cell("t2p: MessageEvent port conversion needs original MessagePort bindings")
                                    _roots.operands[-1].append(value_291)
                                    value_292 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_291)
                                    _roots.operands[-1].append(value_292)
                                    _roots.operands[0].append(value_292)
                                    return value_292
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_293 = local_t2p_l8798_9186709a1b_0.get()
                _roots.operands[-1].append(value_293)
                value_294 = _storage._copy_37f69ecb266d05(value_293, False)
                _roots.operands[-1].append(value_294)
                value_295 = _Cell(value_294)
                _roots.operands[-1].append(value_295)
                value_296 = local_t2p_l8800_7d9328ca8a_17
                value_297 = _Cell(value_296)
                _roots.operands[-1].append(value_297)
                value_298 = local_t2p_l8803_67797f4d96_55
                value_299 = _Cell(value_298)
                _roots.operands[-1].append(value_299)
                value_300 = local_t2p_l8804_53f21061d2_65
                value_301 = _Cell(value_300)
                _roots.operands[-1].append(value_301)
                value_302 = local_t2p_l8805_851105a60a_75
                value_303 = _Cell(value_302)
                _roots.operands[-1].append(value_303)
                value_304 = _Cell("MessageEvent")
                _roots.operands[-1].append(value_304)
                value_305 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94(state, value_295, value_297, value_299, value_301, value_303, value_304)
                _roots.operands[-1].append(value_305)
                local_t2p_l8821_6e3f2eda89_305 = _roots.bind(_Cell(value_305))
            with _roots.heap.statement_context:
                value_307 = local_t2p_l8798_9186709a1b_0.get()
                _roots.operands[-1].append(value_307)
                value_308 = _storage._read_tag_37f69ecb266d05(value_307, _roots.operands[-1])
                value_309 = value_308 == 6
                if value_309:
                    try:
                        value_310 = None
                        try:
                            value_312 = local_t2p_l8798_9186709a1b_0.get()
                            if value_312.tag != 6:
                                raise PortableFault(1, None)
                            value_313 = value_312._read(0)
                            if value_313 is None:
                                raise PortableFault(1, None)
                            value_314 = value_313.get()
                            value_311 = value_314
                        except PortableFault as value_315:
                            value_310 = value_315
                            value_311 = None
                        if value_310 is not None:
                            raise value_310
                        value_311._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_316 = None
                try:
                    value_318 = local_t2p_l8821_6e3f2eda89_305.get()
                    if value_318 is None:
                        raise PortableFault(1, None)
                    value_319 = value_318.get()
                    value_317 = value_319
                except PortableFault as value_320:
                    value_316 = value_320
                    value_317 = None
                value_321 = local_t2p_l8806_4100db5c43_84.get()
                value_322 = _storage._copy_37f69ecb266d05(value_321, False)
                if value_316 is not None:
                    raise value_316
                value_317._cell(2).value = _storage._store_37f69ecb266d05(value_317._cell(2).value, value_322)
            finally:
                _roots.heap.poll()
            try:
                value_323 = None
                try:
                    value_325 = local_t2p_l8821_6e3f2eda89_305.get()
                    if value_325 is None:
                        raise PortableFault(1, None)
                    value_326 = value_325.get()
                    value_327 = (value_326._fields[1].get() if value_326._addressed & (1 << 1) else value_326._fields[1])
                    if value_327 is None:
                        raise PortableFault(1, None)
                    value_328 = value_327.get()
                    value_324 = value_328
                except PortableFault as value_329:
                    value_323 = value_329
                    value_324 = None
                value_330 = local_t2p_l8806_4100db5c43_84.get()
                value_331 = _storage._copy_37f69ecb266d05(value_330, False)
                if value_323 is not None:
                    raise value_323
                value_324._cell(3).value = _storage._store_37f69ecb266d05(value_324._cell(3).value, value_331)
            finally:
                _roots.heap.poll()
            try:
                value_332 = None
                try:
                    value_334 = local_t2p_l8821_6e3f2eda89_305.get()
                    if value_334 is None:
                        raise PortableFault(1, None)
                    value_335 = value_334.get()
                    value_333 = value_335
                except PortableFault as value_336:
                    value_332 = value_336
                    value_333 = None
                value_337 = local_t2p_l8808_ae61562688_106
                if value_332 is not None:
                    raise value_332
                value_333._cell(3).value = value_337
            finally:
                _roots.heap.poll()
            try:
                value_338 = None
                try:
                    value_340 = local_t2p_l8821_6e3f2eda89_305.get()
                    if value_340 is None:
                        raise PortableFault(1, None)
                    value_341 = value_340.get()
                    value_339 = value_341
                except PortableFault as value_342:
                    value_338 = value_342
                    value_339 = None
                value_343 = local_t2p_l8810_51ad1517bd_125
                if value_338 is not None:
                    raise value_338
                value_339._cell(4).value = value_343
            finally:
                _roots.heap.poll()
            try:
                value_344 = local_t2p_l8798_9186709a1b_0.get()
                value_345 = _storage._copy_37f69ecb266d05(value_344, False)
                _roots.operands[0].append(value_345)
                return value_345
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_jsEventDispatchSt_eca679b9e3 = False
def fn_t2p_rt_event_values_ts_jsEventDispatchSt_eca679b9e3(state, local_t2p_l8832_c61c6b0688_0):
    "Generated function: fn_t2p_rt_event_values_ts_jsEventDispatchSt_eca679b9e3"
    global _linked_fn_t2p_rt_event_values_ts_jsEventDispatchSt_eca679b9e3, unit_8bbb157562b1, unit_98e4eb1ed938, unit_b0c8f1d7b34e, unit_c5b759cbee62, unit_d0d8ed127708, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_jsEventDispatchSt_eca679b9e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_6 as unit_b0c8f1d7b34e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_c as unit_d0d8ed127708
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_jsEventDispatchSt_eca679b9e3 = True
    with state._heap.frame(state, (local_t2p_l8832_c61c6b0688_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8832_c61c6b0688_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_jsNodeHasEvent_358_4a52da3db3(state, value_4)
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l8832_c61c6b0688_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_b0c8f1d7b34e.fn_t2p_rt_node_events_ts_jsNodeEventState_6_6af83ee2ad(state, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8832_c61c6b0688_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("")
                _roots.operands[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(False)
                _roots.operands[-1].append(value_16)
                value_17 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49(state, value_12, value_13, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l8833_49ac3da458_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l8833_49ac3da458_17.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = state.global_t2p_rt_event_values_ts_slots_2808____6ddfb193dd.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_a23f0f416c0c47(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_d0d8ed127708.fn_t2p_rt_node_events_ts_jsNodeEventBind_37_ee016e5aca(state, value_20, value_23)
            try:
                value_25 = local_t2p_l8833_49ac3da458_17.get()
                _roots.operands[0].append(value_25)
                return value_25
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495(state, local_t2p_l8865_6c28eeb2cb_0, local_t2p_l8866_5dae375da6_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495, unit_2850828febfe, unit_51fda80c043a, unit_8fb664fd1361, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_157_a605238495 = True
    with state._heap.frame(state, (local_t2p_l8865_6c28eeb2cb_0, local_t2p_l8866_5dae375da6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8865_6c28eeb2cb_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8865_6c28eeb2cb_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("dispatching")
                _roots.operands[-1].append(value_10)
                value_11 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_9, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_14)
                if value_15:
                    value_17 = local_t2p_l8865_6c28eeb2cb_0.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell("target")
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                    _roots.operands[-1].append(value_23)
                    value_16 = value_23
                else:
                    value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_24)
                    value_16 = value_24
                _roots.operands[0].append(value_16)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_eventConstructor__15eb80c711 = False
def fn_t2p_rt_event_values_ts_eventConstructor__15eb80c711(state):
    "Generated function: fn_t2p_rt_event_values_ts_eventConstructor__15eb80c711"
    global _linked_fn_t2p_rt_event_values_ts_eventConstructor__15eb80c711, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_event_values_ts_eventConstructor__15eb80c711:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_event_values_ts_eventConstructor__15eb80c711 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_21d0d19882 = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_21d0d19882(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_21d0d19882"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_21d0d19882, unit_85937ab24578
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_21d0d19882:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_21d0d19882 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_85937ab24578.fn_t2p_rt_event_values_ts_eventPrototype_30_2b104fce07(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_2ec890a352 = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_2ec890a352(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_2ec890a352"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_2ec890a352, unit_3a9701d466b8
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_2ec890a352:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_2ec890a352 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_customPrototype_3_febbe26bd8(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_a5b2464999 = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_a5b2464999(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_a5b2464999"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_a5b2464999, unit_6cb9d543971e
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_a5b2464999:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_a5b2464999 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_customConstructor_8f59795ea0(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
