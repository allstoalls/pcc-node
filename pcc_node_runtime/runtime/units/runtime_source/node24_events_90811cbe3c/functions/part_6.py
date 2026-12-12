# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_jsEmitterCallabl_7137dd883e = False
def fn_t2p_rt_node24_events_ts_jsEmitterCallabl_7137dd883e(state, local_t2p_l10455_c3eaab14d5_0, local_t2p_l10456_6886d27633_1):
    "Generated function: fn_t2p_rt_node24_events_ts_jsEmitterCallabl_7137dd883e"
    global _linked_fn_t2p_rt_node24_events_ts_jsEmitterCallabl_7137dd883e, unit_273e188b9448, unit_7f4a941242ea
    if not _linked_fn_t2p_rt_node24_events_ts_jsEmitterCallabl_7137dd883e:
        from pcc_node_runtime.runtime.units.runtime_source import node24_event_metadata_832ca79062 as unit_273e188b9448
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_e as unit_7f4a941242ea
        _linked_fn_t2p_rt_node24_events_ts_jsEmitterCallabl_7137dd883e = True
    with state._heap.frame(state, (local_t2p_l10455_c3eaab14d5_0, local_t2p_l10456_6886d27633_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_273e188b9448.fn_t2p_rt_node24_event_metadata_ts_jsEmitte_706cdcb603(state)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10455_c3eaab14d5_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10456_6886d27633_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5(state, value_4, value_6, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_init_3229____356b29e530 = False
def fn_t2p_rt_node24_events_ts_init_3229____356b29e530(state, local_t2p_l10474_7167646df5_0, local_t2p_l10475_d9e6825088_1, local_t2p_l10476_43c7a93d8f_2):
    "Generated function: fn_t2p_rt_node24_events_ts_init_3229____356b29e530"
    global _linked_fn_t2p_rt_node24_events_ts_init_3229____356b29e530, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7f4a941242ea, unit_8bbb157562b1, unit_978244ecfe9e, unit_af82285761c5, unit_c5fed1039dd5, unit_de618a50001c, unit_e45cabf4fb24
    if not _linked_fn_t2p_rt_node24_events_ts_init_3229____356b29e530:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_e as unit_7f4a941242ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_1 as unit_af82285761c5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_b as unit_e45cabf4fb24
        _linked_fn_t2p_rt_node24_events_ts_init_3229____356b29e530 = True
    with state._heap.frame(state, (local_t2p_l10474_7167646df5_0, local_t2p_l10475_d9e6825088_1, local_t2p_l10476_43c7a93d8f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10475_d9e6825088_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("_events")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l10475_d9e6825088_1.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = _Cell("_events")
                    _roots.operands[-1].append(value_15)
                    value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l10474_7167646df5_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = (value_19._fields[10].get() if value_19._addressed & (1 << 10) else value_19._fields[10])
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    with _roots.heap.scope_context:
                        try:
                            value_25 = local_t2p_l10475_d9e6825088_1.get()
                            value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                            value_27 = _Cell(value_26)
                            value_28 = _Vector([value_27], 1)
                            local_t2p_l10477_b631e29653_28 = _roots.bind(_Cell(value_28))
                        finally:
                            _roots.heap.poll()
                        value_30 = _roots.keep(local_t2p_l10477_b631e29653_28)
                        value_31 = _roots.keep(value_30)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_22, value_24, value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    value_35 = _Cell("_events")
                    _roots.operands[-1].append(value_35)
                    value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_34, value_35)
                    _roots.operands[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _roots.operands[-1].append(value_37)
                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_17, value_37)
                    value_11 = value_38
                if value_11:
                    with _roots.heap.statement_context:
                        value_39 = local_t2p_l10475_d9e6825088_1.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell("_events")
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867(state)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_41, value_42, value_44)
                    with _roots.heap.statement_context:
                        value_46 = local_t2p_l10475_d9e6825088_1.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("_eventsCount")
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(0.0)
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_48, value_49, value_52)
                    with _roots.heap.statement_context:
                        value_54 = local_t2p_l10475_d9e6825088_1.get()
                        _roots.operands[-1].append(value_54)
                        value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l10474_7167646df5_0.get()
                        _roots.operands[-1].append(value_57)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _roots.operands[-1].append(value_58)
                        value_59 = (value_58._fields[2].get() if value_58._addressed & (1 << 2) else value_58._fields[2])
                        _roots.operands[-1].append(value_59)
                        value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(False)
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_56, value_61, value_64)
                else:
                    with _roots.heap.statement_context:
                        value_66 = local_t2p_l10475_d9e6825088_1.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = local_t2p_l10474_7167646df5_0.get()
                        _roots.operands[-1].append(value_69)
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                        _roots.operands[-1].append(value_71)
                        value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(True)
                        _roots.operands[-1].append(value_74)
                        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_68, value_73, value_76)
            with _roots.heap.statement_context:
                value_78 = local_t2p_l10475_d9e6825088_1.get()
                _roots.operands[-1].append(value_78)
                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell("_maxListeners")
                _roots.operands[-1].append(value_81)
                value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_80, value_81)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_83)
                value_85 = _roots.keep(not (value_84))
                if value_85:
                    with _roots.heap.statement_context:
                        value_86 = local_t2p_l10475_d9e6825088_1.get()
                        _roots.operands[-1].append(value_86)
                        value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell("_maxListeners")
                        _roots.operands[-1].append(value_89)
                        value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _roots.operands[-1].append(value_91)
                        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_88, value_89, value_91)
                else:
                    pass
            with _roots.heap.statement_context:
                value_93 = local_t2p_l10476_43c7a93d8f_2.get()
                _roots.operands[-1].append(value_93)
                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_nil_1257____6770524f1b(state, value_95)
                value_97 = _roots.keep(not (value_96))
                value_98 = value_97
                if value_97:
                    value_99 = local_t2p_l10476_43c7a93d8f_2.get()
                    _roots.operands[-1].append(value_99)
                    value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                    _roots.operands[-1].append(value_100)
                    value_101 = _Cell(value_100)
                    _roots.operands[-1].append(value_101)
                    value_102 = _Cell("captureRejections")
                    _roots.operands[-1].append(value_102)
                    value_103 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_101, value_102)
                    _roots.operands[-1].append(value_103)
                    value_104 = _Cell(value_103)
                    _roots.operands[-1].append(value_104)
                    value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_104)
                    value_98 = value_105
                if value_98:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_106 = local_t2p_l10476_43c7a93d8f_2.get()
                            _roots.operands[-1].append(value_106)
                            value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                            _roots.operands[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = _Cell("captureRejections")
                            _roots.operands[-1].append(value_109)
                            value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_108, value_109)
                            _roots.operands[-1].append(value_110)
                            local_t2p_l10478_91d64432a4_110 = _roots.bind(_Cell(value_110))
                        with _roots.heap.statement_context:
                            value_112 = local_t2p_l10478_91d64432a4_110.get()
                            _roots.operands[-1].append(value_112)
                            value_113 = _storage._read_tag_37f69ecb266d05(value_112, _roots.operands[-1])
                            value_114 = value_113 != 2
                            if value_114:
                                with _roots.heap.statement_context:
                                    value_115 = _Cell("options.captureRejections")
                                    _roots.operands[-1].append(value_115)
                                    value_116 = _Cell("boolean")
                                    _roots.operands[-1].append(value_116)
                                    value_117 = local_t2p_l10478_91d64432a4_110.get()
                                    _roots.operands[-1].append(value_117)
                                    value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                    _roots.operands[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _roots.operands[-1].append(value_119)
                                    value_120 = unit_af82285761c5.fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee(state, value_115, value_116, value_119)
                                    _roots.operands[-1].append(value_120)
                                    _roots.operands[0].append(value_120)
                                    return value_120
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_121 = local_t2p_l10475_d9e6825088_1.get()
                            _roots.operands[-1].append(value_121)
                            value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                            _roots.operands[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _roots.operands[-1].append(value_123)
                            value_124 = local_t2p_l10474_7167646df5_0.get()
                            _roots.operands[-1].append(value_124)
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            _roots.operands[-1].append(value_125)
                            value_126 = (value_125._fields[3].get() if value_125._addressed & (1 << 3) else value_125._fields[3])
                            _roots.operands[-1].append(value_126)
                            value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                            _roots.operands[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _roots.operands[-1].append(value_128)
                            value_129 = local_t2p_l10476_43c7a93d8f_2.get()
                            _roots.operands[-1].append(value_129)
                            value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                            _roots.operands[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _roots.operands[-1].append(value_131)
                            value_132 = _Cell("captureRejections")
                            _roots.operands[-1].append(value_132)
                            value_133 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_131, value_132)
                            _roots.operands[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _roots.operands[-1].append(value_134)
                            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_134)
                            value_136 = _Cell(value_135)
                            _roots.operands[-1].append(value_136)
                            value_137 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_136)
                            _roots.operands[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _roots.operands[-1].append(value_138)
                            value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_123, value_128, value_138)
                else:
                    with _roots.heap.statement_context:
                        value_140 = local_t2p_l10475_d9e6825088_1.get()
                        _roots.operands[-1].append(value_140)
                        value_141 = _storage._copy_37f69ecb266d05(value_140, False)
                        _roots.operands[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _roots.operands[-1].append(value_142)
                        value_143 = local_t2p_l10474_7167646df5_0.get()
                        _roots.operands[-1].append(value_143)
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143.get()
                        _roots.operands[-1].append(value_144)
                        value_145 = (value_144._fields[3].get() if value_144._addressed & (1 << 3) else value_144._fields[3])
                        _roots.operands[-1].append(value_145)
                        value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                        _roots.operands[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _roots.operands[-1].append(value_147)
                        value_148 = local_t2p_l10474_7167646df5_0.get()
                        _roots.operands[-1].append(value_148)
                        if value_148 is None:
                            raise PortableFault(1, None)
                        value_149 = value_148.get()
                        _roots.operands[-1].append(value_149)
                        value_150 = (value_149._fields[1].get() if value_149._addressed & (1 << 1) else value_149._fields[1])
                        _roots.operands[-1].append(value_150)
                        value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                        _roots.operands[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _roots.operands[-1].append(value_152)
                        value_153 = local_t2p_l10474_7167646df5_0.get()
                        _roots.operands[-1].append(value_153)
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153.get()
                        _roots.operands[-1].append(value_154)
                        value_155 = (value_154._fields[3].get() if value_154._addressed & (1 << 3) else value_154._fields[3])
                        _roots.operands[-1].append(value_155)
                        value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                        _roots.operands[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _roots.operands[-1].append(value_157)
                        value_158 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_152, value_157)
                        _roots.operands[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _roots.operands[-1].append(value_159)
                        value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_142, value_147, value_159)
            with _roots.heap.statement_context:
                value_161 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_161)
                _roots.operands[0].append(value_161)
                return value_161
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_add_5029____a2674210b7 = False
def fn_t2p_rt_node24_events_ts_add_5029____a2674210b7(state, local_t2p_l10493_9ebc57710c_0, local_t2p_l10494_491b389134_1, local_t2p_l10495_1eefd01ca3_2, local_t2p_l10496_975e277d51_3, local_t2p_l10497_1d3834886a_4):
    "Generated function: fn_t2p_rt_node24_events_ts_add_5029____a2674210b7"
    global _linked_fn_t2p_rt_node24_events_ts_add_5029____a2674210b7, unit_232313f05355, unit_3f738d404a83, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_89f6078fa493, unit_8bbb157562b1, unit_978244ecfe9e, unit_a7057884c31b, unit_ac2a4879f67a, unit_af82285761c5, unit_c5fed1039dd5, unit_de618a50001c, unit_e35610c692a1, unit_e45cabf4fb24, unit_ec5494ef60a6
    if not _linked_fn_t2p_rt_node24_events_ts_add_5029____a2674210b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_f as unit_89f6078fa493
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_7 as unit_a7057884c31b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_1 as unit_af82285761c5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_a as unit_e35610c692a1
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_b as unit_e45cabf4fb24
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_d as unit_ec5494ef60a6
        _linked_fn_t2p_rt_node24_events_ts_add_5029____a2674210b7 = True
    with state._heap.frame(state, (local_t2p_l10493_9ebc57710c_0, local_t2p_l10494_491b389134_1, local_t2p_l10495_1eefd01ca3_2, local_t2p_l10496_975e277d51_3, local_t2p_l10497_1d3834886a_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10496_975e277d51_3.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_af82285761c5.fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a(state, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l10494_491b389134_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("_events")
                _roots.operands[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l10498_1bb11c5cd9_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_16)
                local_t2p_l10499_21820eee0b_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l10498_1bb11c5cd9_14.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 0
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867(state)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l10498_1bb11c5cd9_14.value = _storage._store_37f69ecb266d05(local_t2p_l10498_1bb11c5cd9_14.value, value_21)
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l10494_491b389134_1.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("_events")
                        _roots.operands[-1].append(value_25)
                        value_26 = local_t2p_l10498_1bb11c5cd9_14.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_24, value_25, value_28)
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l10494_491b389134_1.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell("_eventsCount")
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(0.0)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_32, value_33, value_36)
                else:
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l10498_1bb11c5cd9_14.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell("newListener")
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_40, value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = value_42.tag
                        value_44 = value_43 != 0
                        if value_44:
                            with _roots.heap.statement_context:
                                value_45 = local_t2p_l10494_491b389134_1.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell("emit")
                                _roots.operands[-1].append(value_48)
                                value_49 = local_t2p_l10495_1eefd01ca3_2.get()
                                _roots.operands[-1].append(value_49)
                                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                _roots.operands[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = local_t2p_l10496_975e277d51_3.get()
                                _roots.operands[-1].append(value_52)
                                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _roots.operands[-1].append(value_54)
                                def value_55(capture0, capture1):
                                    def invoke():
                                        return unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369(state, capture0, capture1)
                                    def clone():
                                        value_56 = capture0.get()
                                        value_57 = _storage._copy_37f69ecb266d05(value_56, True)
                                        value_58 = _Cell(value_57)
                                        value_59 = capture1.get()
                                        value_60 = _storage._copy_37f69ecb266d05(value_59, True)
                                        value_61 = _Cell(value_60)
                                        return value_55(value_58, value_61)
                                    return _Function(unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369, invoke, clone, state._function_code(unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369), (state, capture0, capture1,))
                                value_62 = _roots.keep(value_55(value_51, value_54))
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell("target.emit")
                                _roots.operands[-1].append(value_64)
                                value_65 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_47, value_48, value_63, value_64)
                                _roots.operands[-1].append(value_65)
                            with _roots.heap.statement_context:
                                value_66 = local_t2p_l10494_491b389134_1.get()
                                _roots.operands[-1].append(value_66)
                                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                _roots.operands[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = _Cell("_events")
                                _roots.operands[-1].append(value_69)
                                value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_68, value_69)
                                _roots.operands[-1].append(value_70)
                                local_t2p_l10498_1bb11c5cd9_14.value = _storage._store_37f69ecb266d05(local_t2p_l10498_1bb11c5cd9_14.value, value_70)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_71 = local_t2p_l10498_1bb11c5cd9_14.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l10495_1eefd01ca3_2.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_73, value_76)
                        _roots.operands[-1].append(value_77)
                        local_t2p_l10499_21820eee0b_16.value = _storage._store_37f69ecb266d05(local_t2p_l10499_21820eee0b_16.value, value_77)
            with _roots.heap.statement_context:
                value_78 = local_t2p_l10499_21820eee0b_16.get()
                _roots.operands[-1].append(value_78)
                value_79 = _storage._read_tag_37f69ecb266d05(value_78, _roots.operands[-1])
                value_80 = value_79 == 0
                if value_80:
                    with _roots.heap.statement_context:
                        value_81 = local_t2p_l10498_1bb11c5cd9_14.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = local_t2p_l10495_1eefd01ca3_2.get()
                        _roots.operands[-1].append(value_84)
                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = local_t2p_l10496_975e277d51_3.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_83, value_86, value_89)
                    with _roots.heap.statement_context:
                        value_91 = local_t2p_l10494_491b389134_1.get()
                        _roots.operands[-1].append(value_91)
                        value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell("_eventsCount")
                        _roots.operands[-1].append(value_94)
                        value_95 = local_t2p_l10494_491b389134_1.get()
                        _roots.operands[-1].append(value_95)
                        value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                        _roots.operands[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell("_eventsCount")
                        _roots.operands[-1].append(value_98)
                        value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_97, value_98)
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        value_101 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_100)
                        value_102 = value_101 + 1.0
                        value_103 = _Cell(value_102)
                        _roots.operands[-1].append(value_103)
                        value_104 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_93, value_94, value_105)
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_107 = local_t2p_l10499_21820eee0b_16.get()
                            _roots.operands[-1].append(value_107)
                            value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                            _roots.operands[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _roots.operands[-1].append(value_109)
                            value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_109)
                            value_111 = value_110 == "function"
                            if value_111:
                                with _roots.heap.statement_context:
                                    value_112 = local_t2p_l10497_1d3834886a_4.get()
                                    if value_112:
                                        def value_114():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_115 = local_t2p_l10496_975e277d51_3.get()
                                                    value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                                    value_117 = _Cell(value_116)
                                                    value_118 = local_t2p_l10499_21820eee0b_16.get()
                                                    value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                                                    value_120 = _Cell(value_119)
                                                    value_121 = _Vector([value_117, value_120], 2)
                                                    local_t2p_l10500_499e301e2c_121 = _roots.bind(_Cell(value_121))
                                                finally:
                                                    _roots.heap.poll()
                                                value_123 = _roots.keep(local_t2p_l10500_499e301e2c_121)
                                                value_124 = _roots.keep(value_123)
                                            return value_124
                                        value_125 = _roots.keep(value_114())
                                        value_126 = _Cell(value_125)
                                        _roots.operands[-1].append(value_126)
                                        value_127 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_126)
                                        _roots.operands[-1].append(value_127)
                                        value_113 = value_127
                                    else:
                                        def value_128():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_129 = local_t2p_l10499_21820eee0b_16.get()
                                                    value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                                                    value_131 = _Cell(value_130)
                                                    value_132 = local_t2p_l10496_975e277d51_3.get()
                                                    value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                                    value_134 = _Cell(value_133)
                                                    value_135 = _Vector([value_131, value_134], 2)
                                                    local_t2p_l10501_893436b0d5_135 = _roots.bind(_Cell(value_135))
                                                finally:
                                                    _roots.heap.poll()
                                                value_137 = _roots.keep(local_t2p_l10501_893436b0d5_135)
                                                value_138 = _roots.keep(value_137)
                                            return value_138
                                        value_139 = _roots.keep(value_128())
                                        value_140 = _Cell(value_139)
                                        _roots.operands[-1].append(value_140)
                                        value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_140)
                                        _roots.operands[-1].append(value_141)
                                        value_113 = value_141
                                    local_t2p_l10499_21820eee0b_16.value = _storage._store_37f69ecb266d05(local_t2p_l10499_21820eee0b_16.value, value_113)
                                with _roots.heap.statement_context:
                                    value_142 = local_t2p_l10499_21820eee0b_16.get()
                                    _roots.operands[-1].append(value_142)
                                    value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                    _roots.operands[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _roots.operands[-1].append(value_144)
                                    value_145 = local_t2p_l10493_9ebc57710c_0.get()
                                    _roots.operands[-1].append(value_145)
                                    if value_145 is None:
                                        raise PortableFault(1, None)
                                    value_146 = value_145.get()
                                    _roots.operands[-1].append(value_146)
                                    value_147 = (value_146._fields[4].get() if value_146._addressed & (1 << 4) else value_146._fields[4])
                                    _roots.operands[-1].append(value_147)
                                    value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                                    _roots.operands[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _roots.operands[-1].append(value_149)
                                    value_150 = _Cell(0.0)
                                    _roots.operands[-1].append(value_150)
                                    value_151 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_150)
                                    _roots.operands[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _roots.operands[-1].append(value_152)
                                    value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_144, value_149, value_152)
                                with _roots.heap.statement_context:
                                    value_154 = local_t2p_l10498_1bb11c5cd9_14.get()
                                    _roots.operands[-1].append(value_154)
                                    value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                                    _roots.operands[-1].append(value_155)
                                    value_156 = _Cell(value_155)
                                    _roots.operands[-1].append(value_156)
                                    value_157 = local_t2p_l10495_1eefd01ca3_2.get()
                                    _roots.operands[-1].append(value_157)
                                    value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                    _roots.operands[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _roots.operands[-1].append(value_159)
                                    value_160 = local_t2p_l10499_21820eee0b_16.get()
                                    _roots.operands[-1].append(value_160)
                                    value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                                    _roots.operands[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _roots.operands[-1].append(value_162)
                                    value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_156, value_159, value_162)
                            else:
                                with _roots.heap.statement_context:
                                    value_164 = local_t2p_l10493_9ebc57710c_0.get()
                                    _roots.operands[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _roots.operands[-1].append(value_165)
                                    value_166 = local_t2p_l10498_1bb11c5cd9_14.get()
                                    _roots.operands[-1].append(value_166)
                                    value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                                    _roots.operands[-1].append(value_167)
                                    value_168 = _Cell(value_167)
                                    _roots.operands[-1].append(value_168)
                                    value_169 = local_t2p_l10495_1eefd01ca3_2.get()
                                    _roots.operands[-1].append(value_169)
                                    value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                    _roots.operands[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _roots.operands[-1].append(value_171)
                                    value_172 = local_t2p_l10499_21820eee0b_16.get()
                                    _roots.operands[-1].append(value_172)
                                    value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                                    _roots.operands[-1].append(value_173)
                                    value_174 = _Cell(value_173)
                                    _roots.operands[-1].append(value_174)
                                    value_175 = unit_89f6078fa493.fn_t2p_rt_node24_events_ts_mutable_4474____a71e296e1a(state, value_165, value_168, value_171, value_174)
                                    _roots.operands[-1].append(value_175)
                                    local_t2p_l10499_21820eee0b_16.value = _storage._store_37f69ecb266d05(local_t2p_l10499_21820eee0b_16.value, value_175)
                                with _roots.heap.statement_context:
                                    value_176 = local_t2p_l10499_21820eee0b_16.get()
                                    _roots.operands[-1].append(value_176)
                                    value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                                    _roots.operands[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _roots.operands[-1].append(value_178)
                                    value_179 = local_t2p_l10497_1d3834886a_4.get()
                                    if value_179:
                                        value_180 = "unshift"
                                    else:
                                        value_180 = "push"
                                    value_181 = _Cell(value_180)
                                    _roots.operands[-1].append(value_181)
                                    value_182 = local_t2p_l10496_975e277d51_3.get()
                                    _roots.operands[-1].append(value_182)
                                    value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                                    _roots.operands[-1].append(value_183)
                                    value_184 = _Cell(value_183)
                                    _roots.operands[-1].append(value_184)
                                    def value_185(capture0):
                                        def invoke():
                                            return unit_ec5494ef60a6.fn_t2p_rt_node24_events_ts_t2p_static_fn_60_af8c286131(state, capture0)
                                        def clone():
                                            value_186 = capture0.get()
                                            value_187 = _storage._copy_37f69ecb266d05(value_186, True)
                                            value_188 = _Cell(value_187)
                                            return value_185(value_188)
                                        return _Function(unit_ec5494ef60a6.fn_t2p_rt_node24_events_ts_t2p_static_fn_60_af8c286131, invoke, clone, state._function_code(unit_ec5494ef60a6.fn_t2p_rt_node24_events_ts_t2p_static_fn_60_af8c286131), (state, capture0,))
                                    value_189 = _roots.keep(value_185(value_184))
                                    value_190 = _Cell(value_189)
                                    _roots.operands[-1].append(value_190)
                                    value_191 = local_t2p_l10497_1d3834886a_4.get()
                                    if value_191:
                                        value_192 = "existing.unshift"
                                    else:
                                        value_192 = "existing.push"
                                    value_193 = _Cell(value_192)
                                    _roots.operands[-1].append(value_193)
                                    value_194 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_178, value_181, value_190, value_193)
                                    _roots.operands[-1].append(value_194)
                        with _roots.heap.statement_context:
                            value_195 = local_t2p_l10493_9ebc57710c_0.get()
                            _roots.operands[-1].append(value_195)
                            value_196 = _Cell(value_195)
                            _roots.operands[-1].append(value_196)
                            value_197 = local_t2p_l10494_491b389134_1.get()
                            _roots.operands[-1].append(value_197)
                            value_198 = _storage._copy_37f69ecb266d05(value_197, False)
                            _roots.operands[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _roots.operands[-1].append(value_199)
                            value_200 = unit_e35610c692a1.fn_t2p_rt_node24_events_ts_maxListeners_483_dfa37fb974(state, value_196, value_199)
                            _roots.operands[-1].append(value_200)
                            local_t2p_l10502_60ddea0da2_200 = _roots.bind(_Cell(value_200))
                        with _roots.heap.statement_context:
                            value_202 = local_t2p_l10502_60ddea0da2_200.get()
                            _roots.operands[-1].append(value_202)
                            value_203 = _storage._copy_37f69ecb266d05(value_202, False)
                            _roots.operands[-1].append(value_203)
                            value_204 = _Cell(value_203)
                            _roots.operands[-1].append(value_204)
                            value_205 = _Cell(0.0)
                            _roots.operands[-1].append(value_205)
                            value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_205)
                            _roots.operands[-1].append(value_206)
                            value_207 = _Cell(value_206)
                            _roots.operands[-1].append(value_207)
                            value_208 = _Cell("Gt")
                            _roots.operands[-1].append(value_208)
                            value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_204, value_207, value_208)
                            value_210 = value_209
                            if value_209:
                                value_211 = local_t2p_l10499_21820eee0b_16.get()
                                _roots.operands[-1].append(value_211)
                                value_212 = _storage._copy_37f69ecb266d05(value_211, False)
                                _roots.operands[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _roots.operands[-1].append(value_213)
                                value_214 = _Cell("length")
                                _roots.operands[-1].append(value_214)
                                value_215 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_213, value_214)
                                _roots.operands[-1].append(value_215)
                                value_216 = _Cell(value_215)
                                _roots.operands[-1].append(value_216)
                                value_217 = local_t2p_l10502_60ddea0da2_200.get()
                                _roots.operands[-1].append(value_217)
                                value_218 = _storage._copy_37f69ecb266d05(value_217, False)
                                _roots.operands[-1].append(value_218)
                                value_219 = _Cell(value_218)
                                _roots.operands[-1].append(value_219)
                                value_220 = _Cell("Gt")
                                _roots.operands[-1].append(value_220)
                                value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_216, value_219, value_220)
                                value_210 = value_221
                            value_222 = value_210
                            if value_210:
                                value_223 = local_t2p_l10499_21820eee0b_16.get()
                                _roots.operands[-1].append(value_223)
                                value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                                _roots.operands[-1].append(value_224)
                                value_225 = _Cell(value_224)
                                _roots.operands[-1].append(value_225)
                                value_226 = _Cell("warned")
                                _roots.operands[-1].append(value_226)
                                value_227 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_225, value_226)
                                _roots.operands[-1].append(value_227)
                                value_228 = _Cell(value_227)
                                _roots.operands[-1].append(value_228)
                                value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_228)
                                value_230 = _roots.keep(not (value_229))
                                value_222 = value_230
                            if value_222:
                                with _roots.heap.statement_context:
                                    value_231 = _Cell("t2p: Node24 EventEmitter listener-limit warning delivery needs its source warning protocol")
                                    _roots.operands[-1].append(value_231)
                                    value_232 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_231)
                                    _roots.operands[-1].append(value_232)
                                    _roots.operands[0].append(value_232)
                                    return value_232
                            else:
                                pass
            try:
                value_233 = local_t2p_l10494_491b389134_1.get()
                value_234 = _storage._copy_37f69ecb266d05(value_233, False)
                _roots.operands[0].append(value_234)
                return value_234
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_install_13383____5e70d5c94f = False
def fn_t2p_rt_node24_events_ts_install_13383____5e70d5c94f(state, local_t2p_l10571_7eb4a423f6_0, local_t2p_l10572_7922bbc6ea_1, local_t2p_l10573_20eab3f7ce_2) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_install_13383____5e70d5c94f"
    global _linked_fn_t2p_rt_node24_events_ts_install_13383____5e70d5c94f, unit_51fda80c043a
    if not _linked_fn_t2p_rt_node24_events_ts_install_13383____5e70d5c94f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_node24_events_ts_install_13383____5e70d5c94f = True
    with state._heap.frame(state, (local_t2p_l10571_7eb4a423f6_0, local_t2p_l10572_7922bbc6ea_1, local_t2p_l10573_20eab3f7ce_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10571_7eb4a423f6_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10572_7922bbc6ea_1.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l10572_7922bbc6ea_1.get()
                value_12 = "EventEmitter.prototype." + value_11
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10573_20eab3f7ce_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_node24_events_ts_jsEmitterCallabl_7137dd883e(state, value_13, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_8, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_99_916a074ece(state):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_99_916a074ece"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l10636_c158c3d025_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l10636_c158c3d025_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa(state, local_t2p_l10638_d325c7e7b5_0, local_t2p_l10639_1e4c373375_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa = True
    with state._heap.frame(state, (local_t2p_l10638_d325c7e7b5_0, local_t2p_l10639_1e4c373375_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("removeListener")
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l10638_d325c7e7b5_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l10639_1e4c373375_1.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_8, value_11], 3))
                        local_t2p_l10640_c551ae9c12_12 = _roots.bind(_Cell(value_12))
                    value_14 = _roots.keep(local_t2p_l10640_c551ae9c12_12)
                    value_15 = _roots.keep(value_14)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_1bb8256a39 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_14_1bb8256a39(state, local_t2p_l10667_b87a04788f_0, local_t2p_l10668_6acc2133ad_1, local_t2p_l10669_33dff0d179_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_14_1bb8256a39"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_1bb8256a39, unit_c8d80d90f60d
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_1bb8256a39:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_c as unit_c8d80d90f60d
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_1bb8256a39 = True
    with state._heap.frame(state, (local_t2p_l10667_b87a04788f_0, local_t2p_l10668_6acc2133ad_1, local_t2p_l10669_33dff0d179_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10667_b87a04788f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10668_6acc2133ad_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10669_33dff0d179_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_c8d80d90f60d.fn_t2p_rt_node24_events_ts_emit_7382____f0024bbd9c(state, value_5, value_8, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_3af8b9b7da = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_17_3af8b9b7da(state, local_t2p_l10726_5c55bd2538_0, local_t2p_l10727_a6539b7fa3_1, local_t2p_l10728_61cafe83bc_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_17_3af8b9b7da"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_3af8b9b7da, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_af82285761c5
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_3af8b9b7da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_1 as unit_af82285761c5
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_3af8b9b7da = True
    with state._heap.frame(state, (local_t2p_l10726_5c55bd2538_0, local_t2p_l10727_a6539b7fa3_1, local_t2p_l10728_61cafe83bc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10728_61cafe83bc_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l10729_9c5ccd0ed3_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l10729_9c5ccd0ed3_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 2
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("EventEmitter.captureRejections")
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("boolean")
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l10729_9c5ccd0ed3_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_af82285761c5.fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee(state, value_12, value_13, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l10726_5c55bd2538_0.get()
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
                value_23 = local_t2p_l10726_5c55bd2538_0.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l10729_9c5ccd0ed3_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_22, value_27, value_30)
            with _roots.heap.statement_context:
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
