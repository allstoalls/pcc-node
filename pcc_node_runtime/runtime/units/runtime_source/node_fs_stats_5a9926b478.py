# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_fs_stats_ts_StatsRealm_906___6138812d10(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566363637333566373337343631373437333566373437335f7335333734363137343733353236353631366336643566333933303336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(0)

    @property
    def _slot_base_cae662172f(self):
        return self._cell(1)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(2)

    @property
    def _slot_fields_bfe5d69716(self):
        return self._cell(3)

_linked_fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128 = False
def fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128(state, local_t2p_l15011_5b8e4e3bcd_0, local_t2p_l15012_f1f1c400f8_1):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128"
    global _linked_fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128 = True
    with state._heap.frame(state, (local_t2p_l15011_5b8e4e3bcd_0, local_t2p_l15012_f1f1c400f8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15011_5b8e4e3bcd_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15011_5b8e4e3bcd_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l15011_5b8e4e3bcd_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l15011_5b8e4e3bcd_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l15012_f1f1c400f8_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                def value_22(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_11_945ff49693(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = value_23.clone() if value_23 is not None else None
                        value_25 = _Cell(value_24)
                        return value_22(value_25)
                    return _Function(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_11_945ff49693, invoke, clone, state._function_code(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_11_945ff49693), (state, capture0,))
                value_26 = _roots.keep(value_22(value_21))
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_10, value_14, value_18, value_19, value_27)
                _roots.operands[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_install_1278____7484b7abc4 = False
def fn_t2p_rt_node_fs_stats_ts_install_1278____7484b7abc4(state, local_t2p_l15013_dd2944b0df_0, local_t2p_l15014_1379e6ce91_1) -> None:
    "Generated function: fn_t2p_rt_node_fs_stats_ts_install_1278____7484b7abc4"
    global _linked_fn_t2p_rt_node_fs_stats_ts_install_1278____7484b7abc4, unit_73e301235121, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_fs_stats_ts_install_1278____7484b7abc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_fs_stats_ts_install_1278____7484b7abc4 = True
    with state._heap.frame(state, (local_t2p_l15013_dd2944b0df_0, local_t2p_l15014_1379e6ce91_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15013_dd2944b0df_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: Stats prototype storage unavailable")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15015_eb36e1719b_7 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l15015_eb36e1719b_7
                            value_10 = local_t2p_l15014_1379e6ce91_1.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            _roots.heap.poll()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l15014_1379e6ce91_1.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l15015_eb36e1719b_7
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    local_t2p_l15016_b426858938_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    _roots.heap.poll()
                                try:
                                    value_24 = local_t2p_l15016_b426858938_22.get()
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    local_t2p_l15017_e02651e933_26 = value_26
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_28 = local_t2p_l15016_b426858938_22.get()
                                    _roots.operands[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _roots.operands[-1].append(value_29)
                                    value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
                                    if value_30:
                                        def value_31():
                                            nonlocal local_t2p_l15015_eb36e1719b_7, local_t2p_l15017_e02651e933_26
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_32 = local_t2p_l15016_b426858938_22.get()
                                                    _roots.operands[-1].append(value_32)
                                                    if value_32 is None:
                                                        raise PortableFault(1, None)
                                                    value_33 = value_32.get()
                                                    _roots.operands[-1].append(value_33)
                                                    value_34 = (value_33._fields[6].get() if value_33._addressed & (1 << 6) else value_33._fields[6])
                                                    _roots.operands[-1].append(value_34)
                                                    value_35 = _Cell(value_34)
                                                    _roots.operands[-1].append(value_35)
                                                    value_36 = local_t2p_l15017_e02651e933_26
                                                    value_37 = _Cell(value_36)
                                                    _roots.operands[-1].append(value_37)
                                                    def value_38(capture0):
                                                        def invoke(argument1, argument2):
                                                            return fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320(state, capture0, _Cell(argument1), _Cell(argument2))
                                                        def clone():
                                                            value_39 = capture0.get()
                                                            value_40 = _Cell(value_39)
                                                            return value_38(value_40)
                                                        return _Function(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320, invoke, clone, state._function_code(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320), (state, capture0,))
                                                    value_41 = _roots.keep(value_38(value_37))
                                                    value_42 = _Cell(value_41)
                                                    _roots.operands[-1].append(value_42)
                                                    value_43 = fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128(state, value_35, value_42)
                                                    _roots.operands[-1].append(value_43)
                                                    local_t2p_l15018_1e8acb714c_43 = _roots.bind(_Cell(value_43))
                                                with _roots.heap.statement_context:
                                                    value_45 = local_t2p_l15016_b426858938_22.get()
                                                    _roots.operands[-1].append(value_45)
                                                    if value_45 is None:
                                                        raise PortableFault(1, None)
                                                    value_46 = value_45.get()
                                                    _roots.operands[-1].append(value_46)
                                                    value_47 = (value_46._fields[7].get() if value_46._addressed & (1 << 7) else value_46._fields[7])
                                                    _roots.operands[-1].append(value_47)
                                                    value_48 = _Cell(value_47)
                                                    _roots.operands[-1].append(value_48)
                                                    value_49 = local_t2p_l15017_e02651e933_26
                                                    value_50 = _Cell(value_49)
                                                    _roots.operands[-1].append(value_50)
                                                    def value_51(capture0):
                                                        def invoke(argument1, argument2):
                                                            return fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e(state, capture0, _Cell(argument1), _Cell(argument2))
                                                        def clone():
                                                            value_52 = capture0.get()
                                                            value_53 = _Cell(value_52)
                                                            return value_51(value_53)
                                                        return _Function(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e, invoke, clone, state._function_code(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e), (state, capture0,))
                                                    value_54 = _roots.keep(value_51(value_50))
                                                    value_55 = _Cell(value_54)
                                                    _roots.operands[-1].append(value_55)
                                                    value_56 = fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128(state, value_48, value_55)
                                                    _roots.operands[-1].append(value_56)
                                                    local_t2p_l15019_a58ac6a077_56 = _roots.bind(_Cell(value_56))
                                                with _roots.heap.statement_context:
                                                    value_58 = local_t2p_l15013_dd2944b0df_0.get()
                                                    _roots.operands[-1].append(value_58)
                                                    if value_58.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_58._read(0)
                                                    _roots.operands[-1].append(value_59)
                                                    value_60 = _Cell(value_59)
                                                    _roots.operands[-1].append(value_60)
                                                    value_61 = local_t2p_l15017_e02651e933_26
                                                    value_62 = _Cell(value_61)
                                                    _roots.operands[-1].append(value_62)
                                                    value_63 = local_t2p_l15018_1e8acb714c_43.get()
                                                    _roots.operands[-1].append(value_63)
                                                    value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                                    _roots.operands[-1].append(value_64)
                                                    value_65 = _Cell(value_64)
                                                    _roots.operands[-1].append(value_65)
                                                    value_66 = local_t2p_l15019_a58ac6a077_56.get()
                                                    _roots.operands[-1].append(value_66)
                                                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                                    _roots.operands[-1].append(value_67)
                                                    value_68 = _Cell(value_67)
                                                    _roots.operands[-1].append(value_68)
                                                    value_69 = local_t2p_l15016_b426858938_22.get()
                                                    _roots.operands[-1].append(value_69)
                                                    if value_69 is None:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69.get()
                                                    _roots.operands[-1].append(value_70)
                                                    value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                                    value_72 = _Cell(value_71)
                                                    _roots.operands[-1].append(value_72)
                                                    value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_60, value_62, value_65, value_68, value_72)
                                        value_31()
                                    else:
                                        def value_74():
                                            nonlocal local_t2p_l15015_eb36e1719b_7, local_t2p_l15017_e02651e933_26
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_75 = local_t2p_l15016_b426858938_22.get()
                                                    _roots.operands[-1].append(value_75)
                                                    if value_75 is None:
                                                        raise PortableFault(1, None)
                                                    value_76 = value_75.get()
                                                    _roots.operands[-1].append(value_76)
                                                    value_77 = (value_76._fields[5].get() if value_76._addressed & (1 << 5) else value_76._fields[5])
                                                    _roots.operands[-1].append(value_77)
                                                    value_78 = _Cell(value_77)
                                                    _roots.operands[-1].append(value_78)
                                                    value_79 = local_t2p_l15017_e02651e933_26
                                                    value_80 = _Cell(value_79)
                                                    _roots.operands[-1].append(value_80)
                                                    def value_81(capture0):
                                                        def invoke(argument1, argument2):
                                                            return fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31(state, capture0, _Cell(argument1), _Cell(argument2))
                                                        def clone():
                                                            value_82 = capture0.get()
                                                            value_83 = _Cell(value_82)
                                                            return value_81(value_83)
                                                        return _Function(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31, invoke, clone, state._function_code(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31), (state, capture0,))
                                                    value_84 = _roots.keep(value_81(value_80))
                                                    value_85 = _Cell(value_84)
                                                    _roots.operands[-1].append(value_85)
                                                    value_86 = fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128(state, value_78, value_85)
                                                    _roots.operands[-1].append(value_86)
                                                    local_t2p_l15020_b1dce3e58a_86 = _roots.bind(_Cell(value_86))
                                                with _roots.heap.statement_context:
                                                    value_88 = local_t2p_l15017_e02651e933_26
                                                    value_89 = value_88 == "constructor"
                                                    value_90 = value_89
                                                    if value_89:
                                                        value_91 = local_t2p_l15020_b1dce3e58a_86.get()
                                                        _roots.operands[-1].append(value_91)
                                                        value_92 = _storage._read_tag_37f69ecb266d05(value_91, _roots.operands[-1])
                                                        value_93 = value_92 == 6
                                                        value_90 = value_93
                                                    if value_90:
                                                        with _roots.heap.statement_context:
                                                            value_94 = local_t2p_l15020_b1dce3e58a_86.get()
                                                            _roots.operands[-1].append(value_94)
                                                            if value_94.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_95 = value_94._read(0)
                                                            _roots.operands[-1].append(value_95)
                                                            value_96 = _Cell(value_95)
                                                            _roots.operands[-1].append(value_96)
                                                            value_97 = _Cell("prototype")
                                                            _roots.operands[-1].append(value_97)
                                                            value_98 = local_t2p_l15013_dd2944b0df_0.get()
                                                            _roots.operands[-1].append(value_98)
                                                            value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                                                            _roots.operands[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _roots.operands[-1].append(value_100)
                                                            value_101 = _Cell(False)
                                                            _roots.operands[-1].append(value_101)
                                                            value_102 = _Cell(True)
                                                            _roots.operands[-1].append(value_102)
                                                            value_103 = _Cell(False)
                                                            _roots.operands[-1].append(value_103)
                                                            value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_96, value_97, value_100, value_101, value_102, value_103)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_105 = local_t2p_l15013_dd2944b0df_0.get()
                                                    _roots.operands[-1].append(value_105)
                                                    if value_105.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_106 = value_105._read(0)
                                                    _roots.operands[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _roots.operands[-1].append(value_107)
                                                    value_108 = local_t2p_l15017_e02651e933_26
                                                    value_109 = _Cell(value_108)
                                                    _roots.operands[-1].append(value_109)
                                                    value_110 = local_t2p_l15020_b1dce3e58a_86.get()
                                                    _roots.operands[-1].append(value_110)
                                                    value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                                                    _roots.operands[-1].append(value_111)
                                                    value_112 = _Cell(value_111)
                                                    _roots.operands[-1].append(value_112)
                                                    value_113 = local_t2p_l15016_b426858938_22.get()
                                                    _roots.operands[-1].append(value_113)
                                                    if value_113 is None:
                                                        raise PortableFault(1, None)
                                                    value_114 = value_113.get()
                                                    _roots.operands[-1].append(value_114)
                                                    value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                                                    value_116 = _Cell(value_115)
                                                    _roots.operands[-1].append(value_116)
                                                    value_117 = local_t2p_l15016_b426858938_22.get()
                                                    _roots.operands[-1].append(value_117)
                                                    if value_117 is None:
                                                        raise PortableFault(1, None)
                                                    value_118 = value_117.get()
                                                    _roots.operands[-1].append(value_118)
                                                    value_119 = (value_118._fields[3].get() if value_118._addressed & (1 << 3) else value_118._fields[3])
                                                    value_120 = _Cell(value_119)
                                                    _roots.operands[-1].append(value_120)
                                                    value_121 = local_t2p_l15016_b426858938_22.get()
                                                    _roots.operands[-1].append(value_121)
                                                    if value_121 is None:
                                                        raise PortableFault(1, None)
                                                    value_122 = value_121.get()
                                                    _roots.operands[-1].append(value_122)
                                                    value_123 = (value_122._fields[2].get() if value_122._addressed & (1 << 2) else value_122._fields[2])
                                                    value_124 = _Cell(value_123)
                                                    _roots.operands[-1].append(value_124)
                                                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_107, value_109, value_112, value_116, value_120, value_124)
                                        value_74()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_126 = local_t2p_l15015_eb36e1719b_7
                                value_127 = value_126 + 1.0
                                local_t2p_l15015_eb36e1719b_7 = value_127
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_realm_2754____0ac6e4cce4 = False
def fn_t2p_rt_node_fs_stats_ts_realm_2754____0ac6e4cce4(state, local_t2p_l15021_369f0cf349_0):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_realm_2754____0ac6e4cce4"
    global _linked_fn_t2p_rt_node_fs_stats_ts_realm_2754____0ac6e4cce4, unit_232313f05355, unit_44155e0f5133, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_fs_stats_ts_realm_2754____0ac6e4cce4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_stats_metadata_c20f4c4aeb as unit_44155e0f5133
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_fs_stats_ts_realm_2754____0ac6e4cce4 = True
    with state._heap.frame(state, (local_t2p_l15021_369f0cf349_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15021_369f0cf349_0.get()
                if value_2:
                    value_3 = 1.0
                else:
                    value_3 = 0.0
                local_t2p_l15022_19e75e6e39_3 = value_3
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_5 = state.global_t2p_rt_node_fs_stats_ts_realms_999____3fe997618f.get()
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        value_7 = len(value_6.cells)
                        value_8 = int(value_7) & ((1 << 64) - 1)
                        value_9 = float(value_8)
                        value_10 = local_t2p_l15022_19e75e6e39_3
                        value_11 = value_9 <= value_10
                        value_12 = value_11
                    finally:
                        _roots.heap.poll()
                    if not value_12:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_13 = state.global_t2p_rt_node_fs_stats_ts_realms_999____3fe997618f.get()
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                value_15 = len(value_14.cells)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                value_17 = float(value_16)
                                value_18 = value_17 == 1.0
                                local_t2p_l15023_cb87cb9ac3_18 = value_18
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_20 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_23, value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_27)
                                _roots.operands[-1].append(value_28)
                                local_t2p_l15024_97d9fc33d9_28 = _roots.bind(_Cell(value_28))
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l15024_97d9fc33d9_28.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_32, value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_36)
                                _roots.operands[-1].append(value_37)
                                local_t2p_l15025_d89d73ab65_37 = _roots.bind(_Cell(value_37))
                            with _roots.heap.statement_context:
                                value_39 = local_t2p_l15024_97d9fc33d9_28.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                _roots.operands[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = local_t2p_l15023_cb87cb9ac3_18
                                if value_42:
                                    value_44 = state.global_t2p_rt_node_fs_stats_metadata_ts_electro_621413a579.get()
                                    _roots.operands[-1].append(value_44)
                                    value_43 = value_44
                                else:
                                    value_45 = state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_8517d844d0.get()
                                    _roots.operands[-1].append(value_45)
                                    value_43 = value_45
                                value_46 = _Cell(value_43)
                                _roots.operands[-1].append(value_46)
                                value_47 = fn_t2p_rt_node_fs_stats_ts_install_1278____7484b7abc4(state, value_41, value_46)
                            with _roots.heap.statement_context:
                                value_48 = local_t2p_l15025_d89d73ab65_37.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                value_51 = local_t2p_l15023_cb87cb9ac3_18
                                if value_51:
                                    value_53 = state.global_t2p_rt_node_fs_stats_metadata_ts_electro_1a26e47798.get()
                                    _roots.operands[-1].append(value_53)
                                    value_52 = value_53
                                else:
                                    value_54 = state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_d53eeea040.get()
                                    _roots.operands[-1].append(value_54)
                                    value_52 = value_54
                                value_55 = _Cell(value_52)
                                _roots.operands[-1].append(value_55)
                                value_56 = fn_t2p_rt_node_fs_stats_ts_install_1278____7484b7abc4(state, value_50, value_55)
                            with _roots.heap.statement_context:
                                value_57 = state.global_t2p_rt_node_fs_stats_ts_realms_999____3fe997618f.get()
                                _roots.operands[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _roots.operands[-1].append(value_58)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_59 = local_t2p_l15025_d89d73ab65_37.get()
                                        _roots.operands[-1].append(value_59)
                                        value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                        _roots.operands[-1].append(value_60)
                                        value_61 = local_t2p_l15024_97d9fc33d9_28.get()
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = local_t2p_l15025_d89d73ab65_37.get()
                                        _roots.operands[-1].append(value_63)
                                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _roots.operands[-1].append(value_65)
                                        value_66 = _Cell("constructor")
                                        _roots.operands[-1].append(value_66)
                                        value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_65, value_66)
                                        _roots.operands[-1].append(value_67)
                                        value_68 = local_t2p_l15023_cb87cb9ac3_18
                                        if value_68:
                                            value_70 = state.global_t2p_rt_node_fs_stats_metadata_ts_electro_24ebde79ff.get()
                                            _roots.operands[-1].append(value_70)
                                            value_69 = value_70
                                        else:
                                            value_71 = state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_68a6d16039.get()
                                            _roots.operands[-1].append(value_71)
                                            value_69 = value_71
                                        value_72 = _roots.keep(Type_t2p_rt_node_fs_stats_ts_StatsRealm_906___6138812d10(value_60, value_62, value_67, value_69))
                                        local_t2p_l15026_e781d42904_72 = _roots.bind(_Cell(value_72))
                                    value_74 = _roots.keep(local_t2p_l15026_e781d42904_72)
                                    value_75 = _roots.keep(value_74)
                                value_76 = _roots.keep(value_58.capacity)
                                try:
                                    value_58.cells.append(_Cell(value_75))
                                    value_77 = _roots.keep(len(value_58.cells))
                                    value_58.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
                                    if value_58.capacity != value_76:
                                        value_58.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            try:
                value_78 = state.global_t2p_rt_node_fs_stats_ts_realms_999____3fe997618f.get()
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = local_t2p_l15022_19e75e6e39_3
                value_81 = value_80
                if math.isnan(value_81):
                    value_81 = 0
                elif math.isinf(value_81):
                    value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                else:
                    value_81 = int(value_81)
                value_82 = int(value_81) & ((1 << 64) - 1)
                if value_82 < 0 or value_82 >= len(value_79.cells):
                    raise PortableFault(1, None)
                value_83 = value_79.cells[value_82].get()
                _roots.operands[0].append(value_83)
                return value_83
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_stats_3319____425e88b14f = False
def fn_t2p_rt_node_fs_stats_ts_stats_3319____425e88b14f(state, local_t2p_l15027_243484f4c3_0, local_t2p_l15028_06f5c2bd76_1):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_stats_3319____425e88b14f"
    global _linked_fn_t2p_rt_node_fs_stats_ts_stats_3319____425e88b14f, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_fs_stats_ts_stats_3319____425e88b14f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_fs_stats_ts_stats_3319____425e88b14f = True
    with state._heap.frame(state, (local_t2p_l15027_243484f4c3_0, local_t2p_l15028_06f5c2bd76_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15028_06f5c2bd76_1.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_node_fs_stats_ts_realm_2754____0ac6e4cce4(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l15029_31a83c3529_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15029_31a83c3529_5.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("prototype")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l15029_31a83c3529_5.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_14, value_19)
                value_21 = _roots.keep(not (value_20))
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = _Cell("t2p: modified native Stats construction requires its complete field protocol")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15030_977d684b77_23 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l15030_977d684b77_23
                            value_26 = local_t2p_l15029_31a83c3529_5.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_25 < value_32
                            value_34 = value_33
                        finally:
                            _roots.heap.poll()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_35 = local_t2p_l15029_31a83c3529_5.get()
                                _roots.operands[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                _roots.operands[-1].append(value_37)
                                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = local_t2p_l15029_31a83c3529_5.get()
                                _roots.operands[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                                _roots.operands[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = local_t2p_l15030_977d684b77_23
                                value_45 = _roots.keep(value_44)
                                if math.isnan(value_45):
                                    value_45 = 0
                                elif math.isinf(value_45):
                                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                else:
                                    value_45 = int(value_45)
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                if value_46 < 0 or value_46 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_47 = value_43.cells[value_46].get()
                                _roots.operands[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                value_51 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_39, value_50)
                                if value_51:
                                    with _roots.heap.statement_context:
                                        value_52 = _Cell("t2p: inherited Stats field construction requires its complete field protocol")
                                        _roots.operands[-1].append(value_52)
                                        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_52)
                                        _roots.operands[-1].append(value_53)
                                        _roots.operands[0].append(value_53)
                                        return value_53
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_54 = local_t2p_l15030_977d684b77_23
                                value_55 = value_54 + 1.0
                                local_t2p_l15030_977d684b77_23 = value_55
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_56 = local_t2p_l15029_31a83c3529_5.get()
                _roots.operands[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _roots.operands[-1].append(value_57)
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                _roots.operands[-1].append(value_58)
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_60, value_62)
                _roots.operands[-1].append(value_63)
                local_t2p_l15031_40fac5cd7f_63 = _roots.bind(_Cell(value_63))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15032_c08db45d7c_64 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_66 = local_t2p_l15032_c08db45d7c_64
                            value_67 = local_t2p_l15029_31a83c3529_5.get()
                            if value_67 is None:
                                raise PortableFault(1, None)
                            value_68 = value_67.get()
                            value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = len(value_70.cells)
                            value_72 = int(value_71) & ((1 << 64) - 1)
                            value_73 = float(value_72)
                            value_74 = value_66 < value_73
                            value_75 = value_74
                        finally:
                            _roots.heap.poll()
                        if not value_75:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_76 = local_t2p_l15029_31a83c3529_5.get()
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    value_80 = local_t2p_l15032_c08db45d7c_64
                                    value_81 = value_80
                                    if math.isnan(value_81):
                                        value_81 = 0
                                    elif math.isinf(value_81):
                                        value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                    else:
                                        value_81 = int(value_81)
                                    value_82 = int(value_81) & ((1 << 64) - 1)
                                    if value_82 < 0 or value_82 >= len(value_79.cells):
                                        raise PortableFault(1, None)
                                    value_83 = value_79.cells[value_82].get()
                                    local_t2p_l15033_57b457a82c_83 = _roots.bind(_Cell(value_83))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_85)
                                    local_t2p_l15034_8256bd4750_85 = _roots.bind(_Cell(value_85))
                                try:
                                    value_87 = local_t2p_l15033_57b457a82c_83.get()
                                    if value_87 is None:
                                        raise PortableFault(1, None)
                                    value_88 = value_87.get()
                                    value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                                    value_90 = "Stats." + value_89
                                    local_t2p_l15035_02ee97a991_90 = value_90
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_92 = local_t2p_l15033_57b457a82c_83.get()
                                    _roots.operands[-1].append(value_92)
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    _roots.operands[-1].append(value_93)
                                    value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                                    value_95 = value_94 == "mode"
                                    if value_95:
                                        def value_96():
                                            nonlocal local_t2p_l15032_c08db45d7c_64, local_t2p_l15035_02ee97a991_90
                                            with _roots.heap.statement_context:
                                                value_97 = local_t2p_l15027_243484f4c3_0.get()
                                                _roots.operands[-1].append(value_97)
                                                if value_97 is None:
                                                    raise PortableFault(1, None)
                                                value_98 = value_97.get()
                                                _roots.operands[-1].append(value_98)
                                                value_99 = (value_98._fields[9].get() if value_98._addressed & (1 << 9) else value_98._fields[9])
                                                value_100 = _Cell(value_99)
                                                _roots.operands[-1].append(value_100)
                                                value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_100)
                                                _roots.operands[-1].append(value_101)
                                                local_t2p_l15034_8256bd4750_85.value = _storage._store_37f69ecb266d05(local_t2p_l15034_8256bd4750_85.value, value_101)
                                            try:
                                                local_t2p_l15035_02ee97a991_90 = ""
                                            finally:
                                                _roots.heap.poll()
                                        value_96()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_102 = local_t2p_l15033_57b457a82c_83.get()
                                    _roots.operands[-1].append(value_102)
                                    if value_102 is None:
                                        raise PortableFault(1, None)
                                    value_103 = value_102.get()
                                    _roots.operands[-1].append(value_103)
                                    value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
                                    value_105 = value_104 == "dev"
                                    if value_105:
                                        def value_106():
                                            nonlocal local_t2p_l15032_c08db45d7c_64, local_t2p_l15035_02ee97a991_90
                                            with _roots.heap.statement_context:
                                                value_107 = local_t2p_l15027_243484f4c3_0.get()
                                                _roots.operands[-1].append(value_107)
                                                if value_107 is None:
                                                    raise PortableFault(1, None)
                                                value_108 = value_107.get()
                                                _roots.operands[-1].append(value_108)
                                                value_109 = (value_108._fields[11].get() if value_108._addressed & (1 << 11) else value_108._fields[11])
                                                value_110 = value_109 * 4294967296.0
                                                value_111 = local_t2p_l15027_243484f4c3_0.get()
                                                _roots.operands[-1].append(value_111)
                                                if value_111 is None:
                                                    raise PortableFault(1, None)
                                                value_112 = value_111.get()
                                                _roots.operands[-1].append(value_112)
                                                value_113 = (value_112._fields[10].get() if value_112._addressed & (1 << 10) else value_112._fields[10])
                                                value_114 = value_110 + value_113
                                                value_115 = _Cell(value_114)
                                                _roots.operands[-1].append(value_115)
                                                value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_115)
                                                _roots.operands[-1].append(value_116)
                                                local_t2p_l15034_8256bd4750_85.value = _storage._store_37f69ecb266d05(local_t2p_l15034_8256bd4750_85.value, value_116)
                                            try:
                                                local_t2p_l15035_02ee97a991_90 = ""
                                            finally:
                                                _roots.heap.poll()
                                        value_106()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_117 = local_t2p_l15033_57b457a82c_83.get()
                                    _roots.operands[-1].append(value_117)
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    _roots.operands[-1].append(value_118)
                                    value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                                    value_120 = value_119 == "ino"
                                    if value_120:
                                        def value_121():
                                            nonlocal local_t2p_l15032_c08db45d7c_64, local_t2p_l15035_02ee97a991_90
                                            with _roots.heap.statement_context:
                                                value_122 = local_t2p_l15027_243484f4c3_0.get()
                                                _roots.operands[-1].append(value_122)
                                                if value_122 is None:
                                                    raise PortableFault(1, None)
                                                value_123 = value_122.get()
                                                _roots.operands[-1].append(value_123)
                                                value_124 = (value_123._fields[13].get() if value_123._addressed & (1 << 13) else value_123._fields[13])
                                                value_125 = value_124 * 4294967296.0
                                                value_126 = local_t2p_l15027_243484f4c3_0.get()
                                                _roots.operands[-1].append(value_126)
                                                if value_126 is None:
                                                    raise PortableFault(1, None)
                                                value_127 = value_126.get()
                                                _roots.operands[-1].append(value_127)
                                                value_128 = (value_127._fields[12].get() if value_127._addressed & (1 << 12) else value_127._fields[12])
                                                value_129 = value_125 + value_128
                                                value_130 = _Cell(value_129)
                                                _roots.operands[-1].append(value_130)
                                                value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_130)
                                                _roots.operands[-1].append(value_131)
                                                local_t2p_l15034_8256bd4750_85.value = _storage._store_37f69ecb266d05(local_t2p_l15034_8256bd4750_85.value, value_131)
                                            try:
                                                local_t2p_l15035_02ee97a991_90 = ""
                                            finally:
                                                _roots.heap.poll()
                                        value_121()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_132 = local_t2p_l15031_40fac5cd7f_63.get()
                                    _roots.operands[-1].append(value_132)
                                    if value_132 is None:
                                        raise PortableFault(1, None)
                                    value_133 = value_132.get()
                                    _roots.operands[-1].append(value_133)
                                    value_134 = (value_133._fields[3].get() if value_133._addressed & (1 << 3) else value_133._fields[3])
                                    _roots.operands[-1].append(value_134)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    _roots.operands[-1].append(value_135)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_136 = local_t2p_l15033_57b457a82c_83.get()
                                            _roots.operands[-1].append(value_136)
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            _roots.operands[-1].append(value_137)
                                            value_138 = (value_137._fields[0].get() if value_137._addressed & (1 << 0) else value_137._fields[0])
                                            value_139 = _Cell(value_138)
                                            _roots.operands[-1].append(value_139)
                                            value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_139)
                                            _roots.operands[-1].append(value_140)
                                            value_141 = local_t2p_l15034_8256bd4750_85.get()
                                            _roots.operands[-1].append(value_141)
                                            value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                            _roots.operands[-1].append(value_142)
                                            value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_143)
                                            value_144 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_144)
                                            value_145 = local_t2p_l15033_57b457a82c_83.get()
                                            _roots.operands[-1].append(value_145)
                                            if value_145 is None:
                                                raise PortableFault(1, None)
                                            value_146 = value_145.get()
                                            _roots.operands[-1].append(value_146)
                                            value_147 = (value_146._fields[1].get() if value_146._addressed & (1 << 1) else value_146._fields[1])
                                            value_148 = local_t2p_l15033_57b457a82c_83.get()
                                            _roots.operands[-1].append(value_148)
                                            if value_148 is None:
                                                raise PortableFault(1, None)
                                            value_149 = value_148.get()
                                            _roots.operands[-1].append(value_149)
                                            value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                                            value_151 = local_t2p_l15033_57b457a82c_83.get()
                                            _roots.operands[-1].append(value_151)
                                            if value_151 is None:
                                                raise PortableFault(1, None)
                                            value_152 = value_151.get()
                                            _roots.operands[-1].append(value_152)
                                            value_153 = (value_152._fields[2].get() if value_152._addressed & (1 << 2) else value_152._fields[2])
                                            value_154 = local_t2p_l15035_02ee97a991_90
                                            value_155 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_140, value_142, value_143, value_144, False, value_147, value_150, value_153, value_154))
                                            local_t2p_l15036_1c89f53efa_155 = _roots.bind(_Cell(value_155))
                                        value_157 = _roots.keep(local_t2p_l15036_1c89f53efa_155)
                                        value_158 = _roots.keep(value_157)
                                    value_159 = _roots.keep(value_135.capacity)
                                    try:
                                        value_135.cells.append(_Cell(value_158))
                                        value_160 = _roots.keep(len(value_135.cells))
                                        value_135.capacity = value_159 if value_160 <= value_159 else max(value_160, max(1, value_159 * 2))
                                        if value_135.capacity != value_159:
                                            value_135.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_161 = local_t2p_l15032_c08db45d7c_64
                                value_162 = value_161 + 1.0
                                local_t2p_l15032_c08db45d7c_64 = value_162
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_163 = local_t2p_l15031_40fac5cd7f_63.get()
                _roots.operands[-1].append(value_163)
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                value_165 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_164)
                _roots.operands[-1].append(value_165)
                _roots.operands[0].append(value_165)
                return value_165
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_nodeLstatSyncCal_d7df456653 = False
def fn_t2p_rt_node_fs_stats_ts_nodeLstatSyncCal_d7df456653(state, local_t2p_l15037_a00842c908_0, local_t2p_l15038_1dfe5a8811_1):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_nodeLstatSyncCal_d7df456653"
    global _linked_fn_t2p_rt_node_fs_stats_ts_nodeLstatSyncCal_d7df456653, unit_17d8b380b5d6, unit_4140921543a1, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_afafec92a2a5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_fs_stats_ts_nodeLstatSyncCal_d7df456653:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_fs_stats_ts_nodeLstatSyncCal_d7df456653 = True
    with state._heap.frame(state, (local_t2p_l15037_a00842c908_0, local_t2p_l15038_1dfe5a8811_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15037_a00842c908_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l15039_7d4944f08f_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15038_1dfe5a8811_1.get()
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l15039_7d4944f08f_6.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                    value_12 = value_11 == 6
                    value_13 = value_12
                    if not value_12:
                        value_14 = local_t2p_l15039_7d4944f08f_6.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                        value_16 = value_15 == 4
                        value_17 = value_16
                        if value_16:
                            value_18 = local_t2p_l15039_7d4944f08f_6.get()
                            _roots.operands[-1].append(value_18)
                            if value_18.tag != 4:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_b48f3fa3fa(state, value_20)
                            value_17 = value_21
                        value_13 = value_17
                    value_9 = value_13
                if value_9:
                    with _roots.heap.statement_context:
                        value_22 = _Cell("t2p: Electron lstatSync ASAR/Buffer/URL path requires its original protocol")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l15039_7d4944f08f_6.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_26)
                local_t2p_l15040_5ec7f8cd3d_27 = value_27
            with _roots.heap.statement_context:
                value_29 = local_t2p_l15037_a00842c908_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(1.0)
                _roots.operands[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_30, value_31)
                _roots.operands[-1].append(value_32)
                local_t2p_l15041_f854bd6d76_32 = _roots.bind(_Cell(value_32))
            with _roots.heap.statement_context:
                value_34 = local_t2p_l15041_f854bd6d76_32.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._read_tag_37f69ecb266d05(value_34, _roots.operands[-1])
                value_36 = value_35 == 0
                if value_36:
                    value_38 = _Cell(False)
                    _roots.operands[-1].append(value_38)
                    value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_38)
                    _roots.operands[-1].append(value_39)
                    value_37 = value_39
                else:
                    value_40 = local_t2p_l15041_f854bd6d76_32.get()
                    _roots.operands[-1].append(value_40)
                    value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                    _roots.operands[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _Cell("bigint")
                    _roots.operands[-1].append(value_43)
                    value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_42, value_43)
                    _roots.operands[-1].append(value_44)
                    value_37 = value_44
                local_t2p_l15042_a05c1e3ce1_44 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                value_46 = local_t2p_l15041_f854bd6d76_32.get()
                _roots.operands[-1].append(value_46)
                value_47 = _storage._read_tag_37f69ecb266d05(value_46, _roots.operands[-1])
                value_48 = value_47 == 0
                if value_48:
                    value_50 = _Cell(True)
                    _roots.operands[-1].append(value_50)
                    value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_50)
                    _roots.operands[-1].append(value_51)
                    value_49 = value_51
                else:
                    value_52 = local_t2p_l15041_f854bd6d76_32.get()
                    _roots.operands[-1].append(value_52)
                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                    _roots.operands[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell("throwIfNoEntry")
                    _roots.operands[-1].append(value_55)
                    value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_54, value_55)
                    _roots.operands[-1].append(value_56)
                    value_49 = value_56
                local_t2p_l15043_a1dddcf916_56 = _roots.bind(_Cell(value_49))
            with _roots.heap.statement_context:
                value_58 = local_t2p_l15042_a05c1e3ce1_44.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._read_tag_37f69ecb266d05(value_58, _roots.operands[-1])
                value_60 = value_59 == 2
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l15042_a05c1e3ce1_44.get()
                    _roots.operands[-1].append(value_62)
                    if value_62.tag != 2:
                        raise PortableFault(1, None)
                    value_63 = value_62._read(0)
                    value_61 = value_63
                if value_61:
                    with _roots.heap.statement_context:
                        value_64 = _Cell("t2p: BigIntStats source values are not admitted")
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_64)
                        _roots.operands[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                value_67 = value_66 != "macos"
                if value_67:
                    with _roots.heap.statement_context:
                        value_68 = _Cell("t2p: lstatSync requires its qualified executing platform")
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_68)
                        _roots.operands[-1].append(value_69)
                        _roots.operands[0].append(value_69)
                        return value_69
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l15040_5ec7f8cd3d_27
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(False)
                _roots.operands[-1].append(value_72)
                value_73 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_df0e45e171(state, value_71, value_72)
                _roots.operands[-1].append(value_73)
                local_t2p_l15044_cfd8ceb4f3_73 = _roots.bind(_Cell(value_73))
            with _roots.heap.statement_context:
                value_75 = local_t2p_l15044_cfd8ceb4f3_73.get()
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _roots.operands[-1].append(value_76)
                value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                value_78 = value_77 != ""
                if value_78:
                    with _roots.heap.statement_context:
                        value_79 = local_t2p_l15044_cfd8ceb4f3_73.get()
                        _roots.operands[-1].append(value_79)
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79.get()
                        _roots.operands[-1].append(value_80)
                        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                        value_82 = value_81 == "ENOENT"
                        value_83 = value_82
                        if value_82:
                            value_84 = local_t2p_l15043_a1dddcf916_56.get()
                            _roots.operands[-1].append(value_84)
                            value_85 = _storage._read_tag_37f69ecb266d05(value_84, _roots.operands[-1])
                            value_86 = value_85 == 2
                            value_83 = value_86
                        value_87 = value_83
                        if value_83:
                            value_88 = local_t2p_l15043_a1dddcf916_56.get()
                            _roots.operands[-1].append(value_88)
                            if value_88.tag != 2:
                                raise PortableFault(1, None)
                            value_89 = value_88._read(0)
                            value_90 = _roots.keep(not (value_89))
                            value_87 = value_90
                        if value_87:
                            with _roots.heap.statement_context:
                                value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_91)
                                _roots.operands[0].append(value_91)
                                return value_91
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_92 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = local_t2p_l15044_cfd8ceb4f3_73.get()
                        _roots.operands[-1].append(value_94)
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94.get()
                        _roots.operands[-1].append(value_95)
                        value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                        value_97 = _Cell(value_96)
                        _roots.operands[-1].append(value_97)
                        value_98 = local_t2p_l15040_5ec7f8cd3d_27
                        value_99 = _Cell(value_98)
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell("lstat")
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(True)
                        _roots.operands[-1].append(value_101)
                        value_102 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, value_93, value_97, value_99, value_100, value_101)
                        _roots.operands[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _roots.operands[-1].append(value_103)
                        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_103)
                        _roots.operands[-1].append(value_104)
                        _roots.operands[0].append(value_104)
                        return value_104
                else:
                    pass
            with _roots.heap.statement_context:
                value_105 = local_t2p_l15044_cfd8ceb4f3_73.get()
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = local_t2p_l15038_1dfe5a8811_1.get()
                value_108 = _Cell(value_107)
                _roots.operands[-1].append(value_108)
                value_109 = fn_t2p_rt_node_fs_stats_ts_stats_3319____425e88b14f(state, value_106, value_108)
                _roots.operands[-1].append(value_109)
                _roots.operands[0].append(value_109)
                return value_109
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_jsNodeLstatBindi_653085aca5 = False
def fn_t2p_rt_node_fs_stats_ts_jsNodeLstatBindi_653085aca5(state, local_t2p_l15045_b6af5b3bc6_0):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_jsNodeLstatBindi_653085aca5"
    global _linked_fn_t2p_rt_node_fs_stats_ts_jsNodeLstatBindi_653085aca5, unit_44155e0f5133
    if not _linked_fn_t2p_rt_node_fs_stats_ts_jsNodeLstatBindi_653085aca5:
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_stats_metadata_c20f4c4aeb as unit_44155e0f5133
        _linked_fn_t2p_rt_node_fs_stats_ts_jsNodeLstatBindi_653085aca5 = True
    with state._heap.frame(state, (local_t2p_l15045_b6af5b3bc6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15045_b6af5b3bc6_0.get()
                if value_2:
                    value_4 = state.global_t2p_rt_node_fs_stats_ts_electronValue_55_6a63f7a627.get()
                    _roots.operands[-1].append(value_4)
                    value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                    _roots.operands[-1].append(value_5)
                    value_3 = value_5
                else:
                    value_6 = state.global_t2p_rt_node_fs_stats_ts_nodeValue_5555___b43a07f696.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                    _roots.operands[-1].append(value_7)
                    value_3 = value_7
                local_t2p_l15046_622b54ba41_7 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l15046_622b54ba41_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l15045_b6af5b3bc6_0.get()
                        if value_12:
                            value_14 = state.global_t2p_rt_node_fs_stats_metadata_ts_electro_f8e871624d.get()
                            _roots.operands[-1].append(value_14)
                            value_13 = value_14
                        else:
                            value_15 = state.global_t2p_rt_node_fs_stats_metadata_ts_nodeLst_bc23c19870.get()
                            _roots.operands[-1].append(value_15)
                            value_13 = value_15
                        value_16 = _Cell(value_13)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l15045_b6af5b3bc6_0.get()
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        def value_19(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_58_77a4d6aa31(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_20 = capture0.get()
                                value_21 = _Cell(value_20)
                                return value_19(value_21)
                            return _Function(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_58_77a4d6aa31, invoke, clone, state._function_code(fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_58_77a4d6aa31), (state, capture0,))
                        value_22 = _roots.keep(value_19(value_18))
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = fn_t2p_rt_node_fs_stats_ts_callable_1031____720c000128(state, value_16, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l15046_622b54ba41_7.value = _storage._store_37f69ecb266d05(local_t2p_l15046_622b54ba41_7.value, value_24)
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l15045_b6af5b3bc6_0.get()
                        if value_25:
                            try:
                                value_26 = local_t2p_l15046_622b54ba41_7.get()
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                state.global_t2p_rt_node_fs_stats_ts_electronValue_55_6a63f7a627.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_stats_ts_electronValue_55_6a63f7a627.value, value_27)
                            finally:
                                _roots.heap.poll()
                        else:
                            try:
                                value_28 = local_t2p_l15046_622b54ba41_7.get()
                                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                state.global_t2p_rt_node_fs_stats_ts_nodeValue_5555___b43a07f696.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_stats_ts_nodeValue_5555___b43a07f696.value, value_29)
                            finally:
                                _roots.heap.poll()
                else:
                    pass
            try:
                value_30 = local_t2p_l15046_622b54ba41_7.get()
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_11_945ff49693(state, local_t2p_l15047_f6cf393d02_0, local_t2p_l15048_3c0a300b8f_1, local_t2p_l15049_c72098aa8a_2, local_t2p_l15050_75782d92c6_3, local_t2p_l15051_b429dd3de5_4):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_11_945ff49693"
    with state._heap.frame(state, (local_t2p_l15047_f6cf393d02_0, local_t2p_l15048_3c0a300b8f_1, local_t2p_l15049_c72098aa8a_2, local_t2p_l15050_75782d92c6_3, local_t2p_l15051_b429dd3de5_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15047_f6cf393d02_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15050_75782d92c6_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l15051_b429dd3de5_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320 = False
def fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320(state, local_t2p_l15052_f1464aa710_0, local_t2p_l15053_62746d5034_1, local_t2p_l15054_495a3f553e_2):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320"
    global _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320, unit_73e301235121
    if not _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_15_c4254df320 = True
    with state._heap.frame(state, (local_t2p_l15052_f1464aa710_0, local_t2p_l15053_62746d5034_1, local_t2p_l15054_495a3f553e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15052_f1464aa710_0.get()
                value_5 = "t2p: Stats." + value_4
                value_6 = value_5 + " requires its native timestamp protocol"
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e = False
def fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e(state, local_t2p_l15055_e6b93365fd_0, local_t2p_l15056_6491653779_1, local_t2p_l15057_8b05455928_2):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e"
    global _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e, unit_73e301235121
    if not _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_16_dc4ce2915e = True
    with state._heap.frame(state, (local_t2p_l15055_e6b93365fd_0, local_t2p_l15056_6491653779_1, local_t2p_l15057_8b05455928_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15055_e6b93365fd_0.get()
                value_5 = "t2p: Stats." + value_4
                value_6 = value_5 + " requires its native timestamp setter protocol"
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31 = False
def fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31(state, local_t2p_l15058_c4ab44895f_0, local_t2p_l15059_70705d8d49_1, local_t2p_l15060_c443c56b37_2):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31"
    global _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31, unit_232313f05355, unit_44155e0f5133, unit_58f9b655bc45, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_stats_metadata_c20f4c4aeb as unit_44155e0f5133
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_18_84b3598e31 = True
    with state._heap.frame(state, (local_t2p_l15058_c4ab44895f_0, local_t2p_l15059_70705d8d49_1, local_t2p_l15060_c443c56b37_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15058_c4ab44895f_0.get()
                value_5 = value_4 == "constructor"
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: explicit Stats construction requires its complete field protocol")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15058_c4ab44895f_0.get()
                value_9 = value_8 == "_checkModeProperty"
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l15059_70705d8d49_1.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("mode")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = state.global_t2p_rt_node_fs_stats_metadata_ts_statsMo_347f9df5a6.get()
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_835____211a3db586(state, value_15, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l15060_c443c56b37_2.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(0.0)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_21, value_26)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_28)
                        _roots.operands[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15061_ed45bc9cec_29 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_31 = local_t2p_l15061_ed45bc9cec_29
                            value_32 = state.global_t2p_rt_node_fs_stats_metadata_ts_statsKi_ff8069fcde.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_31 < value_36
                            value_38 = value_37
                        finally:
                            _roots.heap.poll()
                        if not value_38:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_39 = state.global_t2p_rt_node_fs_stats_metadata_ts_statsKi_ff8069fcde.get()
                                _roots.operands[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = local_t2p_l15061_ed45bc9cec_29
                                value_42 = _roots.keep(value_41)
                                if math.isnan(value_42):
                                    value_42 = 0
                                elif math.isinf(value_42):
                                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                else:
                                    value_42 = int(value_42)
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                if value_43 < 0 or value_43 >= len(value_40.cells):
                                    raise PortableFault(1, None)
                                value_44 = value_40.cells[value_43].get()
                                _roots.operands[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                value_47 = local_t2p_l15058_c4ab44895f_0.get()
                                value_48 = value_46 == value_47
                                if value_48:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_49 = local_t2p_l15059_70705d8d49_1.get()
                                            _roots.operands[-1].append(value_49)
                                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                            _roots.operands[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _roots.operands[-1].append(value_51)
                                            value_52 = _Cell("_checkModeProperty")
                                            _roots.operands[-1].append(value_52)
                                            value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                                            _roots.operands[-1].append(value_53)
                                            local_t2p_l15062_7240d6b5ad_53 = _roots.bind(_Cell(value_53))
                                        with _roots.heap.statement_context:
                                            value_55 = local_t2p_l15062_7240d6b5ad_53.get()
                                            _roots.operands[-1].append(value_55)
                                            value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                            _roots.operands[-1].append(value_56)
                                            value_57 = _Cell(value_56)
                                            _roots.operands[-1].append(value_57)
                                            value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_57)
                                            value_59 = _roots.keep(not (value_58))
                                            if value_59:
                                                def value_60():
                                                    nonlocal local_t2p_l15061_ed45bc9cec_29
                                                    with _roots.heap.statement_context:
                                                        value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                                        _roots.operands[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _roots.operands[-1].append(value_62)
                                                        value_63 = _Cell("this._checkModeProperty is not a function")
                                                        _roots.operands[-1].append(value_63)
                                                        value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_62, value_63)
                                                        _roots.operands[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _roots.operands[-1].append(value_65)
                                                        value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_65)
                                                        _roots.operands[-1].append(value_66)
                                                        raise _Return(value_66)
                                                value_60()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_67 = local_t2p_l15062_7240d6b5ad_53.get()
                                            _roots.operands[-1].append(value_67)
                                            value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                            _roots.operands[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _roots.operands[-1].append(value_69)
                                            value_70 = local_t2p_l15059_70705d8d49_1.get()
                                            _roots.operands[-1].append(value_70)
                                            value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                            _roots.operands[-1].append(value_71)
                                            value_72 = _Cell(value_71)
                                            _roots.operands[-1].append(value_72)
                                            def value_73():
                                                nonlocal local_t2p_l15061_ed45bc9cec_29
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_74 = state.global_t2p_rt_node_fs_stats_metadata_ts_statsKi_ff8069fcde.get()
                                                        _roots.operands[-1].append(value_74)
                                                        if value_74 is None:
                                                            raise PortableFault(1, None)
                                                        value_75 = value_74.get()
                                                        _roots.operands[-1].append(value_75)
                                                        value_76 = local_t2p_l15061_ed45bc9cec_29
                                                        value_77 = _roots.keep(value_76)
                                                        if math.isnan(value_77):
                                                            value_77 = 0
                                                        elif math.isinf(value_77):
                                                            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                                        else:
                                                            value_77 = int(value_77)
                                                        value_78 = int(value_77) & ((1 << 64) - 1)
                                                        if value_78 < 0 or value_78 >= len(value_75.cells):
                                                            raise PortableFault(1, None)
                                                        value_79 = value_75.cells[value_78].get()
                                                        _roots.operands[-1].append(value_79)
                                                        if value_79 is None:
                                                            raise PortableFault(1, None)
                                                        value_80 = value_79.get()
                                                        _roots.operands[-1].append(value_80)
                                                        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                                                        value_82 = _Cell(value_81)
                                                        _roots.operands[-1].append(value_82)
                                                        value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_82)
                                                        _roots.operands[-1].append(value_83)
                                                        value_84 = _Cell(value_83)
                                                        _roots.operands[-1].append(value_84)
                                                        value_85 = _roots.keep(_Vector([value_84], 1))
                                                        local_t2p_l15063_a85d582079_85 = _roots.bind(_Cell(value_85))
                                                    value_87 = _roots.keep(local_t2p_l15063_a85d582079_85)
                                                    value_88 = _roots.keep(value_87)
                                                return value_88
                                            value_89 = _roots.keep(value_73())
                                            value_90 = _Cell(value_89)
                                            _roots.operands[-1].append(value_90)
                                            value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_69, value_72, value_90)
                                            _roots.operands[-1].append(value_91)
                                            _roots.operands[0].append(value_91)
                                            return value_91
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_92 = local_t2p_l15061_ed45bc9cec_29
                                value_93 = value_92 + 1.0
                                local_t2p_l15061_ed45bc9cec_29 = value_93
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_94 = _Cell("t2p: unknown native Stats method")
                _roots.operands[-1].append(value_94)
                value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_94)
                _roots.operands[-1].append(value_95)
                _roots.operands[0].append(value_95)
                return value_95
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_58_77a4d6aa31(state, local_t2p_l15064_f2a3058ee5_0, local_t2p_l15065_01b5c58930_1, local_t2p_l15066_54fdac42e5_2):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_t2p_static_fn_58_77a4d6aa31"
    with state._heap.frame(state, (local_t2p_l15064_f2a3058ee5_0, local_t2p_l15065_01b5c58930_1, local_t2p_l15066_54fdac42e5_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15066_54fdac42e5_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l15064_f2a3058ee5_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_fs_stats_ts_nodeLstatSyncCal_d7df456653(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_ts_realms_999___ini_8b7587636d(state):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_realms_999___ini_8b7587636d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46293_b247dfe3a2_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46293_b247dfe3a2_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_stats_ts_nodeValue_5555___4908c61400 = False
def fn_t2p_rt_node_fs_stats_ts_nodeValue_5555___4908c61400(state):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_nodeValue_5555___4908c61400"
    global _linked_fn_t2p_rt_node_fs_stats_ts_nodeValue_5555___4908c61400, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_stats_ts_nodeValue_5555___4908c61400:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_stats_ts_nodeValue_5555___4908c61400 = True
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

_linked_fn_t2p_rt_node_fs_stats_ts_electronValue_55_198193c8a3 = False
def fn_t2p_rt_node_fs_stats_ts_electronValue_55_198193c8a3(state):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_electronValue_55_198193c8a3"
    global _linked_fn_t2p_rt_node_fs_stats_ts_electronValue_55_198193c8a3, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_stats_ts_electronValue_55_198193c8a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_stats_ts_electronValue_55_198193c8a3 = True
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

def fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_43a2865270(state):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_43a2865270"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_ts_realms_999___ini_8b7587636d(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_8c65f32a5e(state):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_8c65f32a5e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_ts_nodeValue_5555___4908c61400(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_a8a35726ad(state):
    "Generated function: fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_a8a35726ad"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_ts_electronValue_55_198193c8a3(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
