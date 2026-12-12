# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_emit_7382____f0024bbd9c = False
def fn_t2p_rt_node24_events_ts_emit_7382____f0024bbd9c(state, local_t2p_l10516_c68a9419cc_0, local_t2p_l10517_1917855931_1, local_t2p_l10518_9073acafd8_2):
    "Generated function: fn_t2p_rt_node24_events_ts_emit_7382____f0024bbd9c"
    global _linked_fn_t2p_rt_node24_events_ts_emit_7382____f0024bbd9c, unit_232313f05355, unit_3f738d404a83, unit_47baa0ffc110, unit_51fda80c043a, unit_60442216a399, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_af82285761c5, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node24_events_ts_emit_7382____f0024bbd9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_0 as unit_47baa0ffc110
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_5 as unit_60442216a399
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_1 as unit_af82285761c5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node24_events_ts_emit_7382____f0024bbd9c = True
    with state._heap.frame(state, (local_t2p_l10516_c68a9419cc_0, local_t2p_l10517_1917855931_1, local_t2p_l10518_9073acafd8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10518_9073acafd8_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l10519_986687b7f1_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l10520_57cd343f28_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l10520_57cd343f28_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l10521_b3523e8616_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10522_5cb40ab0b5_13 = 1.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l10522_5cb40ab0b5_13
                            value_16 = local_t2p_l10518_9073acafd8_2.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            _roots.heap.poll()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_23 = local_t2p_l10521_b3523e8616_12.get()
                                _roots.operands[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _roots.operands[-1].append(value_24)
                                value_25 = local_t2p_l10518_9073acafd8_2.get()
                                _roots.operands[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = local_t2p_l10522_5cb40ab0b5_13
                                value_28 = _roots.keep(value_27)
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_26.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_26.cells[value_29].get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                _roots.operands[-1].append(value_31)
                                value_32 = _roots.keep(value_24.capacity)
                                try:
                                    value_24.cells.append(_Cell(value_31))
                                    value_33 = _roots.keep(len(value_24.cells))
                                    value_24.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                    if value_24.capacity != value_32:
                                        value_24.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l10522_5cb40ab0b5_13
                                value_35 = value_34 + 1.0
                                local_t2p_l10522_5cb40ab0b5_13 = value_35
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_36 = local_t2p_l10521_b3523e8616_12.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l10523_12aba5306d_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                value_40 = local_t2p_l10519_986687b7f1_7.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("error")
                _roots.operands[-1].append(value_43)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_42, value_45)
                local_t2p_l10524_28004aab48_46 = value_46
            with _roots.heap.statement_context:
                value_48 = local_t2p_l10517_1917855931_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell("_events")
                _roots.operands[-1].append(value_51)
                value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_50, value_51)
                _roots.operands[-1].append(value_52)
                local_t2p_l10525_cfdbe714b1_52 = _roots.bind(_Cell(value_52))
            with _roots.heap.statement_context:
                value_54 = local_t2p_l10525_cfdbe714b1_52.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._read_tag_37f69ecb266d05(value_54, _roots.operands[-1])
                value_56 = value_55 != 0
                if value_56:
                    with _roots.heap.statement_context:
                        value_57 = local_t2p_l10524_28004aab48_46
                        value_58 = value_57
                        if value_57:
                            value_59 = local_t2p_l10525_cfdbe714b1_52.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = local_t2p_l10516_c68a9419cc_0.get()
                            _roots.operands[-1].append(value_62)
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            _roots.operands[-1].append(value_63)
                            value_64 = (value_63._fields[5].get() if value_63._addressed & (1 << 5) else value_63._fields[5])
                            _roots.operands[-1].append(value_64)
                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_61, value_66)
                            _roots.operands[-1].append(value_67)
                            value_68 = value_67.tag
                            value_69 = value_68 != 0
                            value_58 = value_69
                        if value_58:
                            with _roots.heap.statement_context:
                                value_70 = local_t2p_l10517_1917855931_1.get()
                                _roots.operands[-1].append(value_70)
                                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                _roots.operands[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell("emit")
                                _roots.operands[-1].append(value_73)
                                value_74 = local_t2p_l10516_c68a9419cc_0.get()
                                _roots.operands[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _roots.operands[-1].append(value_75)
                                value_76 = local_t2p_l10523_12aba5306d_38.get()
                                _roots.operands[-1].append(value_76)
                                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                _roots.operands[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _roots.operands[-1].append(value_78)
                                def value_79(capture0, capture1):
                                    def invoke():
                                        return unit_60442216a399.fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b(state, capture0, capture1)
                                    def clone():
                                        value_80 = capture0.get()
                                        value_81 = _Cell(value_80)
                                        value_82 = capture1.get()
                                        value_83 = _storage._copy_37f69ecb266d05(value_82, True)
                                        value_84 = _Cell(value_83)
                                        return value_79(value_81, value_84)
                                    return _Function(unit_60442216a399.fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b, invoke, clone, state._function_code(unit_60442216a399.fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b), (state, capture0, capture1,))
                                value_85 = _roots.keep(value_79(value_75, value_78))
                                value_86 = _Cell(value_85)
                                _roots.operands[-1].append(value_86)
                                value_87 = _Cell("this.emit")
                                _roots.operands[-1].append(value_87)
                                value_88 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_72, value_73, value_86, value_87)
                                _roots.operands[-1].append(value_88)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_89 = local_t2p_l10524_28004aab48_46
                        if value_89:
                            with _roots.heap.statement_context:
                                value_90 = local_t2p_l10525_cfdbe714b1_52.get()
                                _roots.operands[-1].append(value_90)
                                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                _roots.operands[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _roots.operands[-1].append(value_92)
                                value_93 = _Cell("error")
                                _roots.operands[-1].append(value_93)
                                value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_92, value_93)
                                _roots.operands[-1].append(value_94)
                                value_95 = value_94.tag
                                value_96 = value_95 == 0
                                local_t2p_l10524_28004aab48_46 = value_96
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_97 = local_t2p_l10524_28004aab48_46
                        value_98 = _roots.keep(not (value_97))
                        if value_98:
                            with _roots.heap.statement_context:
                                value_99 = _Cell(False)
                                _roots.operands[-1].append(value_99)
                                value_100 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_99)
                                _roots.operands[-1].append(value_100)
                                raise _Return(value_100)
                        else:
                            pass
            with _roots.heap.statement_context:
                value_101 = local_t2p_l10524_28004aab48_46
                if value_101:
                    with _roots.heap.statement_context:
                        value_102 = _Cell("t2p: Node24 EventEmitter unhandled error inspection/stack needs its source error protocol")
                        _roots.operands[-1].append(value_102)
                        value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_102)
                        _roots.operands[-1].append(value_103)
                        raise _Return(value_103)
                else:
                    pass
            with _roots.heap.statement_context:
                value_104 = local_t2p_l10525_cfdbe714b1_52.get()
                _roots.operands[-1].append(value_104)
                value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = local_t2p_l10519_986687b7f1_7.get()
                _roots.operands[-1].append(value_107)
                value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(value_108)
                _roots.operands[-1].append(value_109)
                value_110 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_106, value_109)
                _roots.operands[-1].append(value_110)
                local_t2p_l10526_18483e2695_110 = _roots.bind(_Cell(value_110))
            with _roots.heap.statement_context:
                value_112 = local_t2p_l10526_18483e2695_110.get()
                _roots.operands[-1].append(value_112)
                value_113 = _storage._read_tag_37f69ecb266d05(value_112, _roots.operands[-1])
                value_114 = value_113 == 0
                if value_114:
                    with _roots.heap.statement_context:
                        value_115 = _Cell(False)
                        _roots.operands[-1].append(value_115)
                        value_116 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_115)
                        _roots.operands[-1].append(value_116)
                        raise _Return(value_116)
                else:
                    pass
            with _roots.heap.statement_context:
                value_117 = local_t2p_l10526_18483e2695_110.get()
                _roots.operands[-1].append(value_117)
                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                _roots.operands[-1].append(value_118)
                value_119 = _Cell(value_118)
                _roots.operands[-1].append(value_119)
                value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_119)
                value_121 = value_120 == "function"
                if value_121:
                    with _roots.heap.statement_context:
                        value_122 = local_t2p_l10516_c68a9419cc_0.get()
                        _roots.operands[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _roots.operands[-1].append(value_123)
                        value_124 = local_t2p_l10517_1917855931_1.get()
                        _roots.operands[-1].append(value_124)
                        value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                        _roots.operands[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _roots.operands[-1].append(value_126)
                        value_127 = local_t2p_l10526_18483e2695_110.get()
                        _roots.operands[-1].append(value_127)
                        value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                        _roots.operands[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell("apply")
                        _roots.operands[-1].append(value_130)
                        value_131 = local_t2p_l10517_1917855931_1.get()
                        _roots.operands[-1].append(value_131)
                        value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                        _roots.operands[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _roots.operands[-1].append(value_133)
                        value_134 = local_t2p_l10523_12aba5306d_38.get()
                        _roots.operands[-1].append(value_134)
                        value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                        _roots.operands[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _roots.operands[-1].append(value_136)
                        def value_137(capture0, capture1):
                            def invoke():
                                return unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_83_2f69b5e530(state, capture0, capture1)
                            def clone():
                                value_138 = capture0.get()
                                value_139 = _storage._copy_37f69ecb266d05(value_138, True)
                                value_140 = _Cell(value_139)
                                value_141 = capture1.get()
                                value_142 = _storage._copy_37f69ecb266d05(value_141, True)
                                value_143 = _Cell(value_142)
                                return value_137(value_140, value_143)
                            return _Function(unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_83_2f69b5e530, invoke, clone, state._function_code(unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_83_2f69b5e530), (state, capture0, capture1,))
                        value_144 = _roots.keep(value_137(value_133, value_136))
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        value_146 = _Cell("handler.apply")
                        _roots.operands[-1].append(value_146)
                        value_147 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_129, value_130, value_145, value_146)
                        _roots.operands[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _roots.operands[-1].append(value_148)
                        value_149 = unit_47baa0ffc110.fn_t2p_rt_node24_events_ts_captureResult_71_22886c7df8(state, value_123, value_126, value_148)
                else:
                    with _roots.heap.statement_context:
                        value_150 = local_t2p_l10526_18483e2695_110.get()
                        _roots.operands[-1].append(value_150)
                        value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                        _roots.operands[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _roots.operands[-1].append(value_152)
                        value_153 = local_t2p_l10516_c68a9419cc_0.get()
                        _roots.operands[-1].append(value_153)
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153.get()
                        _roots.operands[-1].append(value_154)
                        value_155 = (value_154._fields[4].get() if value_154._addressed & (1 << 4) else value_154._fields[4])
                        _roots.operands[-1].append(value_155)
                        value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                        _roots.operands[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _roots.operands[-1].append(value_157)
                        value_158 = local_t2p_l10526_18483e2695_110.get()
                        _roots.operands[-1].append(value_158)
                        value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                        _roots.operands[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        value_161 = local_t2p_l10516_c68a9419cc_0.get()
                        _roots.operands[-1].append(value_161)
                        if value_161 is None:
                            raise PortableFault(1, None)
                        value_162 = value_161.get()
                        _roots.operands[-1].append(value_162)
                        value_163 = (value_162._fields[4].get() if value_162._addressed & (1 << 4) else value_162._fields[4])
                        _roots.operands[-1].append(value_163)
                        value_164 = _storage._copy_37f69ecb266d05(value_163, False)
                        _roots.operands[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        value_166 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_160, value_165)
                        _roots.operands[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _roots.operands[-1].append(value_167)
                        value_168 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_167)
                        value_169 = value_168 + 1.0
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        value_171 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_170)
                        _roots.operands[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _roots.operands[-1].append(value_172)
                        value_173 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_152, value_157, value_172)
                    with _roots.heap.statement_context:
                        value_174 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l10527_8675f18804_175 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            with _roots.heap.statement_context:
                                                value_177 = local_t2p_l10527_8675f18804_175
                                                value_178 = _Cell(value_177)
                                                _roots.operands[-1].append(value_178)
                                                value_179 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_178)
                                                _roots.operands[-1].append(value_179)
                                                value_180 = _Cell(value_179)
                                                _roots.operands[-1].append(value_180)
                                                value_181 = local_t2p_l10526_18483e2695_110.get()
                                                _roots.operands[-1].append(value_181)
                                                value_182 = _storage._copy_37f69ecb266d05(value_181, False)
                                                _roots.operands[-1].append(value_182)
                                                value_183 = _Cell(value_182)
                                                _roots.operands[-1].append(value_183)
                                                value_184 = _Cell("length")
                                                _roots.operands[-1].append(value_184)
                                                value_185 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_183, value_184)
                                                _roots.operands[-1].append(value_185)
                                                value_186 = _Cell(value_185)
                                                _roots.operands[-1].append(value_186)
                                                value_187 = _Cell("Lt")
                                                _roots.operands[-1].append(value_187)
                                                value_188 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_180, value_186, value_187)
                                                value_189 = value_188
                                            if not value_189:
                                                break
                                            try:
                                                def value_190():
                                                    nonlocal local_t2p_l10524_28004aab48_46, local_t2p_l10527_8675f18804_175
                                                    with _roots.heap.statement_context:
                                                        value_191 = local_t2p_l10516_c68a9419cc_0.get()
                                                        _roots.operands[-1].append(value_191)
                                                        value_192 = _Cell(value_191)
                                                        _roots.operands[-1].append(value_192)
                                                        value_193 = local_t2p_l10517_1917855931_1.get()
                                                        _roots.operands[-1].append(value_193)
                                                        value_194 = _storage._copy_37f69ecb266d05(value_193, False)
                                                        _roots.operands[-1].append(value_194)
                                                        value_195 = _Cell(value_194)
                                                        _roots.operands[-1].append(value_195)
                                                        value_196 = local_t2p_l10526_18483e2695_110.get()
                                                        _roots.operands[-1].append(value_196)
                                                        value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                                                        _roots.operands[-1].append(value_197)
                                                        value_198 = _Cell(value_197)
                                                        _roots.operands[-1].append(value_198)
                                                        value_199 = local_t2p_l10527_8675f18804_175
                                                        value_200 = _Cell(value_199)
                                                        _roots.operands[-1].append(value_200)
                                                        value_201 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_198, value_200)
                                                        _roots.operands[-1].append(value_201)
                                                        value_202 = _Cell(value_201)
                                                        _roots.operands[-1].append(value_202)
                                                        value_203 = local_t2p_l10517_1917855931_1.get()
                                                        _roots.operands[-1].append(value_203)
                                                        value_204 = _storage._copy_37f69ecb266d05(value_203, False)
                                                        _roots.operands[-1].append(value_204)
                                                        value_205 = _Cell(value_204)
                                                        _roots.operands[-1].append(value_205)
                                                        value_206 = local_t2p_l10521_b3523e8616_12.get()
                                                        _roots.operands[-1].append(value_206)
                                                        value_207 = _Cell(value_206)
                                                        _roots.operands[-1].append(value_207)
                                                        value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_202, value_205, value_207)
                                                        _roots.operands[-1].append(value_208)
                                                        value_209 = _Cell(value_208)
                                                        _roots.operands[-1].append(value_209)
                                                        value_210 = unit_47baa0ffc110.fn_t2p_rt_node24_events_ts_captureResult_71_22886c7df8(state, value_192, value_195, value_209)
                                                value_190()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_211():
                                                    nonlocal local_t2p_l10524_28004aab48_46, local_t2p_l10527_8675f18804_175
                                                    try:
                                                        value_212 = local_t2p_l10527_8675f18804_175
                                                        value_213 = value_212 + 1.0
                                                        local_t2p_l10527_8675f18804_175 = value_213
                                                    finally:
                                                        _roots.heap.poll()
                                                value_211()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                            except _Thrown as value_175:
                                raise
                        except BaseException as value_175:
                            value_174 = value_175
                        if not isinstance(value_174, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_174):
                                    with _roots.heap.statement_context:
                                        value_214 = local_t2p_l10526_18483e2695_110.get()
                                        _roots.operands[-1].append(value_214)
                                        value_215 = _storage._copy_37f69ecb266d05(value_214, False)
                                        _roots.operands[-1].append(value_215)
                                        value_216 = _Cell(value_215)
                                        _roots.operands[-1].append(value_216)
                                        value_217 = local_t2p_l10516_c68a9419cc_0.get()
                                        _roots.operands[-1].append(value_217)
                                        if value_217 is None:
                                            raise PortableFault(1, None)
                                        value_218 = value_217.get()
                                        _roots.operands[-1].append(value_218)
                                        value_219 = (value_218._fields[4].get() if value_218._addressed & (1 << 4) else value_218._fields[4])
                                        _roots.operands[-1].append(value_219)
                                        value_220 = _storage._copy_37f69ecb266d05(value_219, False)
                                        _roots.operands[-1].append(value_220)
                                        value_221 = _Cell(value_220)
                                        _roots.operands[-1].append(value_221)
                                        value_222 = local_t2p_l10526_18483e2695_110.get()
                                        _roots.operands[-1].append(value_222)
                                        value_223 = _storage._copy_37f69ecb266d05(value_222, False)
                                        _roots.operands[-1].append(value_223)
                                        value_224 = _Cell(value_223)
                                        _roots.operands[-1].append(value_224)
                                        value_225 = local_t2p_l10516_c68a9419cc_0.get()
                                        _roots.operands[-1].append(value_225)
                                        if value_225 is None:
                                            raise PortableFault(1, None)
                                        value_226 = value_225.get()
                                        _roots.operands[-1].append(value_226)
                                        value_227 = (value_226._fields[4].get() if value_226._addressed & (1 << 4) else value_226._fields[4])
                                        _roots.operands[-1].append(value_227)
                                        value_228 = _storage._copy_37f69ecb266d05(value_227, False)
                                        _roots.operands[-1].append(value_228)
                                        value_229 = _Cell(value_228)
                                        _roots.operands[-1].append(value_229)
                                        value_230 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_224, value_229)
                                        _roots.operands[-1].append(value_230)
                                        value_231 = _Cell(value_230)
                                        _roots.operands[-1].append(value_231)
                                        value_232 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_231)
                                        value_233 = value_232 - 1.0
                                        value_234 = _Cell(value_233)
                                        _roots.operands[-1].append(value_234)
                                        value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_234)
                                        _roots.operands[-1].append(value_235)
                                        value_236 = _Cell(value_235)
                                        _roots.operands[-1].append(value_236)
                                        value_237 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_216, value_221, value_236)
                            except BaseException as value_175:
                                value_174 = value_175
                        if value_174 is not None:
                            raise value_174
            with _roots.heap.statement_context:
                value_238 = _Cell(True)
                _roots.operands[-1].append(value_238)
                value_239 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_238)
                _roots.operands[-1].append(value_239)
                raise _Return(value_239)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_removeAll_10481__b48de15fa8 = False
