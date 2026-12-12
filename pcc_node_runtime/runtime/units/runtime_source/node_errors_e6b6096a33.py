# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_errors_ts_ErrorPrototype_580_63098efbef(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663635373237323666373237333566373437335f73343537323732366637323530373236663734366637343739373036353566333533383330"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_base_cae662172f(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

_linked_fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6 = False
def fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, local_t2p_l7991_5cb1ee2997_0, local_t2p_l7992_96f33e54b3_1, local_t2p_l7993_bf1937c313_2):
    "Generated function: fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6"
    global _linked_fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6 = True
    with state._heap.frame(state, (local_t2p_l7991_5cb1ee2997_0, local_t2p_l7992_96f33e54b3_1, local_t2p_l7993_bf1937c313_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_4)
                local_t2p_l7994_59a977bced_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7995_fbb1b99a87_5 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l7995_fbb1b99a87_5
                            value_8 = state.global_t2p_rt_node_errors_ts_prototypes_649____5d76db7935.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_15 = state.global_t2p_rt_node_errors_ts_prototypes_649____5d76db7935.get()
                                _roots.operands[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = local_t2p_l7995_fbb1b99a87_5
                                value_18 = _roots.keep(value_17)
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                                value_23 = local_t2p_l7992_96f33e54b3_1.get()
                                value_24 = value_22 == value_23
                                value_25 = value_24
                                if value_24:
                                    value_26 = state.global_t2p_rt_node_errors_ts_prototypes_649____5d76db7935.get()
                                    _roots.operands[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _roots.operands[-1].append(value_27)
                                    value_28 = local_t2p_l7995_fbb1b99a87_5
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
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _roots.operands[-1].append(value_32)
                                    value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                    _roots.operands[-1].append(value_33)
                                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                    _roots.operands[-1].append(value_34)
                                    value_35 = local_t2p_l7991_5cb1ee2997_0.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _storage._equal_37f69ecb266d05(value_34, value_36)
                                    value_25 = value_37
                                if value_25:
                                    try:
                                        value_38 = state.global_t2p_rt_node_errors_ts_prototypes_649____5d76db7935.get()
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = local_t2p_l7995_fbb1b99a87_5
                                        value_41 = value_40
                                        if math.isnan(value_41):
                                            value_41 = 0
                                        elif math.isinf(value_41):
                                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                        else:
                                            value_41 = int(value_41)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        if value_42 < 0 or value_42 >= len(value_39.cells):
                                            raise PortableFault(1, None)
                                        value_43 = value_39.cells[value_42].get()
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                        local_t2p_l7994_59a977bced_4.value = _storage._store_37f69ecb266d05(local_t2p_l7994_59a977bced_4.value, value_46)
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
                                value_47 = local_t2p_l7995_fbb1b99a87_5
                                value_48 = value_47 + 1.0
                                local_t2p_l7995_fbb1b99a87_5 = value_48
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_49 = local_t2p_l7994_59a977bced_4.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._read_tag_37f69ecb266d05(value_49, _roots.operands[-1])
                value_51 = value_50 == 0
                if value_51:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _roots.operands[-1].append(value_52)
                            local_t2p_l7996_b8614f8534_52 = _roots.bind(_Cell(value_52))
                        with _roots.heap.statement_context:
                            value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _roots.operands[-1].append(value_54)
                            local_t2p_l7997_61c25222e7_54 = _roots.bind(_Cell(value_54))
                        with _roots.heap.statement_context:
                            value_56 = local_t2p_l7996_b8614f8534_52.get()
                            _roots.operands[-1].append(value_56)
                            value_57 = _storage._read_tag_37f69ecb266d05(value_56, _roots.operands[-1])
                            value_58 = value_57 != 6
                            value_59 = value_58
                            if not value_58:
                                value_60 = local_t2p_l7997_61c25222e7_54.get()
                                _roots.operands[-1].append(value_60)
                                value_61 = _storage._read_tag_37f69ecb266d05(value_60, _roots.operands[-1])
                                value_62 = value_61 != 6
                                value_59 = value_62
                            if value_59:
                                with _roots.heap.statement_context:
                                    value_63 = _Cell("t2p: missing Node error prototype")
                                    _roots.operands[-1].append(value_63)
                                    value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_63)
                                    _roots.operands[-1].append(value_64)
                                    _roots.operands[0].append(value_64)
                                    return value_64
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_65 = _roots.keep(None)
                            try:
                                value_67 = local_t2p_l7996_b8614f8534_52.get()
                                _roots.operands[-1].append(value_67)
                                if value_67.tag != 6:
                                    raise PortableFault(1, None)
                                value_68 = value_67._read(0)
                                _roots.operands[-1].append(value_68)
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68.get()
                                _roots.operands[-1].append(value_69)
                                value_66 = value_69
                            except PortableFault as value_70:
                                value_65 = value_70
                                value_66 = None
                            value_71 = local_t2p_l7991_5cb1ee2997_0.get()
                            _roots.operands[-1].append(value_71)
                            value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                            _roots.operands[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _roots.operands[-1].append(value_73)
                            value_74 = _Cell("prototype")
                            _roots.operands[-1].append(value_74)
                            value_75 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_73, value_74)
                            _roots.operands[-1].append(value_75)
                            if value_65 is not None:
                                raise value_65
                            value_66._cell(0).value = _storage._store_37f69ecb266d05(value_66._cell(0).value, value_75)
                        try:
                            value_76 = None
                            try:
                                value_78 = local_t2p_l7997_61c25222e7_54.get()
                                if value_78.tag != 6:
                                    raise PortableFault(1, None)
                                value_79 = value_78._read(0)
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                value_77 = value_80
                            except PortableFault as value_81:
                                value_76 = value_81
                                value_77 = None
                            value_82 = local_t2p_l7996_b8614f8534_52.get()
                            value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                            if value_76 is not None:
                                raise value_76
                            value_77._cell(0).value = _storage._store_37f69ecb266d05(value_77._cell(0).value, value_83)
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_84 = local_t2p_l7996_b8614f8534_52.get()
                            _roots.operands[-1].append(value_84)
                            if value_84.tag != 6:
                                raise PortableFault(1, None)
                            value_85 = value_84._read(0)
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = _Cell("constructor")
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell("get constructor")
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell(0.0)
                            _roots.operands[-1].append(value_89)
                            value_90 = local_t2p_l7991_5cb1ee2997_0.get()
                            _roots.operands[-1].append(value_90)
                            value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            def value_93(capture0):
                                def invoke(argument1, argument2):
                                    return fn_t2p_rt_node_errors_ts_t2p_static_fn_1497_12e72439f4(state, capture0, _Cell(argument1), _Cell(argument2))
                                def clone():
                                    value_94 = capture0.get()
                                    value_95 = _storage._copy_37f69ecb266d05(value_94, True)
                                    value_96 = _Cell(value_95)
                                    return value_93(value_96)
                                return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_1497_12e72439f4, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_1497_12e72439f4), (state, capture0,))
                            value_97 = _roots.keep(value_93(value_92))
                            value_98 = _Cell(value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_88, value_89, value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _roots.operands[-1].append(value_100)
                            value_101 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _roots.operands[-1].append(value_102)
                            value_103 = _Cell(False)
                            _roots.operands[-1].append(value_103)
                            value_104 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_86, value_87, value_100, value_102, value_103)
                        with _roots.heap.statement_context:
                            value_105 = local_t2p_l7997_61c25222e7_54.get()
                            _roots.operands[-1].append(value_105)
                            if value_105.tag != 6:
                                raise PortableFault(1, None)
                            value_106 = value_105._read(0)
                            _roots.operands[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _roots.operands[-1].append(value_107)
                            value_108 = _Cell("constructor")
                            _roots.operands[-1].append(value_108)
                            value_109 = _Cell("get constructor")
                            _roots.operands[-1].append(value_109)
                            value_110 = _Cell(0.0)
                            _roots.operands[-1].append(value_110)
                            value_111 = local_t2p_l7991_5cb1ee2997_0.get()
                            _roots.operands[-1].append(value_111)
                            value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                            _roots.operands[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _roots.operands[-1].append(value_113)
                            def value_114(capture0):
                                def invoke(argument1, argument2):
                                    return fn_t2p_rt_node_errors_ts_t2p_static_fn_1660_470969f6d4(state, capture0, _Cell(argument1), _Cell(argument2))
                                def clone():
                                    value_115 = capture0.get()
                                    value_116 = _storage._copy_37f69ecb266d05(value_115, True)
                                    value_117 = _Cell(value_116)
                                    return value_114(value_117)
                                return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_1660_470969f6d4, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_1660_470969f6d4), (state, capture0,))
                            value_118 = _roots.keep(value_114(value_113))
                            value_119 = _Cell(value_118)
                            _roots.operands[-1].append(value_119)
                            value_120 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_109, value_110, value_119)
                            _roots.operands[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _roots.operands[-1].append(value_121)
                            value_122 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _roots.operands[-1].append(value_123)
                            value_124 = _Cell(False)
                            _roots.operands[-1].append(value_124)
                            value_125 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_107, value_108, value_121, value_123, value_124)
                        with _roots.heap.statement_context:
                            value_126 = local_t2p_l7996_b8614f8534_52.get()
                            _roots.operands[-1].append(value_126)
                            if value_126.tag != 6:
                                raise PortableFault(1, None)
                            value_127 = value_126._read(0)
                            _roots.operands[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _roots.operands[-1].append(value_128)
                            value_129 = _Cell("toString")
                            _roots.operands[-1].append(value_129)
                            value_130 = _Cell("toString")
                            _roots.operands[-1].append(value_130)
                            value_131 = _Cell(0.0)
                            _roots.operands[-1].append(value_131)
                            value_132 = local_t2p_l7992_96f33e54b3_1.get()
                            value_133 = _Cell(value_132)
                            _roots.operands[-1].append(value_133)
                            def value_134(capture0):
                                def invoke(argument1, argument2):
                                    return fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345(state, capture0, _Cell(argument1), _Cell(argument2))
                                def clone():
                                    value_135 = capture0.get()
                                    value_136 = _Cell(value_135)
                                    return value_134(value_136)
                                return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345), (state, capture0,))
                            value_137 = _roots.keep(value_134(value_133))
                            value_138 = _Cell(value_137)
                            _roots.operands[-1].append(value_138)
                            value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_130, value_131, value_138)
                            _roots.operands[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _roots.operands[-1].append(value_140)
                            value_141 = _Cell(False)
                            _roots.operands[-1].append(value_141)
                            value_142 = _Cell(True)
                            _roots.operands[-1].append(value_142)
                            value_143 = _Cell(True)
                            _roots.operands[-1].append(value_143)
                            value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_128, value_129, value_140, value_141, value_142, value_143)
                        try:
                            value_145 = local_t2p_l7997_61c25222e7_54.get()
                            value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                            local_t2p_l7994_59a977bced_4.value = _storage._store_37f69ecb266d05(local_t2p_l7994_59a977bced_4.value, value_146)
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_147 = state.global_t2p_rt_node_errors_ts_prototypes_649____5d76db7935.get()
                            _roots.operands[-1].append(value_147)
                            if value_147 is None:
                                raise PortableFault(1, None)
                            value_148 = value_147.get()
                            _roots.operands[-1].append(value_148)
                            with _roots.heap.scope_context:
                                try:
                                    value_149 = local_t2p_l7992_96f33e54b3_1.get()
                                    value_150 = local_t2p_l7991_5cb1ee2997_0.get()
                                    value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                                    value_152 = local_t2p_l7997_61c25222e7_54.get()
                                    value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                    value_154 = Type_t2p_rt_node_errors_ts_ErrorPrototype_580_63098efbef(value_149, value_151, value_153)
                                    local_t2p_l7998_f0fb535974_154 = _roots.bind(_Cell(value_154))
                                finally:
                                    _roots.heap.poll()
                                value_156 = _roots.keep(local_t2p_l7998_f0fb535974_154)
                                value_157 = _roots.keep(value_156)
                            value_158 = _roots.keep(value_148.capacity)
                            try:
                                value_148.cells.append(_Cell(value_157))
                                value_159 = _roots.keep(len(value_148.cells))
                                value_148.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                                if value_148.capacity != value_158:
                                    value_148.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_160 = local_t2p_l7991_5cb1ee2997_0.get()
                _roots.operands[-1].append(value_160)
                value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                _roots.operands[-1].append(value_161)
                value_162 = _Cell(value_161)
                _roots.operands[-1].append(value_162)
                value_163 = local_t2p_l7993_bf1937c313_2.get()
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                value_165 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_162, value_164)
                _roots.operands[-1].append(value_165)
                local_t2p_l7999_b0bfd190a9_165 = _roots.bind(_Cell(value_165))
            with _roots.heap.statement_context:
                value_167 = local_t2p_l7999_b0bfd190a9_165.get()
                _roots.operands[-1].append(value_167)
                value_168 = _storage._read_tag_37f69ecb266d05(value_167, _roots.operands[-1])
                value_169 = value_168 != 6
                if value_169:
                    with _roots.heap.statement_context:
                        value_170 = _Cell("t2p: missing Node error value")
                        _roots.operands[-1].append(value_170)
                        value_171 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_170)
                        _roots.operands[-1].append(value_171)
                        _roots.operands[0].append(value_171)
                        return value_171
                else:
                    pass
            with _roots.heap.statement_context:
                value_172 = local_t2p_l7994_59a977bced_4.get()
                _roots.operands[-1].append(value_172)
                value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                _roots.operands[-1].append(value_173)
                value_174 = _Cell(value_173)
                _roots.operands[-1].append(value_174)
                value_175 = _Cell("Node coded error")
                _roots.operands[-1].append(value_175)
                with _roots.heap.scope_context:
                    try:
                        value_176 = [_Cell(item) for item in ("message", "code", "name", "toString", "constructor", "cause", "valueOf", "hasOwnProperty", "propertyIsEnumerable", "path", "dest", "syscall", "errno", "then", "toJSON",)]
                        value_177 = _Vector(value_176, 15)
                        local_t2p_l8000_5da6baef57_177 = _roots.bind(_Cell(value_177))
                    finally:
                        _roots.heap.poll()
                    value_179 = _roots.keep(local_t2p_l8000_5da6baef57_177)
                    value_180 = _roots.keep(value_179)
                value_181 = _Cell(value_180)
                _roots.operands[-1].append(value_181)
                value_182 = _Cell(True)
                _roots.operands[-1].append(value_182)
                value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_174, value_175, value_181, value_182)
                _roots.operands[-1].append(value_183)
                local_t2p_l8001_88cec355a8_183 = _roots.bind(_Cell(value_183))
            with _roots.heap.statement_context:
                value_185 = local_t2p_l8001_88cec355a8_183.get()
                _roots.operands[-1].append(value_185)
                value_186 = _storage._read_tag_37f69ecb266d05(value_185, _roots.operands[-1])
                value_187 = value_186 != 6
                if value_187:
                    with _roots.heap.statement_context:
                        value_188 = _Cell("t2p: missing Node error property policy")
                        _roots.operands[-1].append(value_188)
                        value_189 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_188)
                        _roots.operands[-1].append(value_189)
                        _roots.operands[0].append(value_189)
                        return value_189
                else:
                    pass
            try:
                value_190 = None
                try:
                    value_192 = local_t2p_l7999_b0bfd190a9_165.get()
                    if value_192.tag != 6:
                        raise PortableFault(1, None)
                    value_193 = value_192._read(0)
                    if value_193 is None:
                        raise PortableFault(1, None)
                    value_194 = value_193.get()
                    value_191 = value_194
                except PortableFault as value_195:
                    value_190 = value_195
                    value_191 = None
                value_196 = local_t2p_l7994_59a977bced_4.get()
                value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                if value_190 is not None:
                    raise value_190
                value_191._cell(0).value = _storage._store_37f69ecb266d05(value_191._cell(0).value, value_197)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_198 = local_t2p_l8001_88cec355a8_183.get()
                _roots.operands[-1].append(value_198)
                value_199 = _storage._copy_37f69ecb266d05(value_198, False)
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(value_199)
                _roots.operands[-1].append(value_200)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_201 = _Cell("toPrimitive")
                        _roots.operands[-1].append(value_201)
                        value_202 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_201)
                        _roots.operands[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _roots.operands[-1].append(value_203)
                        value_204 = _Cell("toStringTag")
                        _roots.operands[-1].append(value_204)
                        value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_204)
                        _roots.operands[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _roots.operands[-1].append(value_206)
                        value_207 = _roots.keep(_Vector([value_203, value_206], 2))
                        local_t2p_l8002_114c635b2f_207 = _roots.bind(_Cell(value_207))
                    value_209 = _roots.keep(local_t2p_l8002_114c635b2f_207)
                    value_210 = _roots.keep(value_209)
                value_211 = _Cell(value_210)
                _roots.operands[-1].append(value_211)
                value_212 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_200, value_211)
                _roots.operands[-1].append(value_212)
            try:
                value_213 = None
                try:
                    value_215 = local_t2p_l7999_b0bfd190a9_165.get()
                    if value_215.tag != 6:
                        raise PortableFault(1, None)
                    value_216 = value_215._read(0)
                    if value_216 is None:
                        raise PortableFault(1, None)
                    value_217 = value_216.get()
                    value_214 = value_217
                except PortableFault as value_218:
                    value_213 = value_218
                    value_214 = None
                value_219 = local_t2p_l8001_88cec355a8_183.get()
                if value_219.tag != 6:
                    raise PortableFault(1, None)
                value_220 = value_219._read(0)
                if value_220 is None:
                    raise PortableFault(1, None)
                value_221 = value_220.get()
                value_222 = (value_221._fields[5].get() if value_221._addressed & (1 << 5) else value_221._fields[5])
                value_223 = _storage._copy_798546d244897c(value_222, False)
                if value_213 is not None:
                    raise value_213
                value_214._cell(5).value = _storage._store_798546d244897c(value_214._cell(5).value, value_223)
            finally:
                _roots.heap.poll()
            try:
                value_224 = None
                try:
                    value_226 = local_t2p_l7999_b0bfd190a9_165.get()
                    if value_226.tag != 6:
                        raise PortableFault(1, None)
                    value_227 = value_226._read(0)
                    if value_227 is None:
                        raise PortableFault(1, None)
                    value_228 = value_227.get()
                    value_225 = value_228
                except PortableFault as value_229:
                    value_224 = value_229
                    value_225 = None
                if value_224 is not None:
                    raise value_224
                value_225._cell(7).value = "Error"
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_230 = local_t2p_l7999_b0bfd190a9_165.get()
                _roots.operands[-1].append(value_230)
                if value_230.tag != 6:
                    raise PortableFault(1, None)
                value_231 = value_230._read(0)
                _roots.operands[-1].append(value_231)
                value_232 = _Cell(value_231)
                _roots.operands[-1].append(value_232)
                value_233 = _Cell("code")
                _roots.operands[-1].append(value_233)
                value_234 = local_t2p_l7992_96f33e54b3_1.get()
                value_235 = _Cell(value_234)
                _roots.operands[-1].append(value_235)
                value_236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_235)
                _roots.operands[-1].append(value_236)
                value_237 = _Cell(value_236)
                _roots.operands[-1].append(value_237)
                value_238 = _Cell(True)
                _roots.operands[-1].append(value_238)
                value_239 = _Cell(True)
                _roots.operands[-1].append(value_239)
                value_240 = _Cell(True)
                _roots.operands[-1].append(value_240)
                value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_232, value_233, value_237, value_238, value_239, value_240)
            try:
                value_242 = local_t2p_l7999_b0bfd190a9_165.get()
                value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                _roots.operands[0].append(value_243)
                return value_243
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75 = False
def fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, local_t2p_l8003_59f77f2ecc_0, local_t2p_l8004_f1145b6e0f_1, local_t2p_l8005_be3c927325_2):
    "Generated function: fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75"
    global _linked_fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75 = True
    with state._heap.frame(state, (local_t2p_l8003_59f77f2ecc_0, local_t2p_l8004_f1145b6e0f_1, local_t2p_l8005_be3c927325_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8003_59f77f2ecc_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8005_be3c927325_2.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l8006_f57153fec8_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8006_f57153fec8_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 != 6
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("t2p: missing native Node error storage")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                        _roots.operands[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8006_f57153fec8_9.get()
                _roots.operands[-1].append(value_16)
                if value_16.tag != 6:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("code")
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l8004_f1145b6e0f_1.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_18, value_19, value_23, value_24, value_25, value_26)
            try:
                value_28 = local_t2p_l8006_f57153fec8_9.get()
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4 = False
def fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, local_t2p_l8007_61ecf75a28_0) -> str:
    "Generated function: fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4"
    global _linked_fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_be57b8cdc201, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4 = True
    with state._heap.frame(state, (local_t2p_l8007_61ecf75a28_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8007_61ecf75a28_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l8007_61ecf75a28_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l8007_61ecf75a28_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_11)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l8007_61ecf75a28_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 == 5
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l8007_61ecf75a28_0.get()
                        _roots.operands[-1].append(value_16)
                        if value_16.tag != 5:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_18)
                        value_20 = "type symbol (" + value_19
                        value_21 = value_20 + ")"
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8007_61ecf75a28_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 == 2
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l8007_61ecf75a28_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_27)
                        value_29 = "type boolean (" + value_28
                        value_30 = value_29 + ")"
                        return value_30
                else:
                    pass
            with _roots.heap.statement_context:
                value_31 = local_t2p_l8007_61ecf75a28_0.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                value_33 = value_32 == 3
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l8007_61ecf75a28_0.get()
                        _roots.operands[-1].append(value_34)
                        if value_34.tag != 3:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(0)
                        value_36 = value_35 == 0.0
                        value_37 = value_36
                        if value_36:
                            value_38 = local_t2p_l8007_61ecf75a28_0.get()
                            _roots.operands[-1].append(value_38)
                            if value_38.tag != 3:
                                raise PortableFault(1, None)
                            value_39 = value_38._read(0)
                            if value_39 == 0.0:
                                value_40 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_39))
                            else:
                                value_40 = 1.0 / value_39
                            value_41 = value_40 < 0.0
                            value_37 = value_41
                        if value_37:
                            try:
                                return "type number (-0)"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_42 = local_t2p_l8007_61ecf75a28_0.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_44)
                        value_46 = "type number (" + value_45
                        value_47 = value_46 + ")"
                        return value_47
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = local_t2p_l8007_61ecf75a28_0.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                value_50 = value_49 == 4
                if value_50:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_51 = local_t2p_l8007_61ecf75a28_0.get()
                                    if value_51.tag != 4:
                                        raise PortableFault(1, None)
                                    value_52 = value_51._read(0)
                                    value_53 = value_52.encode('utf-16-le')
                                    def value_54(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_55 = value_54(value_53)
                                    local_t2p_l8008_bccbfb1fa6_55 = _roots.bind(_Cell(value_55))
                                finally:
                                    _roots.heap.poll()
                                value_57 = _roots.keep(local_t2p_l8008_bccbfb1fa6_55)
                                value_58 = _roots.keep(value_57)
                            local_t2p_l8009_ac581f82ad_58 = _roots.bind(_Cell(value_58))
                        with _roots.heap.statement_context:
                            value_60 = local_t2p_l8009_ac581f82ad_58.get()
                            _roots.operands[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _roots.operands[-1].append(value_61)
                            value_62 = _roots.keep(len(value_61.cells))
                            value_63 = int(value_62) & ((1 << 64) - 1)
                            value_64 = float(value_63)
                            value_65 = value_64 > 28.0
                            if value_65:
                                value_67 = local_t2p_l8009_ac581f82ad_58.get()
                                _roots.operands[-1].append(value_67)
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                _roots.operands[-1].append(value_68)
                                value_69 = _roots.keep(0.0)
                                if math.isnan(value_69):
                                    value_69 = 0
                                elif math.isinf(value_69):
                                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                else:
                                    value_69 = int(value_69)
                                value_70 = int(value_69) & ((1 << 64) - 1)
                                value_71 = _roots.keep(25.0)
                                if math.isnan(value_71):
                                    value_71 = 0
                                elif math.isinf(value_71):
                                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                else:
                                    value_71 = int(value_71)
                                value_72 = int(value_71) & ((1 << 64) - 1)
                                if value_70 < 0 or value_72 < value_70 or value_72 > len(value_68.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_73 = _roots.keep(bytearray())
                                for value_74 in range(value_70, value_72):
                                    value_75 = _roots.keep(value_68.cells[value_74].get())
                                    if not (0 <= value_75 <= 65535) or int(value_75) != value_75:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_76 = _roots.keep(int(value_75))
                                    value_73.append(value_76 & 255)
                                    value_73.append(value_76 >> 8)
                                try:
                                    value_77 = value_73.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_78 = value_77 + "..."
                                value_66 = value_78
                            else:
                                value_79 = local_t2p_l8007_61ecf75a28_0.get()
                                _roots.operands[-1].append(value_79)
                                if value_79.tag != 4:
                                    raise PortableFault(1, None)
                                value_80 = value_79._read(0)
                                value_66 = value_80
                            local_t2p_l8010_f8ac981207_80 = value_66
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_82 = local_t2p_l8010_f8ac981207_80
                                    value_83 = value_82.encode('utf-16-le')
                                    def value_84(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_85 = value_84(value_83)
                                    local_t2p_l8011_987af6a0f4_85 = _roots.bind(_Cell(value_85))
                                finally:
                                    _roots.heap.poll()
                                value_87 = _roots.keep(local_t2p_l8011_987af6a0f4_85)
                                value_88 = _roots.keep(value_87)
                            local_t2p_l8012_4933b48cf3_88 = _roots.bind(_Cell(value_88))
                        try:
                            local_t2p_l8013_9faf789b04_89 = False
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l8014_2856fb982c_90 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_92 = local_t2p_l8014_2856fb982c_90
                                        value_93 = local_t2p_l8012_4933b48cf3_88.get()
                                        if value_93 is None:
                                            raise PortableFault(1, None)
                                        value_94 = value_93.get()
                                        value_95 = len(value_94.cells)
                                        value_96 = int(value_95) & ((1 << 64) - 1)
                                        value_97 = float(value_96)
                                        value_98 = value_92 < value_97
                                        value_99 = value_98
                                    finally:
                                        _roots.heap.poll()
                                    if not value_99:
                                        break
                                    try:
                                        def value_100():
                                            nonlocal local_t2p_l8010_f8ac981207_80, local_t2p_l8013_9faf789b04_89, local_t2p_l8014_2856fb982c_90
                                            with _roots.heap.statement_context:
                                                value_101 = local_t2p_l8012_4933b48cf3_88.get()
                                                _roots.operands[-1].append(value_101)
                                                if value_101 is None:
                                                    raise PortableFault(1, None)
                                                value_102 = value_101.get()
                                                _roots.operands[-1].append(value_102)
                                                value_103 = local_t2p_l8014_2856fb982c_90
                                                value_104 = _roots.keep(value_103)
                                                if math.isnan(value_104):
                                                    value_104 = 0
                                                elif math.isinf(value_104):
                                                    value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                                else:
                                                    value_104 = int(value_104)
                                                value_105 = int(value_104) & ((1 << 64) - 1)
                                                if value_105 < 0 or value_105 >= len(value_102.cells):
                                                    raise PortableFault(1, None)
                                                value_106 = value_102.cells[value_105].get()
                                                value_107 = value_106 == 39.0
                                                if value_107:
                                                    try:
                                                        local_t2p_l8013_9faf789b04_89 = True
                                                    finally:
                                                        _roots.heap.poll()
                                                else:
                                                    pass
                                        value_100()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_108():
                                            nonlocal local_t2p_l8010_f8ac981207_80, local_t2p_l8013_9faf789b04_89, local_t2p_l8014_2856fb982c_90
                                            try:
                                                value_109 = local_t2p_l8014_2856fb982c_90
                                                value_110 = value_109 + 1.0
                                                local_t2p_l8014_2856fb982c_90 = value_110
                                            finally:
                                                _roots.heap.poll()
                                        value_108()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_111 = local_t2p_l8013_9faf789b04_89
                            value_112 = _roots.keep(not (value_111))
                            if value_112:
                                try:
                                    value_113 = local_t2p_l8010_f8ac981207_80
                                    value_114 = "type string ('" + value_113
                                    value_115 = value_114 + "')"
                                    return value_115
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_116 = local_t2p_l8010_f8ac981207_80
                            value_117 = _Cell(value_116)
                            _roots.operands[-1].append(value_117)
                            value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_117)
                            _roots.operands[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _roots.operands[-1].append(value_119)
                            value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _roots.operands[-1].append(value_121)
                            value_122 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _roots.operands[-1].append(value_123)
                            value_124 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8(state, value_119, value_121, value_123)
                            _roots.operands[-1].append(value_124)
                            local_t2p_l8015_1e783661df_124 = _roots.bind(_Cell(value_124))
                        with _roots.heap.statement_context:
                            value_126 = local_t2p_l8015_1e783661df_124.get()
                            _roots.operands[-1].append(value_126)
                            value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                            _roots.operands[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _roots.operands[-1].append(value_128)
                            value_129 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_128)
                            value_130 = "type string (" + value_129
                            value_131 = value_130 + ")"
                            return value_131
                else:
                    pass
            with _roots.heap.statement_context:
                value_132 = local_t2p_l8007_61ecf75a28_0.get()
                _roots.operands[-1].append(value_132)
                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_134)
                value_136 = value_135 == "function"
                if value_136:
                    with _roots.heap.statement_context:
                        value_137 = local_t2p_l8007_61ecf75a28_0.get()
                        _roots.operands[-1].append(value_137)
                        value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                        _roots.operands[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _roots.operands[-1].append(value_139)
                        value_140 = _Cell("name")
                        _roots.operands[-1].append(value_140)
                        value_141 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_139, value_140)
                        _roots.operands[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _roots.operands[-1].append(value_142)
                        value_143 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_142)
                        value_144 = "function " + value_143
                        value_145 = value_144 + ""
                        return value_145
                else:
                    pass
            with _roots.heap.statement_context:
                value_146 = local_t2p_l8007_61ecf75a28_0.get()
                _roots.operands[-1].append(value_146)
                value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                _roots.operands[-1].append(value_147)
                value_148 = _Cell(value_147)
                _roots.operands[-1].append(value_148)
                value_149 = _Cell("constructor")
                _roots.operands[-1].append(value_149)
                value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_148, value_149)
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(value_150)
                _roots.operands[-1].append(value_151)
                value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_151)
                value_153 = value_152
                if value_152:
                    value_154 = local_t2p_l8007_61ecf75a28_0.get()
                    _roots.operands[-1].append(value_154)
                    value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                    _roots.operands[-1].append(value_155)
                    value_156 = _Cell(value_155)
                    _roots.operands[-1].append(value_156)
                    value_157 = _Cell("constructor")
                    _roots.operands[-1].append(value_157)
                    value_158 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_156, value_157)
                    _roots.operands[-1].append(value_158)
                    value_159 = _Cell(value_158)
                    _roots.operands[-1].append(value_159)
                    value_160 = _Cell("name")
                    _roots.operands[-1].append(value_160)
                    value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_160)
                    _roots.operands[-1].append(value_161)
                    value_162 = _Cell(value_161)
                    _roots.operands[-1].append(value_162)
                    value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_159, value_162)
                    value_153 = value_163
                if value_153:
                    with _roots.heap.statement_context:
                        value_164 = local_t2p_l8007_61ecf75a28_0.get()
                        _roots.operands[-1].append(value_164)
                        value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                        _roots.operands[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _roots.operands[-1].append(value_166)
                        value_167 = _Cell("constructor")
                        _roots.operands[-1].append(value_167)
                        value_168 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_166, value_167)
                        _roots.operands[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _roots.operands[-1].append(value_169)
                        value_170 = _Cell("name")
                        _roots.operands[-1].append(value_170)
                        value_171 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_169, value_170)
                        _roots.operands[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _roots.operands[-1].append(value_172)
                        value_173 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_172)
                        value_174 = "an instance of " + value_173
                        value_175 = value_174 + ""
                        return value_175
                else:
                    pass
            with _roots.heap.statement_context:
                value_176 = _Cell("t2p: Node error received-value inspection for this object is not translated yet")
                _roots.operands[-1].append(value_176)
                value_177 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_176)
                _roots.operands[-1].append(value_177)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3 = False
def fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, local_t2p_l8016_b14c542232_0) -> str:
    "Generated function: fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3"
    global _linked_fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3 = True
    with state._heap.frame(state, (local_t2p_l8016_b14c542232_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8016_b14c542232_0.get()
                value_3 = value_2
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3,))
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_5)
                local_t2p_l8017_9a5c702c09_6 = value_6
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8016_b14c542232_0.get()
                if 1.0 == 0.0:
                    value_9 = float('nan')
                else:
                    try:
                        value_9 = math.fmod(value_8, 1.0)
                    except ValueError:
                        value_9 = float('nan')
                value_10 = value_9 != 0.0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l8016_b14c542232_0.get()
                    value_13 = value_12 <= 4294967296.0
                    value_14 = value_13
                    if value_13:
                        value_15 = local_t2p_l8016_b14c542232_0.get()
                        value_16 = _roots.keep(-(4294967296.0))
                        value_17 = value_15 >= value_16
                        value_14 = value_17
                    value_11 = value_14
                if value_11:
                    try:
                        value_18 = local_t2p_l8017_9a5c702c09_6
                        return value_18
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l8017_9a5c702c09_6
                        value_20 = value_19.encode('utf-16-le')
                        def value_21(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_22 = value_21(value_20)
                        local_t2p_l8018_cf4d45ceba_22 = _roots.bind(_Cell(value_22))
                    finally:
                        _roots.heap.poll()
                    value_24 = _roots.keep(local_t2p_l8018_cf4d45ceba_22)
                    value_25 = _roots.keep(value_24)
                local_t2p_l8019_f25b60c865_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l8019_f25b60c865_25.get()
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = _roots.keep(0.0)
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_31 = value_28.cells[value_30].get()
                value_32 = value_31 == 45.0
                if value_32:
                    value_33 = 1.0
                else:
                    value_33 = 0.0
                local_t2p_l8020_f537b73b8c_33 = value_33
            try:
                local_t2p_l8021_190f22b7ec_34 = ""
            finally:
                _roots.heap.poll()
            try:
                value_36 = local_t2p_l8019_f25b60c865_25.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = len(value_37.cells)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = float(value_39)
                local_t2p_l8022_b361a5dfb3_40 = value_40
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_42 = local_t2p_l8022_b361a5dfb3_40
                            value_43 = local_t2p_l8020_f537b73b8c_33
                            value_44 = value_43 + 4.0
                            value_45 = value_42 >= value_44
                            value_46 = value_45
                        finally:
                            _roots.heap.poll()
                        if not value_46:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_47 = local_t2p_l8019_f25b60c865_25.get()
                                _roots.operands[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = local_t2p_l8022_b361a5dfb3_40
                                value_50 = value_49 - 3.0
                                value_51 = _roots.keep(value_50)
                                if math.isnan(value_51):
                                    value_51 = 0
                                elif math.isinf(value_51):
                                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                else:
                                    value_51 = int(value_51)
                                value_52 = int(value_51) & ((1 << 64) - 1)
                                value_53 = local_t2p_l8022_b361a5dfb3_40
                                value_54 = _roots.keep(value_53)
                                if math.isnan(value_54):
                                    value_54 = 0
                                elif math.isinf(value_54):
                                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                else:
                                    value_54 = int(value_54)
                                value_55 = int(value_54) & ((1 << 64) - 1)
                                if value_52 < 0 or value_55 < value_52 or value_55 > len(value_48.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_56 = _roots.keep(bytearray())
                                for value_57 in range(value_52, value_55):
                                    value_58 = _roots.keep(value_48.cells[value_57].get())
                                    if not (0 <= value_58 <= 65535) or int(value_58) != value_58:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_59 = _roots.keep(int(value_58))
                                    value_56.append(value_59 & 255)
                                    value_56.append(value_59 >> 8)
                                try:
                                    value_60 = value_56.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_61 = "_" + value_60
                                value_62 = local_t2p_l8021_190f22b7ec_34
                                value_63 = value_61 + value_62
                                local_t2p_l8021_190f22b7ec_34 = value_63
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_64 = local_t2p_l8022_b361a5dfb3_40
                                value_65 = value_64 - 3.0
                                local_t2p_l8022_b361a5dfb3_40 = value_65
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_66 = local_t2p_l8019_f25b60c865_25.get()
                _roots.operands[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _roots.operands[-1].append(value_67)
                value_68 = _roots.keep(0.0)
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                value_70 = local_t2p_l8022_b361a5dfb3_40
                value_71 = _roots.keep(value_70)
                if math.isnan(value_71):
                    value_71 = 0
                elif math.isinf(value_71):
                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                else:
                    value_71 = int(value_71)
                value_72 = int(value_71) & ((1 << 64) - 1)
                if value_69 < 0 or value_72 < value_69 or value_72 > len(value_67.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_73 = _roots.keep(bytearray())
                for value_74 in range(value_69, value_72):
                    value_75 = _roots.keep(value_67.cells[value_74].get())
                    if not (0 <= value_75 <= 65535) or int(value_75) != value_75:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_76 = _roots.keep(int(value_75))
                    value_73.append(value_76 & 255)
                    value_73.append(value_76 >> 8)
                try:
                    value_77 = value_73.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_78 = local_t2p_l8021_190f22b7ec_34
                value_79 = value_77 + value_78
                return value_79
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_jsNodeValidateInte_1093284a45 = False
def fn_t2p_rt_node_errors_ts_jsNodeValidateInte_1093284a45(state, local_t2p_l8023_7a5a665339_0, local_t2p_l8024_85b9e5c6cf_1, local_t2p_l8025_d5185f4699_2, local_t2p_l8026_16c53be827_3) -> float:
    "Generated function: fn_t2p_rt_node_errors_ts_jsNodeValidateInte_1093284a45"
    global _linked_fn_t2p_rt_node_errors_ts_jsNodeValidateInte_1093284a45, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_errors_ts_jsNodeValidateInte_1093284a45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_errors_ts_jsNodeValidateInte_1093284a45 = True
    with state._heap.frame(state, (local_t2p_l8023_7a5a665339_0, local_t2p_l8024_85b9e5c6cf_1, local_t2p_l8025_d5185f4699_2, local_t2p_l8026_16c53be827_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8023_7a5a665339_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 != 3
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l8024_85b9e5c6cf_1.get()
                        value_12 = "The \"" + value_11
                        value_13 = value_12 + "\" argument must be of type number. Received "
                        value_14 = local_t2p_l8023_7a5a665339_0.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_16)
                        value_18 = value_13 + value_17
                        value_19 = value_18 + ""
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_9, value_10, value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_22)
                        _roots.operands[-1].append(value_23)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_24 = local_t2p_l8023_7a5a665339_0.get()
                if value_24.tag != 3:
                    raise PortableFault(1, None)
                value_25 = value_24._read(0)
                local_t2p_l8027_effbc7f02f_25 = value_25
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_27 = local_t2p_l8027_effbc7f02f_25
                value_28 = local_t2p_l8027_effbc7f02f_25
                value_29 = value_27 != value_28
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l8027_effbc7f02f_25
                    if 0.0 == 0.0:
                        value_32 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_32 = 1.0 / 0.0
                    value_33 = value_31 == value_32
                    value_30 = value_33
                value_34 = value_30
                if not value_30:
                    value_35 = local_t2p_l8027_effbc7f02f_25
                    value_36 = _roots.keep(-(1.0))
                    if 0.0 == 0.0:
                        value_37 = float('nan') if value_36 == 0.0 or math.isnan(value_36) else math.copysign(float('inf'), value_36 * math.copysign(1.0, 0.0))
                    else:
                        value_37 = value_36 / 0.0
                    value_38 = value_35 == value_37
                    value_34 = value_38
                value_39 = value_34
                if not value_34:
                    value_40 = local_t2p_l8027_effbc7f02f_25
                    if 1.0 == 0.0:
                        value_41 = float('nan')
                    else:
                        try:
                            value_41 = math.fmod(value_40, 1.0)
                        except ValueError:
                            value_41 = float('nan')
                    value_42 = value_41 != 0.0
                    value_39 = value_42
                if value_39:
                    with _roots.heap.statement_context:
                        value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_45)
                        value_46 = local_t2p_l8024_85b9e5c6cf_1.get()
                        value_47 = "The value of \"" + value_46
                        value_48 = value_47 + "\" is out of range. It must be an integer. Received "
                        value_49 = local_t2p_l8027_effbc7f02f_25
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_50)
                        value_52 = value_48 + value_51
                        value_53 = value_52 + ""
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_44, value_45, value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_56)
                        _roots.operands[-1].append(value_57)
                else:
                    with _roots.heap.statement_context:
                        value_58 = local_t2p_l8027_effbc7f02f_25
                        value_59 = local_t2p_l8025_d5185f4699_2.get()
                        value_60 = value_58 < value_59
                        value_61 = value_60
                        if not value_60:
                            value_62 = local_t2p_l8027_effbc7f02f_25
                            value_63 = local_t2p_l8026_16c53be827_3.get()
                            value_64 = value_62 > value_63
                            value_61 = value_64
                        if value_61:
                            with _roots.heap.statement_context:
                                value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell("ERR_OUT_OF_RANGE")
                                _roots.operands[-1].append(value_67)
                                value_68 = local_t2p_l8024_85b9e5c6cf_1.get()
                                value_69 = "The value of \"" + value_68
                                value_70 = value_69 + "\" is out of range. It must be >= "
                                with _roots.heap.scope_context:
                                    try:
                                        value_71 = local_t2p_l8025_d5185f4699_2.get()
                                        local_t2p_l8028_c01bcf3527_71 = value_71
                                    finally:
                                        _roots.heap.poll()
                                    value_73 = local_t2p_l8028_c01bcf3527_71
                                    value_74 = value_73 == 0.0
                                    if value_74:
                                        value_75 = "0"
                                    else:
                                        value_76 = local_t2p_l8028_c01bcf3527_71
                                        value_77 = _roots.keep(_t2p_float_text(value_76, 64, "Decimal"))
                                        value_75 = value_77
                                    value_78 = _roots.keep(value_75)
                                value_79 = value_70 + value_78
                                value_80 = value_79 + " && <= "
                                with _roots.heap.scope_context:
                                    try:
                                        value_81 = local_t2p_l8026_16c53be827_3.get()
                                        local_t2p_l8029_102766c9fe_81 = value_81
                                    finally:
                                        _roots.heap.poll()
                                    value_83 = local_t2p_l8029_102766c9fe_81
                                    value_84 = value_83 == 0.0
                                    if value_84:
                                        value_85 = "0"
                                    else:
                                        value_86 = local_t2p_l8029_102766c9fe_81
                                        value_87 = _roots.keep(_t2p_float_text(value_86, 64, "Decimal"))
                                        value_85 = value_87
                                    value_88 = _roots.keep(value_85)
                                value_89 = value_80 + value_88
                                value_90 = value_89 + ". Received "
                                value_91 = local_t2p_l8027_effbc7f02f_25
                                value_92 = _Cell(value_91)
                                _roots.operands[-1].append(value_92)
                                value_93 = fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_92)
                                value_94 = value_90 + value_93
                                value_95 = value_94 + ""
                                value_96 = _Cell(value_95)
                                _roots.operands[-1].append(value_96)
                                value_97 = fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_66, value_67, value_96)
                                _roots.operands[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _roots.operands[-1].append(value_98)
                                value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_98)
                                _roots.operands[-1].append(value_99)
                        else:
                            pass
            try:
                value_100 = local_t2p_l8027_effbc7f02f_25
                return value_100
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_systemErrorGuard_7_702136e1c9 = False
def fn_t2p_rt_node_errors_ts_systemErrorGuard_7_702136e1c9(state, local_t2p_l8030_8496a59b03_0, local_t2p_l8031_2ba4f5fc4f_1):
    "Generated function: fn_t2p_rt_node_errors_ts_systemErrorGuard_7_702136e1c9"
    global _linked_fn_t2p_rt_node_errors_ts_systemErrorGuard_7_702136e1c9, unit_51fda80c043a, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_errors_ts_systemErrorGuard_7_702136e1c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_errors_ts_systemErrorGuard_7_702136e1c9 = True
    with state._heap.frame(state, (local_t2p_l8030_8496a59b03_0, local_t2p_l8031_2ba4f5fc4f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8030_8496a59b03_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8031_2ba4f5fc4f_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = state.global_t2p_rt_node_errors_ts_systemErrorKeys_68_da29a67cdc.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_5, value_7, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l8032_8c8cc96bd3_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l8032_8c8cc96bd3_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("toPrimitive")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("toStringTag")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_18, value_21], 2))
                        local_t2p_l8033_80d9422ba5_22 = _roots.bind(_Cell(value_22))
                    value_24 = _roots.keep(local_t2p_l8033_80d9422ba5_22)
                    value_25 = _roots.keep(value_24)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_15, value_26)
                _roots.operands[-1].append(value_27)
            try:
                value_28 = local_t2p_l8032_8c8cc96bd3_11.get()
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_systemErrorChain_7_0712044381 = False
def fn_t2p_rt_node_errors_ts_systemErrorChain_7_0712044381(state):
    "Generated function: fn_t2p_rt_node_errors_ts_systemErrorChain_7_0712044381"
    global _linked_fn_t2p_rt_node_errors_ts_systemErrorChain_7_0712044381, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_errors_ts_systemErrorChain_7_0712044381:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_errors_ts_systemErrorChain_7_0712044381 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_errors_ts_systemErrorPrototy_4bc5330f83.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_node_errors_ts_systemErrorPrototy_4bc5330f83.get()
                        value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                        _roots.operands[0].append(value_5)
                        return value_5
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("prototype")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l8034_b6bdbe5743_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8035_e3fc8e3d2b_10 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l8035_e3fc8e3d2b_10
                            value_13 = value_12 < 3.0
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_15 = local_t2p_l8034_b6bdbe5743_9.get()
                                    _roots.operands[-1].append(value_15)
                                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                    _roots.operands[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _roots.operands[-1].append(value_17)
                                    value_18 = _Cell("Node system error prototype")
                                    _roots.operands[-1].append(value_18)
                                    value_19 = fn_t2p_rt_node_errors_ts_systemErrorGuard_7_702136e1c9(state, value_17, value_18)
                                    _roots.operands[-1].append(value_19)
                                    local_t2p_l8036_e52a0f1d12_19 = _roots.bind(_Cell(value_19))
                                with _roots.heap.statement_context:
                                    value_21 = local_t2p_l8036_e52a0f1d12_19.get()
                                    _roots.operands[-1].append(value_21)
                                    value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                                    value_23 = value_22 != 6
                                    if value_23:
                                        def value_24():
                                            nonlocal local_t2p_l8035_e3fc8e3d2b_10
                                            with _roots.heap.statement_context:
                                                value_25 = _Cell("t2p: missing Node system error prototype")
                                                _roots.operands[-1].append(value_25)
                                                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                                                _roots.operands[-1].append(value_26)
                                                raise _Return(value_26)
                                        value_24()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_27 = local_t2p_l8035_e3fc8e3d2b_10
                                    value_28 = value_27 == 0.0
                                    if value_28:
                                        def value_29():
                                            nonlocal local_t2p_l8035_e3fc8e3d2b_10
                                            with _roots.heap.statement_context:
                                                value_30 = local_t2p_l8036_e52a0f1d12_19.get()
                                                _roots.operands[-1].append(value_30)
                                                if value_30.tag != 6:
                                                    raise PortableFault(1, None)
                                                value_31 = value_30._read(0)
                                                _roots.operands[-1].append(value_31)
                                                value_32 = _Cell(value_31)
                                                _roots.operands[-1].append(value_32)
                                                value_33 = _Cell("toString")
                                                _roots.operands[-1].append(value_33)
                                                value_34 = _Cell("toString")
                                                _roots.operands[-1].append(value_34)
                                                value_35 = _Cell(0.0)
                                                _roots.operands[-1].append(value_35)
                                                def value_36():
                                                    def invoke(argument0, argument1):
                                                        return fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3(state, _Cell(argument0), _Cell(argument1))
                                                    def clone():
                                                        return value_36()
                                                    return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3), (state, ))
                                                value_37 = _roots.keep(value_36())
                                                value_38 = _Cell(value_37)
                                                _roots.operands[-1].append(value_38)
                                                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_34, value_35, value_38)
                                                _roots.operands[-1].append(value_39)
                                                value_40 = _Cell(value_39)
                                                _roots.operands[-1].append(value_40)
                                                value_41 = _Cell(False)
                                                _roots.operands[-1].append(value_41)
                                                value_42 = _Cell(True)
                                                _roots.operands[-1].append(value_42)
                                                value_43 = _Cell(True)
                                                _roots.operands[-1].append(value_43)
                                                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_32, value_33, value_40, value_41, value_42, value_43)
                                        value_29()
                                    else:
                                        pass
                                try:
                                    value_45 = local_t2p_l8036_e52a0f1d12_19.get()
                                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                    local_t2p_l8034_b6bdbe5743_9.value = _storage._store_37f69ecb266d05(local_t2p_l8034_b6bdbe5743_9.value, value_46)
                                finally:
                                    _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_47 = local_t2p_l8035_e3fc8e3d2b_10
                                value_48 = value_47 + 1.0
                                local_t2p_l8035_e3fc8e3d2b_10 = value_48
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_49 = local_t2p_l8034_b6bdbe5743_9.get()
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                state.global_t2p_rt_node_errors_ts_systemErrorPrototy_4bc5330f83.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_errors_ts_systemErrorPrototy_4bc5330f83.value, value_50)
            finally:
                _roots.heap.poll()
            try:
                value_51 = local_t2p_l8034_b6bdbe5743_9.get()
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6 = False
def fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6(state, local_t2p_l8037_a63d3145ad_0, local_t2p_l8038_4a1c1ccfd0_1, local_t2p_l8039_ddf6ce9f8b_2, local_t2p_l8040_0bc78e8a0a_3, local_t2p_l8041_b84e7f7368_4, local_t2p_l8042_b2a781f472_5, local_t2p_l8043_a267261aa7_6):
    "Generated function: fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6"
    global _linked_fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6 = True
    with state._heap.frame(state, (local_t2p_l8037_a63d3145ad_0, local_t2p_l8038_4a1c1ccfd0_1, local_t2p_l8039_ddf6ce9f8b_2, local_t2p_l8040_0bc78e8a0a_3, local_t2p_l8041_b84e7f7368_4, local_t2p_l8042_b2a781f472_5, local_t2p_l8043_a267261aa7_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = fn_t2p_rt_node_errors_ts_systemErrorChain_7_0712044381(state)
                _roots.operands[-1].append(value_8)
                local_t2p_l8044_2448fe8c62_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l8038_4a1c1ccfd0_1.get()
                value_13 = "" + value_12
                value_14 = value_13 + ": "
                value_15 = local_t2p_l8042_b2a781f472_5.get()
                value_16 = value_14 + value_15
                value_17 = value_16 + " returned "
                value_18 = local_t2p_l8039_ddf6ce9f8b_2.get()
                value_19 = value_17 + value_18
                value_20 = value_19 + " ("
                value_21 = local_t2p_l8040_0bc78e8a0a_3.get()
                value_22 = value_20 + value_21
                value_23 = value_22 + ") "
                value_24 = local_t2p_l8041_b84e7f7368_4.get()
                value_25 = value_23 + value_24
                value_26 = value_25 + ""
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_11, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l8045_6ddb93af8a_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_30)
                local_t2p_l8046_9ce1e99486_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8044_2448fe8c62_8.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell("Node system error")
                _roots.operands[-1].append(value_35)
                value_36 = fn_t2p_rt_node_errors_ts_systemErrorGuard_7_702136e1c9(state, value_34, value_35)
                _roots.operands[-1].append(value_36)
                local_t2p_l8047_06e5ef0c0f_36 = _roots.bind(_Cell(value_36))
            with _roots.heap.statement_context:
                value_38 = local_t2p_l8045_6ddb93af8a_28.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._read_tag_37f69ecb266d05(value_38, _roots.operands[-1])
                value_40 = value_39 != 6
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l8046_9ce1e99486_30.get()
                    _roots.operands[-1].append(value_42)
                    value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                    value_44 = value_43 != 6
                    value_41 = value_44
                value_45 = value_41
                if not value_41:
                    value_46 = local_t2p_l8047_06e5ef0c0f_36.get()
                    _roots.operands[-1].append(value_46)
                    value_47 = _storage._read_tag_37f69ecb266d05(value_46, _roots.operands[-1])
                    value_48 = value_47 != 6
                    value_45 = value_48
                if value_45:
                    with _roots.heap.statement_context:
                        value_49 = _Cell("t2p: missing Node system error storage")
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_49)
                        _roots.operands[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
                else:
                    pass
            with _roots.heap.statement_context:
                value_51 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_51)
                if value_51.tag != 6:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell("code")
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l8039_ddf6ce9f8b_2.get()
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(True)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(True)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(True)
                _roots.operands[-1].append(value_61)
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_53, value_54, value_58, value_59, value_60, value_61)
            with _roots.heap.statement_context:
                value_63 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_63)
                if value_63.tag != 6:
                    raise PortableFault(1, None)
                value_64 = value_63._read(0)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = _Cell("message")
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l8040_0bc78e8a0a_3.get()
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_68)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(True)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(True)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(True)
                _roots.operands[-1].append(value_73)
                value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_65, value_66, value_70, value_71, value_72, value_73)
            with _roots.heap.statement_context:
                value_75 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_75)
                if value_75.tag != 6:
                    raise PortableFault(1, None)
                value_76 = value_75._read(0)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell("path")
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l8041_b84e7f7368_4.get()
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_80)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(True)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(True)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(True)
                _roots.operands[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_77, value_78, value_82, value_83, value_84, value_85)
            with _roots.heap.statement_context:
                value_87 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_87)
                if value_87.tag != 6:
                    raise PortableFault(1, None)
                value_88 = value_87._read(0)
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell("syscall")
                _roots.operands[-1].append(value_90)
                value_91 = local_t2p_l8042_b2a781f472_5.get()
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_92)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell(True)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(True)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(True)
                _roots.operands[-1].append(value_97)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_89, value_90, value_94, value_95, value_96, value_97)
            with _roots.heap.statement_context:
                value_99 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_99)
                if value_99.tag != 6:
                    raise PortableFault(1, None)
                value_100 = value_99._read(0)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell("errno")
                _roots.operands[-1].append(value_102)
                value_103 = local_t2p_l8043_a267261aa7_6.get()
                value_104 = value_103
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_104,))
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(True)
                _roots.operands[-1].append(value_107)
                value_108 = _Cell(True)
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(True)
                _roots.operands[-1].append(value_109)
                value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_101, value_102, value_106, value_107, value_108, value_109)
            try:
                value_111 = None
                try:
                    value_113 = local_t2p_l8045_6ddb93af8a_28.get()
                    if value_113.tag != 6:
                        raise PortableFault(1, None)
                    value_114 = value_113._read(0)
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_115 = value_114.get()
                    value_112 = value_115
                except PortableFault as value_116:
                    value_111 = value_116
                    value_112 = None
                value_117 = local_t2p_l8044_2448fe8c62_8.get()
                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                if value_111 is not None:
                    raise value_111
                value_112._cell(0).value = _storage._store_37f69ecb266d05(value_112._cell(0).value, value_118)
            finally:
                _roots.heap.poll()
            try:
                value_119 = None
                try:
                    value_121 = local_t2p_l8045_6ddb93af8a_28.get()
                    if value_121.tag != 6:
                        raise PortableFault(1, None)
                    value_122 = value_121._read(0)
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122.get()
                    value_120 = value_123
                except PortableFault as value_124:
                    value_119 = value_124
                    value_120 = None
                value_125 = local_t2p_l8047_06e5ef0c0f_36.get()
                if value_125.tag != 6:
                    raise PortableFault(1, None)
                value_126 = value_125._read(0)
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126.get()
                value_128 = (value_127._fields[5].get() if value_127._addressed & (1 << 5) else value_127._fields[5])
                value_129 = _storage._copy_798546d244897c(value_128, False)
                if value_119 is not None:
                    raise value_119
                value_120._cell(5).value = _storage._store_798546d244897c(value_120._cell(5).value, value_129)
            finally:
                _roots.heap.poll()
            try:
                value_130 = None
                try:
                    value_132 = local_t2p_l8045_6ddb93af8a_28.get()
                    if value_132.tag != 6:
                        raise PortableFault(1, None)
                    value_133 = value_132._read(0)
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133.get()
                    value_131 = value_134
                except PortableFault as value_135:
                    value_130 = value_135
                    value_131 = None
                if value_130 is not None:
                    raise value_130
                value_131._cell(7).value = "Error"
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_136 = local_t2p_l8045_6ddb93af8a_28.get()
                _roots.operands[-1].append(value_136)
                if value_136.tag != 6:
                    raise PortableFault(1, None)
                value_137 = value_136._read(0)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = _Cell("code")
                _roots.operands[-1].append(value_139)
                value_140 = local_t2p_l8037_a63d3145ad_0.get()
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_141)
                _roots.operands[-1].append(value_142)
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = _Cell(True)
                _roots.operands[-1].append(value_144)
                value_145 = _Cell(True)
                _roots.operands[-1].append(value_145)
                value_146 = _Cell(True)
                _roots.operands[-1].append(value_146)
                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_138, value_139, value_143, value_144, value_145, value_146)
            with _roots.heap.statement_context:
                value_148 = local_t2p_l8045_6ddb93af8a_28.get()
                _roots.operands[-1].append(value_148)
                if value_148.tag != 6:
                    raise PortableFault(1, None)
                value_149 = value_148._read(0)
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                value_151 = _Cell("name")
                _roots.operands[-1].append(value_151)
                value_152 = _Cell("SystemError")
                _roots.operands[-1].append(value_152)
                value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_152)
                _roots.operands[-1].append(value_153)
                value_154 = _Cell(value_153)
                _roots.operands[-1].append(value_154)
                value_155 = _Cell(False)
                _roots.operands[-1].append(value_155)
                value_156 = _Cell(True)
                _roots.operands[-1].append(value_156)
                value_157 = _Cell(True)
                _roots.operands[-1].append(value_157)
                value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_150, value_151, value_154, value_155, value_156, value_157)
            with _roots.heap.statement_context:
                value_159 = local_t2p_l8045_6ddb93af8a_28.get()
                _roots.operands[-1].append(value_159)
                if value_159.tag != 6:
                    raise PortableFault(1, None)
                value_160 = value_159._read(0)
                _roots.operands[-1].append(value_160)
                value_161 = _Cell(value_160)
                _roots.operands[-1].append(value_161)
                value_162 = _Cell("info")
                _roots.operands[-1].append(value_162)
                value_163 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_163)
                value_164 = _storage._copy_37f69ecb266d05(value_163, False)
                _roots.operands[-1].append(value_164)
                value_165 = _Cell(value_164)
                _roots.operands[-1].append(value_165)
                value_166 = _Cell(True)
                _roots.operands[-1].append(value_166)
                value_167 = _Cell(False)
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(True)
                _roots.operands[-1].append(value_168)
                value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_161, value_162, value_165, value_166, value_167, value_168)
            with _roots.heap.statement_context:
                value_170 = local_t2p_l8045_6ddb93af8a_28.get()
                _roots.operands[-1].append(value_170)
                if value_170.tag != 6:
                    raise PortableFault(1, None)
                value_171 = value_170._read(0)
                _roots.operands[-1].append(value_171)
                value_172 = _Cell(value_171)
                _roots.operands[-1].append(value_172)
                value_173 = _Cell("errno")
                _roots.operands[-1].append(value_173)
                value_174 = _Cell("get")
                _roots.operands[-1].append(value_174)
                value_175 = _Cell(0.0)
                _roots.operands[-1].append(value_175)
                value_176 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_176)
                value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                _roots.operands[-1].append(value_177)
                value_178 = _Cell(value_177)
                _roots.operands[-1].append(value_178)
                def value_179(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_180 = capture0.get()
                        value_181 = _storage._copy_37f69ecb266d05(value_180, True)
                        value_182 = _Cell(value_181)
                        return value_179(value_182)
                    return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9), (state, capture0,))
                value_183 = _roots.keep(value_179(value_178))
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                value_185 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_174, value_175, value_184)
                _roots.operands[-1].append(value_185)
                value_186 = _Cell(value_185)
                _roots.operands[-1].append(value_186)
                value_187 = _Cell("set")
                _roots.operands[-1].append(value_187)
                value_188 = _Cell(1.0)
                _roots.operands[-1].append(value_188)
                value_189 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_189)
                value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                _roots.operands[-1].append(value_190)
                value_191 = _Cell(value_190)
                _roots.operands[-1].append(value_191)
                def value_192(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_193 = capture0.get()
                        value_194 = _storage._copy_37f69ecb266d05(value_193, True)
                        value_195 = _Cell(value_194)
                        return value_192(value_195)
                    return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a), (state, capture0,))
                value_196 = _roots.keep(value_192(value_191))
                value_197 = _Cell(value_196)
                _roots.operands[-1].append(value_197)
                value_198 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_187, value_188, value_197)
                _roots.operands[-1].append(value_198)
                value_199 = _Cell(value_198)
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(True)
                _roots.operands[-1].append(value_200)
                value_201 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_172, value_173, value_186, value_199, value_200)
            with _roots.heap.statement_context:
                value_202 = local_t2p_l8045_6ddb93af8a_28.get()
                _roots.operands[-1].append(value_202)
                if value_202.tag != 6:
                    raise PortableFault(1, None)
                value_203 = value_202._read(0)
                _roots.operands[-1].append(value_203)
                value_204 = _Cell(value_203)
                _roots.operands[-1].append(value_204)
                value_205 = _Cell("syscall")
                _roots.operands[-1].append(value_205)
                value_206 = _Cell("get")
                _roots.operands[-1].append(value_206)
                value_207 = _Cell(0.0)
                _roots.operands[-1].append(value_207)
                value_208 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_208)
                value_209 = _storage._copy_37f69ecb266d05(value_208, False)
                _roots.operands[-1].append(value_209)
                value_210 = _Cell(value_209)
                _roots.operands[-1].append(value_210)
                def value_211(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_212 = capture0.get()
                        value_213 = _storage._copy_37f69ecb266d05(value_212, True)
                        value_214 = _Cell(value_213)
                        return value_211(value_214)
                    return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4), (state, capture0,))
                value_215 = _roots.keep(value_211(value_210))
                value_216 = _Cell(value_215)
                _roots.operands[-1].append(value_216)
                value_217 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_206, value_207, value_216)
                _roots.operands[-1].append(value_217)
                value_218 = _Cell(value_217)
                _roots.operands[-1].append(value_218)
                value_219 = _Cell("set")
                _roots.operands[-1].append(value_219)
                value_220 = _Cell(1.0)
                _roots.operands[-1].append(value_220)
                value_221 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_221)
                value_222 = _storage._copy_37f69ecb266d05(value_221, False)
                _roots.operands[-1].append(value_222)
                value_223 = _Cell(value_222)
                _roots.operands[-1].append(value_223)
                def value_224(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_225 = capture0.get()
                        value_226 = _storage._copy_37f69ecb266d05(value_225, True)
                        value_227 = _Cell(value_226)
                        return value_224(value_227)
                    return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f), (state, capture0,))
                value_228 = _roots.keep(value_224(value_223))
                value_229 = _Cell(value_228)
                _roots.operands[-1].append(value_229)
                value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_219, value_220, value_229)
                _roots.operands[-1].append(value_230)
                value_231 = _Cell(value_230)
                _roots.operands[-1].append(value_231)
                value_232 = _Cell(True)
                _roots.operands[-1].append(value_232)
                value_233 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_204, value_205, value_218, value_231, value_232)
            with _roots.heap.statement_context:
                value_234 = local_t2p_l8045_6ddb93af8a_28.get()
                _roots.operands[-1].append(value_234)
                if value_234.tag != 6:
                    raise PortableFault(1, None)
                value_235 = value_234._read(0)
                _roots.operands[-1].append(value_235)
                value_236 = _Cell(value_235)
                _roots.operands[-1].append(value_236)
                value_237 = _Cell("path")
                _roots.operands[-1].append(value_237)
                value_238 = _Cell("get")
                _roots.operands[-1].append(value_238)
                value_239 = _Cell(0.0)
                _roots.operands[-1].append(value_239)
                value_240 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_240)
                value_241 = _storage._copy_37f69ecb266d05(value_240, False)
                _roots.operands[-1].append(value_241)
                value_242 = _Cell(value_241)
                _roots.operands[-1].append(value_242)
                def value_243(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_244 = capture0.get()
                        value_245 = _storage._copy_37f69ecb266d05(value_244, True)
                        value_246 = _Cell(value_245)
                        return value_243(value_246)
                    return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1), (state, capture0,))
                value_247 = _roots.keep(value_243(value_242))
                value_248 = _Cell(value_247)
                _roots.operands[-1].append(value_248)
                value_249 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_238, value_239, value_248)
                _roots.operands[-1].append(value_249)
                value_250 = _Cell(value_249)
                _roots.operands[-1].append(value_250)
                value_251 = _Cell("set")
                _roots.operands[-1].append(value_251)
                value_252 = _Cell(1.0)
                _roots.operands[-1].append(value_252)
                value_253 = local_t2p_l8046_9ce1e99486_30.get()
                _roots.operands[-1].append(value_253)
                value_254 = _storage._copy_37f69ecb266d05(value_253, False)
                _roots.operands[-1].append(value_254)
                value_255 = _Cell(value_254)
                _roots.operands[-1].append(value_255)
                def value_256(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_257 = capture0.get()
                        value_258 = _storage._copy_37f69ecb266d05(value_257, True)
                        value_259 = _Cell(value_258)
                        return value_256(value_259)
                    return _Function(fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430, invoke, clone, state._function_code(fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430), (state, capture0,))
                value_260 = _roots.keep(value_256(value_255))
                value_261 = _Cell(value_260)
                _roots.operands[-1].append(value_261)
                value_262 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_251, value_252, value_261)
                _roots.operands[-1].append(value_262)
                value_263 = _Cell(value_262)
                _roots.operands[-1].append(value_263)
                value_264 = _Cell(True)
                _roots.operands[-1].append(value_264)
                value_265 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_236, value_237, value_250, value_263, value_264)
            try:
                value_266 = local_t2p_l8045_6ddb93af8a_28.get()
                value_267 = _storage._copy_37f69ecb266d05(value_266, False)
                _roots.operands[0].append(value_267)
                return value_267
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_errors_ts_t2p_static_fn_1497_12e72439f4(state, local_t2p_l8048_03f529ab2e_0, local_t2p_l8049_e5dd5883e7_1, local_t2p_l8050_81a0df839e_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_1497_12e72439f4"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l8048_03f529ab2e_0.get()
            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8048_03f529ab2e_0, local_t2p_l8049_e5dd5883e7_1, local_t2p_l8050_81a0df839e_2, _leaf_result))

