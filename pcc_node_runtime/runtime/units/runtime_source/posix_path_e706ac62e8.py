# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257 = False
def fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257(state, local_t2p_l11099_c21bd38dd9_0) -> str:
    "Generated function: fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257"
    global _linked_fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257 = True
    with state._heap.frame(state, (local_t2p_l11099_c21bd38dd9_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11099_c21bd38dd9_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l11100_65b80d37d9_4 = _roots.bind(_Cell(value_4))
            try:
                value_6 = local_t2p_l11100_65b80d37d9_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = len(value_7.cells)
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                value_11 = value_10 > 0.0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l11100_65b80d37d9_4.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_15 = 0.0
                    if math.isnan(value_15):
                        value_15 = 0
                    elif math.isinf(value_15):
                        value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                    else:
                        value_15 = int(value_15)
                    value_16 = int(value_15) & ((1 << 64) - 1)
                    if value_16 < 0 or value_16 >= len(value_14.cells):
                        raise PortableFault(1, None)
                    value_17 = value_14.cells[value_16].get()
                    value_18 = value_17 == 47.0
                    value_12 = value_18
                local_t2p_l11101_3bfcbd903c_18 = value_12
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l11102_d4181ecd46_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l11102_d4181ecd46_20)
                    value_23 = _roots.keep(value_22)
                local_t2p_l11103_00816c99f8_23 = _roots.bind(_Cell(value_23))
            try:
                local_t2p_l11104_67cd724e1c_24 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11105_f3d072f62d_25 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l11105_f3d072f62d_25
                            value_28 = local_t2p_l11100_65b80d37d9_4.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 <= value_32
                            value_34 = value_33
                        finally:
                            _roots.heap.poll()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_35 = local_t2p_l11105_f3d072f62d_25
                                value_36 = local_t2p_l11100_65b80d37d9_4.get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = _roots.keep(len(value_37.cells))
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                value_40 = float(value_39)
                                value_41 = value_35 == value_40
                                value_42 = value_41
                                if not value_41:
                                    value_43 = local_t2p_l11100_65b80d37d9_4.get()
                                    _roots.operands[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _roots.operands[-1].append(value_44)
                                    value_45 = local_t2p_l11105_f3d072f62d_25
                                    value_46 = _roots.keep(value_45)
                                    if math.isnan(value_46):
                                        value_46 = 0
                                    elif math.isinf(value_46):
                                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                    else:
                                        value_46 = int(value_46)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    if value_47 < 0 or value_47 >= len(value_44.cells):
                                        raise PortableFault(1, None)
                                    value_48 = value_44.cells[value_47].get()
                                    value_49 = value_48 == 47.0
                                    value_42 = value_49
                                if value_42:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l11100_65b80d37d9_4.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = local_t2p_l11104_67cd724e1c_24
                                        value_53 = _Cell(value_52)
                                        _roots.operands[-1].append(value_53)
                                        value_54 = local_t2p_l11105_f3d072f62d_25
                                        value_55 = _Cell(value_54)
                                        _roots.operands[-1].append(value_55)
                                        value_56 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_51, value_53, value_55)
                                        local_t2p_l11106_45166e0e8c_56 = value_56
                                    try:
                                        value_58 = local_t2p_l11105_f3d072f62d_25
                                        value_59 = value_58 + 1.0
                                        local_t2p_l11104_67cd724e1c_24 = value_59
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_60 = local_t2p_l11106_45166e0e8c_56
                                        value_61 = value_60 == ""
                                        value_62 = value_61
                                        if not value_61:
                                            value_63 = local_t2p_l11106_45166e0e8c_56
                                            value_64 = value_63 == "."
                                            value_62 = value_64
                                        if value_62:
                                            def value_65():
                                                nonlocal local_t2p_l11101_3bfcbd903c_18, local_t2p_l11104_67cd724e1c_24, local_t2p_l11105_f3d072f62d_25, local_t2p_l11106_45166e0e8c_56
                                                with _roots.heap.statement_context:
                                                    raise _Continue()
                                            value_65()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l11106_45166e0e8c_56
                                        value_67 = value_66 == ".."
                                        if value_67:
                                            def value_68():
                                                nonlocal local_t2p_l11101_3bfcbd903c_18, local_t2p_l11104_67cd724e1c_24, local_t2p_l11105_f3d072f62d_25, local_t2p_l11106_45166e0e8c_56
                                                with _roots.heap.statement_context:
                                                    value_69 = local_t2p_l11103_00816c99f8_23.get()
                                                    _roots.operands[-1].append(value_69)
                                                    if value_69 is None:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69.get()
                                                    _roots.operands[-1].append(value_70)
                                                    value_71 = _roots.keep(len(value_70.cells))
                                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                                    value_73 = float(value_72)
                                                    value_74 = value_73 > 0.0
                                                    value_75 = value_74
                                                    if value_74:
                                                        value_76 = local_t2p_l11103_00816c99f8_23.get()
                                                        _roots.operands[-1].append(value_76)
                                                        if value_76 is None:
                                                            raise PortableFault(1, None)
                                                        value_77 = value_76.get()
                                                        _roots.operands[-1].append(value_77)
                                                        value_78 = local_t2p_l11103_00816c99f8_23.get()
                                                        _roots.operands[-1].append(value_78)
                                                        if value_78 is None:
                                                            raise PortableFault(1, None)
                                                        value_79 = value_78.get()
                                                        _roots.operands[-1].append(value_79)
                                                        value_80 = _roots.keep(len(value_79.cells))
                                                        value_81 = int(value_80) & ((1 << 64) - 1)
                                                        value_82 = float(value_81)
                                                        value_83 = value_82 - 1.0
                                                        value_84 = _roots.keep(value_83)
                                                        if math.isnan(value_84):
                                                            value_84 = 0
                                                        elif math.isinf(value_84):
                                                            value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                                                        else:
                                                            value_84 = int(value_84)
                                                        value_85 = int(value_84) & ((1 << 64) - 1)
                                                        if value_85 < 0 or value_85 >= len(value_77.cells):
                                                            raise PortableFault(1, None)
                                                        value_86 = value_77.cells[value_85].get()
                                                        value_87 = value_86 != ".."
                                                        value_75 = value_87
                                                    if value_75:
                                                        with _roots.heap.statement_context:
                                                            value_88 = local_t2p_l11103_00816c99f8_23.get()
                                                            _roots.operands[-1].append(value_88)
                                                            if value_88 is None:
                                                                raise PortableFault(1, None)
                                                            value_89 = value_88.get()
                                                            _roots.operands[-1].append(value_89)
                                                            value_90 = _roots.keep(len(value_89.cells))
                                                            value_91 = int(value_90) & ((1 << 64) - 1)
                                                            value_92 = value_91 > 0
                                                            if value_92:
                                                                with _roots.heap.statement_context:
                                                                    value_93 = local_t2p_l11103_00816c99f8_23.get()
                                                                    _roots.operands[-1].append(value_93)
                                                                    value_94 = local_t2p_l11103_00816c99f8_23.get()
                                                                    _roots.operands[-1].append(value_94)
                                                                    if value_94 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_95 = value_94.get()
                                                                    _roots.operands[-1].append(value_95)
                                                                    value_96 = _roots.keep(len(value_95.cells))
                                                                    value_97 = int(value_96) & ((1 << 64) - 1)
                                                                    value_98 = value_97 - 1
                                                                    value_99 = int(value_98) & ((1 << 64) - 1)
                                                                    if value_93 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_100 = value_93.get()
                                                                    _roots.operands[-1].append(value_100)
                                                                    if value_99 < 0 or value_99 > len(value_100.cells):
                                                                        raise PortableFault(1, None)
                                                                    for value_101 in value_100.cells[value_99:]:
                                                                        value_101.clear()
                                                                    del value_100.cells[value_99:]
                                                            else:
                                                                pass
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l11101_3bfcbd903c_18
                                                            value_103 = _roots.keep(not (value_102))
                                                            if value_103:
                                                                with _roots.heap.statement_context:
                                                                    value_104 = local_t2p_l11103_00816c99f8_23.get()
                                                                    _roots.operands[-1].append(value_104)
                                                                    if value_104 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_105 = value_104.get()
                                                                    _roots.operands[-1].append(value_105)
                                                                    value_106 = local_t2p_l11106_45166e0e8c_56
                                                                    value_107 = _roots.keep(value_105.capacity)
                                                                    try:
                                                                        value_105.cells.append(_Cell(value_106))
                                                                        value_108 = _roots.keep(len(value_105.cells))
                                                                        value_105.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                                                                        if value_105.capacity != value_107:
                                                                            value_105.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            else:
                                                                pass
                                            value_68()
                                        else:
                                            def value_109():
                                                nonlocal local_t2p_l11101_3bfcbd903c_18, local_t2p_l11104_67cd724e1c_24, local_t2p_l11105_f3d072f62d_25, local_t2p_l11106_45166e0e8c_56
                                                with _roots.heap.statement_context:
                                                    value_110 = local_t2p_l11103_00816c99f8_23.get()
                                                    _roots.operands[-1].append(value_110)
                                                    if value_110 is None:
                                                        raise PortableFault(1, None)
                                                    value_111 = value_110.get()
                                                    _roots.operands[-1].append(value_111)
                                                    value_112 = local_t2p_l11106_45166e0e8c_56
                                                    value_113 = _roots.keep(value_111.capacity)
                                                    try:
                                                        value_111.cells.append(_Cell(value_112))
                                                        value_114 = _roots.keep(len(value_111.cells))
                                                        value_111.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                                                        if value_111.capacity != value_113:
                                                            value_111.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_109()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_115 = local_t2p_l11105_f3d072f62d_25
                                value_116 = value_115 + 1.0
                                local_t2p_l11105_f3d072f62d_25 = value_116
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_117 = local_t2p_l11101_3bfcbd903c_18
                if value_117:
                    value_118 = "/"
                else:
                    value_118 = ""
                local_t2p_l11107_c80c573e1a_118 = value_118
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11108_3c11846335_119 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_121 = local_t2p_l11108_3c11846335_119
                            value_122 = local_t2p_l11103_00816c99f8_23.get()
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122.get()
                            value_124 = len(value_123.cells)
                            value_125 = int(value_124) & ((1 << 64) - 1)
                            value_126 = float(value_125)
                            value_127 = value_121 < value_126
                            value_128 = value_127
                        finally:
                            _roots.heap.poll()
                        if not value_128:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_129 = local_t2p_l11108_3c11846335_119
                                value_130 = value_129 > 0.0
                                if value_130:
                                    try:
                                        value_131 = local_t2p_l11107_c80c573e1a_118
                                        value_132 = value_131 + "/"
                                        local_t2p_l11107_c80c573e1a_118 = value_132
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            try:
                                value_133 = local_t2p_l11107_c80c573e1a_118
                                value_134 = local_t2p_l11103_00816c99f8_23.get()
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134.get()
                                value_136 = local_t2p_l11108_3c11846335_119
                                value_137 = value_136
                                if math.isnan(value_137):
                                    value_137 = 0
                                elif math.isinf(value_137):
                                    value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                                else:
                                    value_137 = int(value_137)
                                value_138 = int(value_137) & ((1 << 64) - 1)
                                if value_138 < 0 or value_138 >= len(value_135.cells):
                                    raise PortableFault(1, None)
                                value_139 = value_135.cells[value_138].get()
                                value_140 = value_133 + value_139
                                local_t2p_l11107_c80c573e1a_118 = value_140
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_141 = local_t2p_l11108_3c11846335_119
                                value_142 = value_141 + 1.0
                                local_t2p_l11108_3c11846335_119 = value_142
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_143 = local_t2p_l11107_c80c573e1a_118
                value_144 = value_143 == ""
                if value_144:
                    try:
                        local_t2p_l11107_c80c573e1a_118 = "."
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_145 = local_t2p_l11100_65b80d37d9_4.get()
                _roots.operands[-1].append(value_145)
                if value_145 is None:
                    raise PortableFault(1, None)
                value_146 = value_145.get()
                _roots.operands[-1].append(value_146)
                value_147 = _roots.keep(len(value_146.cells))
                value_148 = int(value_147) & ((1 << 64) - 1)
                value_149 = float(value_148)
                value_150 = value_149 > 0.0
                value_151 = value_150
                if value_150:
                    value_152 = local_t2p_l11100_65b80d37d9_4.get()
                    _roots.operands[-1].append(value_152)
                    if value_152 is None:
                        raise PortableFault(1, None)
                    value_153 = value_152.get()
                    _roots.operands[-1].append(value_153)
                    value_154 = local_t2p_l11100_65b80d37d9_4.get()
                    _roots.operands[-1].append(value_154)
                    if value_154 is None:
                        raise PortableFault(1, None)
                    value_155 = value_154.get()
                    _roots.operands[-1].append(value_155)
                    value_156 = _roots.keep(len(value_155.cells))
                    value_157 = int(value_156) & ((1 << 64) - 1)
                    value_158 = float(value_157)
                    value_159 = value_158 - 1.0
                    value_160 = _roots.keep(value_159)
                    if math.isnan(value_160):
                        value_160 = 0
                    elif math.isinf(value_160):
                        value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                    else:
                        value_160 = int(value_160)
                    value_161 = int(value_160) & ((1 << 64) - 1)
                    if value_161 < 0 or value_161 >= len(value_153.cells):
                        raise PortableFault(1, None)
                    value_162 = value_153.cells[value_161].get()
                    value_163 = value_162 == 47.0
                    value_151 = value_163
                value_164 = value_151
                if value_151:
                    value_165 = local_t2p_l11107_c80c573e1a_118
                    value_166 = value_165 != "/"
                    value_164 = value_166
                if value_164:
                    try:
                        value_167 = local_t2p_l11107_c80c573e1a_118
                        value_168 = value_167 + "/"
                        local_t2p_l11107_c80c573e1a_118 = value_168
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_169 = local_t2p_l11107_c80c573e1a_118
                return value_169
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_posix_path_ts_posixJoin_913____78f1cbabce(state, local_t2p_l11109_0d2d66eae6_0) -> str:
    "Generated function: fn_t2p_rt_posix_path_ts_posixJoin_913____78f1cbabce"
    with state._heap.frame(state, (local_t2p_l11109_0d2d66eae6_0,)) as _roots:
        try:
            try:
                local_t2p_l11110_ca204168eb_1 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11111_0a91b27c64_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l11111_0a91b27c64_2
                            value_5 = local_t2p_l11109_0d2d66eae6_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            _roots.heap.poll()
                        if not value_11:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l11109_0d2d66eae6_0.get()
                                _roots.operands[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l11111_0a91b27c64_2
                                value_15 = _roots.keep(value_14)
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                value_18 = value_17 == ""
                                if value_18:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l11110_ca204168eb_1
                                value_20 = value_19 != ""
                                if value_20:
                                    try:
                                        value_21 = local_t2p_l11110_ca204168eb_1
                                        value_22 = value_21 + "/"
                                        local_t2p_l11110_ca204168eb_1 = value_22
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            try:
                                value_23 = local_t2p_l11110_ca204168eb_1
                                value_24 = local_t2p_l11109_0d2d66eae6_0.get()
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = local_t2p_l11111_0a91b27c64_2
                                value_27 = value_26
                                if math.isnan(value_27):
                                    value_27 = 0
                                elif math.isinf(value_27):
                                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                else:
                                    value_27 = int(value_27)
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                if value_28 < 0 or value_28 >= len(value_25.cells):
                                    raise PortableFault(1, None)
                                value_29 = value_25.cells[value_28].get()
                                value_30 = value_23 + value_29
                                local_t2p_l11110_ca204168eb_1 = value_30
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_31 = local_t2p_l11111_0a91b27c64_2
                                value_32 = value_31 + 1.0
                                local_t2p_l11111_0a91b27c64_2 = value_32
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_33 = local_t2p_l11110_ca204168eb_1
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257(state, value_34)
                return value_35
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba = False
def fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba(state, local_t2p_l11112_bf98923ed7_0) -> str:
    "Generated function: fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba"
    global _linked_fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba = True
    with state._heap.frame(state, (local_t2p_l11112_bf98923ed7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11112_bf98923ed7_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257(state, value_3)
                local_t2p_l11113_c18fae5ced_4 = value_4
            with _roots.heap.statement_context:
                value_6 = local_t2p_l11113_c18fae5ced_4
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l11114_79a3550d7c_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l11114_79a3550d7c_8.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = _roots.keep(len(value_11.cells))
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 > 1.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l11114_79a3550d7c_8.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = local_t2p_l11114_79a3550d7c_8.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _roots.keep(len(value_20.cells))
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    value_23 = float(value_22)
                    value_24 = value_23 - 1.0
                    value_25 = _roots.keep(value_24)
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_26 < 0 or value_26 >= len(value_18.cells):
                        raise PortableFault(1, None)
                    value_27 = value_18.cells[value_26].get()
                    value_28 = value_27 == 47.0
                    value_16 = value_28
                if value_16:
                    value_30 = local_t2p_l11114_79a3550d7c_8.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(0.0)
                    _roots.operands[-1].append(value_32)
                    value_33 = local_t2p_l11114_79a3550d7c_8.get()
                    _roots.operands[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _roots.keep(len(value_34.cells))
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    value_37 = float(value_36)
                    value_38 = value_37 - 1.0
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_31, value_32, value_39)
                    value_29 = value_40
                else:
                    value_41 = local_t2p_l11113_c18fae5ced_4
                    value_29 = value_41
                return value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_posix_path_ts_posixIsAbsolute_133_cf55f9e88d = False
def fn_t2p_rt_posix_path_ts_posixIsAbsolute_133_cf55f9e88d(state, local_t2p_l11115_927d15e627_0) -> bool:
    "Generated function: fn_t2p_rt_posix_path_ts_posixIsAbsolute_133_cf55f9e88d"
    global _linked_fn_t2p_rt_posix_path_ts_posixIsAbsolute_133_cf55f9e88d, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_posix_path_ts_posixIsAbsolute_133_cf55f9e88d:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_posix_path_ts_posixIsAbsolute_133_cf55f9e88d = True
    with state._heap.frame(state, (local_t2p_l11115_927d15e627_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11115_927d15e627_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l11116_ed33939c97_4 = _roots.bind(_Cell(value_4))
            try:
                value_6 = local_t2p_l11116_ed33939c97_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = len(value_7.cells)
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                value_11 = value_10 > 0.0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l11116_ed33939c97_4.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_15 = 0.0
                    if math.isnan(value_15):
                        value_15 = 0
                    elif math.isinf(value_15):
                        value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                    else:
                        value_15 = int(value_15)
                    value_16 = int(value_15) & ((1 << 64) - 1)
                    if value_16 < 0 or value_16 >= len(value_14.cells):
                        raise PortableFault(1, None)
                    value_17 = value_14.cells[value_16].get()
                    value_18 = value_17 == 47.0
                    value_12 = value_18
                return value_12
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143 = False
def fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143(state, local_t2p_l11117_f919e2b307_0) -> str:
    "Generated function: fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143"
    global _linked_fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143 = True
    with state._heap.frame(state, (local_t2p_l11117_f919e2b307_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11117_f919e2b307_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l11118_8d195d6515_4 = _roots.bind(_Cell(value_4))
            try:
                value_6 = local_t2p_l11118_8d195d6515_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = len(value_7.cells)
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                local_t2p_l11119_2d687d5e06_10 = value_10
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_12 = local_t2p_l11119_2d687d5e06_10
                        value_13 = value_12 > 0.0
                        value_14 = value_13
                        if value_13:
                            value_15 = local_t2p_l11118_8d195d6515_4.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = local_t2p_l11119_2d687d5e06_10
                            value_18 = value_17 - 1.0
                            value_19 = value_18
                            if math.isnan(value_19):
                                value_19 = 0
                            elif math.isinf(value_19):
                                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                            else:
                                value_19 = int(value_19)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            if value_20 < 0 or value_20 >= len(value_16.cells):
                                raise PortableFault(1, None)
                            value_21 = value_16.cells[value_20].get()
                            value_22 = value_21 == 47.0
                            value_14 = value_22
                        value_23 = value_14
                    finally:
                        _roots.heap.poll()
                    if not value_23:
                        break
                    try:
                        try:
                            value_24 = local_t2p_l11119_2d687d5e06_10
                            value_25 = value_24 - 1.0
                            local_t2p_l11119_2d687d5e06_10 = value_25
                        finally:
                            _roots.heap.poll()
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
                value_26 = local_t2p_l11119_2d687d5e06_10
                local_t2p_l11120_ca0f119896_26 = value_26
            finally:
                _roots.heap.poll()
            try:
                value_28 = -(1.0)
                local_t2p_l11121_6a23d3de3e_28 = value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_30 = local_t2p_l11120_ca0f119896_26
                        value_31 = value_30 > 0.0
                        value_32 = value_31
                        if value_31:
                            value_33 = local_t2p_l11118_8d195d6515_4.get()
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = local_t2p_l11120_ca0f119896_26
                            value_36 = value_35 - 1.0
                            value_37 = value_36
                            if math.isnan(value_37):
                                value_37 = 0
                            elif math.isinf(value_37):
                                value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                            else:
                                value_37 = int(value_37)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            if value_38 < 0 or value_38 >= len(value_34.cells):
                                raise PortableFault(1, None)
                            value_39 = value_34.cells[value_38].get()
                            value_40 = value_39 != 47.0
                            value_32 = value_40
                        value_41 = value_32
                    finally:
                        _roots.heap.poll()
                    if not value_41:
                        break
                    try:
                        try:
                            value_42 = local_t2p_l11120_ca0f119896_26
                            value_43 = value_42 - 1.0
                            local_t2p_l11120_ca0f119896_26 = value_43
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_44 = local_t2p_l11121_6a23d3de3e_28
                            value_45 = value_44 < 0.0
                            value_46 = value_45
                            if value_45:
                                value_47 = local_t2p_l11118_8d195d6515_4.get()
                                _roots.operands[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = local_t2p_l11120_ca0f119896_26
                                value_50 = _roots.keep(value_49)
                                if math.isnan(value_50):
                                    value_50 = 0
                                elif math.isinf(value_50):
                                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                else:
                                    value_50 = int(value_50)
                                value_51 = int(value_50) & ((1 << 64) - 1)
                                if value_51 < 0 or value_51 >= len(value_48.cells):
                                    raise PortableFault(1, None)
                                value_52 = value_48.cells[value_51].get()
                                value_53 = value_52 == 46.0
                                value_46 = value_53
                            if value_46:
                                try:
                                    value_54 = local_t2p_l11120_ca0f119896_26
                                    local_t2p_l11121_6a23d3de3e_28 = value_54
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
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
                value_55 = local_t2p_l11121_6a23d3de3e_28
                value_56 = local_t2p_l11120_ca0f119896_26
                value_57 = value_55 <= value_56
                value_58 = value_57
                if not value_57:
                    value_59 = local_t2p_l11119_2d687d5e06_10
                    value_60 = local_t2p_l11120_ca0f119896_26
                    value_61 = value_59 - value_60
                    value_62 = value_61 == 2.0
                    value_63 = value_62
                    if value_62:
                        value_64 = local_t2p_l11118_8d195d6515_4.get()
                        _roots.operands[-1].append(value_64)
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = local_t2p_l11120_ca0f119896_26
                        value_67 = _roots.keep(value_66)
                        if math.isnan(value_67):
                            value_67 = 0
                        elif math.isinf(value_67):
                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                        else:
                            value_67 = int(value_67)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        if value_68 < 0 or value_68 >= len(value_65.cells):
                            raise PortableFault(1, None)
                        value_69 = value_65.cells[value_68].get()
                        value_70 = value_69 == 46.0
                        value_63 = value_70
                    value_71 = value_63
                    if value_63:
                        value_72 = local_t2p_l11118_8d195d6515_4.get()
                        _roots.operands[-1].append(value_72)
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l11120_ca0f119896_26
                        value_75 = value_74 + 1.0
                        value_76 = _roots.keep(value_75)
                        if math.isnan(value_76):
                            value_76 = 0
                        elif math.isinf(value_76):
                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                        else:
                            value_76 = int(value_76)
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        if value_77 < 0 or value_77 >= len(value_73.cells):
                            raise PortableFault(1, None)
                        value_78 = value_73.cells[value_77].get()
                        value_79 = value_78 == 46.0
                        value_71 = value_79
                    value_58 = value_71
                if value_58:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l11118_8d195d6515_4.get()
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = local_t2p_l11121_6a23d3de3e_28
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = local_t2p_l11119_2d687d5e06_10
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_81, value_83, value_85)
                return value_86
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_posix_path_ts_posixDirname_1828___6d372a3a82 = False
def fn_t2p_rt_posix_path_ts_posixDirname_1828___6d372a3a82(state, local_t2p_l11122_d4834be4c1_0) -> str:
    "Generated function: fn_t2p_rt_posix_path_ts_posixDirname_1828___6d372a3a82"
    global _linked_fn_t2p_rt_posix_path_ts_posixDirname_1828___6d372a3a82, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_posix_path_ts_posixDirname_1828___6d372a3a82:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_posix_path_ts_posixDirname_1828___6d372a3a82 = True
    with state._heap.frame(state, (local_t2p_l11122_d4834be4c1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11122_d4834be4c1_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l11123_6692c1f0d0_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l11123_6692c1f0d0_4.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(len(value_7.cells))
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                value_11 = value_10 == 0.0
                if value_11:
                    try:
                        return "."
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_12 = local_t2p_l11123_6692c1f0d0_4.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 - 1.0
                local_t2p_l11124_decbe62d8a_17 = value_17
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_19 = local_t2p_l11124_decbe62d8a_17
                        value_20 = value_19 > 0.0
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l11123_6692c1f0d0_4.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = local_t2p_l11124_decbe62d8a_17
                            value_25 = value_24
                            if math.isnan(value_25):
                                value_25 = 0
                            elif math.isinf(value_25):
                                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                            else:
                                value_25 = int(value_25)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            if value_26 < 0 or value_26 >= len(value_23.cells):
                                raise PortableFault(1, None)
                            value_27 = value_23.cells[value_26].get()
                            value_28 = value_27 == 47.0
                            value_21 = value_28
                        value_29 = value_21
                    finally:
                        _roots.heap.poll()
                    if not value_29:
                        break
                    try:
                        try:
                            value_30 = local_t2p_l11124_decbe62d8a_17
                            value_31 = value_30 - 1.0
                            local_t2p_l11124_decbe62d8a_17 = value_31
                        finally:
                            _roots.heap.poll()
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
                while True:
                    try:
                        value_32 = local_t2p_l11124_decbe62d8a_17
                        value_33 = value_32 >= 1.0
                        value_34 = value_33
                        if value_33:
                            value_35 = local_t2p_l11123_6692c1f0d0_4.get()
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = local_t2p_l11124_decbe62d8a_17
                            value_38 = value_37
                            if math.isnan(value_38):
                                value_38 = 0
                            elif math.isinf(value_38):
                                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                            else:
                                value_38 = int(value_38)
                            value_39 = int(value_38) & ((1 << 64) - 1)
                            if value_39 < 0 or value_39 >= len(value_36.cells):
                                raise PortableFault(1, None)
                            value_40 = value_36.cells[value_39].get()
                            value_41 = value_40 != 47.0
                            value_34 = value_41
                        value_42 = value_34
                    finally:
                        _roots.heap.poll()
                    if not value_42:
                        break
                    try:
                        try:
                            value_43 = local_t2p_l11124_decbe62d8a_17
                            value_44 = value_43 - 1.0
                            local_t2p_l11124_decbe62d8a_17 = value_44
                        finally:
                            _roots.heap.poll()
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
                value_45 = local_t2p_l11124_decbe62d8a_17
                value_46 = value_45 < 1.0
                if value_46:
                    with _roots.heap.statement_context:
                        value_47 = local_t2p_l11123_6692c1f0d0_4.get()
                        _roots.operands[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _roots.keep(0.0)
                        if math.isnan(value_49):
                            value_49 = 0
                        elif math.isinf(value_49):
                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                        else:
                            value_49 = int(value_49)
                        value_50 = int(value_49) & ((1 << 64) - 1)
                        if value_50 < 0 or value_50 >= len(value_48.cells):
                            raise PortableFault(1, None)
                        value_51 = value_48.cells[value_50].get()
                        value_52 = value_51 == 47.0
                        if value_52:
                            value_53 = "/"
                        else:
                            value_53 = "."
                        return value_53
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l11124_decbe62d8a_17
                value_55 = value_54 == 1.0
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l11123_6692c1f0d0_4.get()
                    _roots.operands[-1].append(value_57)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _roots.operands[-1].append(value_58)
                    value_59 = _roots.keep(0.0)
                    if math.isnan(value_59):
                        value_59 = 0
                    elif math.isinf(value_59):
                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                    else:
                        value_59 = int(value_59)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    if value_60 < 0 or value_60 >= len(value_58.cells):
                        raise PortableFault(1, None)
                    value_61 = value_58.cells[value_60].get()
                    value_62 = value_61 == 47.0
                    value_56 = value_62
                if value_56:
                    try:
                        return "//"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_63 = local_t2p_l11123_6692c1f0d0_4.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(0.0)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l11124_decbe62d8a_17
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_64, value_65, value_67)
                return value_68
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_posix_path_ts_posixBasename_2151__2635dbfc00 = False
def fn_t2p_rt_posix_path_ts_posixBasename_2151__2635dbfc00(state, local_t2p_l11125_ea7cf4aa06_0, local_t2p_l11126_bd43716a6e_1) -> str:
    "Generated function: fn_t2p_rt_posix_path_ts_posixBasename_2151__2635dbfc00"
    global _linked_fn_t2p_rt_posix_path_ts_posixBasename_2151__2635dbfc00, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_posix_path_ts_posixBasename_2151__2635dbfc00:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_posix_path_ts_posixBasename_2151__2635dbfc00 = True
    with state._heap.frame(state, (local_t2p_l11125_ea7cf4aa06_0, local_t2p_l11126_bd43716a6e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11125_ea7cf4aa06_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l11127_bc21121017_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l11126_bd43716a6e_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l11128_6d0316f0d6_9 = _roots.bind(_Cell(value_9))
            try:
                local_t2p_l11129_9b9db56cd1_10 = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_12 = -(1.0)
                local_t2p_l11130_e99792c043_12 = value_12
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l11131_eef26b5965_13 = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_15 = local_t2p_l11128_6d0316f0d6_9.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = _roots.keep(len(value_16.cells))
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 > 0.0
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l11128_6d0316f0d6_9.get()
                    _roots.operands[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _roots.keep(len(value_23.cells))
                    value_25 = int(value_24) & ((1 << 64) - 1)
                    value_26 = float(value_25)
                    value_27 = local_t2p_l11127_bc21121017_5.get()
                    _roots.operands[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _roots.keep(len(value_28.cells))
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    value_31 = float(value_30)
                    value_32 = value_26 <= value_31
                    value_21 = value_32
                if value_21:
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l11125_ea7cf4aa06_0.get()
                        value_34 = local_t2p_l11126_bd43716a6e_1.get()
                        value_35 = value_33 == value_34
                        if value_35:
                            try:
                                return ""
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    try:
                        value_36 = local_t2p_l11128_6d0316f0d6_9.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = len(value_37.cells)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        value_40 = float(value_39)
                        value_41 = value_40 - 1.0
                        local_t2p_l11132_dda90254ea_41 = value_41
                    finally:
                        _roots.heap.poll()
                    try:
                        value_43 = -(1.0)
                        local_t2p_l11133_b416b5559e_43 = value_43
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        try:
                            value_45 = local_t2p_l11127_bc21121017_5.get()
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            value_47 = len(value_46.cells)
                            value_48 = int(value_47) & ((1 << 64) - 1)
                            value_49 = float(value_48)
                            value_50 = value_49 - 1.0
                            local_t2p_l11134_117de8db41_50 = value_50
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_52 = local_t2p_l11134_117de8db41_50
                                    value_53 = value_52 >= 0.0
                                    value_54 = value_53
                                finally:
                                    _roots.heap.poll()
                                if not value_54:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l11127_bc21121017_5.get()
                                        _roots.operands[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _roots.operands[-1].append(value_56)
                                        value_57 = local_t2p_l11134_117de8db41_50
                                        value_58 = _roots.keep(value_57)
                                        if math.isnan(value_58):
                                            value_58 = 0
                                        elif math.isinf(value_58):
                                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                        else:
                                            value_58 = int(value_58)
                                        value_59 = int(value_58) & ((1 << 64) - 1)
                                        if value_59 < 0 or value_59 >= len(value_56.cells):
                                            raise PortableFault(1, None)
                                        value_60 = value_56.cells[value_59].get()
                                        value_61 = value_60 == 47.0
                                        if value_61:
                                            def value_62():
                                                nonlocal local_t2p_l11129_9b9db56cd1_10, local_t2p_l11130_e99792c043_12, local_t2p_l11131_eef26b5965_13, local_t2p_l11132_dda90254ea_41, local_t2p_l11133_b416b5559e_43, local_t2p_l11134_117de8db41_50
                                                with _roots.heap.statement_context:
                                                    value_63 = local_t2p_l11131_eef26b5965_13
                                                    value_64 = _roots.keep(not (value_63))
                                                    if value_64:
                                                        try:
                                                            value_65 = local_t2p_l11134_117de8db41_50
                                                            value_66 = value_65 + 1.0
                                                            local_t2p_l11129_9b9db56cd1_10 = value_66
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_62()
                                        else:
                                            def value_67():
                                                nonlocal local_t2p_l11129_9b9db56cd1_10, local_t2p_l11130_e99792c043_12, local_t2p_l11131_eef26b5965_13, local_t2p_l11132_dda90254ea_41, local_t2p_l11133_b416b5559e_43, local_t2p_l11134_117de8db41_50
                                                with _roots.heap.statement_context:
                                                    value_68 = local_t2p_l11133_b416b5559e_43
                                                    value_69 = value_68 < 0.0
                                                    if value_69:
                                                        try:
                                                            local_t2p_l11131_eef26b5965_13 = False
                                                        finally:
                                                            _roots.heap.poll()
                                                        try:
                                                            value_70 = local_t2p_l11134_117de8db41_50
                                                            value_71 = value_70 + 1.0
                                                            local_t2p_l11133_b416b5559e_43 = value_71
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_72 = local_t2p_l11132_dda90254ea_41
                                                    value_73 = value_72 >= 0.0
                                                    if value_73:
                                                        with _roots.heap.statement_context:
                                                            value_74 = local_t2p_l11127_bc21121017_5.get()
                                                            _roots.operands[-1].append(value_74)
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            _roots.operands[-1].append(value_75)
                                                            value_76 = local_t2p_l11134_117de8db41_50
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
                                                            value_80 = local_t2p_l11128_6d0316f0d6_9.get()
                                                            _roots.operands[-1].append(value_80)
                                                            if value_80 is None:
                                                                raise PortableFault(1, None)
                                                            value_81 = value_80.get()
                                                            _roots.operands[-1].append(value_81)
                                                            value_82 = local_t2p_l11132_dda90254ea_41
                                                            value_83 = _roots.keep(value_82)
                                                            if math.isnan(value_83):
                                                                value_83 = 0
                                                            elif math.isinf(value_83):
                                                                value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                                                            else:
                                                                value_83 = int(value_83)
                                                            value_84 = int(value_83) & ((1 << 64) - 1)
                                                            if value_84 < 0 or value_84 >= len(value_81.cells):
                                                                raise PortableFault(1, None)
                                                            value_85 = value_81.cells[value_84].get()
                                                            value_86 = value_79 == value_85
                                                            if value_86:
                                                                try:
                                                                    value_87 = local_t2p_l11132_dda90254ea_41
                                                                    value_88 = value_87 - 1.0
                                                                    local_t2p_l11132_dda90254ea_41 = value_88
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    value_89 = local_t2p_l11132_dda90254ea_41
                                                                    value_90 = value_89 < 0.0
                                                                    if value_90:
                                                                        try:
                                                                            value_91 = local_t2p_l11134_117de8db41_50
                                                                            local_t2p_l11130_e99792c043_12 = value_91
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                    else:
                                                                        pass
                                                            else:
                                                                try:
                                                                    value_92 = -(1.0)
                                                                    local_t2p_l11132_dda90254ea_41 = value_92
                                                                finally:
                                                                    _roots.heap.poll()
                                                                try:
                                                                    value_93 = local_t2p_l11133_b416b5559e_43
                                                                    local_t2p_l11130_e99792c043_12 = value_93
                                                                finally:
                                                                    _roots.heap.poll()
                                                    else:
                                                        pass
                                            value_67()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_94 = local_t2p_l11134_117de8db41_50
                                        value_95 = value_94 - 1.0
                                        local_t2p_l11134_117de8db41_50 = value_95
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    with _roots.heap.statement_context:
                        value_96 = local_t2p_l11129_9b9db56cd1_10
                        value_97 = local_t2p_l11130_e99792c043_12
                        value_98 = value_96 == value_97
                        if value_98:
                            try:
                                value_99 = local_t2p_l11133_b416b5559e_43
                                local_t2p_l11130_e99792c043_12 = value_99
                            finally:
                                _roots.heap.poll()
                        else:
                            with _roots.heap.statement_context:
                                value_100 = local_t2p_l11130_e99792c043_12
                                value_101 = value_100 < 0.0
                                if value_101:
                                    try:
                                        value_102 = local_t2p_l11127_bc21121017_5.get()
                                        if value_102 is None:
                                            raise PortableFault(1, None)
                                        value_103 = value_102.get()
                                        value_104 = len(value_103.cells)
                                        value_105 = int(value_104) & ((1 << 64) - 1)
                                        value_106 = float(value_105)
                                        local_t2p_l11130_e99792c043_12 = value_106
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                    with _roots.heap.statement_context:
                        value_107 = local_t2p_l11127_bc21121017_5.get()
                        _roots.operands[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _roots.operands[-1].append(value_108)
                        value_109 = local_t2p_l11129_9b9db56cd1_10
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        value_111 = local_t2p_l11130_e99792c043_12
                        value_112 = value_111 < 0.0
                        if value_112:
                            value_113 = 0.0
                        else:
                            value_114 = local_t2p_l11130_e99792c043_12
                            value_113 = value_114
                        value_115 = _Cell(value_113)
                        _roots.operands[-1].append(value_115)
                        value_116 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_108, value_110, value_115)
                        return value_116
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    value_117 = local_t2p_l11127_bc21121017_5.get()
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117.get()
                    value_119 = len(value_118.cells)
                    value_120 = int(value_119) & ((1 << 64) - 1)
                    value_121 = float(value_120)
                    value_122 = value_121 - 1.0
                    local_t2p_l11135_cfd6bbe7ff_122 = value_122
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_124 = local_t2p_l11135_cfd6bbe7ff_122
                            value_125 = value_124 >= 0.0
                            value_126 = value_125
                        finally:
                            _roots.heap.poll()
                        if not value_126:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_127 = local_t2p_l11127_bc21121017_5.get()
                                _roots.operands[-1].append(value_127)
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127.get()
                                _roots.operands[-1].append(value_128)
                                value_129 = local_t2p_l11135_cfd6bbe7ff_122
                                value_130 = _roots.keep(value_129)
                                if math.isnan(value_130):
                                    value_130 = 0
                                elif math.isinf(value_130):
                                    value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                else:
                                    value_130 = int(value_130)
                                value_131 = int(value_130) & ((1 << 64) - 1)
                                if value_131 < 0 or value_131 >= len(value_128.cells):
                                    raise PortableFault(1, None)
                                value_132 = value_128.cells[value_131].get()
                                value_133 = value_132 == 47.0
                                if value_133:
                                    with _roots.heap.statement_context:
                                        value_134 = local_t2p_l11131_eef26b5965_13
                                        value_135 = _roots.keep(not (value_134))
                                        if value_135:
                                            def value_136():
                                                nonlocal local_t2p_l11129_9b9db56cd1_10, local_t2p_l11130_e99792c043_12, local_t2p_l11131_eef26b5965_13, local_t2p_l11135_cfd6bbe7ff_122
                                                try:
                                                    value_137 = local_t2p_l11135_cfd6bbe7ff_122
                                                    value_138 = value_137 + 1.0
                                                    local_t2p_l11129_9b9db56cd1_10 = value_138
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    raise _Break()
                                            value_136()
                                        else:
                                            pass
                                else:
                                    with _roots.heap.statement_context:
                                        value_139 = local_t2p_l11130_e99792c043_12
                                        value_140 = value_139 < 0.0
                                        if value_140:
                                            def value_141():
                                                nonlocal local_t2p_l11129_9b9db56cd1_10, local_t2p_l11130_e99792c043_12, local_t2p_l11131_eef26b5965_13, local_t2p_l11135_cfd6bbe7ff_122
                                                try:
                                                    local_t2p_l11131_eef26b5965_13 = False
                                                finally:
                                                    _roots.heap.poll()
                                                try:
                                                    value_142 = local_t2p_l11135_cfd6bbe7ff_122
                                                    value_143 = value_142 + 1.0
                                                    local_t2p_l11130_e99792c043_12 = value_143
                                                finally:
                                                    _roots.heap.poll()
                                            value_141()
                                        else:
                                            pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_144 = local_t2p_l11135_cfd6bbe7ff_122
                                value_145 = value_144 - 1.0
                                local_t2p_l11135_cfd6bbe7ff_122 = value_145
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_146 = local_t2p_l11130_e99792c043_12
                value_147 = value_146 < 0.0
                if value_147:
                    value_148 = ""
                else:
                    value_149 = local_t2p_l11127_bc21121017_5.get()
                    _roots.operands[-1].append(value_149)
                    value_150 = _Cell(value_149)
                    _roots.operands[-1].append(value_150)
                    value_151 = local_t2p_l11129_9b9db56cd1_10
                    value_152 = _Cell(value_151)
                    _roots.operands[-1].append(value_152)
                    value_153 = local_t2p_l11130_e99792c043_12
                    value_154 = _Cell(value_153)
                    _roots.operands[-1].append(value_154)
                    value_155 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_150, value_152, value_154)
                    value_148 = value_155
                return value_148
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
