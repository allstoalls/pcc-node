# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_node_runtime import _values as _storage
from pcc_js.units import text_units as unit_5a862511f9f3
def fn_pcc_node_semantics_posix_path_ts_posixNo_0450e7f737(state, local_t2p_l0_f2d30b3280_0) -> str:
    "Generated function: fn_pcc_node_semantics_posix_path_ts_posixNo_0450e7f737"
    value_2 = local_t2p_l0_f2d30b3280_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_3)
    local_t2p_l1_135d58562b_4 = _Cell(value_4)
    value_6 = local_t2p_l1_135d58562b_4.get()
    if value_6 is None:
        raise PortableFault(1, None)
    value_7 = value_6.get()
    value_8 = len(value_7.cells)
    value_9 = int(value_8) & ((1 << 64) - 1)
    value_10 = float(value_9)
    value_11 = 0.0
    value_12 = value_10 > value_11
    value_13 = value_12
    if value_12:
        value_14 = local_t2p_l1_135d58562b_4.get()
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14.get()
        value_16 = 0.0
        value_17 = value_16
        if math.isnan(value_17):
            value_17 = 0
        elif math.isinf(value_17):
            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
        else:
            value_17 = int(value_17)
        value_18 = int(value_17) & ((1 << 64) - 1)
        if value_18 < 0 or value_18 >= len(value_15.cells):
            raise PortableFault(1, None)
        value_19 = value_15.cells[value_18].get()
        value_20 = 47.0
        value_21 = value_19 == value_20
        value_13 = value_21
    local_t2p_l2_2f5406a576_21 = _Cell(value_13)
    value_23 = _Vector([], 0)
    local_t2p_l3_4724bf89c3_23 = _Cell(value_23)
    value_25 = local_t2p_l3_4724bf89c3_23
    local_t2p_l4_683efe3e44_25 = _Cell(value_25)
    value_27 = 0.0
    local_t2p_l5_b0cb50bf84_27 = _Cell(value_27)
    value_29 = 0.0
    local_t2p_l6_67104717c4_29 = _Cell(value_29)
    while True:
        value_31 = local_t2p_l6_67104717c4_29.get()
        value_32 = local_t2p_l1_135d58562b_4.get()
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32.get()
        value_34 = len(value_33.cells)
        value_35 = int(value_34) & ((1 << 64) - 1)
        value_36 = float(value_35)
        value_37 = value_31 <= value_36
        if not value_37:
            break
        try:
            value_38 = local_t2p_l6_67104717c4_29.get()
            value_39 = local_t2p_l1_135d58562b_4.get()
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39.get()
            value_41 = len(value_40.cells)
            value_42 = int(value_41) & ((1 << 64) - 1)
            value_43 = float(value_42)
            value_44 = value_38 == value_43
            value_45 = value_44
            if not value_44:
                value_46 = local_t2p_l1_135d58562b_4.get()
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                value_48 = local_t2p_l6_67104717c4_29.get()
                value_49 = value_48
                if math.isnan(value_49):
                    value_49 = 0
                elif math.isinf(value_49):
                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                else:
                    value_49 = int(value_49)
                value_50 = int(value_49) & ((1 << 64) - 1)
                if value_50 < 0 or value_50 >= len(value_47.cells):
                    raise PortableFault(1, None)
                value_51 = value_47.cells[value_50].get()
                value_52 = 47.0
                value_53 = value_51 == value_52
                value_45 = value_53
            if value_45:
                value_54 = local_t2p_l1_135d58562b_4.get()
                value_55 = _Cell(value_54)
                value_56 = local_t2p_l5_b0cb50bf84_27.get()
                value_57 = _Cell(value_56)
                value_58 = local_t2p_l6_67104717c4_29.get()
                value_59 = _Cell(value_58)
                value_60 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Stri_642b9d4860(state, value_55, value_57, value_59)
                local_t2p_l7_cf2c831fd4_60 = _Cell(value_60)
                value_62 = local_t2p_l6_67104717c4_29.get()
                value_63 = 1.0
                value_64 = value_62 + value_63
                local_t2p_l5_b0cb50bf84_27.value = value_64
                value_65 = local_t2p_l7_cf2c831fd4_60.get()
                value_66 = ""
                value_67 = value_65 == value_66
                value_68 = value_67
                if not value_67:
                    value_69 = local_t2p_l7_cf2c831fd4_60.get()
                    value_70 = "."
                    value_71 = value_69 == value_70
                    value_68 = value_71
                if value_68:
                    raise _Continue()
                else:
                    pass
                value_72 = local_t2p_l7_cf2c831fd4_60.get()
                value_73 = ".."
                value_74 = value_72 == value_73
                if value_74:
                    value_75 = local_t2p_l4_683efe3e44_25.get()
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    value_77 = len(value_76.cells)
                    value_78 = int(value_77) & ((1 << 64) - 1)
                    value_79 = float(value_78)
                    value_80 = 0.0
                    value_81 = value_79 > value_80
                    value_82 = value_81
                    if value_81:
                        value_83 = local_t2p_l4_683efe3e44_25.get()
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83.get()
                        value_85 = local_t2p_l4_683efe3e44_25.get()
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_86 = value_85.get()
                        value_87 = len(value_86.cells)
                        value_88 = int(value_87) & ((1 << 64) - 1)
                        value_89 = float(value_88)
                        value_90 = 1.0
                        value_91 = value_89 - value_90
                        value_92 = value_91
                        if math.isnan(value_92):
                            value_92 = 0
                        elif math.isinf(value_92):
                            value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                        else:
                            value_92 = int(value_92)
                        value_93 = int(value_92) & ((1 << 64) - 1)
                        if value_93 < 0 or value_93 >= len(value_84.cells):
                            raise PortableFault(1, None)
                        value_94 = value_84.cells[value_93].get()
                        value_95 = ".."
                        value_96 = value_94 != value_95
                        value_82 = value_96
                    if value_82:
                        value_97 = local_t2p_l4_683efe3e44_25.get()
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97.get()
                        value_99 = len(value_98.cells)
                        value_100 = int(value_99) & ((1 << 64) - 1)
                        value_101 = 0
                        value_102 = value_100 > value_101
                        if value_102:
                            value_103 = local_t2p_l4_683efe3e44_25.get()
                            value_104 = local_t2p_l4_683efe3e44_25.get()
                            if value_104 is None:
                                raise PortableFault(1, None)
                            value_105 = value_104.get()
                            value_106 = len(value_105.cells)
                            value_107 = int(value_106) & ((1 << 64) - 1)
                            value_108 = 1
                            value_109 = value_107 - value_108
                            value_110 = int(value_109) & ((1 << 64) - 1)
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_111 = value_103.get()
                            if value_110 < 0 or value_110 > len(value_111.cells):
                                raise PortableFault(1, None)
                            for value_112 in value_111.cells[value_110:]:
                                value_112.clear()
                            del value_111.cells[value_110:]
                        else:
                            pass
                    else:
                        value_113 = local_t2p_l2_2f5406a576_21.get()
                        value_114 = not (value_113)
                        if value_114:
                            value_115 = local_t2p_l4_683efe3e44_25.get()
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_117 = local_t2p_l7_cf2c831fd4_60.get()
                            value_118 = value_116.capacity
                            try:
                                value_116.cells.append(_Cell(value_117))
                                value_119 = len(value_116.cells)
                                value_116.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                                if value_116.capacity != value_118:
                                    value_116.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                else:
                    value_120 = local_t2p_l4_683efe3e44_25.get()
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_121 = value_120.get()
                    value_122 = local_t2p_l7_cf2c831fd4_60.get()
                    value_123 = value_121.capacity
                    try:
                        value_121.cells.append(_Cell(value_122))
                        value_124 = len(value_121.cells)
                        value_121.capacity = value_123 if value_124 <= value_123 else max(value_124, max(1, value_123 * 2))
                        if value_121.capacity != value_123:
                            value_121.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            else:
                pass
        except _Continue:
            pass
        except _Break:
            break
        try:
            value_125 = local_t2p_l6_67104717c4_29.get()
            value_126 = 1.0
            value_127 = value_125 + value_126
            local_t2p_l6_67104717c4_29.value = value_127
        except _Continue:
            continue
        except _Break:
            break
    value_128 = local_t2p_l2_2f5406a576_21.get()
    if value_128:
        value_130 = "/"
        value_129 = value_130
    else:
        value_131 = ""
        value_129 = value_131
    local_t2p_l8_73d7c64049_131 = _Cell(value_129)
    value_133 = 0.0
    local_t2p_l9_48b1474cb7_133 = _Cell(value_133)
    while True:
        value_135 = local_t2p_l9_48b1474cb7_133.get()
        value_136 = local_t2p_l4_683efe3e44_25.get()
        if value_136 is None:
            raise PortableFault(1, None)
        value_137 = value_136.get()
        value_138 = len(value_137.cells)
        value_139 = int(value_138) & ((1 << 64) - 1)
        value_140 = float(value_139)
        value_141 = value_135 < value_140
        if not value_141:
            break
        try:
            value_142 = local_t2p_l9_48b1474cb7_133.get()
            value_143 = 0.0
            value_144 = value_142 > value_143
            if value_144:
                value_145 = local_t2p_l8_73d7c64049_131.get()
                value_146 = "/"
                value_147 = value_145 + value_146
                local_t2p_l8_73d7c64049_131.value = value_147
            else:
                pass
            value_148 = local_t2p_l8_73d7c64049_131.get()
            value_149 = local_t2p_l4_683efe3e44_25.get()
            if value_149 is None:
                raise PortableFault(1, None)
            value_150 = value_149.get()
            value_151 = local_t2p_l9_48b1474cb7_133.get()
            value_152 = value_151
            if math.isnan(value_152):
                value_152 = 0
            elif math.isinf(value_152):
                value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
            else:
                value_152 = int(value_152)
            value_153 = int(value_152) & ((1 << 64) - 1)
            if value_153 < 0 or value_153 >= len(value_150.cells):
                raise PortableFault(1, None)
            value_154 = value_150.cells[value_153].get()
            value_155 = value_148 + value_154
            local_t2p_l8_73d7c64049_131.value = value_155
        except _Continue:
            pass
        except _Break:
            break
        try:
            value_156 = local_t2p_l9_48b1474cb7_133.get()
            value_157 = 1.0
            value_158 = value_156 + value_157
            local_t2p_l9_48b1474cb7_133.value = value_158
        except _Continue:
            continue
        except _Break:
            break
    value_159 = local_t2p_l8_73d7c64049_131.get()
    value_160 = ""
    value_161 = value_159 == value_160
    if value_161:
        value_162 = "."
        local_t2p_l8_73d7c64049_131.value = value_162
    else:
        pass
    value_163 = local_t2p_l1_135d58562b_4.get()
    if value_163 is None:
        raise PortableFault(1, None)
    value_164 = value_163.get()
    value_165 = len(value_164.cells)
    value_166 = int(value_165) & ((1 << 64) - 1)
    value_167 = float(value_166)
    value_168 = 0.0
    value_169 = value_167 > value_168
    value_170 = value_169
    if value_169:
        value_171 = local_t2p_l1_135d58562b_4.get()
        if value_171 is None:
            raise PortableFault(1, None)
        value_172 = value_171.get()
        value_173 = local_t2p_l1_135d58562b_4.get()
        if value_173 is None:
            raise PortableFault(1, None)
        value_174 = value_173.get()
        value_175 = len(value_174.cells)
        value_176 = int(value_175) & ((1 << 64) - 1)
        value_177 = float(value_176)
        value_178 = 1.0
        value_179 = value_177 - value_178
        value_180 = value_179
        if math.isnan(value_180):
            value_180 = 0
        elif math.isinf(value_180):
            value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
        else:
            value_180 = int(value_180)
        value_181 = int(value_180) & ((1 << 64) - 1)
        if value_181 < 0 or value_181 >= len(value_172.cells):
            raise PortableFault(1, None)
        value_182 = value_172.cells[value_181].get()
        value_183 = 47.0
        value_184 = value_182 == value_183
        value_170 = value_184
    value_185 = value_170
    if value_170:
        value_186 = local_t2p_l8_73d7c64049_131.get()
        value_187 = "/"
        value_188 = value_186 != value_187
        value_185 = value_188
    if value_185:
        value_189 = local_t2p_l8_73d7c64049_131.get()
        value_190 = "/"
        value_191 = value_189 + value_190
        local_t2p_l8_73d7c64049_131.value = value_191
    else:
        pass
    value_192 = local_t2p_l8_73d7c64049_131.get()
    return value_192
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_node_semantics_posix_path_ts_posixJo_7b4e9d3aba(state, local_t2p_l10_bfb1783f2d_0) -> str:
    "Generated function: fn_pcc_node_semantics_posix_path_ts_posixJo_7b4e9d3aba"
    value_2 = ""
    local_t2p_l11_3de17e38ad_2 = _Cell(value_2)
    value_4 = 0.0
    local_t2p_l12_ce5cecb714_4 = _Cell(value_4)
    while True:
        value_6 = local_t2p_l12_ce5cecb714_4.get()
        value_7 = local_t2p_l10_bfb1783f2d_0.get()
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_6 < value_11
        if not value_12:
            break
        try:
            value_13 = local_t2p_l10_bfb1783f2d_0.get()
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13.get()
            value_15 = local_t2p_l12_ce5cecb714_4.get()
            value_16 = value_15
            if math.isnan(value_16):
                value_16 = 0
            elif math.isinf(value_16):
                value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
            else:
                value_16 = int(value_16)
            value_17 = int(value_16) & ((1 << 64) - 1)
            if value_17 < 0 or value_17 >= len(value_14.cells):
                raise PortableFault(1, None)
            value_18 = value_14.cells[value_17].get()
            value_19 = ""
            value_20 = value_18 == value_19
            if value_20:
                raise _Continue()
            else:
                pass
            value_21 = local_t2p_l11_3de17e38ad_2.get()
            value_22 = ""
            value_23 = value_21 != value_22
            if value_23:
                value_24 = local_t2p_l11_3de17e38ad_2.get()
                value_25 = "/"
                value_26 = value_24 + value_25
                local_t2p_l11_3de17e38ad_2.value = value_26
            else:
                pass
            value_27 = local_t2p_l11_3de17e38ad_2.get()
            value_28 = local_t2p_l10_bfb1783f2d_0.get()
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28.get()
            value_30 = local_t2p_l12_ce5cecb714_4.get()
            value_31 = value_30
            if math.isnan(value_31):
                value_31 = 0
            elif math.isinf(value_31):
                value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
            else:
                value_31 = int(value_31)
            value_32 = int(value_31) & ((1 << 64) - 1)
            if value_32 < 0 or value_32 >= len(value_29.cells):
                raise PortableFault(1, None)
            value_33 = value_29.cells[value_32].get()
            value_34 = value_27 + value_33
            local_t2p_l11_3de17e38ad_2.value = value_34
        except _Continue:
            pass
        except _Break:
            break
        try:
            value_35 = local_t2p_l12_ce5cecb714_4.get()
            value_36 = 1.0
            value_37 = value_35 + value_36
            local_t2p_l12_ce5cecb714_4.value = value_37
        except _Continue:
            continue
        except _Break:
            break
    value_38 = local_t2p_l11_3de17e38ad_2.get()
    value_39 = _Cell(value_38)
    value_40 = fn_pcc_node_semantics_posix_path_ts_posixNo_0450e7f737(state, value_39)
    return value_40
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_node_semantics_posix_path_ts_posixRe_4b49cc0296(state, local_t2p_l13_7c5e0b83ce_0) -> str:
    "Generated function: fn_pcc_node_semantics_posix_path_ts_posixRe_4b49cc0296"
    value_2 = local_t2p_l13_7c5e0b83ce_0.get()
    value_3 = _Cell(value_2)
    value_4 = fn_pcc_node_semantics_posix_path_ts_posixNo_0450e7f737(state, value_3)
    local_t2p_l14_1e0578a88a_4 = _Cell(value_4)
    value_6 = local_t2p_l14_1e0578a88a_4.get()
    value_7 = _Cell(value_6)
    value_8 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_7)
    local_t2p_l15_c11a0aeb31_8 = _Cell(value_8)
    value_10 = local_t2p_l15_c11a0aeb31_8.get()
    if value_10 is None:
        raise PortableFault(1, None)
    value_11 = value_10.get()
    value_12 = len(value_11.cells)
    value_13 = int(value_12) & ((1 << 64) - 1)
    value_14 = float(value_13)
    value_15 = 1.0
    value_16 = value_14 > value_15
    value_17 = value_16
    if value_16:
        value_18 = local_t2p_l15_c11a0aeb31_8.get()
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18.get()
        value_20 = local_t2p_l15_c11a0aeb31_8.get()
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20.get()
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        value_24 = float(value_23)
        value_25 = 1.0
        value_26 = value_24 - value_25
        value_27 = value_26
        if math.isnan(value_27):
            value_27 = 0
        elif math.isinf(value_27):
            value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
        else:
            value_27 = int(value_27)
        value_28 = int(value_27) & ((1 << 64) - 1)
        if value_28 < 0 or value_28 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_29 = value_19.cells[value_28].get()
        value_30 = 47.0
        value_31 = value_29 == value_30
        value_17 = value_31
    if value_17:
        value_33 = local_t2p_l15_c11a0aeb31_8.get()
        value_34 = _Cell(value_33)
        value_35 = 0.0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l15_c11a0aeb31_8.get()
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37.get()
        value_39 = len(value_38.cells)
        value_40 = int(value_39) & ((1 << 64) - 1)
        value_41 = float(value_40)
        value_42 = 1.0
        value_43 = value_41 - value_42
        value_44 = _Cell(value_43)
        value_45 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Stri_642b9d4860(state, value_34, value_36, value_44)
        value_32 = value_45
    else:
        value_46 = local_t2p_l14_1e0578a88a_4.get()
        value_32 = value_46
    return value_32
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_node_semantics_posix_path_ts_posixIs_5798740f39(state, local_t2p_l16_0ee134e0ea_0) -> bool:
    "Generated function: fn_pcc_node_semantics_posix_path_ts_posixIs_5798740f39"
    value_2 = local_t2p_l16_0ee134e0ea_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_3)
    local_t2p_l17_abcbcd630c_4 = _Cell(value_4)
    value_6 = local_t2p_l17_abcbcd630c_4.get()
    if value_6 is None:
        raise PortableFault(1, None)
    value_7 = value_6.get()
    value_8 = len(value_7.cells)
    value_9 = int(value_8) & ((1 << 64) - 1)
    value_10 = float(value_9)
    value_11 = 0.0
    value_12 = value_10 > value_11
    value_13 = value_12
    if value_12:
        value_14 = local_t2p_l17_abcbcd630c_4.get()
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14.get()
        value_16 = 0.0
        value_17 = value_16
        if math.isnan(value_17):
            value_17 = 0
        elif math.isinf(value_17):
            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
        else:
            value_17 = int(value_17)
        value_18 = int(value_17) & ((1 << 64) - 1)
        if value_18 < 0 or value_18 >= len(value_15.cells):
            raise PortableFault(1, None)
        value_19 = value_15.cells[value_18].get()
        value_20 = 47.0
        value_21 = value_19 == value_20
        value_13 = value_21
    return value_13
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_node_semantics_posix_path_ts_posixEx_63eab7f275(state, local_t2p_l18_8601e4b9fd_0) -> str:
    "Generated function: fn_pcc_node_semantics_posix_path_ts_posixEx_63eab7f275"
    value_2 = local_t2p_l18_8601e4b9fd_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_3)
    local_t2p_l19_4c1a73dcb3_4 = _Cell(value_4)
    value_6 = local_t2p_l19_4c1a73dcb3_4.get()
    if value_6 is None:
        raise PortableFault(1, None)
    value_7 = value_6.get()
    value_8 = len(value_7.cells)
    value_9 = int(value_8) & ((1 << 64) - 1)
    value_10 = float(value_9)
    local_t2p_l20_414de710bd_10 = _Cell(value_10)
    while True:
        value_12 = local_t2p_l20_414de710bd_10.get()
        value_13 = 0.0
        value_14 = value_12 > value_13
        value_15 = value_14
        if value_14:
            value_16 = local_t2p_l19_4c1a73dcb3_4.get()
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16.get()
            value_18 = local_t2p_l20_414de710bd_10.get()
            value_19 = 1.0
            value_20 = value_18 - value_19
            value_21 = value_20
            if math.isnan(value_21):
                value_21 = 0
            elif math.isinf(value_21):
                value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
            else:
                value_21 = int(value_21)
            value_22 = int(value_21) & ((1 << 64) - 1)
            if value_22 < 0 or value_22 >= len(value_17.cells):
                raise PortableFault(1, None)
            value_23 = value_17.cells[value_22].get()
            value_24 = 47.0
            value_25 = value_23 == value_24
            value_15 = value_25
        if not value_15:
            break
        try:
            value_26 = local_t2p_l20_414de710bd_10.get()
            value_27 = 1.0
            value_28 = value_26 - value_27
            local_t2p_l20_414de710bd_10.value = value_28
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
    value_29 = local_t2p_l20_414de710bd_10.get()
    local_t2p_l21_5df930dc86_29 = _Cell(value_29)
    value_31 = 1.0
    value_32 = -(value_31)
    local_t2p_l22_ac72df1520_32 = _Cell(value_32)
    while True:
        value_34 = local_t2p_l21_5df930dc86_29.get()
        value_35 = 0.0
        value_36 = value_34 > value_35
        value_37 = value_36
        if value_36:
            value_38 = local_t2p_l19_4c1a73dcb3_4.get()
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38.get()
            value_40 = local_t2p_l21_5df930dc86_29.get()
            value_41 = 1.0
            value_42 = value_40 - value_41
            value_43 = value_42
            if math.isnan(value_43):
                value_43 = 0
            elif math.isinf(value_43):
                value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
            else:
                value_43 = int(value_43)
            value_44 = int(value_43) & ((1 << 64) - 1)
            if value_44 < 0 or value_44 >= len(value_39.cells):
                raise PortableFault(1, None)
            value_45 = value_39.cells[value_44].get()
            value_46 = 47.0
            value_47 = value_45 != value_46
            value_37 = value_47
        if not value_37:
            break
        try:
            value_48 = local_t2p_l21_5df930dc86_29.get()
            value_49 = 1.0
            value_50 = value_48 - value_49
            local_t2p_l21_5df930dc86_29.value = value_50
            value_51 = local_t2p_l22_ac72df1520_32.get()
            value_52 = 0.0
            value_53 = value_51 < value_52
            value_54 = value_53
            if value_53:
                value_55 = local_t2p_l19_4c1a73dcb3_4.get()
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                value_57 = local_t2p_l21_5df930dc86_29.get()
                value_58 = value_57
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
                value_61 = 46.0
                value_62 = value_60 == value_61
                value_54 = value_62
            if value_54:
                value_63 = local_t2p_l21_5df930dc86_29.get()
                local_t2p_l22_ac72df1520_32.value = value_63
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
    value_64 = local_t2p_l22_ac72df1520_32.get()
    value_65 = local_t2p_l21_5df930dc86_29.get()
    value_66 = value_64 <= value_65
    value_67 = value_66
    if not value_66:
        value_68 = local_t2p_l20_414de710bd_10.get()
        value_69 = local_t2p_l21_5df930dc86_29.get()
        value_70 = value_68 - value_69
        value_71 = 2.0
        value_72 = value_70 == value_71
        value_73 = value_72
        if value_72:
            value_74 = local_t2p_l19_4c1a73dcb3_4.get()
            if value_74 is None:
                raise PortableFault(1, None)
            value_75 = value_74.get()
            value_76 = local_t2p_l21_5df930dc86_29.get()
            value_77 = value_76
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
            value_80 = 46.0
            value_81 = value_79 == value_80
            value_73 = value_81
        value_82 = value_73
        if value_73:
            value_83 = local_t2p_l19_4c1a73dcb3_4.get()
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83.get()
            value_85 = local_t2p_l21_5df930dc86_29.get()
            value_86 = 1.0
            value_87 = value_85 + value_86
            value_88 = value_87
            if math.isnan(value_88):
                value_88 = 0
            elif math.isinf(value_88):
                value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
            else:
                value_88 = int(value_88)
            value_89 = int(value_88) & ((1 << 64) - 1)
            if value_89 < 0 or value_89 >= len(value_84.cells):
                raise PortableFault(1, None)
            value_90 = value_84.cells[value_89].get()
            value_91 = 46.0
            value_92 = value_90 == value_91
            value_82 = value_92
        value_67 = value_82
    if value_67:
        value_93 = ""
        return value_93
    else:
        pass
    value_94 = local_t2p_l19_4c1a73dcb3_4.get()
    value_95 = _Cell(value_94)
    value_96 = local_t2p_l22_ac72df1520_32.get()
    value_97 = _Cell(value_96)
    value_98 = local_t2p_l20_414de710bd_10.get()
    value_99 = _Cell(value_98)
    value_100 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Stri_642b9d4860(state, value_95, value_97, value_99)
    return value_100
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_node_semantics_posix_path_ts_posixDi_df32d30816(state, local_t2p_l23_70c7383ef8_0) -> str:
    "Generated function: fn_pcc_node_semantics_posix_path_ts_posixDi_df32d30816"
    value_2 = local_t2p_l23_70c7383ef8_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_3)
    local_t2p_l24_80c640f929_4 = _Cell(value_4)
    value_6 = local_t2p_l24_80c640f929_4.get()
    if value_6 is None:
        raise PortableFault(1, None)
    value_7 = value_6.get()
    value_8 = len(value_7.cells)
    value_9 = int(value_8) & ((1 << 64) - 1)
    value_10 = float(value_9)
    value_11 = 0.0
    value_12 = value_10 == value_11
    if value_12:
        value_13 = "."
        return value_13
    else:
        pass
    value_14 = local_t2p_l24_80c640f929_4.get()
    if value_14 is None:
        raise PortableFault(1, None)
    value_15 = value_14.get()
    value_16 = len(value_15.cells)
    value_17 = int(value_16) & ((1 << 64) - 1)
    value_18 = float(value_17)
    value_19 = 1.0
    value_20 = value_18 - value_19
    local_t2p_l25_e68f9c066f_20 = _Cell(value_20)
    while True:
        value_22 = local_t2p_l25_e68f9c066f_20.get()
        value_23 = 0.0
        value_24 = value_22 > value_23
        value_25 = value_24
        if value_24:
            value_26 = local_t2p_l24_80c640f929_4.get()
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26.get()
            value_28 = local_t2p_l25_e68f9c066f_20.get()
            value_29 = value_28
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
            value_32 = 47.0
            value_33 = value_31 == value_32
            value_25 = value_33
        if not value_25:
            break
        try:
            value_34 = local_t2p_l25_e68f9c066f_20.get()
            value_35 = 1.0
            value_36 = value_34 - value_35
            local_t2p_l25_e68f9c066f_20.value = value_36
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
    while True:
        value_37 = local_t2p_l25_e68f9c066f_20.get()
        value_38 = 1.0
        value_39 = value_37 >= value_38
        value_40 = value_39
        if value_39:
            value_41 = local_t2p_l24_80c640f929_4.get()
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41.get()
            value_43 = local_t2p_l25_e68f9c066f_20.get()
            value_44 = value_43
            if math.isnan(value_44):
                value_44 = 0
            elif math.isinf(value_44):
                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
            else:
                value_44 = int(value_44)
            value_45 = int(value_44) & ((1 << 64) - 1)
            if value_45 < 0 or value_45 >= len(value_42.cells):
                raise PortableFault(1, None)
            value_46 = value_42.cells[value_45].get()
            value_47 = 47.0
            value_48 = value_46 != value_47
            value_40 = value_48
        if not value_40:
            break
        try:
            value_49 = local_t2p_l25_e68f9c066f_20.get()
            value_50 = 1.0
            value_51 = value_49 - value_50
            local_t2p_l25_e68f9c066f_20.value = value_51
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
    value_52 = local_t2p_l25_e68f9c066f_20.get()
    value_53 = 1.0
    value_54 = value_52 < value_53
    if value_54:
        value_55 = local_t2p_l24_80c640f929_4.get()
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55.get()
        value_57 = 0.0
        value_58 = value_57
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
        value_61 = 47.0
        value_62 = value_60 == value_61
        if value_62:
            value_64 = "/"
            value_63 = value_64
        else:
            value_65 = "."
            value_63 = value_65
        return value_63
    else:
        pass
    value_66 = local_t2p_l25_e68f9c066f_20.get()
    value_67 = 1.0
    value_68 = value_66 == value_67
    value_69 = value_68
    if value_68:
        value_70 = local_t2p_l24_80c640f929_4.get()
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70.get()
        value_72 = 0.0
        value_73 = value_72
        if math.isnan(value_73):
            value_73 = 0
        elif math.isinf(value_73):
            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
        else:
            value_73 = int(value_73)
        value_74 = int(value_73) & ((1 << 64) - 1)
        if value_74 < 0 or value_74 >= len(value_71.cells):
            raise PortableFault(1, None)
        value_75 = value_71.cells[value_74].get()
        value_76 = 47.0
        value_77 = value_75 == value_76
        value_69 = value_77
    if value_69:
        value_78 = "//"
        return value_78
    else:
        pass
    value_79 = local_t2p_l24_80c640f929_4.get()
    value_80 = _Cell(value_79)
    value_81 = 0.0
    value_82 = _Cell(value_81)
    value_83 = local_t2p_l25_e68f9c066f_20.get()
    value_84 = _Cell(value_83)
    value_85 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Stri_642b9d4860(state, value_80, value_82, value_84)
    return value_85
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_node_semantics_posix_path_ts_posixBa_84f7642a27(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1) -> str:
    "Generated function: fn_pcc_node_semantics_posix_path_ts_posixBa_84f7642a27"
    value_3 = local_t2p_l26_3953cfda15_0.get()
    value_4 = _Cell(value_3)
    value_5 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_4)
    local_t2p_l28_fa5f01525c_5 = _Cell(value_5)
    value_7 = local_t2p_l27_bbe1d21ecf_1.get()
    value_8 = _Cell(value_7)
    value_9 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_8)
    local_t2p_l29_4c5d1997b2_9 = _Cell(value_9)
    value_11 = 0.0
    local_t2p_l30_f4b3324412_11 = _Cell(value_11)
    value_13 = 1.0
    value_14 = -(value_13)
    local_t2p_l31_c45a39a612_14 = _Cell(value_14)
    value_16 = True
    local_t2p_l32_adacdc6612_16 = _Cell(value_16)
    value_18 = local_t2p_l29_4c5d1997b2_9.get()
    if value_18 is None:
        raise PortableFault(1, None)
    value_19 = value_18.get()
    value_20 = len(value_19.cells)
    value_21 = int(value_20) & ((1 << 64) - 1)
    value_22 = float(value_21)
    value_23 = 0.0
    value_24 = value_22 > value_23
    value_25 = value_24
    if value_24:
        value_26 = local_t2p_l29_4c5d1997b2_9.get()
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26.get()
        value_28 = len(value_27.cells)
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = local_t2p_l28_fa5f01525c_5.get()
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31.get()
        value_33 = len(value_32.cells)
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = value_30 <= value_35
        value_25 = value_36
    if value_25:
        value_37 = local_t2p_l26_3953cfda15_0.get()
        value_38 = local_t2p_l27_bbe1d21ecf_1.get()
        value_39 = value_37 == value_38
        if value_39:
            value_40 = ""
            return value_40
        else:
            pass
        value_41 = local_t2p_l29_4c5d1997b2_9.get()
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41.get()
        value_43 = len(value_42.cells)
        value_44 = int(value_43) & ((1 << 64) - 1)
        value_45 = float(value_44)
        value_46 = 1.0
        value_47 = value_45 - value_46
        local_t2p_l33_2273933e52_47 = _Cell(value_47)
        value_49 = 1.0
        value_50 = -(value_49)
        local_t2p_l34_ff37ecc8ca_50 = _Cell(value_50)
        value_52 = local_t2p_l28_fa5f01525c_5.get()
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52.get()
        value_54 = len(value_53.cells)
        value_55 = int(value_54) & ((1 << 64) - 1)
        value_56 = float(value_55)
        value_57 = 1.0
        value_58 = value_56 - value_57
        local_t2p_l35_b2aa569bbd_58 = _Cell(value_58)
        while True:
            value_60 = local_t2p_l35_b2aa569bbd_58.get()
            value_61 = 0.0
            value_62 = value_60 >= value_61
            if not value_62:
                break
            try:
                value_63 = local_t2p_l28_fa5f01525c_5.get()
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                value_65 = local_t2p_l35_b2aa569bbd_58.get()
                value_66 = value_65
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                if value_67 < 0 or value_67 >= len(value_64.cells):
                    raise PortableFault(1, None)
                value_68 = value_64.cells[value_67].get()
                value_69 = 47.0
                value_70 = value_68 == value_69
                if value_70:
                    value_71 = local_t2p_l32_adacdc6612_16.get()
                    value_72 = not (value_71)
                    if value_72:
                        value_73 = local_t2p_l35_b2aa569bbd_58.get()
                        value_74 = 1.0
                        value_75 = value_73 + value_74
                        local_t2p_l30_f4b3324412_11.value = value_75
                        raise _Break()
                    else:
                        pass
                else:
                    value_76 = local_t2p_l34_ff37ecc8ca_50.get()
                    value_77 = 0.0
                    value_78 = value_76 < value_77
                    if value_78:
                        value_79 = False
                        local_t2p_l32_adacdc6612_16.value = value_79
                        value_80 = local_t2p_l35_b2aa569bbd_58.get()
                        value_81 = 1.0
                        value_82 = value_80 + value_81
                        local_t2p_l34_ff37ecc8ca_50.value = value_82
                    else:
                        pass
                    value_83 = local_t2p_l33_2273933e52_47.get()
                    value_84 = 0.0
                    value_85 = value_83 >= value_84
                    if value_85:
                        value_86 = local_t2p_l28_fa5f01525c_5.get()
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86.get()
                        value_88 = local_t2p_l35_b2aa569bbd_58.get()
                        value_89 = value_88
                        if math.isnan(value_89):
                            value_89 = 0
                        elif math.isinf(value_89):
                            value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                        else:
                            value_89 = int(value_89)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        if value_90 < 0 or value_90 >= len(value_87.cells):
                            raise PortableFault(1, None)
                        value_91 = value_87.cells[value_90].get()
                        value_92 = local_t2p_l29_4c5d1997b2_9.get()
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92.get()
                        value_94 = local_t2p_l33_2273933e52_47.get()
                        value_95 = value_94
                        if math.isnan(value_95):
                            value_95 = 0
                        elif math.isinf(value_95):
                            value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                        else:
                            value_95 = int(value_95)
                        value_96 = int(value_95) & ((1 << 64) - 1)
                        if value_96 < 0 or value_96 >= len(value_93.cells):
                            raise PortableFault(1, None)
                        value_97 = value_93.cells[value_96].get()
                        value_98 = value_91 == value_97
                        if value_98:
                            value_99 = local_t2p_l33_2273933e52_47.get()
                            value_100 = 1.0
                            value_101 = value_99 - value_100
                            local_t2p_l33_2273933e52_47.value = value_101
                            value_102 = local_t2p_l33_2273933e52_47.get()
                            value_103 = 0.0
                            value_104 = value_102 < value_103
                            if value_104:
                                value_105 = local_t2p_l35_b2aa569bbd_58.get()
                                local_t2p_l31_c45a39a612_14.value = value_105
                            else:
                                pass
                        else:
                            value_106 = 1.0
                            value_107 = -(value_106)
                            local_t2p_l33_2273933e52_47.value = value_107
                            value_108 = local_t2p_l34_ff37ecc8ca_50.get()
                            local_t2p_l31_c45a39a612_14.value = value_108
                    else:
                        pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_109 = local_t2p_l35_b2aa569bbd_58.get()
                value_110 = 1.0
                value_111 = value_109 - value_110
                local_t2p_l35_b2aa569bbd_58.value = value_111
            except _Continue:
                continue
            except _Break:
                break
        value_112 = local_t2p_l30_f4b3324412_11.get()
        value_113 = local_t2p_l31_c45a39a612_14.get()
        value_114 = value_112 == value_113
        if value_114:
            value_115 = local_t2p_l34_ff37ecc8ca_50.get()
            local_t2p_l31_c45a39a612_14.value = value_115
        else:
            value_116 = local_t2p_l31_c45a39a612_14.get()
            value_117 = 0.0
            value_118 = value_116 < value_117
            if value_118:
                value_119 = local_t2p_l28_fa5f01525c_5.get()
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                value_121 = len(value_120.cells)
                value_122 = int(value_121) & ((1 << 64) - 1)
                value_123 = float(value_122)
                local_t2p_l31_c45a39a612_14.value = value_123
            else:
                pass
        value_124 = local_t2p_l28_fa5f01525c_5.get()
        value_125 = _Cell(value_124)
        value_126 = local_t2p_l30_f4b3324412_11.get()
        value_127 = _Cell(value_126)
        value_128 = local_t2p_l31_c45a39a612_14.get()
        value_129 = 0.0
        value_130 = value_128 < value_129
        if value_130:
            value_132 = 0.0
            value_131 = value_132
        else:
            value_133 = local_t2p_l31_c45a39a612_14.get()
            value_131 = value_133
        value_134 = _Cell(value_131)
        value_135 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Stri_642b9d4860(state, value_125, value_127, value_134)
        return value_135
    else:
        pass
    value_136 = local_t2p_l28_fa5f01525c_5.get()
    if value_136 is None:
        raise PortableFault(1, None)
    value_137 = value_136.get()
    value_138 = len(value_137.cells)
    value_139 = int(value_138) & ((1 << 64) - 1)
    value_140 = float(value_139)
    value_141 = 1.0
    value_142 = value_140 - value_141
    local_t2p_l36_817f2a98e4_142 = _Cell(value_142)
    while True:
        value_144 = local_t2p_l36_817f2a98e4_142.get()
        value_145 = 0.0
        value_146 = value_144 >= value_145
        if not value_146:
            break
        try:
            value_147 = local_t2p_l28_fa5f01525c_5.get()
            if value_147 is None:
                raise PortableFault(1, None)
            value_148 = value_147.get()
            value_149 = local_t2p_l36_817f2a98e4_142.get()
            value_150 = value_149
            if math.isnan(value_150):
                value_150 = 0
            elif math.isinf(value_150):
                value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
            else:
                value_150 = int(value_150)
            value_151 = int(value_150) & ((1 << 64) - 1)
            if value_151 < 0 or value_151 >= len(value_148.cells):
                raise PortableFault(1, None)
            value_152 = value_148.cells[value_151].get()
            value_153 = 47.0
            value_154 = value_152 == value_153
            if value_154:
                value_155 = local_t2p_l32_adacdc6612_16.get()
                value_156 = not (value_155)
                if value_156:
                    value_157 = local_t2p_l36_817f2a98e4_142.get()
                    value_158 = 1.0
                    value_159 = value_157 + value_158
                    local_t2p_l30_f4b3324412_11.value = value_159
                    raise _Break()
                else:
                    pass
            else:
                value_160 = local_t2p_l31_c45a39a612_14.get()
                value_161 = 0.0
                value_162 = value_160 < value_161
                if value_162:
                    value_163 = False
                    local_t2p_l32_adacdc6612_16.value = value_163
                    value_164 = local_t2p_l36_817f2a98e4_142.get()
                    value_165 = 1.0
                    value_166 = value_164 + value_165
                    local_t2p_l31_c45a39a612_14.value = value_166
                else:
                    pass
        except _Continue:
            pass
        except _Break:
            break
        try:
            value_167 = local_t2p_l36_817f2a98e4_142.get()
            value_168 = 1.0
            value_169 = value_167 - value_168
            local_t2p_l36_817f2a98e4_142.value = value_169
        except _Continue:
            continue
        except _Break:
            break
    value_170 = local_t2p_l31_c45a39a612_14.get()
    value_171 = 0.0
    value_172 = value_170 < value_171
    if value_172:
        value_174 = ""
        value_173 = value_174
    else:
        value_175 = local_t2p_l28_fa5f01525c_5.get()
        value_176 = _Cell(value_175)
        value_177 = local_t2p_l30_f4b3324412_11.get()
        value_178 = _Cell(value_177)
        value_179 = local_t2p_l31_c45a39a612_14.get()
        value_180 = _Cell(value_179)
        value_181 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Stri_642b9d4860(state, value_176, value_178, value_180)
        value_173 = value_181
    return value_173
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None
