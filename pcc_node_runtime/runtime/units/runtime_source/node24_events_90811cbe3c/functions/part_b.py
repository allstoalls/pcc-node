# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867 = False
def fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867(state):
    "Generated function: fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867"
    global _linked_fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867 = True
    with state._heap.frame(state, ()) as _roots:
        try:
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
                _roots.operands[0].append(value_7)
                return value_7
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_remove_8776____c2f81fec79 = False
def fn_t2p_rt_node24_events_ts_remove_8776____c2f81fec79(state, local_t2p_l10528_b23c3bc63f_0, local_t2p_l10529_812567f7c5_1, local_t2p_l10530_ce8b7464ae_2, local_t2p_l10531_cf2152e685_3):
    "Generated function: fn_t2p_rt_node24_events_ts_remove_8776____c2f81fec79"
    global _linked_fn_t2p_rt_node24_events_ts_remove_8776____c2f81fec79, unit_232313f05355, unit_37fa0439de43, unit_3f738d404a83, unit_51fda80c043a, unit_7b3fe7ddb961, unit_89f6078fa493, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_af82285761c5, unit_c8d80d90f60d, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f7fb2c430173
    if not _linked_fn_t2p_rt_node24_events_ts_remove_8776____c2f81fec79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_37fa0439de43
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_f as unit_89f6078fa493
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_1 as unit_af82285761c5
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_c as unit_c8d80d90f60d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_6 as unit_f7fb2c430173
        _linked_fn_t2p_rt_node24_events_ts_remove_8776____c2f81fec79 = True
    with state._heap.frame(state, (local_t2p_l10528_b23c3bc63f_0, local_t2p_l10529_812567f7c5_1, local_t2p_l10530_ce8b7464ae_2, local_t2p_l10531_cf2152e685_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10531_cf2152e685_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_af82285761c5.fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a(state, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l10529_812567f7c5_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("_events")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l10532_0feb68b0b5_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l10532_0feb68b0b5_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 0
                if value_17:
                    try:
                        value_18 = local_t2p_l10529_812567f7c5_1.get()
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[0].append(value_19)
                        return value_19
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l10532_0feb68b0b5_13.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l10530_ce8b7464ae_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_22, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l10533_ccf4e36d76_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                value_28 = local_t2p_l10533_ccf4e36d76_26.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 0
                if value_30:
                    try:
                        value_31 = local_t2p_l10529_812567f7c5_1.get()
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _roots.operands[0].append(value_32)
                        return value_32
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_33 = local_t2p_l10533_ccf4e36d76_26.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l10531_cf2152e685_3.get()
                _roots.operands[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_35, value_38)
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l10533_ccf4e36d76_26.get()
                    _roots.operands[-1].append(value_41)
                    value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                    _roots.operands[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _roots.operands[-1].append(value_43)
                    value_44 = _Cell("listener")
                    _roots.operands[-1].append(value_44)
                    value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_43, value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = local_t2p_l10531_cf2152e685_3.get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                    _roots.operands[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_46, value_49)
                    value_40 = value_50
                if value_40:
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l10529_812567f7c5_1.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell("_eventsCount")
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l10529_812567f7c5_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell("_eventsCount")
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_57, value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_60)
                        value_62 = value_61 - 1.0
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_53, value_54, value_65)
                    with _roots.heap.statement_context:
                        value_67 = local_t2p_l10529_812567f7c5_1.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l10528_b23c3bc63f_0.get()
                        _roots.operands[-1].append(value_70)
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                        _roots.operands[-1].append(value_72)
                        value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_69, value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_76)
                        if value_77:
                            with _roots.heap.statement_context:
                                value_78 = local_t2p_l10532_0feb68b0b5_13.get()
                                _roots.operands[-1].append(value_78)
                                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                _roots.operands[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _roots.operands[-1].append(value_80)
                                value_81 = local_t2p_l10530_ce8b7464ae_2.get()
                                _roots.operands[-1].append(value_81)
                                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                _roots.operands[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _roots.operands[-1].append(value_83)
                                value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _roots.operands[-1].append(value_85)
                                value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_80, value_83, value_85)
                        else:
                            with _roots.heap.statement_context:
                                value_87 = local_t2p_l10529_812567f7c5_1.get()
                                _roots.operands[-1].append(value_87)
                                value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                                _roots.operands[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _roots.operands[-1].append(value_89)
                                value_90 = _Cell("_eventsCount")
                                _roots.operands[-1].append(value_90)
                                value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_89, value_90)
                                _roots.operands[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _roots.operands[-1].append(value_92)
                                value_93 = _Cell(0.0)
                                _roots.operands[-1].append(value_93)
                                value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_93)
                                _roots.operands[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _roots.operands[-1].append(value_95)
                                value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_92, value_95)
                                if value_96:
                                    with _roots.heap.statement_context:
                                        value_97 = local_t2p_l10529_812567f7c5_1.get()
                                        _roots.operands[-1].append(value_97)
                                        value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                        _roots.operands[-1].append(value_98)
                                        value_99 = _Cell(value_98)
                                        _roots.operands[-1].append(value_99)
                                        value_100 = _Cell("_events")
                                        _roots.operands[-1].append(value_100)
                                        value_101 = fn_t2p_rt_node24_events_ts_object_1347____1ad0b10867(state)
                                        _roots.operands[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _roots.operands[-1].append(value_102)
                                        value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_99, value_100, value_102)
                                else:
                                    with _roots.heap.statement_context:
                                        value_104 = local_t2p_l10532_0feb68b0b5_13.get()
                                        _roots.operands[-1].append(value_104)
                                        value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                                        _roots.operands[-1].append(value_105)
                                        value_106 = _Cell(value_105)
                                        _roots.operands[-1].append(value_106)
                                        value_107 = local_t2p_l10530_ce8b7464ae_2.get()
                                        _roots.operands[-1].append(value_107)
                                        value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                        _roots.operands[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _roots.operands[-1].append(value_109)
                                        value_110 = _Cell(True)
                                        _roots.operands[-1].append(value_110)
                                        value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190(state, value_106, value_109, value_110)
                    with _roots.heap.statement_context:
                        value_112 = local_t2p_l10532_0feb68b0b5_13.get()
                        _roots.operands[-1].append(value_112)
                        value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                        _roots.operands[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = _Cell("removeListener")
                        _roots.operands[-1].append(value_115)
                        value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_114, value_115)
                        _roots.operands[-1].append(value_116)
                        value_117 = value_116.tag
                        value_118 = value_117 != 0
                        if value_118:
                            with _roots.heap.statement_context:
                                value_119 = local_t2p_l10529_812567f7c5_1.get()
                                _roots.operands[-1].append(value_119)
                                value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                                _roots.operands[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _roots.operands[-1].append(value_121)
                                value_122 = _Cell("emit")
                                _roots.operands[-1].append(value_122)
                                value_123 = local_t2p_l10530_ce8b7464ae_2.get()
                                _roots.operands[-1].append(value_123)
                                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                                _roots.operands[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _roots.operands[-1].append(value_125)
                                value_126 = local_t2p_l10531_cf2152e685_3.get()
                                _roots.operands[-1].append(value_126)
                                value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                _roots.operands[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _roots.operands[-1].append(value_128)
                                value_129 = _roots.keep(local_t2p_l10533_ccf4e36d76_26)
                                value_130 = _Cell(value_129)
                                _roots.operands[-1].append(value_130)
                                def value_131(capture0, capture1, capture2):
                                    def invoke():
                                        return unit_37fa0439de43.fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb(state, capture0, capture1, capture2)
                                    def clone():
                                        value_132 = capture0.get()
                                        value_133 = _storage._copy_37f69ecb266d05(value_132, True)
                                        value_134 = _Cell(value_133)
                                        value_135 = capture1.get()
                                        value_136 = _storage._copy_37f69ecb266d05(value_135, True)
                                        value_137 = _Cell(value_136)
                                        value_138 = capture2.get()
                                        value_139 = _Cell(value_138)
                                        return value_131(value_134, value_137, value_139)
                                    return _Function(unit_37fa0439de43.fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb, invoke, clone, state._function_code(unit_37fa0439de43.fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb), (state, capture0, capture1, capture2,))
                                value_140 = _roots.keep(value_131(value_125, value_128, value_130))
                                value_141 = _Cell(value_140)
                                _roots.operands[-1].append(value_141)
                                value_142 = _Cell("this.emit")
                                _roots.operands[-1].append(value_142)
                                value_143 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_121, value_122, value_141, value_142)
                                _roots.operands[-1].append(value_143)
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_144 = local_t2p_l10533_ccf4e36d76_26.get()
                        _roots.operands[-1].append(value_144)
                        value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                        _roots.operands[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _roots.operands[-1].append(value_146)
                        value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_146)
                        value_148 = value_147 != "function"
                        if value_148:
                            with _roots.heap.statement_context:
                                value_149 = local_t2p_l10528_b23c3bc63f_0.get()
                                _roots.operands[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _roots.operands[-1].append(value_150)
                                value_151 = local_t2p_l10532_0feb68b0b5_13.get()
                                _roots.operands[-1].append(value_151)
                                value_152 = _storage._copy_37f69ecb266d05(value_151, False)
                                _roots.operands[-1].append(value_152)
                                value_153 = _Cell(value_152)
                                _roots.operands[-1].append(value_153)
                                value_154 = local_t2p_l10530_ce8b7464ae_2.get()
                                _roots.operands[-1].append(value_154)
                                value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                                _roots.operands[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _roots.operands[-1].append(value_156)
                                value_157 = local_t2p_l10533_ccf4e36d76_26.get()
                                _roots.operands[-1].append(value_157)
                                value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                _roots.operands[-1].append(value_158)
                                value_159 = _Cell(value_158)
                                _roots.operands[-1].append(value_159)
                                value_160 = unit_89f6078fa493.fn_t2p_rt_node24_events_ts_mutable_4474____a71e296e1a(state, value_150, value_153, value_156, value_159)
                                _roots.operands[-1].append(value_160)
                                local_t2p_l10533_ccf4e36d76_26.value = _storage._store_37f69ecb266d05(local_t2p_l10533_ccf4e36d76_26.value, value_160)
                            try:
                                value_161 = -(1.0)
                                local_t2p_l10534_63379f1444_161 = value_161
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                with _roots.heap.statement_context:
                                    value_163 = local_t2p_l10533_ccf4e36d76_26.get()
                                    _roots.operands[-1].append(value_163)
                                    value_164 = _storage._copy_37f69ecb266d05(value_163, False)
                                    _roots.operands[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _roots.operands[-1].append(value_165)
                                    value_166 = _Cell("length")
                                    _roots.operands[-1].append(value_166)
                                    value_167 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_165, value_166)
                                    _roots.operands[-1].append(value_167)
                                    value_168 = _Cell(value_167)
                                    _roots.operands[-1].append(value_168)
                                    value_169 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_168)
                                    value_170 = value_169 - 1.0
                                    local_t2p_l10535_b67ffffe53_170 = value_170
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_172 = local_t2p_l10535_b67ffffe53_170
                                            value_173 = value_172 >= 0.0
                                            value_174 = value_173
                                        finally:
                                            _roots.heap.poll()
                                        if not value_174:
                                            break
                                        try:
                                            def value_175():
                                                nonlocal local_t2p_l10534_63379f1444_161, local_t2p_l10535_b67ffffe53_170
                                                with _roots.heap.statement_context:
                                                    value_176 = local_t2p_l10533_ccf4e36d76_26.get()
                                                    _roots.operands[-1].append(value_176)
                                                    value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                                                    _roots.operands[-1].append(value_177)
                                                    value_178 = _Cell(value_177)
                                                    _roots.operands[-1].append(value_178)
                                                    value_179 = local_t2p_l10535_b67ffffe53_170
                                                    value_180 = _Cell(value_179)
                                                    _roots.operands[-1].append(value_180)
                                                    value_181 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_178, value_180)
                                                    _roots.operands[-1].append(value_181)
                                                    value_182 = _Cell(value_181)
                                                    _roots.operands[-1].append(value_182)
                                                    value_183 = local_t2p_l10531_cf2152e685_3.get()
                                                    _roots.operands[-1].append(value_183)
                                                    value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                                                    _roots.operands[-1].append(value_184)
                                                    value_185 = _Cell(value_184)
                                                    _roots.operands[-1].append(value_185)
                                                    value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_182, value_185)
                                                    value_187 = value_186
                                                    if not value_186:
                                                        value_188 = local_t2p_l10533_ccf4e36d76_26.get()
                                                        _roots.operands[-1].append(value_188)
                                                        value_189 = _storage._copy_37f69ecb266d05(value_188, False)
                                                        _roots.operands[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _roots.operands[-1].append(value_190)
                                                        value_191 = local_t2p_l10535_b67ffffe53_170
                                                        value_192 = _Cell(value_191)
                                                        _roots.operands[-1].append(value_192)
                                                        value_193 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_190, value_192)
                                                        _roots.operands[-1].append(value_193)
                                                        value_194 = _Cell(value_193)
                                                        _roots.operands[-1].append(value_194)
                                                        value_195 = _Cell("listener")
                                                        _roots.operands[-1].append(value_195)
                                                        value_196 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_194, value_195)
                                                        _roots.operands[-1].append(value_196)
                                                        value_197 = _Cell(value_196)
                                                        _roots.operands[-1].append(value_197)
                                                        value_198 = local_t2p_l10531_cf2152e685_3.get()
                                                        _roots.operands[-1].append(value_198)
                                                        value_199 = _storage._copy_37f69ecb266d05(value_198, False)
                                                        _roots.operands[-1].append(value_199)
                                                        value_200 = _Cell(value_199)
                                                        _roots.operands[-1].append(value_200)
                                                        value_201 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_197, value_200)
                                                        value_187 = value_201
                                                    if value_187:
                                                        try:
                                                            value_202 = local_t2p_l10535_b67ffffe53_170
                                                            local_t2p_l10534_63379f1444_161 = value_202
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_175()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_203():
                                                nonlocal local_t2p_l10534_63379f1444_161, local_t2p_l10535_b67ffffe53_170
                                                try:
                                                    value_204 = local_t2p_l10535_b67ffffe53_170
                                                    value_205 = value_204 - 1.0
                                                    local_t2p_l10535_b67ffffe53_170 = value_205
                                                finally:
                                                    _roots.heap.poll()
                                            value_203()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_206 = local_t2p_l10534_63379f1444_161
                                value_207 = value_206 < 0.0
                                if value_207:
                                    try:
                                        value_208 = local_t2p_l10529_812567f7c5_1.get()
                                        value_209 = _storage._copy_37f69ecb266d05(value_208, False)
                                        _roots.operands[0].append(value_209)
                                        return value_209
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_210 = local_t2p_l10534_63379f1444_161
                                value_211 = value_210 == 0.0
                                if value_211:
                                    with _roots.heap.statement_context:
                                        value_212 = local_t2p_l10533_ccf4e36d76_26.get()
                                        _roots.operands[-1].append(value_212)
                                        value_213 = _storage._copy_37f69ecb266d05(value_212, False)
                                        _roots.operands[-1].append(value_213)
                                        value_214 = _Cell(value_213)
                                        _roots.operands[-1].append(value_214)
                                        value_215 = _Cell("shift")
                                        _roots.operands[-1].append(value_215)
                                        def value_216():
                                            def invoke():
                                                return unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_t2p_static_fn_99_916a074ece(state)
                                            def clone():
                                                return value_216()
                                            return _Function(unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_t2p_static_fn_99_916a074ece, invoke, clone, state._function_code(unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_t2p_static_fn_99_916a074ece), (state, ))
                                        value_217 = _roots.keep(value_216())
                                        value_218 = _Cell(value_217)
                                        _roots.operands[-1].append(value_218)
                                        value_219 = _Cell("list.shift")
                                        _roots.operands[-1].append(value_219)
                                        value_220 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_214, value_215, value_218, value_219)
                                        _roots.operands[-1].append(value_220)
                                else:
                                    with _roots.heap.statement_context:
                                        def value_221():
                                            nonlocal local_t2p_l10534_63379f1444_161
                                            try:
                                                value_222 = local_t2p_l10534_63379f1444_161
                                                local_t2p_l10536_25829fea96_222 = value_222
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_224 = local_t2p_l10536_25829fea96_222
                                                        value_225 = value_224 + 1.0
                                                        value_226 = _Cell(value_225)
                                                        _roots.operands[-1].append(value_226)
                                                        value_227 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_226)
                                                        _roots.operands[-1].append(value_227)
                                                        value_228 = _Cell(value_227)
                                                        _roots.operands[-1].append(value_228)
                                                        value_229 = local_t2p_l10533_ccf4e36d76_26.get()
                                                        _roots.operands[-1].append(value_229)
                                                        value_230 = _storage._copy_37f69ecb266d05(value_229, False)
                                                        _roots.operands[-1].append(value_230)
                                                        value_231 = _Cell(value_230)
                                                        _roots.operands[-1].append(value_231)
                                                        value_232 = _Cell("length")
                                                        _roots.operands[-1].append(value_232)
                                                        value_233 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_231, value_232)
                                                        _roots.operands[-1].append(value_233)
                                                        value_234 = _Cell(value_233)
                                                        _roots.operands[-1].append(value_234)
                                                        value_235 = _Cell("Lt")
                                                        _roots.operands[-1].append(value_235)
                                                        value_236 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_228, value_234, value_235)
                                                        value_237 = value_236
                                                    if not value_237:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_238 = local_t2p_l10533_ccf4e36d76_26.get()
                                                            _roots.operands[-1].append(value_238)
                                                            value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                                                            _roots.operands[-1].append(value_239)
                                                            value_240 = _Cell(value_239)
                                                            _roots.operands[-1].append(value_240)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_241 = local_t2p_l10536_25829fea96_222
                                                                    local_t2p_l10537_bfd0bb5d55_241 = value_241
                                                                finally:
                                                                    _roots.heap.poll()
                                                                value_243 = local_t2p_l10537_bfd0bb5d55_241
                                                                value_244 = value_243 == 0.0
                                                                if value_244:
                                                                    value_245 = "0"
                                                                else:
                                                                    value_246 = local_t2p_l10537_bfd0bb5d55_241
                                                                    value_247 = _roots.keep(_t2p_float_text(value_246, 64, "Decimal"))
                                                                    value_245 = value_247
                                                                value_248 = _roots.keep(value_245)
                                                            value_249 = "" + value_248
                                                            value_250 = _Cell(value_249)
                                                            _roots.operands[-1].append(value_250)
                                                            value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_250)
                                                            _roots.operands[-1].append(value_251)
                                                            value_252 = _Cell(value_251)
                                                            _roots.operands[-1].append(value_252)
                                                            value_253 = local_t2p_l10533_ccf4e36d76_26.get()
                                                            _roots.operands[-1].append(value_253)
                                                            value_254 = _storage._copy_37f69ecb266d05(value_253, False)
                                                            _roots.operands[-1].append(value_254)
                                                            value_255 = _Cell(value_254)
                                                            _roots.operands[-1].append(value_255)
                                                            value_256 = local_t2p_l10536_25829fea96_222
                                                            value_257 = value_256 + 1.0
                                                            value_258 = _Cell(value_257)
                                                            _roots.operands[-1].append(value_258)
                                                            value_259 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_255, value_258)
                                                            _roots.operands[-1].append(value_259)
                                                            value_260 = _Cell(value_259)
                                                            _roots.operands[-1].append(value_260)
                                                            value_261 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_240, value_252, value_260)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_262 = local_t2p_l10536_25829fea96_222
                                                            value_263 = value_262 + 1.0
                                                            local_t2p_l10536_25829fea96_222 = value_263
                                                        finally:
                                                            _roots.heap.poll()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_221()
                                    with _roots.heap.statement_context:
                                        value_264 = local_t2p_l10533_ccf4e36d76_26.get()
                                        _roots.operands[-1].append(value_264)
                                        value_265 = _storage._copy_37f69ecb266d05(value_264, False)
                                        _roots.operands[-1].append(value_265)
                                        value_266 = _Cell(value_265)
                                        _roots.operands[-1].append(value_266)
                                        value_267 = _Cell("pop")
                                        _roots.operands[-1].append(value_267)
                                        def value_268():
                                            def invoke():
                                                return unit_c8d80d90f60d.fn_t2p_rt_node24_events_ts_t2p_static_fn_10_7827899d2b(state)
                                            def clone():
                                                return value_268()
                                            return _Function(unit_c8d80d90f60d.fn_t2p_rt_node24_events_ts_t2p_static_fn_10_7827899d2b, invoke, clone, state._function_code(unit_c8d80d90f60d.fn_t2p_rt_node24_events_ts_t2p_static_fn_10_7827899d2b), (state, ))
                                        value_269 = _roots.keep(value_268())
                                        value_270 = _Cell(value_269)
                                        _roots.operands[-1].append(value_270)
                                        value_271 = _Cell("list.pop")
                                        _roots.operands[-1].append(value_271)
                                        value_272 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_266, value_267, value_270, value_271)
                                        _roots.operands[-1].append(value_272)
                            with _roots.heap.statement_context:
                                value_273 = local_t2p_l10533_ccf4e36d76_26.get()
                                _roots.operands[-1].append(value_273)
                                value_274 = _storage._copy_37f69ecb266d05(value_273, False)
                                _roots.operands[-1].append(value_274)
                                value_275 = _Cell(value_274)
                                _roots.operands[-1].append(value_275)
                                value_276 = _Cell("length")
                                _roots.operands[-1].append(value_276)
                                value_277 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_275, value_276)
                                _roots.operands[-1].append(value_277)
                                value_278 = _Cell(value_277)
                                _roots.operands[-1].append(value_278)
                                value_279 = _Cell(1.0)
                                _roots.operands[-1].append(value_279)
                                value_280 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_279)
                                _roots.operands[-1].append(value_280)
                                value_281 = _Cell(value_280)
                                _roots.operands[-1].append(value_281)
                                value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_278, value_281)
                                if value_282:
                                    with _roots.heap.statement_context:
                                        value_283 = local_t2p_l10532_0feb68b0b5_13.get()
                                        _roots.operands[-1].append(value_283)
                                        value_284 = _storage._copy_37f69ecb266d05(value_283, False)
                                        _roots.operands[-1].append(value_284)
                                        value_285 = _Cell(value_284)
                                        _roots.operands[-1].append(value_285)
                                        value_286 = local_t2p_l10530_ce8b7464ae_2.get()
                                        _roots.operands[-1].append(value_286)
                                        value_287 = _storage._copy_37f69ecb266d05(value_286, False)
                                        _roots.operands[-1].append(value_287)
                                        value_288 = _Cell(value_287)
                                        _roots.operands[-1].append(value_288)
                                        value_289 = local_t2p_l10533_ccf4e36d76_26.get()
                                        _roots.operands[-1].append(value_289)
                                        value_290 = _storage._copy_37f69ecb266d05(value_289, False)
                                        _roots.operands[-1].append(value_290)
                                        value_291 = _Cell(value_290)
                                        _roots.operands[-1].append(value_291)
                                        value_292 = _Cell(0.0)
                                        _roots.operands[-1].append(value_292)
                                        value_293 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_291, value_292)
                                        _roots.operands[-1].append(value_293)
                                        value_294 = _Cell(value_293)
                                        _roots.operands[-1].append(value_294)
                                        value_295 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_285, value_288, value_294)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_296 = local_t2p_l10532_0feb68b0b5_13.get()
                                _roots.operands[-1].append(value_296)
                                value_297 = _storage._copy_37f69ecb266d05(value_296, False)
                                _roots.operands[-1].append(value_297)
                                value_298 = _Cell(value_297)
                                _roots.operands[-1].append(value_298)
                                value_299 = _Cell("removeListener")
                                _roots.operands[-1].append(value_299)
                                value_300 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_298, value_299)
                                _roots.operands[-1].append(value_300)
                                value_301 = value_300.tag
                                value_302 = value_301 != 0
                                if value_302:
                                    with _roots.heap.statement_context:
                                        value_303 = local_t2p_l10529_812567f7c5_1.get()
                                        _roots.operands[-1].append(value_303)
                                        value_304 = _storage._copy_37f69ecb266d05(value_303, False)
                                        _roots.operands[-1].append(value_304)
                                        value_305 = _Cell(value_304)
                                        _roots.operands[-1].append(value_305)
                                        value_306 = _Cell("emit")
                                        _roots.operands[-1].append(value_306)
                                        value_307 = local_t2p_l10530_ce8b7464ae_2.get()
                                        _roots.operands[-1].append(value_307)
                                        value_308 = _storage._copy_37f69ecb266d05(value_307, False)
                                        _roots.operands[-1].append(value_308)
                                        value_309 = _Cell(value_308)
                                        _roots.operands[-1].append(value_309)
                                        value_310 = local_t2p_l10531_cf2152e685_3.get()
                                        _roots.operands[-1].append(value_310)
                                        value_311 = _storage._copy_37f69ecb266d05(value_310, False)
                                        _roots.operands[-1].append(value_311)
                                        value_312 = _Cell(value_311)
                                        _roots.operands[-1].append(value_312)
                                        def value_313(capture0, capture1):
                                            def invoke():
                                                return unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa(state, capture0, capture1)
                                            def clone():
                                                value_314 = capture0.get()
                                                value_315 = _storage._copy_37f69ecb266d05(value_314, True)
                                                value_316 = _Cell(value_315)
                                                value_317 = capture1.get()
                                                value_318 = _storage._copy_37f69ecb266d05(value_317, True)
                                                value_319 = _Cell(value_318)
                                                return value_313(value_316, value_319)
                                            return _Function(unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa, invoke, clone, state._function_code(unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_t2p_static_fn_10_9932d714fa), (state, capture0, capture1,))
                                        value_320 = _roots.keep(value_313(value_309, value_312))
                                        value_321 = _Cell(value_320)
                                        _roots.operands[-1].append(value_321)
                                        value_322 = _Cell("this.emit")
                                        _roots.operands[-1].append(value_322)
                                        value_323 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_305, value_306, value_321, value_322)
                                        _roots.operands[-1].append(value_323)
                                else:
                                    pass
                        else:
                            pass
            try:
                value_324 = local_t2p_l10529_812567f7c5_1.get()
                value_325 = _storage._copy_37f69ecb266d05(value_324, False)
                _roots.operands[0].append(value_325)
                return value_325
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_78_9838886cc2(state, local_t2p_l10622_1e17c3c2a5_0, local_t2p_l10623_de7c4317d7_1) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_78_9838886cc2"
    with state._heap.frame(state, (local_t2p_l10622_1e17c3c2a5_0, local_t2p_l10623_de7c4317d7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10622_1e17c3c2a5_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10623_de7c4317d7_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _roots.keep(value_4.capacity)
                try:
                    value_4.cells.append(_Cell(value_6))
                    value_8 = _roots.keep(len(value_4.cells))
                    value_4.capacity = value_7 if value_8 <= value_7 else max(value_8, max(1, value_7 * 2))
                    if value_4.capacity != value_7:
                        value_4.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value