def fn_t2p_rt_node24_events_ts_removeAll_10481__b48de15fa8(state, local_t2p_l10538_633bee3e93_0, local_t2p_l10539_27f4ec419a_1, local_t2p_l10540_debc100ab3_2):
    "Generated function: fn_t2p_rt_node24_events_ts_removeAll_10481__b48de15fa8"
    global _linked_fn_t2p_rt_node24_events_ts_removeAll_10481__b48de15fa8, unit_232313f05355, unit_3f738d404a83, unit_51fda80c043a, unit_60442216a399, unit_7b3fe7ddb961, unit_89f6078fa493, unit_8bbb157562b1, unit_978244ecfe9e, unit_a7057884c31b, unit_ac2a4879f67a, unit_af82285761c5, unit_c5fed1039dd5, unit_de618a50001c, unit_e35610c692a1, unit_e45cabf4fb24
    if not _linked_fn_t2p_rt_node24_events_ts_removeAll_10481__b48de15fa8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_5 as unit_60442216a399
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
        _linked_fn_t2p_rt_node24_events_ts_removeAll_10481__b48de15fa8 = True
    with state._heap.frame(state, (local_t2p_l10538_633bee3e93_0, local_t2p_l10539_27f4ec419a_1, local_t2p_l10540_debc100ab3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10540_debc100ab3_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l10541_1d4782743c_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l10539_27f4ec419a_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("_events")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l10542_4f9fbdf6bc_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l10542_4f9fbdf6bc_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 0
                if value_17:
                    try:
                        value_18 = local_t2p_l10539_27f4ec419a_1.get()
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[0].append(value_19)
                        return value_19
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l10542_4f9fbdf6bc_13.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("removeListener")
                _roots.operands[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_22, value_23)
                _roots.operands[-1].append(value_24)
                value_25 = value_24.tag
                value_26 = value_25 == 0
                if value_26:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l10540_debc100ab3_2.get()
                        _roots.operands[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _roots.keep(len(value_28.cells))
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        value_31 = float(value_30)
                        value_32 = value_31 == 0.0
                        if value_32:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l10539_27f4ec419a_1.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell("_events")
                                _roots.operands[-1].append(value_36)
                                value_37 = unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867(state)
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_35, value_36, value_38)
                            with _roots.heap.statement_context:
                                value_40 = local_t2p_l10539_27f4ec419a_1.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                _roots.operands[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell("_eventsCount")
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(0.0)
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_42, value_43, value_46)
                        else:
                            with _roots.heap.statement_context:
                                value_48 = local_t2p_l10542_4f9fbdf6bc_13.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                value_51 = local_t2p_l10541_1d4782743c_7.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_50, value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = value_54.tag
                                value_56 = value_55 != 0
                                if value_56:
                                    with _roots.heap.statement_context:
                                        value_57 = local_t2p_l10539_27f4ec419a_1.get()
                                        _roots.operands[-1].append(value_57)
                                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _roots.operands[-1].append(value_59)
                                        value_60 = _Cell("_eventsCount")
                                        _roots.operands[-1].append(value_60)
                                        value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_59, value_60)
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_62)
                                        value_64 = value_63 - 1.0
                                        local_t2p_l10543_199b3e4f10_64 = value_64
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l10539_27f4ec419a_1.get()
                                        _roots.operands[-1].append(value_66)
                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                        _roots.operands[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _roots.operands[-1].append(value_68)
                                        value_69 = _Cell("_eventsCount")
                                        _roots.operands[-1].append(value_69)
                                        value_70 = local_t2p_l10543_199b3e4f10_64
                                        value_71 = _Cell(value_70)
                                        _roots.operands[-1].append(value_71)
                                        value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_71)
                                        _roots.operands[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _roots.operands[-1].append(value_73)
                                        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_68, value_69, value_73)
                                    with _roots.heap.statement_context:
                                        value_75 = local_t2p_l10543_199b3e4f10_64
                                        value_76 = value_75 == 0.0
                                        if value_76:
                                            def value_77():
                                                nonlocal local_t2p_l10543_199b3e4f10_64
                                                with _roots.heap.statement_context:
                                                    value_78 = local_t2p_l10539_27f4ec419a_1.get()
                                                    _roots.operands[-1].append(value_78)
                                                    value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                                    _roots.operands[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _roots.operands[-1].append(value_80)
                                                    value_81 = _Cell("_events")
                                                    _roots.operands[-1].append(value_81)
                                                    value_82 = unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867(state)
                                                    _roots.operands[-1].append(value_82)
                                                    value_83 = _Cell(value_82)
                                                    _roots.operands[-1].append(value_83)
                                                    value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_80, value_81, value_83)
                                            value_77()
                                        else:
                                            def value_85():
                                                nonlocal local_t2p_l10543_199b3e4f10_64
                                                with _roots.heap.statement_context:
                                                    value_86 = local_t2p_l10542_4f9fbdf6bc_13.get()
                                                    _roots.operands[-1].append(value_86)
                                                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                                    _roots.operands[-1].append(value_87)
                                                    value_88 = _Cell(value_87)
                                                    _roots.operands[-1].append(value_88)
                                                    value_89 = local_t2p_l10541_1d4782743c_7.get()
                                                    _roots.operands[-1].append(value_89)
                                                    value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                                    _roots.operands[-1].append(value_90)
                                                    value_91 = _Cell(value_90)
                                                    _roots.operands[-1].append(value_91)
                                                    value_92 = _Cell(True)
                                                    _roots.operands[-1].append(value_92)
                                                    value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190(state, value_88, value_91, value_92)
                                            value_85()
                                else:
                                    pass
                    with _roots.heap.statement_context:
                        value_94 = local_t2p_l10539_27f4ec419a_1.get()
                        _roots.operands[-1].append(value_94)
                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                        _roots.operands[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _roots.operands[-1].append(value_96)
                        value_97 = local_t2p_l10538_633bee3e93_0.get()
                        _roots.operands[-1].append(value_97)
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97.get()
                        _roots.operands[-1].append(value_98)
                        value_99 = (value_98._fields[2].get() if value_98._addressed & (1 << 2) else value_98._fields[2])
                        _roots.operands[-1].append(value_99)
                        value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _roots.operands[-1].append(value_101)
                        value_102 = _Cell(False)
                        _roots.operands[-1].append(value_102)
                        value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_102)
                        _roots.operands[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_96, value_101, value_104)
                    try:
                        value_106 = local_t2p_l10539_27f4ec419a_1.get()
                        value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                        _roots.operands[0].append(value_107)
                        return value_107
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_108 = local_t2p_l10540_debc100ab3_2.get()
                _roots.operands[-1].append(value_108)
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108.get()
                _roots.operands[-1].append(value_109)
                value_110 = _roots.keep(len(value_109.cells))
                value_111 = int(value_110) & ((1 << 64) - 1)
                value_112 = float(value_111)
                value_113 = value_112 == 0.0
                if value_113:
                    with _roots.heap.statement_context:
                        value_114 = local_t2p_l10538_633bee3e93_0.get()
                        _roots.operands[-1].append(value_114)
                        if value_114 is None:
                            raise PortableFault(1, None)
                        value_115 = value_114.get()
                        _roots.operands[-1].append(value_115)
                        value_116 = (value_115._fields[9].get() if value_115._addressed & (1 << 9) else value_115._fields[9])
                        _roots.operands[-1].append(value_116)
                        value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                        _roots.operands[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _roots.operands[-1].append(value_118)
                        value_119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = local_t2p_l10542_4f9fbdf6bc_13.get()
                                value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                value_123 = _Cell(value_122)
                                value_124 = _Vector([value_123], 1)
                                local_t2p_l10544_16717df9ac_124 = _roots.bind(_Cell(value_124))
                            finally:
                                _roots.heap.poll()
                            value_126 = _roots.keep(local_t2p_l10544_16717df9ac_124)
                            value_127 = _roots.keep(value_126)
                        value_128 = _Cell(value_127)
                        _roots.operands[-1].append(value_128)
                        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_118, value_120, value_128)
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        value_131 = local_t2p_l10539_27f4ec419a_1.get()
                        _roots.operands[-1].append(value_131)
                        value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                        _roots.operands[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _roots.operands[-1].append(value_133)
                        def value_134(capture0):
                            def invoke(argument1):
                                return unit_e35610c692a1.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2(state, capture0, _Cell(argument1))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _storage._copy_37f69ecb266d05(value_135, True)
                                value_137 = _Cell(value_136)
                                return value_134(value_137)
                            return _Function(unit_e35610c692a1.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2, invoke, clone, state._function_code(unit_e35610c692a1.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2), (state, capture0,))
                        value_138 = _roots.keep(value_134(value_133))
                        value_139 = _Cell(value_138)
                        _roots.operands[-1].append(value_139)
                        value_140 = unit_60442216a399.fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96(state, value_130, value_139)
                    with _roots.heap.statement_context:
                        value_141 = local_t2p_l10539_27f4ec419a_1.get()
                        _roots.operands[-1].append(value_141)
                        value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                        _roots.operands[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _roots.operands[-1].append(value_143)
                        value_144 = _Cell("removeAllListeners")
                        _roots.operands[-1].append(value_144)
                        def value_145():
                            def invoke():
                                return unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d(state)
                            def clone():
                                return value_145()
                            return _Function(unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d, invoke, clone, state._function_code(unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d), (state, ))
                        value_146 = _roots.keep(value_145())
                        value_147 = _Cell(value_146)
                        _roots.operands[-1].append(value_147)
                        value_148 = _Cell("this.removeAllListeners")
                        _roots.operands[-1].append(value_148)
                        value_149 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_143, value_144, value_147, value_148)
                        _roots.operands[-1].append(value_149)
                    with _roots.heap.statement_context:
                        value_150 = local_t2p_l10539_27f4ec419a_1.get()
                        _roots.operands[-1].append(value_150)
                        value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                        _roots.operands[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _roots.operands[-1].append(value_152)
                        value_153 = _Cell("_events")
                        _roots.operands[-1].append(value_153)
                        value_154 = unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867(state)
                        _roots.operands[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_152, value_153, value_155)
                    with _roots.heap.statement_context:
                        value_157 = local_t2p_l10539_27f4ec419a_1.get()
                        _roots.operands[-1].append(value_157)
                        value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                        _roots.operands[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _roots.operands[-1].append(value_159)
                        value_160 = _Cell("_eventsCount")
                        _roots.operands[-1].append(value_160)
                        value_161 = _Cell(0.0)
                        _roots.operands[-1].append(value_161)
                        value_162 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_161)
                        _roots.operands[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _roots.operands[-1].append(value_163)
                        value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_159, value_160, value_163)
                    with _roots.heap.statement_context:
                        value_165 = local_t2p_l10539_27f4ec419a_1.get()
                        _roots.operands[-1].append(value_165)
                        value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                        _roots.operands[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _roots.operands[-1].append(value_167)
                        value_168 = local_t2p_l10538_633bee3e93_0.get()
                        _roots.operands[-1].append(value_168)
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168.get()
                        _roots.operands[-1].append(value_169)
                        value_170 = (value_169._fields[2].get() if value_169._addressed & (1 << 2) else value_169._fields[2])
                        _roots.operands[-1].append(value_170)
                        value_171 = _storage._copy_37f69ecb266d05(value_170, False)
                        _roots.operands[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _roots.operands[-1].append(value_172)
                        value_173 = _Cell(False)
                        _roots.operands[-1].append(value_173)
                        value_174 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_173)
                        _roots.operands[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        value_176 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_167, value_172, value_175)
                    try:
                        value_177 = local_t2p_l10539_27f4ec419a_1.get()
                        value_178 = _storage._copy_37f69ecb266d05(value_177, False)
                        _roots.operands[0].append(value_178)
                        return value_178
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_179 = local_t2p_l10542_4f9fbdf6bc_13.get()
                _roots.operands[-1].append(value_179)
                value_180 = _storage._copy_37f69ecb266d05(value_179, False)
                _roots.operands[-1].append(value_180)
                value_181 = _Cell(value_180)
                _roots.operands[-1].append(value_181)
                value_182 = local_t2p_l10541_1d4782743c_7.get()
                _roots.operands[-1].append(value_182)
                value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                _roots.operands[-1].append(value_183)
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                value_185 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_181, value_184)
                _roots.operands[-1].append(value_185)
                local_t2p_l10545_361f97eaa4_185 = _roots.bind(_Cell(value_185))
            with _roots.heap.statement_context:
                value_187 = local_t2p_l10545_361f97eaa4_185.get()
                _roots.operands[-1].append(value_187)
                value_188 = _storage._copy_37f69ecb266d05(value_187, False)
                _roots.operands[-1].append(value_188)
                value_189 = _Cell(value_188)
                _roots.operands[-1].append(value_189)
                value_190 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_189)
                value_191 = value_190 == "function"
                if value_191:
                    with _roots.heap.statement_context:
                        value_192 = local_t2p_l10539_27f4ec419a_1.get()
                        _roots.operands[-1].append(value_192)
                        value_193 = _storage._copy_37f69ecb266d05(value_192, False)
                        _roots.operands[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _roots.operands[-1].append(value_194)
                        value_195 = _Cell("removeListener")
                        _roots.operands[-1].append(value_195)
                        value_196 = local_t2p_l10541_1d4782743c_7.get()
                        _roots.operands[-1].append(value_196)
                        value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                        _roots.operands[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _roots.operands[-1].append(value_198)
                        value_199 = local_t2p_l10545_361f97eaa4_185.get()
                        _roots.operands[-1].append(value_199)
                        value_200 = _storage._copy_37f69ecb266d05(value_199, False)
                        _roots.operands[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _roots.operands[-1].append(value_201)
                        def value_202(capture0, capture1):
                            def invoke():
                                return unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_d49644693e(state, capture0, capture1)
                            def clone():
                                value_203 = capture0.get()
                                value_204 = _storage._copy_37f69ecb266d05(value_203, True)
                                value_205 = _Cell(value_204)
                                value_206 = capture1.get()
                                value_207 = _storage._copy_37f69ecb266d05(value_206, True)
                                value_208 = _Cell(value_207)
                                return value_202(value_205, value_208)
                            return _Function(unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_d49644693e, invoke, clone, state._function_code(unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_d49644693e), (state, capture0, capture1,))
                        value_209 = _roots.keep(value_202(value_198, value_201))
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        value_211 = _Cell("this.removeListener")
                        _roots.operands[-1].append(value_211)
                        value_212 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_194, value_195, value_210, value_211)
                        _roots.operands[-1].append(value_212)
                else:
                    with _roots.heap.statement_context:
                        value_213 = local_t2p_l10545_361f97eaa4_185.get()
                        _roots.operands[-1].append(value_213)
                        value_214 = _storage._read_tag_37f69ecb266d05(value_213, _roots.operands[-1])
                        value_215 = value_214 != 0
                        if value_215:
                            with _roots.heap.statement_context:
                                with _roots.heap.statement_context:
                                    value_216 = local_t2p_l10545_361f97eaa4_185.get()
                                    _roots.operands[-1].append(value_216)
                                    value_217 = _storage._copy_37f69ecb266d05(value_216, False)
                                    _roots.operands[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _roots.operands[-1].append(value_218)
                                    value_219 = _Cell("length")
                                    _roots.operands[-1].append(value_219)
                                    value_220 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_218, value_219)
                                    _roots.operands[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _roots.operands[-1].append(value_221)
                                    value_222 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_221)
                                    value_223 = value_222 - 1.0
                                    local_t2p_l10546_0066565ff4_223 = value_223
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_225 = local_t2p_l10546_0066565ff4_223
                                            value_226 = value_225 >= 0.0
                                            value_227 = value_226
                                        finally:
                                            _roots.heap.poll()
                                        if not value_227:
                                            break
                                        try:
                                            def value_228():
                                                nonlocal local_t2p_l10546_0066565ff4_223
                                                try:
                                                    value_229 = local_t2p_l10546_0066565ff4_223
                                                    local_t2p_l10547_0f1a8aea13_229 = value_229
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_231 = local_t2p_l10539_27f4ec419a_1.get()
                                                    _roots.operands[-1].append(value_231)
                                                    value_232 = _storage._copy_37f69ecb266d05(value_231, False)
                                                    _roots.operands[-1].append(value_232)
                                                    value_233 = _Cell(value_232)
                                                    _roots.operands[-1].append(value_233)
                                                    value_234 = _Cell("removeListener")
                                                    _roots.operands[-1].append(value_234)
                                                    value_235 = local_t2p_l10541_1d4782743c_7.get()
                                                    _roots.operands[-1].append(value_235)
                                                    value_236 = _storage._copy_37f69ecb266d05(value_235, False)
                                                    _roots.operands[-1].append(value_236)
                                                    value_237 = _Cell(value_236)
                                                    _roots.operands[-1].append(value_237)
                                                    value_238 = local_t2p_l10545_361f97eaa4_185.get()
                                                    _roots.operands[-1].append(value_238)
                                                    value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                                                    _roots.operands[-1].append(value_239)
                                                    value_240 = _Cell(value_239)
                                                    _roots.operands[-1].append(value_240)
                                                    value_241 = local_t2p_l10547_0f1a8aea13_229
                                                    value_242 = _Cell(value_241)
                                                    _roots.operands[-1].append(value_242)
                                                    def value_243(capture0, capture1, capture2):
                                                        def invoke():
                                                            return unit_89f6078fa493.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4(state, capture0, capture1, capture2)
                                                        def clone():
                                                            value_244 = capture0.get()
                                                            value_245 = _storage._copy_37f69ecb266d05(value_244, True)
                                                            value_246 = _Cell(value_245)
                                                            value_247 = capture1.get()
                                                            value_248 = _storage._copy_37f69ecb266d05(value_247, True)
                                                            value_249 = _Cell(value_248)
                                                            value_250 = capture2.get()
                                                            value_251 = _Cell(value_250)
                                                            return value_243(value_246, value_249, value_251)
                                                        return _Function(unit_89f6078fa493.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4, invoke, clone, state._function_code(unit_89f6078fa493.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4), (state, capture0, capture1, capture2,))
                                                    value_252 = _roots.keep(value_243(value_237, value_240, value_242))
                                                    value_253 = _Cell(value_252)
                                                    _roots.operands[-1].append(value_253)
                                                    value_254 = _Cell("this.removeListener")
                                                    _roots.operands[-1].append(value_254)
                                                    value_255 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_233, value_234, value_253, value_254)
                                                    _roots.operands[-1].append(value_255)
                                            value_228()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_256():
                                                nonlocal local_t2p_l10546_0066565ff4_223
                                                try:
                                                    value_257 = local_t2p_l10546_0066565ff4_223
                                                    value_258 = value_257 - 1.0
                                                    local_t2p_l10546_0066565ff4_223 = value_258
                                                finally:
                                                    _roots.heap.poll()
                                            value_256()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
            try:
                value_259 = local_t2p_l10539_27f4ec419a_1.get()
                value_260 = _storage._copy_37f69ecb266d05(value_259, False)
                _roots.operands[0].append(value_260)
                return value_260
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_10_7827899d2b(state):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_10_7827899d2b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l10637_ac79abfdda_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l10637_ac79abfdda_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value
