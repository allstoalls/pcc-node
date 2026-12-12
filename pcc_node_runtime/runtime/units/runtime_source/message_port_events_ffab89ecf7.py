# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_message_port_events_ts_jsPortEven_33abd1060a = False
def fn_t2p_rt_message_port_events_ts_jsPortEven_33abd1060a(state, local_t2p_l14443_1bea7bddd7_0, local_t2p_l14444_fed0290c3f_1):
    "Generated function: fn_t2p_rt_message_port_events_ts_jsPortEven_33abd1060a"
    global _linked_fn_t2p_rt_message_port_events_ts_jsPortEven_33abd1060a, unit_5b21311afb88, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_message_port_events_ts_jsPortEven_33abd1060a:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_message_port_events_ts_jsPortEven_33abd1060a = True
    with state._heap.frame(state, (local_t2p_l14443_1bea7bddd7_0, local_t2p_l14444_fed0290c3f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14444_fed0290c3f_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l14445_1ffdd62aec_6 = _roots.bind(_Cell(value_6))
            try:
                value_8 = local_t2p_l14445_1ffdd62aec_6.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                local_t2p_l14446_42fe4eb1c0_10 = _roots.bind(_Cell(value_10))
            finally:
                _roots.heap.poll()
            try:
                value_12 = local_t2p_l14445_1ffdd62aec_6.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[7].get() if value_13._addressed & (1 << 7) else value_13._fields[7])
                local_t2p_l14447_f195007c5f_14 = _roots.bind(_Cell(value_14))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_16 = local_t2p_l14443_1bea7bddd7_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                local_t2p_l14448_5de72f2317_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l14443_1bea7bddd7_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                def value_25(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669(state, capture0, _Cell(argument1))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        return value_25(value_27)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669), (state, capture0,))
                value_28 = _roots.keep(value_25(value_24))
                local_t2p_l14449_1e567dc20d_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = local_t2p_l14445_1ffdd62aec_6.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("newListener")
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("")
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(1.0)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l14445_1ffdd62aec_6.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l14448_5de72f2317_21.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                def value_39(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture1.get()
                        value_43 = value_42.clone() if value_42 is not None else None
                        value_44 = _Cell(value_43)
                        return value_39(value_41, value_44)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752), (state, capture0, capture1,))
                value_45 = _roots.keep(value_39(value_36, value_38))
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_33, value_34, value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(False)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(True)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(False)
                _roots.operands[-1].append(value_53)
                value_54 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad(state, value_31, value_32, value_48, value_49, value_50, value_51, value_52, value_53)
            with _roots.heap.statement_context:
                value_55 = local_t2p_l14445_1ffdd62aec_6.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("removeListener")
                _roots.operands[-1].append(value_57)
                value_58 = _Cell("")
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(1.0)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l14445_1ffdd62aec_6.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l14449_1e567dc20d_28.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                def value_64(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_65 = capture0.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture1.get()
                        value_68 = value_67.clone() if value_67 is not None else None
                        value_69 = _Cell(value_68)
                        return value_64(value_66, value_69)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2), (state, capture0, capture1,))
                value_70 = _roots.keep(value_64(value_61, value_63))
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_58, value_59, value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(False)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(False)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(False)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(True)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(False)
                _roots.operands[-1].append(value_78)
                value_79 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_jsNodeAdd_10315____a479b9e9ad(state, value_56, value_57, value_73, value_74, value_75, value_76, value_77, value_78)
            with _roots.heap.statement_context:
                value_80 = _roots.keep(None)
                try:
                    value_82 = local_t2p_l14445_1ffdd62aec_6.get()
                    _roots.operands[-1].append(value_82)
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    _roots.operands[-1].append(value_83)
                    value_81 = value_83
                except PortableFault as value_84:
                    value_80 = value_84
                    value_81 = None
                value_85 = local_t2p_l14446_42fe4eb1c0_10.get()
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = local_t2p_l14448_5de72f2317_21.get()
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                def value_89(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5, argument6, argument7, argument8):
                        return fn_t2p_rt_message_port_events_ts_t2p_static_7744249692(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_90 = capture0.get()
                        value_91 = value_90.clone() if value_90 is not None else None
                        value_92 = _Cell(value_91)
                        value_93 = capture1.get()
                        value_94 = value_93.clone() if value_93 is not None else None
                        value_95 = _Cell(value_94)
                        return value_89(value_92, value_95)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_7744249692, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_7744249692), (state, capture0, capture1,))
                value_96 = _roots.keep(value_89(value_86, value_88))
                if value_80 is not None:
                    raise value_80
                value_81._cell(6).value = value_96
            with _roots.heap.statement_context:
                value_97 = _roots.keep(None)
                try:
                    value_99 = local_t2p_l14445_1ffdd62aec_6.get()
                    _roots.operands[-1].append(value_99)
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99.get()
                    _roots.operands[-1].append(value_100)
                    value_98 = value_100
                except PortableFault as value_101:
                    value_97 = value_101
                    value_98 = None
                value_102 = local_t2p_l14447_f195007c5f_14.get()
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = local_t2p_l14449_1e567dc20d_28.get()
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                def value_106(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_message_port_events_ts_t2p_static_b243bf3688(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_107 = capture0.get()
                        value_108 = value_107.clone() if value_107 is not None else None
                        value_109 = _Cell(value_108)
                        value_110 = capture1.get()
                        value_111 = value_110.clone() if value_110 is not None else None
                        value_112 = _Cell(value_111)
                        return value_106(value_109, value_112)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_b243bf3688, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_b243bf3688), (state, capture0, capture1,))
                value_113 = _roots.keep(value_106(value_103, value_105))
                if value_97 is not None:
                    raise value_97
                value_98._cell(7).value = value_113
            with _roots.heap.statement_context:
                value_114 = _roots.keep(None)
                try:
                    value_116 = local_t2p_l14443_1bea7bddd7_0.get()
                    _roots.operands[-1].append(value_116)
                    if value_116 is None:
                        raise PortableFault(1, None)
                    value_117 = value_116.get()
                    _roots.operands[-1].append(value_117)
                    value_115 = value_117
                except PortableFault as value_118:
                    value_114 = value_118
                    value_115 = None
                value_119 = local_t2p_l14445_1ffdd62aec_6.get()
                _roots.operands[-1].append(value_119)
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                def value_121(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301(state, capture0, _Cell(argument1))
                    def clone():
                        value_122 = capture0.get()
                        value_123 = _Cell(value_122)
                        return value_121(value_123)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301), (state, capture0,))
                value_124 = _roots.keep(value_121(value_120))
                if value_114 is not None:
                    raise value_114
                value_115._cell(8).value = value_124
            with _roots.heap.statement_context:
                value_125 = _roots.keep(None)
                try:
                    value_127 = local_t2p_l14443_1bea7bddd7_0.get()
                    _roots.operands[-1].append(value_127)
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127.get()
                    _roots.operands[-1].append(value_128)
                    value_126 = value_128
                except PortableFault as value_129:
                    value_125 = value_129
                    value_126 = None
                value_130 = local_t2p_l14445_1ffdd62aec_6.get()
                _roots.operands[-1].append(value_130)
                value_131 = _Cell(value_130)
                _roots.operands[-1].append(value_131)
                def value_132(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7(state, capture0, _Cell(argument1))
                    def clone():
                        value_133 = capture0.get()
                        value_134 = _Cell(value_133)
                        return value_132(value_134)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7), (state, capture0,))
                value_135 = _roots.keep(value_132(value_131))
                if value_125 is not None:
                    raise value_125
                value_126._cell(9).value = value_135
            with _roots.heap.statement_context:
                value_136 = _roots.keep(None)
                try:
                    value_138 = local_t2p_l14443_1bea7bddd7_0.get()
                    _roots.operands[-1].append(value_138)
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138.get()
                    _roots.operands[-1].append(value_139)
                    value_137 = value_139
                except PortableFault as value_140:
                    value_136 = value_140
                    value_137 = None
                value_141 = local_t2p_l14445_1ffdd62aec_6.get()
                _roots.operands[-1].append(value_141)
                value_142 = _Cell(value_141)
                _roots.operands[-1].append(value_142)
                def value_143(capture0):
                    def invoke():
                        return fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7(state, capture0)
                    def clone():
                        value_144 = capture0.get()
                        value_145 = _Cell(value_144)
                        return value_143(value_145)
                    return _Function(fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7, invoke, clone, state._function_code(fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7), (state, capture0,))
                value_146 = _roots.keep(value_143(value_142))
                if value_136 is not None:
                    raise value_136
                value_137._cell(10).value = value_146
            try:
                value_147 = local_t2p_l14445_1ffdd62aec_6.get()
                _roots.operands[0].append(value_147)
                return value_147
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8 = False
def fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8(state, local_t2p_l14450_7be9ff8536_0, local_t2p_l14451_5b9914af26_1) -> None:
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8"
    global _linked_fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8, unit_72718de1863b
    if not _linked_fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        _linked_fn_t2p_rt_message_port_events_ts_t2p_static_9bc4dc9df8 = True
    with state._heap.frame(state, (local_t2p_l14450_7be9ff8536_0, local_t2p_l14451_5b9914af26_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14451_5b9914af26_1.get()
                value_4 = value_3 == 0.0
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l14450_7be9ff8536_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(True)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42(state, value_6, value_7)
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l14450_7be9ff8536_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710(state, value_10)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669 = False
def fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669(state, local_t2p_l14452_511de4a1a2_0, local_t2p_l14453_0730093336_1) -> None:
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669"
    global _linked_fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669, unit_72718de1863b
    if not _linked_fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        _linked_fn_t2p_rt_message_port_events_ts_t2p_static_cf7f0aa669 = True
    with state._heap.frame(state, (local_t2p_l14452_511de4a1a2_0, local_t2p_l14453_0730093336_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14453_0730093336_1.get()
                value_4 = value_3 == 0.0
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l14452_511de4a1a2_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortStop_3600___b3818ef6d8(state, value_6)
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l14452_511de4a1a2_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(False)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42(state, value_9, value_10)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752 = False
def fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752(state, local_t2p_l14454_7dc66c7717_0, local_t2p_l14455_308f3c29cd_1, local_t2p_l14456_9b8c3c6885_2, local_t2p_l14457_547a3c58b6_3):
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752"
    global _linked_fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752, unit_8bbb157562b1, unit_978244ecfe9e, unit_98e4eb1ed938
    if not _linked_fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        _linked_fn_t2p_rt_message_port_events_ts_t2p_static_5e9d8a2752 = True
    with state._heap.frame(state, (local_t2p_l14454_7dc66c7717_0, local_t2p_l14455_308f3c29cd_1, local_t2p_l14456_9b8c3c6885_2, local_t2p_l14457_547a3c58b6_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14457_547a3c58b6_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l14458_94327fc731_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l14458_94327fc731_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 4
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l14458_94327fc731_8.get()
                    _roots.operands[-1].append(value_14)
                    if value_14.tag != 4:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    value_16 = value_15 == "message"
                    value_13 = value_16
                if value_13:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l14455_308f3c29cd_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l14454_7dc66c7717_0.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell("message")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b(state, value_19, value_20)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_22 = value_17.invoke(value_21)
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2 = False
def fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2(state, local_t2p_l14459_1757ea61b4_0, local_t2p_l14460_581957e8a1_1, local_t2p_l14461_7e694a9f34_2, local_t2p_l14462_3dbdebffb9_3):
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2"
    global _linked_fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2, unit_8bbb157562b1, unit_978244ecfe9e, unit_98e4eb1ed938
    if not _linked_fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        _linked_fn_t2p_rt_message_port_events_ts_t2p_static_d6e64df7f2 = True
    with state._heap.frame(state, (local_t2p_l14459_1757ea61b4_0, local_t2p_l14460_581957e8a1_1, local_t2p_l14461_7e694a9f34_2, local_t2p_l14462_3dbdebffb9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14462_3dbdebffb9_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l14463_4e37e2a371_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l14463_4e37e2a371_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 4
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l14463_4e37e2a371_8.get()
                    _roots.operands[-1].append(value_14)
                    if value_14.tag != 4:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    value_16 = value_15 == "message"
                    value_13 = value_16
                if value_13:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l14460_581957e8a1_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l14459_1757ea61b4_0.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell("message")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b(state, value_19, value_20)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_22 = value_17.invoke(value_21)
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_events_ts_t2p_static_7744249692(state, local_t2p_l14464_b1eaadb59e_0, local_t2p_l14465_b2ec659376_1, local_t2p_l14466_17f224e3b6_2, local_t2p_l14467_9073794cb0_3, local_t2p_l14468_a3f33dd5ed_4, local_t2p_l14469_f7cd9aae5c_5, local_t2p_l14470_b8e2e173aa_6, local_t2p_l14471_0389ded0b5_7, local_t2p_l14472_ec913e9bc7_8) -> None:
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_7744249692"
    with state._heap.frame(state, (local_t2p_l14464_b1eaadb59e_0, local_t2p_l14465_b2ec659376_1, local_t2p_l14466_17f224e3b6_2, local_t2p_l14467_9073794cb0_3, local_t2p_l14468_a3f33dd5ed_4, local_t2p_l14469_f7cd9aae5c_5, local_t2p_l14470_b8e2e173aa_6, local_t2p_l14471_0389ded0b5_7, local_t2p_l14472_ec913e9bc7_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l14467_9073794cb0_3.get()
                value_11 = value_10 == "message"
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l14465_b2ec659376_1.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l14466_17f224e3b6_2.get()
                        value_14 = value_13 - 1.0
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_15 = value_12.invoke(value_14)
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l14464_b1eaadb59e_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l14466_17f224e3b6_2.get()
                value_18 = local_t2p_l14467_9073794cb0_3.get()
                value_19 = local_t2p_l14468_a3f33dd5ed_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l14469_f7cd9aae5c_5.get()
                value_22 = local_t2p_l14470_b8e2e173aa_6.get()
                value_23 = local_t2p_l14471_0389ded0b5_7.get()
                value_24 = local_t2p_l14472_ec913e9bc7_8.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_26 = value_16.invoke(value_17, value_18, value_20, value_21, value_22, value_23, value_25)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_events_ts_t2p_static_b243bf3688(state, local_t2p_l14473_c805488f96_0, local_t2p_l14474_08fcfcd1aa_1, local_t2p_l14475_96a15a5789_2, local_t2p_l14476_84cc1611a3_3, local_t2p_l14477_03b8bba306_4, local_t2p_l14478_35c1a17f4d_5) -> None:
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_b243bf3688"
    with state._heap.frame(state, (local_t2p_l14473_c805488f96_0, local_t2p_l14474_08fcfcd1aa_1, local_t2p_l14475_96a15a5789_2, local_t2p_l14476_84cc1611a3_3, local_t2p_l14477_03b8bba306_4, local_t2p_l14478_35c1a17f4d_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l14476_84cc1611a3_3.get()
                value_8 = value_7 == "message"
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l14474_08fcfcd1aa_1.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l14475_96a15a5789_2.get()
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_11 = value_9.invoke(value_10)
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l14473_c805488f96_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l14475_96a15a5789_2.get()
                value_14 = local_t2p_l14476_84cc1611a3_3.get()
                value_15 = local_t2p_l14477_03b8bba306_4.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l14478_35c1a17f4d_5.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_18 = value_12.invoke(value_13, value_14, value_16, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301 = False
def fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301(state, local_t2p_l14479_cd7e728e86_0, local_t2p_l14480_18e90beb66_1) -> None:
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301"
    global _linked_fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301, unit_9f1977b686e8
    if not _linked_fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_8 as unit_9f1977b686e8
        _linked_fn_t2p_rt_message_port_events_ts_t2p_static_5293ee4301 = True
    with state._heap.frame(state, (local_t2p_l14479_cd7e728e86_0, local_t2p_l14480_18e90beb66_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14479_cd7e728e86_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("message")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l14480_18e90beb66_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_9f1977b686e8.fn_t2p_rt_node_events_ts_jsNodeEmit_20240___575087be47(state, value_4, value_5, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7 = False
def fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7(state, local_t2p_l14481_cf2d81355a_0, local_t2p_l14482_9bf480427b_1) -> None:
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7"
    global _linked_fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7, unit_9f1977b686e8
    if not _linked_fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_8 as unit_9f1977b686e8
        _linked_fn_t2p_rt_message_port_events_ts_t2p_static_547d3937f7 = True
    with state._heap.frame(state, (local_t2p_l14481_cf2d81355a_0, local_t2p_l14482_9bf480427b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14481_cf2d81355a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("messageerror")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l14482_9bf480427b_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_9f1977b686e8.fn_t2p_rt_node_events_ts_jsNodeEmit_20240___575087be47(state, value_4, value_5, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7 = False
def fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7(state, local_t2p_l14483_b79b4dd377_0) -> None:
    "Generated function: fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7"
    global _linked_fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7, unit_8bbb157562b1, unit_9f1977b686e8, unit_b0c8f1d7b34e
    if not _linked_fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_8 as unit_9f1977b686e8
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_6 as unit_b0c8f1d7b34e
        _linked_fn_t2p_rt_message_port_events_ts_t2p_static_efbd1e0cd7 = True
    with state._heap.frame(state, (local_t2p_l14483_b79b4dd377_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14483_b79b4dd377_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("close")
                _roots.operands[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_9f1977b686e8.fn_t2p_rt_node_events_ts_jsNodeEvent_2998___cc2ba1694c(state, value_4, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_b0c8f1d7b34e.fn_t2p_rt_node_events_ts_jsNodeDispatch_204_4b1f9b5fd0(state, value_3, value_9)
            return None
        except _Return as returned:
            return returned.value