def fn_t2p_rt_node_errors_ts_t2p_static_fn_1660_470969f6d4(state, local_t2p_l8051_0a4b56c880_0, local_t2p_l8052_34b7fbb029_1, local_t2p_l8053_899a3befe5_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_1660_470969f6d4"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l8051_0a4b56c880_0.get()
            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8051_0a4b56c880_0, local_t2p_l8052_34b7fbb029_1, local_t2p_l8053_899a3befe5_2, _leaf_result))

_linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345 = False
def fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345(state, local_t2p_l8054_9a0c3feb05_0, local_t2p_l8055_b323ae9f46_1, local_t2p_l8056_69d0a8fc93_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345"
    global _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345, unit_8bbb157562b1, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1810_d46569a345 = True
    with state._heap.frame(state, (local_t2p_l8054_9a0c3feb05_0, local_t2p_l8055_b323ae9f46_1, local_t2p_l8056_69d0a8fc93_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8055_b323ae9f46_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("name")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_9)
                value_11 = "" + value_10
                value_12 = value_11 + " ["
                value_13 = local_t2p_l8054_9a0c3feb05_0.get()
                value_14 = value_12 + value_13
                value_15 = value_14 + "]: "
                value_16 = local_t2p_l8055_b323ae9f46_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("message")
                _roots.operands[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_21)
                value_23 = value_15 + value_22
                value_24 = value_23 + ""
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_25)
                _roots.operands[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3 = False
def fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3(state, local_t2p_l8057_debb867ce3_0, local_t2p_l8058_a9ce544794_1):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3"
    global _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3, unit_8bbb157562b1, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_7955_97a3ffc8b3 = True
    with state._heap.frame(state, (local_t2p_l8057_debb867ce3_0, local_t2p_l8058_a9ce544794_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8057_debb867ce3_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("name")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_8)
                value_10 = "" + value_9
                value_11 = value_10 + " ["
                value_12 = local_t2p_l8057_debb867ce3_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("code")
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_17)
                value_19 = value_11 + value_18
                value_20 = value_19 + "]: "
                value_21 = local_t2p_l8057_debb867ce3_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("message")
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_26)
                value_28 = value_20 + value_27
                value_29 = value_28 + ""
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_30)
                _roots.operands[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9 = False
def fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9(state, local_t2p_l8059_1af47646b7_0, local_t2p_l8060_7747c679ad_1, local_t2p_l8061_704f8762e1_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9"
    global _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_9835_d26a2db7d9 = True
    with state._heap.frame(state, (local_t2p_l8059_1af47646b7_0, local_t2p_l8060_7747c679ad_1, local_t2p_l8061_704f8762e1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8059_1af47646b7_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("errno")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a = False
def fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a(state, local_t2p_l8062_6831ee8103_0, local_t2p_l8063_6712e6817b_1, local_t2p_l8064_b3746c63d8_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a"
    global _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_9940_b329528e0a = True
    with state._heap.frame(state, (local_t2p_l8062_6831ee8103_0, local_t2p_l8063_6712e6817b_1, local_t2p_l8064_b3746c63d8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8062_6831ee8103_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("errno")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l8064_b3746c63d8_2.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(len(value_9.cells))
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 > 0.0
                if value_13:
                    value_15 = local_t2p_l8064_b3746c63d8_2.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _roots.keep(0.0)
                    if math.isnan(value_17):
                        value_17 = 0
                    elif math.isinf(value_17):
                        value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                    else:
                        value_17 = int(value_17)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    if value_18 < 0 or value_18 >= len(value_16.cells):
                        raise PortableFault(1, None)
                    value_19 = value_16.cells[value_18].get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_14 = value_20
                else:
                    value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_21)
                    value_14 = value_21
                value_22 = _Cell(value_14)
                _roots.operands[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_6, value_7, value_22)
            with _roots.heap.statement_context:
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4 = False
def fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4(state, local_t2p_l8065_bb006ece26_0, local_t2p_l8066_f0624d7e18_1, local_t2p_l8067_c385a03c1e_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4"
    global _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1016_a95ec8e7b4 = True
    with state._heap.frame(state, (local_t2p_l8065_bb006ece26_0, local_t2p_l8066_f0624d7e18_1, local_t2p_l8067_c385a03c1e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8065_bb006ece26_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("syscall")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f = False
def fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f(state, local_t2p_l8068_29b023d853_0, local_t2p_l8069_2f1479a298_1, local_t2p_l8070_12d4173156_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f"
    global _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1026_be07bea58f = True
    with state._heap.frame(state, (local_t2p_l8068_29b023d853_0, local_t2p_l8069_2f1479a298_1, local_t2p_l8070_12d4173156_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8068_29b023d853_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("syscall")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l8070_12d4173156_2.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(len(value_9.cells))
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 > 0.0
                if value_13:
                    value_15 = local_t2p_l8070_12d4173156_2.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _roots.keep(0.0)
                    if math.isnan(value_17):
                        value_17 = 0
                    elif math.isinf(value_17):
                        value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                    else:
                        value_17 = int(value_17)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    if value_18 < 0 or value_18 >= len(value_16.cells):
                        raise PortableFault(1, None)
                    value_19 = value_16.cells[value_18].get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_14 = value_20
                else:
                    value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_21)
                    value_14 = value_21
                value_22 = _Cell(value_14)
                _roots.operands[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_6, value_7, value_22)
            with _roots.heap.statement_context:
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1 = False
def fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1(state, local_t2p_l8071_61e1548551_0, local_t2p_l8072_0e3f3c9672_1, local_t2p_l8073_c3021dadfc_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1"
    global _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1048_2e398b6eb1 = True
    with state._heap.frame(state, (local_t2p_l8071_61e1548551_0, local_t2p_l8072_0e3f3c9672_1, local_t2p_l8073_c3021dadfc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8071_61e1548551_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("path")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l8074_9871ddf8ed_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8074_9871ddf8ed_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l8074_9871ddf8ed_8.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                    value_16 = value_15 == 1
                    value_13 = value_16
                value_17 = value_13
                if not value_13:
                    value_18 = local_t2p_l8074_9871ddf8ed_8.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                    value_20 = value_19 == 4
                    value_17 = value_20
                if value_17:
                    try:
                        value_21 = local_t2p_l8074_9871ddf8ed_8.get()
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[0].append(value_22)
                        return value_22
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = _Cell("t2p: Node system error path conversion requires its original value protocol")
                _roots.operands[-1].append(value_23)
                value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430 = False
def fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430(state, local_t2p_l8075_ad8a26d0ae_0, local_t2p_l8076_ac7d44243c_1, local_t2p_l8077_e43a3677b4_2):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430"
    global _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_errors_ts_t2p_static_fn_1082_a7186ed430 = True
    with state._heap.frame(state, (local_t2p_l8075_ad8a26d0ae_0, local_t2p_l8076_ac7d44243c_1, local_t2p_l8077_e43a3677b4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8077_e43a3677b4_2.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 > 0.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l8077_e43a3677b4_2.get()
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _roots.keep(0.0)
                    if math.isnan(value_13):
                        value_13 = 0
                    elif math.isinf(value_13):
                        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                    else:
                        value_13 = int(value_13)
                    value_14 = int(value_13) & ((1 << 64) - 1)
                    if value_14 < 0 or value_14 >= len(value_12.cells):
                        raise PortableFault(1, None)
                    value_15 = value_12.cells[value_14].get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_17)
                    value_10 = value_18
                if value_10:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("t2p: Node system error path assignment requires the original Buffer protocol")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_19)
                        _roots.operands[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l8075_ad8a26d0ae_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("path")
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_23, value_24, value_26)
            with _roots.heap.statement_context:
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_errors_ts_prototypes_649___i_7fb49a58c8(state):
    "Generated function: fn_t2p_rt_node_errors_ts_prototypes_649___i_7fb49a58c8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45825_d53509850c_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45825_d53509850c_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_errors_ts_systemErrorPrototy_05b338a976 = False
def fn_t2p_rt_node_errors_ts_systemErrorPrototy_05b338a976(state):
    "Generated function: fn_t2p_rt_node_errors_ts_systemErrorPrototy_05b338a976"
    global _linked_fn_t2p_rt_node_errors_ts_systemErrorPrototy_05b338a976, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_errors_ts_systemErrorPrototy_05b338a976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_errors_ts_systemErrorPrototy_05b338a976 = True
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

def fn_t2p_rt_node_errors_ts_systemErrorKeys_68_f3f9857b23(state):
    "Generated function: fn_t2p_rt_node_errors_ts_systemErrorKeys_68_f3f9857b23"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("message", "code", "name", "toString", "info", "errno", "syscall", "path", "dest", "cause", "valueOf", "hasOwnProperty", "propertyIsEnumerable", "then", "toJSON",)]
                        value_2 = _Vector(value_1, 15)
                        local_t2p_l45826_b202bfc7a3_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l45826_b202bfc7a3_2)
                    value_5 = _roots.keep(value_4)
                _roots.operands[0].append(value_5)
                return value_5
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_89493df3c9(state):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_89493df3c9"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_errors_ts_prototypes_649___i_7fb49a58c8(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_38c43c7ac2(state):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_38c43c7ac2"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_errors_ts_systemErrorPrototy_05b338a976(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_0dc5c4bf4b(state):
    "Generated function: fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_0dc5c4bf4b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_errors_ts_systemErrorKeys_68_f3f9857b23(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
