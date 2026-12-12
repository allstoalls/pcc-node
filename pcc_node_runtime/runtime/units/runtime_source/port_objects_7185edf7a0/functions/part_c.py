# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_key_2594____c094259267 = False
def fn_t2p_rt_port_objects_ts_key_2594____c094259267(state, local_t2p_l9544_2419750622_0):
    "Generated function: fn_t2p_rt_port_objects_ts_key_2594____c094259267"
    global _linked_fn_t2p_rt_port_objects_ts_key_2594____c094259267, unit_2850828febfe
    if not _linked_fn_t2p_rt_port_objects_ts_key_2594____c094259267:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        _linked_fn_t2p_rt_port_objects_ts_key_2594____c094259267 = True
    with state._heap.frame(state, (local_t2p_l9544_2419750622_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9544_2419750622_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_readTransfer_3711_65b09d62d3 = False
def fn_t2p_rt_port_objects_ts_readTransfer_3711_65b09d62d3(state, local_t2p_l9562_06ae1ef6e9_0):
    "Generated function: fn_t2p_rt_port_objects_ts_readTransfer_3711_65b09d62d3"
    global _linked_fn_t2p_rt_port_objects_ts_readTransfer_3711_65b09d62d3, unit_4038530adaae, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_readTransfer_3711_65b09d62d3:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0 import types as unit_4038530adaae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_readTransfer_3711_65b09d62d3 = True
    with state._heap.frame(state, (local_t2p_l9562_06ae1ef6e9_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9562_06ae1ef6e9_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_5 = _Vector([], 0)
                                        local_t2p_l9563_9324675532_5 = _roots.bind(_Cell(value_5))
                                    finally:
                                        _roots.heap.poll()
                                    value_7 = _roots.keep(local_t2p_l9563_9324675532_5)
                                    value_8 = _roots.keep(value_7)
                                value_9 = _roots.keep(unit_4038530adaae.Type_t2p_rt_port_objects_ts_TransferRead_3653_0b6190b1bc(False, value_8))
                                local_t2p_l9564_f4a64a3fcc_9 = _roots.bind(_Cell(value_9))
                            value_11 = _roots.keep(local_t2p_l9564_f4a64a3fcc_9)
                            value_12 = _roots.keep(value_11)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l9565_93804b041a_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l9565_93804b041a_13)
                    value_16 = _roots.keep(value_15)
                local_t2p_l9566_8d5e09b927_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l9562_06ae1ef6e9_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_20)
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l9562_06ae1ef6e9_0.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_24)
                        local_t2p_l9567_1da2004c57_25 = value_25
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l9568_f6f55f77b4_26 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_28 = local_t2p_l9568_f6f55f77b4_26
                                    value_29 = local_t2p_l9567_1da2004c57_25
                                    value_30 = value_28 < value_29
                                    value_31 = value_30
                                finally:
                                    _roots.heap.poll()
                                if not value_31:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l9566_8d5e09b927_16.get()
                                        _roots.operands[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _roots.operands[-1].append(value_33)
                                        value_34 = local_t2p_l9562_06ae1ef6e9_0.get()
                                        _roots.operands[-1].append(value_34)
                                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                        _roots.operands[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _roots.operands[-1].append(value_36)
                                        value_37 = local_t2p_l9568_f6f55f77b4_26
                                        value_38 = _Cell(value_37)
                                        _roots.operands[-1].append(value_38)
                                        value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_36, value_38)
                                        _roots.operands[-1].append(value_39)
                                        value_40 = _roots.keep(value_33.capacity)
                                        try:
                                            value_33.cells.append(_Cell(value_39))
                                            value_41 = _roots.keep(len(value_33.cells))
                                            value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                            if value_33.capacity != value_40:
                                                value_33.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_42 = local_t2p_l9568_f6f55f77b4_26
                                        value_43 = value_42 + 1.0
                                        local_t2p_l9568_f6f55f77b4_26 = value_43
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_44 = local_t2p_l9566_8d5e09b927_16.get()
                                value_45 = unit_4038530adaae.Type_t2p_rt_port_objects_ts_TransferRead_3653_0b6190b1bc(True, value_44)
                                local_t2p_l9569_15c89a0bcf_45 = _roots.bind(_Cell(value_45))
                            finally:
                                _roots.heap.poll()
                            value_47 = _roots.keep(local_t2p_l9569_15c89a0bcf_45)
                            value_48 = _roots.keep(value_47)
                        _roots.operands[0].append(value_48)
                        return value_48
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l9562_06ae1ef6e9_0.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell("iterator")
                _roots.operands[-1].append(value_52)
                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_51, value_54)
                _roots.operands[-1].append(value_55)
                local_t2p_l9570_4105ebc12d_55 = _roots.bind(_Cell(value_55))
            with _roots.heap.statement_context:
                value_57 = local_t2p_l9570_4105ebc12d_55.get()
                _roots.operands[-1].append(value_57)
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_59)
                value_61 = _roots.keep(not (value_60))
                if value_61:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_62 = _Vector([], 0)
                                        local_t2p_l9571_347dc07a9b_62 = _roots.bind(_Cell(value_62))
                                    finally:
                                        _roots.heap.poll()
                                    value_64 = _roots.keep(local_t2p_l9571_347dc07a9b_62)
                                    value_65 = _roots.keep(value_64)
                                value_66 = _roots.keep(unit_4038530adaae.Type_t2p_rt_port_objects_ts_TransferRead_3653_0b6190b1bc(False, value_65))
                                local_t2p_l9572_f641a6989f_66 = _roots.bind(_Cell(value_66))
                            value_68 = _roots.keep(local_t2p_l9572_f641a6989f_66)
                            value_69 = _roots.keep(value_68)
                        _roots.operands[0].append(value_69)
                        return value_69
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l9570_4105ebc12d_55.get()
                _roots.operands[-1].append(value_70)
                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l9562_06ae1ef6e9_0.get()
                _roots.operands[-1].append(value_73)
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                with _roots.heap.scope_context:
                    try:
                        value_76 = _Vector([], 0)
                        local_t2p_l9573_3950298219_76 = _roots.bind(_Cell(value_76))
                    finally:
                        _roots.heap.poll()
                    value_78 = _roots.keep(local_t2p_l9573_3950298219_76)
                    value_79 = _roots.keep(value_78)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_72, value_75, value_80)
                _roots.operands[-1].append(value_81)
                local_t2p_l9574_6b351eaf17_81 = _roots.bind(_Cell(value_81))
            with _roots.heap.statement_context:
                value_83 = local_t2p_l9574_6b351eaf17_81.get()
                _roots.operands[-1].append(value_83)
                value_84 = _storage._read_tag_37f69ecb266d05(value_83, _roots.operands[-1])
                value_85 = value_84 != 6
                if value_85:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = _Vector([], 0)
                                        local_t2p_l9575_dd658a1fb2_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        _roots.heap.poll()
                                    value_88 = _roots.keep(local_t2p_l9575_dd658a1fb2_86)
                                    value_89 = _roots.keep(value_88)
                                value_90 = _roots.keep(unit_4038530adaae.Type_t2p_rt_port_objects_ts_TransferRead_3653_0b6190b1bc(False, value_89))
                                local_t2p_l9576_31d2a73af7_90 = _roots.bind(_Cell(value_90))
                            value_92 = _roots.keep(local_t2p_l9576_31d2a73af7_90)
                            value_93 = _roots.keep(value_92)
                        _roots.operands[0].append(value_93)
                        return value_93
                else:
                    pass
            with _roots.heap.statement_context:
                value_94 = local_t2p_l9574_6b351eaf17_81.get()
                _roots.operands[-1].append(value_94)
                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell("next")
                _roots.operands[-1].append(value_97)
                value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_96, value_97)
                _roots.operands[-1].append(value_98)
                local_t2p_l9577_124fcbd474_98 = _roots.bind(_Cell(value_98))
            with _roots.heap.statement_context:
                value_100 = local_t2p_l9577_124fcbd474_98.get()
                _roots.operands[-1].append(value_100)
                value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_102)
                value_104 = _roots.keep(not (value_103))
                if value_104:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_105 = _Vector([], 0)
                                        local_t2p_l9578_10caaafc77_105 = _roots.bind(_Cell(value_105))
                                    finally:
                                        _roots.heap.poll()
                                    value_107 = _roots.keep(local_t2p_l9578_10caaafc77_105)
                                    value_108 = _roots.keep(value_107)
                                value_109 = _roots.keep(unit_4038530adaae.Type_t2p_rt_port_objects_ts_TransferRead_3653_0b6190b1bc(False, value_108))
                                local_t2p_l9579_e1aa74a073_109 = _roots.bind(_Cell(value_109))
                            value_111 = _roots.keep(local_t2p_l9579_e1aa74a073_109)
                            value_112 = _roots.keep(value_111)
                        _roots.operands[0].append(value_112)
                        return value_112
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_113 = True
                        finally:
                            _roots.heap.poll()
                        if not value_113:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_114 = local_t2p_l9577_124fcbd474_98.get()
                                    _roots.operands[-1].append(value_114)
                                    value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                                    _roots.operands[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _roots.operands[-1].append(value_116)
                                    value_117 = local_t2p_l9574_6b351eaf17_81.get()
                                    _roots.operands[-1].append(value_117)
                                    value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                    _roots.operands[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _roots.operands[-1].append(value_119)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_120 = _Vector([], 0)
                                            local_t2p_l9580_d8c1175347_120 = _roots.bind(_Cell(value_120))
                                        finally:
                                            _roots.heap.poll()
                                        value_122 = _roots.keep(local_t2p_l9580_d8c1175347_120)
                                        value_123 = _roots.keep(value_122)
                                    value_124 = _Cell(value_123)
                                    _roots.operands[-1].append(value_124)
                                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_116, value_119, value_124)
                                    _roots.operands[-1].append(value_125)
                                    local_t2p_l9581_f7d5cd2fa1_125 = _roots.bind(_Cell(value_125))
                                with _roots.heap.statement_context:
                                    value_127 = local_t2p_l9581_f7d5cd2fa1_125.get()
                                    _roots.operands[-1].append(value_127)
                                    value_128 = _storage._read_tag_37f69ecb266d05(value_127, _roots.operands[-1])
                                    value_129 = value_128 != 6
                                    if value_129:
                                        def value_130():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_131 = _Vector([], 0)
                                                                local_t2p_l9582_7696693ea0_131 = _roots.bind(_Cell(value_131))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_133 = _roots.keep(local_t2p_l9582_7696693ea0_131)
                                                            value_134 = _roots.keep(value_133)
                                                        value_135 = _roots.keep(unit_4038530adaae.Type_t2p_rt_port_objects_ts_TransferRead_3653_0b6190b1bc(False, value_134))
                                                        local_t2p_l9583_e363a48c77_135 = _roots.bind(_Cell(value_135))
                                                    value_137 = _roots.keep(local_t2p_l9583_e363a48c77_135)
                                                    value_138 = _roots.keep(value_137)
                                                raise _Return(value_138)
                                        value_130()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_139 = local_t2p_l9581_f7d5cd2fa1_125.get()
                                    _roots.operands[-1].append(value_139)
                                    value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                    _roots.operands[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _roots.operands[-1].append(value_141)
                                    value_142 = _Cell("done")
                                    _roots.operands[-1].append(value_142)
                                    value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_141, value_142)
                                    _roots.operands[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _roots.operands[-1].append(value_144)
                                    value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_144)
                                    if value_145:
                                        def value_146():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_147 = local_t2p_l9566_8d5e09b927_16.get()
                                                        value_148 = unit_4038530adaae.Type_t2p_rt_port_objects_ts_TransferRead_3653_0b6190b1bc(True, value_147)
                                                        local_t2p_l9584_22b1f10055_148 = _roots.bind(_Cell(value_148))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_150 = _roots.keep(local_t2p_l9584_22b1f10055_148)
                                                    value_151 = _roots.keep(value_150)
                                                raise _Return(value_151)
                                        value_146()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_152 = local_t2p_l9566_8d5e09b927_16.get()
                                    _roots.operands[-1].append(value_152)
                                    if value_152 is None:
                                        raise PortableFault(1, None)
                                    value_153 = value_152.get()
                                    _roots.operands[-1].append(value_153)
                                    value_154 = local_t2p_l9581_f7d5cd2fa1_125.get()
                                    _roots.operands[-1].append(value_154)
                                    value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                                    _roots.operands[-1].append(value_155)
                                    value_156 = _Cell(value_155)
                                    _roots.operands[-1].append(value_156)
                                    value_157 = _Cell("value")
                                    _roots.operands[-1].append(value_157)
                                    value_158 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_156, value_157)
                                    _roots.operands[-1].append(value_158)
                                    value_159 = _roots.keep(value_153.capacity)
                                    try:
                                        value_153.cells.append(_Cell(value_158))
                                        value_160 = _roots.keep(len(value_153.cells))
                                        value_153.capacity = value_159 if value_160 <= value_159 else max(value_160, max(1, value_159 * 2))
                                        if value_153.capacity != value_159:
                                            value_153.owner = object()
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
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_wrapper_6381____8c818176c7 = False
def fn_t2p_rt_port_objects_ts_wrapper_6381____8c818176c7(state, local_t2p_l9603_8e1548b4e1_0):
    "Generated function: fn_t2p_rt_port_objects_ts_wrapper_6381____8c818176c7"
    global _linked_fn_t2p_rt_port_objects_ts_wrapper_6381____8c818176c7, unit_444c7d4cf45a, unit_4594cbb4be20, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_port_objects_ts_wrapper_6381____8c818176c7:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_4 as unit_444c7d4cf45a
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_8 as unit_4594cbb4be20
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_port_objects_ts_wrapper_6381____8c818176c7 = True
    with state._heap.frame(state, (local_t2p_l9603_8e1548b4e1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l9604_df8817e0bb_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = _Cell("MessagePort.eventHandler")
                _roots.operands[-1].append(value_4)
                value_5 = _roots.keep(local_t2p_l9604_df8817e0bb_2)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1, argument2):
                        return unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979, invoke, clone, state._function_code(unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_t2p_static_fn_650_5087493979), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_4, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l9604_df8817e0bb_2.value = _storage._store_37f69ecb266d05(local_t2p_l9604_df8817e0bb_2.value, value_12)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9604_df8817e0bb_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("handler")
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l9603_8e1548b4e1_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_19)
            try:
                value_21 = local_t2p_l9604_df8817e0bb_2.get()
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068(state, local_t2p_l9699_8ba86a4020_0, local_t2p_l9700_988d5850b9_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068, unit_425c72173048
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068 = True
    with state._heap.frame(state, (local_t2p_l9699_8ba86a4020_0, local_t2p_l9700_988d5850b9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("ERR_CONSTRUCT_CALL_INVALID")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Constructor cannot be called")
                _roots.operands[-1].append(value_4)
                value_5 = unit_425c72173048.fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1(state, local_t2p_l9703_d251da7b5e_0, local_t2p_l9704_62687e6d43_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1, unit_425c72173048
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1 = True
    with state._heap.frame(state, (local_t2p_l9703_d251da7b5e_0, local_t2p_l9704_62687e6d43_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("ERR_CONSTRUCT_CALL_REQUIRED")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Cannot call constructor without `new`")
                _roots.operands[-1].append(value_4)
                value_5 = unit_425c72173048.fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_8038b11e85 = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_8038b11e85(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_8038b11e85"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_8038b11e85, unit_d967e2834616
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_8038b11e85:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_8038b11e85 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_noPorts_2012___in_3c275ece64(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
