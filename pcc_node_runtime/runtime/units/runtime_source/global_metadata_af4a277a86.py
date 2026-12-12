# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663637366336663632363136633566366436353734363136343631373436313566373437335f73343736633666363236313663346536313734363937363635353037323666373036353732373437393566333133393339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_symbol_b76a7ca153(self):
        return self._cell(1)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(2)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(3)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(4)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(5)

    @property
    def _slot_valueKind_f94334e5a2(self):
        return self._cell(6)

    @property
    def _slot_getName_63178481c6(self):
        return self._cell(7)

    @property
    def _slot_getLength_33106425b6(self):
        return self._cell(8)

    @property
    def _slot_getText_93861f46c8(self):
        return self._cell(9)

    @property
    def _slot_getConstructible_aceb003d55(self):
        return self._cell(10)

    @property
    def _slot_setName_3e1a767c79(self):
        return self._cell(11)

    @property
    def _slot_setLength_b755645f3a(self):
        return self._cell(12)

    @property
    def _slot_setText_3e45066c16(self):
        return self._cell(13)

    @property
    def _slot_setConstructible_29f80ebbf9(self):
        return self._cell(14)

def fn_t2p_rt_global_metadata_ts_globalNativePr_0957315ed3(state) -> str:
    "Generated function: fn_t2p_rt_global_metadata_ts_globalNativePr_0957315ed3"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "32f459e684d0700d3755faafff91f8daefccb78bd2c6b00bc5f0c9dd93914130"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_global_metadata_ts_globalNativePr_b10ff01748(state):
    "Generated function: fn_t2p_rt_global_metadata_ts_globalNativePr_b10ff01748"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Object", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7140_3d31041614_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l7140_3d31041614_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Function", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7141_c1e15c783c_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l7141_c1e15c783c_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7142_647f47d9ed_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l7142_647f47d9ed_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Number", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7143_1adb6e9c1b_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l7143_1adb6e9c1b_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("parseFloat", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7144_4647cb632a_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l7144_4647cb632a_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("parseInt", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7145_262534f77e_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l7145_262534f77e_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Infinity", False, False, False, False, False, "number", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7146_9b14933544_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l7146_9b14933544_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("NaN", False, False, False, False, False, "number", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7147_0f963edd59_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l7147_0f963edd59_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("undefined", False, False, False, False, False, "undefined", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7148_52c2d6a4a7_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l7148_52c2d6a4a7_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Boolean", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7149_b1a7c1430e_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l7149_b1a7c1430e_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("String", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7150_1b3cd048f8_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l7150_1b3cd048f8_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Symbol", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7151_150b11d732_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l7151_150b11d732_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Date", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7152_3445aa0bfa_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l7152_3445aa0bfa_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Promise", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7153_74c4e8ba4f_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l7153_74c4e8ba4f_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("RegExp", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7154_1ded42d1b1_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l7154_1ded42d1b1_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Error", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7155_01e396395e_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l7155_01e396395e_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("AggregateError", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7156_8dd8acf1ec_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l7156_8dd8acf1ec_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("EvalError", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7157_6ce1a2790f_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l7157_6ce1a2790f_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("RangeError", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7158_71e094e511_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l7158_71e094e511_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ReferenceError", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7159_843748307f_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l7159_843748307f_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("SyntaxError", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7160_4254081a2a_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l7160_4254081a2a_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("TypeError", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7161_a0344ed164_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l7161_a0344ed164_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("URIError", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7162_bf23abc8d6_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l7162_bf23abc8d6_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("globalThis", False, False, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7163_fd5d5562c4_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l7163_fd5d5562c4_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("JSON", False, False, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7164_4eaa8ab548_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l7164_4eaa8ab548_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Math", False, False, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7165_4e7933e32b_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l7165_4e7933e32b_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Intl", False, False, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7166_5aa28a762c_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l7166_5aa28a762c_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ArrayBuffer", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7167_923515021c_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l7167_923515021c_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Atomics", False, False, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7168_647df12488_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l7168_647df12488_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Uint8Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7169_0fdde1d347_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l7169_0fdde1d347_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Int8Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7170_251c9fbe61_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l7170_251c9fbe61_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Uint16Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7171_8a5bb8025d_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l7171_8a5bb8025d_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Int16Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7172_37b63c69c7_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l7172_37b63c69c7_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Uint32Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7173_bb697a05f7_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l7173_bb697a05f7_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Int32Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7174_e547716525_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l7174_e547716525_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Float32Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7175_4c7889a222_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l7175_4c7889a222_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Float64Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7176_e7e562490e_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l7176_e7e562490e_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Uint8ClampedArray", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7177_0cf7303260_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l7177_0cf7303260_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("BigUint64Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7178_d582877f36_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l7178_d582877f36_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("BigInt64Array", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7179_c9787ce4df_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l7179_c9787ce4df_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("DataView", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7180_4011bd3b6d_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l7180_4011bd3b6d_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Map", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7181_5af05d8c0f_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l7181_5af05d8c0f_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("BigInt", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7182_103c2a0a7b_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l7182_103c2a0a7b_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Set", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7183_6b2b7ba4bd_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l7183_6b2b7ba4bd_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("WeakMap", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7184_198ce0e1aa_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l7184_198ce0e1aa_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("WeakSet", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7185_f49fd77a01_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l7185_f49fd77a01_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Proxy", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7186_13711dfe5d_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l7186_13711dfe5d_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Reflect", False, False, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7187_5423d51729_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l7187_5423d51729_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("FinalizationRegistry", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7188_b9119e8e7c_241 = _roots.bind(_Cell(value_241))
                            finally:
                                _roots.heap.poll()
                            value_243 = _roots.keep(local_t2p_l7188_b9119e8e7c_241)
                            value_244 = _roots.keep(value_243)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("WeakRef", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7189_cc60dafece_246 = _roots.bind(_Cell(value_246))
                            finally:
                                _roots.heap.poll()
                            value_248 = _roots.keep(local_t2p_l7189_cc60dafece_246)
                            value_249 = _roots.keep(value_248)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        with _roots.heap.scope_context:
                            try:
                                value_251 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("decodeURI", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7190_ecf5ead273_251 = _roots.bind(_Cell(value_251))
                            finally:
                                _roots.heap.poll()
                            value_253 = _roots.keep(local_t2p_l7190_ecf5ead273_251)
                            value_254 = _roots.keep(value_253)
                        value_255 = _Cell(value_254)
                        _roots.operands[-1].append(value_255)
                        with _roots.heap.scope_context:
                            try:
                                value_256 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("decodeURIComponent", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7191_f959b14cb8_256 = _roots.bind(_Cell(value_256))
                            finally:
                                _roots.heap.poll()
                            value_258 = _roots.keep(local_t2p_l7191_f959b14cb8_256)
                            value_259 = _roots.keep(value_258)
                        value_260 = _Cell(value_259)
                        _roots.operands[-1].append(value_260)
                        with _roots.heap.scope_context:
                            try:
                                value_261 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("encodeURI", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7192_c034bb5975_261 = _roots.bind(_Cell(value_261))
                            finally:
                                _roots.heap.poll()
                            value_263 = _roots.keep(local_t2p_l7192_c034bb5975_261)
                            value_264 = _roots.keep(value_263)
                        value_265 = _Cell(value_264)
                        _roots.operands[-1].append(value_265)
                        with _roots.heap.scope_context:
                            try:
                                value_266 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("encodeURIComponent", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7193_0457cbe106_266 = _roots.bind(_Cell(value_266))
                            finally:
                                _roots.heap.poll()
                            value_268 = _roots.keep(local_t2p_l7193_0457cbe106_266)
                            value_269 = _roots.keep(value_268)
                        value_270 = _Cell(value_269)
                        _roots.operands[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("escape", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7194_2e3729dbb4_271 = _roots.bind(_Cell(value_271))
                            finally:
                                _roots.heap.poll()
                            value_273 = _roots.keep(local_t2p_l7194_2e3729dbb4_271)
                            value_274 = _roots.keep(value_273)
                        value_275 = _Cell(value_274)
                        _roots.operands[-1].append(value_275)
                        with _roots.heap.scope_context:
                            try:
                                value_276 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("unescape", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7195_96f06ecf15_276 = _roots.bind(_Cell(value_276))
                            finally:
                                _roots.heap.poll()
                            value_278 = _roots.keep(local_t2p_l7195_96f06ecf15_276)
                            value_279 = _roots.keep(value_278)
                        value_280 = _Cell(value_279)
                        _roots.operands[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("eval", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7196_032b168592_281 = _roots.bind(_Cell(value_281))
                            finally:
                                _roots.heap.poll()
                            value_283 = _roots.keep(local_t2p_l7196_032b168592_281)
                            value_284 = _roots.keep(value_283)
                        value_285 = _Cell(value_284)
                        _roots.operands[-1].append(value_285)
                        with _roots.heap.scope_context:
                            try:
                                value_286 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("isFinite", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7197_fe5f37f949_286 = _roots.bind(_Cell(value_286))
                            finally:
                                _roots.heap.poll()
                            value_288 = _roots.keep(local_t2p_l7197_fe5f37f949_286)
                            value_289 = _roots.keep(value_288)
                        value_290 = _Cell(value_289)
                        _roots.operands[-1].append(value_290)
                        with _roots.heap.scope_context:
                            try:
                                value_291 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("isNaN", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7198_78e6e6fbc1_291 = _roots.bind(_Cell(value_291))
                            finally:
                                _roots.heap.poll()
                            value_293 = _roots.keep(local_t2p_l7198_78e6e6fbc1_291)
                            value_294 = _roots.keep(value_293)
                        value_295 = _Cell(value_294)
                        _roots.operands[-1].append(value_295)
                        with _roots.heap.scope_context:
                            try:
                                value_296 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("console", False, False, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7199_eb931d9f2b_296 = _roots.bind(_Cell(value_296))
                            finally:
                                _roots.heap.poll()
                            value_298 = _roots.keep(local_t2p_l7199_eb931d9f2b_296)
                            value_299 = _roots.keep(value_298)
                        value_300 = _Cell(value_299)
                        _roots.operands[-1].append(value_300)
                        with _roots.heap.scope_context:
                            try:
                                value_301 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("process", False, False, True, False, True, "", "get", 0.0, "get() {\n      return _process;\n    }", False, "set", 1.0, "set(value) {\n      _process = value;\n    }", False)
                                local_t2p_l7200_e5d308daea_301 = _roots.bind(_Cell(value_301))
                            finally:
                                _roots.heap.poll()
                            value_303 = _roots.keep(local_t2p_l7200_e5d308daea_301)
                            value_304 = _roots.keep(value_303)
                        value_305 = _Cell(value_304)
                        _roots.operands[-1].append(value_305)
                        with _roots.heap.scope_context:
                            try:
                                value_306 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("global", False, True, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7201_1dc634420e_306 = _roots.bind(_Cell(value_306))
                            finally:
                                _roots.heap.poll()
                            value_308 = _roots.keep(local_t2p_l7201_1dc634420e_306)
                            value_309 = _roots.keep(value_308)
                        value_310 = _Cell(value_309)
                        _roots.operands[-1].append(value_310)
                        with _roots.heap.scope_context:
                            try:
                                value_311 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Buffer", False, False, True, False, True, "", "get", 0.0, "get() {\n      return _Buffer;\n    }", False, "set", 1.0, "set(value) {\n      _Buffer = value;\n    }", False)
                                local_t2p_l7202_4bb4e1a8f4_311 = _roots.bind(_Cell(value_311))
                            finally:
                                _roots.heap.poll()
                            value_313 = _roots.keep(local_t2p_l7202_4bb4e1a8f4_311)
                            value_314 = _roots.keep(value_313)
                        value_315 = _Cell(value_314)
                        _roots.operands[-1].append(value_315)
                        with _roots.heap.scope_context:
                            try:
                                value_316 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("clearImmediate", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7203_92de603d0e_316 = _roots.bind(_Cell(value_316))
                            finally:
                                _roots.heap.poll()
                            value_318 = _roots.keep(local_t2p_l7203_92de603d0e_316)
                            value_319 = _roots.keep(value_318)
                        value_320 = _Cell(value_319)
                        _roots.operands[-1].append(value_320)
                        with _roots.heap.scope_context:
                            try:
                                value_321 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("setImmediate", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7204_f573cb52d3_321 = _roots.bind(_Cell(value_321))
                            finally:
                                _roots.heap.poll()
                            value_323 = _roots.keep(local_t2p_l7204_f573cb52d3_321)
                            value_324 = _roots.keep(value_323)
                        value_325 = _Cell(value_324)
                        _roots.operands[-1].append(value_325)
                        with _roots.heap.scope_context:
                            try:
                                value_326 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("URL", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7205_5b796b286b_326 = _roots.bind(_Cell(value_326))
                            finally:
                                _roots.heap.poll()
                            value_328 = _roots.keep(local_t2p_l7205_5b796b286b_326)
                            value_329 = _roots.keep(value_328)
                        value_330 = _Cell(value_329)
                        _roots.operands[-1].append(value_330)
                        with _roots.heap.scope_context:
                            try:
                                value_331 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("URLSearchParams", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7206_2ccedc7685_331 = _roots.bind(_Cell(value_331))
                            finally:
                                _roots.heap.poll()
                            value_333 = _roots.keep(local_t2p_l7206_2ccedc7685_331)
                            value_334 = _roots.keep(value_333)
                        value_335 = _Cell(value_334)
                        _roots.operands[-1].append(value_335)
                        with _roots.heap.scope_context:
                            try:
                                value_336 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("DOMException", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7207_e220053686_336 = _roots.bind(_Cell(value_336))
                            finally:
                                _roots.heap.poll()
                            value_338 = _roots.keep(local_t2p_l7207_e220053686_336)
                            value_339 = _roots.keep(value_338)
                        value_340 = _Cell(value_339)
                        _roots.operands[-1].append(value_340)
                        with _roots.heap.scope_context:
                            try:
                                value_341 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("AbortController", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7208_b426a7e4bc_341 = _roots.bind(_Cell(value_341))
                            finally:
                                _roots.heap.poll()
                            value_343 = _roots.keep(local_t2p_l7208_b426a7e4bc_341)
                            value_344 = _roots.keep(value_343)
                        value_345 = _Cell(value_344)
                        _roots.operands[-1].append(value_345)
                        with _roots.heap.scope_context:
                            try:
                                value_346 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("AbortSignal", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7209_2ccda53f1d_346 = _roots.bind(_Cell(value_346))
                            finally:
                                _roots.heap.poll()
                            value_348 = _roots.keep(local_t2p_l7209_2ccda53f1d_346)
                            value_349 = _roots.keep(value_348)
                        value_350 = _Cell(value_349)
                        _roots.operands[-1].append(value_350)
                        with _roots.heap.scope_context:
                            try:
                                value_351 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Event", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7210_3ff118c529_351 = _roots.bind(_Cell(value_351))
                            finally:
                                _roots.heap.poll()
                            value_353 = _roots.keep(local_t2p_l7210_3ff118c529_351)
                            value_354 = _roots.keep(value_353)
                        value_355 = _Cell(value_354)
                        _roots.operands[-1].append(value_355)
                        with _roots.heap.scope_context:
                            try:
                                value_356 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("EventTarget", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7211_1a11e9c42c_356 = _roots.bind(_Cell(value_356))
                            finally:
                                _roots.heap.poll()
                            value_358 = _roots.keep(local_t2p_l7211_1a11e9c42c_356)
                            value_359 = _roots.keep(value_358)
                        value_360 = _Cell(value_359)
                        _roots.operands[-1].append(value_360)
                        with _roots.heap.scope_context:
                            try:
                                value_361 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("TextEncoder", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7212_6c0840b09c_361 = _roots.bind(_Cell(value_361))
                            finally:
                                _roots.heap.poll()
                            value_363 = _roots.keep(local_t2p_l7212_6c0840b09c_361)
                            value_364 = _roots.keep(value_363)
                        value_365 = _Cell(value_364)
                        _roots.operands[-1].append(value_365)
                        with _roots.heap.scope_context:
                            try:
                                value_366 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("TextDecoder", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7213_8f2cddc7e7_366 = _roots.bind(_Cell(value_366))
                            finally:
                                _roots.heap.poll()
                            value_368 = _roots.keep(local_t2p_l7213_8f2cddc7e7_366)
                            value_369 = _roots.keep(value_368)
                        value_370 = _Cell(value_369)
                        _roots.operands[-1].append(value_370)
                        with _roots.heap.scope_context:
                            try:
                                value_371 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("TransformStream", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7214_76c3a8b6b7_371 = _roots.bind(_Cell(value_371))
                            finally:
                                _roots.heap.poll()
                            value_373 = _roots.keep(local_t2p_l7214_76c3a8b6b7_371)
                            value_374 = _roots.keep(value_373)
                        value_375 = _Cell(value_374)
                        _roots.operands[-1].append(value_375)
                        with _roots.heap.scope_context:
                            try:
                                value_376 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("TransformStreamDefaultController", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7215_ee75b24c3c_376 = _roots.bind(_Cell(value_376))
                            finally:
                                _roots.heap.poll()
                            value_378 = _roots.keep(local_t2p_l7215_ee75b24c3c_376)
                            value_379 = _roots.keep(value_378)
                        value_380 = _Cell(value_379)
                        _roots.operands[-1].append(value_380)
                        with _roots.heap.scope_context:
                            try:
                                value_381 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("WritableStream", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7216_78faad439f_381 = _roots.bind(_Cell(value_381))
                            finally:
                                _roots.heap.poll()
                            value_383 = _roots.keep(local_t2p_l7216_78faad439f_381)
                            value_384 = _roots.keep(value_383)
                        value_385 = _Cell(value_384)
                        _roots.operands[-1].append(value_385)
                        with _roots.heap.scope_context:
                            try:
                                value_386 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("WritableStreamDefaultController", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7217_7dc81bb82e_386 = _roots.bind(_Cell(value_386))
                            finally:
                                _roots.heap.poll()
                            value_388 = _roots.keep(local_t2p_l7217_7dc81bb82e_386)
                            value_389 = _roots.keep(value_388)
                        value_390 = _Cell(value_389)
                        _roots.operands[-1].append(value_390)
                        with _roots.heap.scope_context:
                            try:
                                value_391 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("WritableStreamDefaultWriter", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7218_0fe87275ee_391 = _roots.bind(_Cell(value_391))
                            finally:
                                _roots.heap.poll()
                            value_393 = _roots.keep(local_t2p_l7218_0fe87275ee_391)
                            value_394 = _roots.keep(value_393)
                        value_395 = _Cell(value_394)
                        _roots.operands[-1].append(value_395)
                        with _roots.heap.scope_context:
                            try:
                                value_396 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ReadableStream", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7219_17965aac85_396 = _roots.bind(_Cell(value_396))
                            finally:
                                _roots.heap.poll()
                            value_398 = _roots.keep(local_t2p_l7219_17965aac85_396)
                            value_399 = _roots.keep(value_398)
                        value_400 = _Cell(value_399)
                        _roots.operands[-1].append(value_400)
                        with _roots.heap.scope_context:
                            try:
                                value_401 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ReadableStreamDefaultReader", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7220_4f6a08324a_401 = _roots.bind(_Cell(value_401))
                            finally:
                                _roots.heap.poll()
                            value_403 = _roots.keep(local_t2p_l7220_4f6a08324a_401)
                            value_404 = _roots.keep(value_403)
                        value_405 = _Cell(value_404)
                        _roots.operands[-1].append(value_405)
                        with _roots.heap.scope_context:
                            try:
                                value_406 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ReadableStreamBYOBReader", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7221_a8a3d72d4b_406 = _roots.bind(_Cell(value_406))
                            finally:
                                _roots.heap.poll()
                            value_408 = _roots.keep(local_t2p_l7221_a8a3d72d4b_406)
                            value_409 = _roots.keep(value_408)
                        value_410 = _Cell(value_409)
                        _roots.operands[-1].append(value_410)
                        with _roots.heap.scope_context:
                            try:
                                value_411 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ReadableStreamBYOBRequest", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7222_48d0ba667d_411 = _roots.bind(_Cell(value_411))
                            finally:
                                _roots.heap.poll()
                            value_413 = _roots.keep(local_t2p_l7222_48d0ba667d_411)
                            value_414 = _roots.keep(value_413)
                        value_415 = _Cell(value_414)
                        _roots.operands[-1].append(value_415)
                        with _roots.heap.scope_context:
                            try:
                                value_416 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ReadableByteStreamController", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7223_0705d3227c_416 = _roots.bind(_Cell(value_416))
                            finally:
                                _roots.heap.poll()
                            value_418 = _roots.keep(local_t2p_l7223_0705d3227c_416)
                            value_419 = _roots.keep(value_418)
                        value_420 = _Cell(value_419)
                        _roots.operands[-1].append(value_420)
                        with _roots.heap.scope_context:
                            try:
                                value_421 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ReadableStreamDefaultController", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7224_59fc93fe23_421 = _roots.bind(_Cell(value_421))
                            finally:
                                _roots.heap.poll()
                            value_423 = _roots.keep(local_t2p_l7224_59fc93fe23_421)
                            value_424 = _roots.keep(value_423)
                        value_425 = _Cell(value_424)
                        _roots.operands[-1].append(value_425)
                        with _roots.heap.scope_context:
                            try:
                                value_426 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("ByteLengthQueuingStrategy", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7225_bc64b4c100_426 = _roots.bind(_Cell(value_426))
                            finally:
                                _roots.heap.poll()
                            value_428 = _roots.keep(local_t2p_l7225_bc64b4c100_426)
                            value_429 = _roots.keep(value_428)
                        value_430 = _Cell(value_429)
                        _roots.operands[-1].append(value_430)
                        with _roots.heap.scope_context:
                            try:
                                value_431 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("CountQueuingStrategy", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7226_e856636b2f_431 = _roots.bind(_Cell(value_431))
                            finally:
                                _roots.heap.poll()
                            value_433 = _roots.keep(local_t2p_l7226_e856636b2f_431)
                            value_434 = _roots.keep(value_433)
                        value_435 = _Cell(value_434)
                        _roots.operands[-1].append(value_435)
                        with _roots.heap.scope_context:
                            try:
                                value_436 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("TextEncoderStream", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7227_efeec548d1_436 = _roots.bind(_Cell(value_436))
                            finally:
                                _roots.heap.poll()
                            value_438 = _roots.keep(local_t2p_l7227_efeec548d1_436)
                            value_439 = _roots.keep(value_438)
                        value_440 = _Cell(value_439)
                        _roots.operands[-1].append(value_440)
                        with _roots.heap.scope_context:
                            try:
                                value_441 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("TextDecoderStream", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7228_c4401d79f6_441 = _roots.bind(_Cell(value_441))
                            finally:
                                _roots.heap.poll()
                            value_443 = _roots.keep(local_t2p_l7228_c4401d79f6_441)
                            value_444 = _roots.keep(value_443)
                        value_445 = _Cell(value_444)
                        _roots.operands[-1].append(value_445)
                        with _roots.heap.scope_context:
                            try:
                                value_446 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("CompressionStream", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7229_f78b47c1aa_446 = _roots.bind(_Cell(value_446))
                            finally:
                                _roots.heap.poll()
                            value_448 = _roots.keep(local_t2p_l7229_f78b47c1aa_446)
                            value_449 = _roots.keep(value_448)
                        value_450 = _Cell(value_449)
                        _roots.operands[-1].append(value_450)
                        with _roots.heap.scope_context:
                            try:
                                value_451 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("DecompressionStream", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7230_bc9d521ebb_451 = _roots.bind(_Cell(value_451))
                            finally:
                                _roots.heap.poll()
                            value_453 = _roots.keep(local_t2p_l7230_bc9d521ebb_451)
                            value_454 = _roots.keep(value_453)
                        value_455 = _Cell(value_454)
                        _roots.operands[-1].append(value_455)
                        with _roots.heap.scope_context:
                            try:
                                value_456 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("clearInterval", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7231_99f46aafd5_456 = _roots.bind(_Cell(value_456))
                            finally:
                                _roots.heap.poll()
                            value_458 = _roots.keep(local_t2p_l7231_99f46aafd5_456)
                            value_459 = _roots.keep(value_458)
                        value_460 = _Cell(value_459)
                        _roots.operands[-1].append(value_460)
                        with _roots.heap.scope_context:
                            try:
                                value_461 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("clearTimeout", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7232_ba525b2220_461 = _roots.bind(_Cell(value_461))
                            finally:
                                _roots.heap.poll()
                            value_463 = _roots.keep(local_t2p_l7232_ba525b2220_461)
                            value_464 = _roots.keep(value_463)
                        value_465 = _Cell(value_464)
                        _roots.operands[-1].append(value_465)
                        with _roots.heap.scope_context:
                            try:
                                value_466 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("setInterval", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7233_7cf1dede9e_466 = _roots.bind(_Cell(value_466))
                            finally:
                                _roots.heap.poll()
                            value_468 = _roots.keep(local_t2p_l7233_7cf1dede9e_466)
                            value_469 = _roots.keep(value_468)
                        value_470 = _Cell(value_469)
                        _roots.operands[-1].append(value_470)
                        with _roots.heap.scope_context:
                            try:
                                value_471 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("setTimeout", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7234_7edd4e3d81_471 = _roots.bind(_Cell(value_471))
                            finally:
                                _roots.heap.poll()
                            value_473 = _roots.keep(local_t2p_l7234_7edd4e3d81_471)
                            value_474 = _roots.keep(value_473)
                        value_475 = _Cell(value_474)
                        _roots.operands[-1].append(value_475)
                        with _roots.heap.scope_context:
                            try:
                                value_476 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("queueMicrotask", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7235_5e4041d979_476 = _roots.bind(_Cell(value_476))
                            finally:
                                _roots.heap.poll()
                            value_478 = _roots.keep(local_t2p_l7235_5e4041d979_476)
                            value_479 = _roots.keep(value_478)
                        value_480 = _Cell(value_479)
                        _roots.operands[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("structuredClone", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7236_63bb624412_481 = _roots.bind(_Cell(value_481))
                            finally:
                                _roots.heap.poll()
                            value_483 = _roots.keep(local_t2p_l7236_63bb624412_481)
                            value_484 = _roots.keep(value_483)
                        value_485 = _Cell(value_484)
                        _roots.operands[-1].append(value_485)
                        with _roots.heap.scope_context:
                            try:
                                value_486 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("atob", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7237_fcb86d4a55_486 = _roots.bind(_Cell(value_486))
                            finally:
                                _roots.heap.poll()
                            value_488 = _roots.keep(local_t2p_l7237_fcb86d4a55_486)
                            value_489 = _roots.keep(value_488)
                        value_490 = _Cell(value_489)
                        _roots.operands[-1].append(value_490)
                        with _roots.heap.scope_context:
                            try:
                                value_491 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("btoa", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7238_f05eaaae13_491 = _roots.bind(_Cell(value_491))
                            finally:
                                _roots.heap.poll()
                            value_493 = _roots.keep(local_t2p_l7238_f05eaaae13_491)
                            value_494 = _roots.keep(value_493)
                        value_495 = _Cell(value_494)
                        _roots.operands[-1].append(value_495)
                        with _roots.heap.scope_context:
                            try:
                                value_496 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("BroadcastChannel", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7239_fed4d00f90_496 = _roots.bind(_Cell(value_496))
                            finally:
                                _roots.heap.poll()
                            value_498 = _roots.keep(local_t2p_l7239_fed4d00f90_496)
                            value_499 = _roots.keep(value_498)
                        value_500 = _Cell(value_499)
                        _roots.operands[-1].append(value_500)
                        with _roots.heap.scope_context:
                            try:
                                value_501 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("MessageChannel", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7240_258fbce07f_501 = _roots.bind(_Cell(value_501))
                            finally:
                                _roots.heap.poll()
                            value_503 = _roots.keep(local_t2p_l7240_258fbce07f_501)
                            value_504 = _roots.keep(value_503)
                        value_505 = _Cell(value_504)
                        _roots.operands[-1].append(value_505)
                        with _roots.heap.scope_context:
                            try:
                                value_506 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("MessagePort", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7241_b5addc4f08_506 = _roots.bind(_Cell(value_506))
                            finally:
                                _roots.heap.poll()
                            value_508 = _roots.keep(local_t2p_l7241_b5addc4f08_506)
                            value_509 = _roots.keep(value_508)
                        value_510 = _Cell(value_509)
                        _roots.operands[-1].append(value_510)
                        with _roots.heap.scope_context:
                            try:
                                value_511 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Blob", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7242_d3d0cbcde4_511 = _roots.bind(_Cell(value_511))
                            finally:
                                _roots.heap.poll()
                            value_513 = _roots.keep(local_t2p_l7242_d3d0cbcde4_511)
                            value_514 = _roots.keep(value_513)
                        value_515 = _Cell(value_514)
                        _roots.operands[-1].append(value_515)
                        with _roots.heap.scope_context:
                            try:
                                value_516 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("File", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7243_916ff4543d_516 = _roots.bind(_Cell(value_516))
                            finally:
                                _roots.heap.poll()
                            value_518 = _roots.keep(local_t2p_l7243_916ff4543d_516)
                            value_519 = _roots.keep(value_518)
                        value_520 = _Cell(value_519)
                        _roots.operands[-1].append(value_520)
                        with _roots.heap.scope_context:
                            try:
                                value_521 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Performance", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7244_93ec0a55f9_521 = _roots.bind(_Cell(value_521))
                            finally:
                                _roots.heap.poll()
                            value_523 = _roots.keep(local_t2p_l7244_93ec0a55f9_521)
                            value_524 = _roots.keep(value_523)
                        value_525 = _Cell(value_524)
                        _roots.operands[-1].append(value_525)
                        with _roots.heap.scope_context:
                            try:
                                value_526 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("PerformanceEntry", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7245_7a959b7409_526 = _roots.bind(_Cell(value_526))
                            finally:
                                _roots.heap.poll()
                            value_528 = _roots.keep(local_t2p_l7245_7a959b7409_526)
                            value_529 = _roots.keep(value_528)
                        value_530 = _Cell(value_529)
                        _roots.operands[-1].append(value_530)
                        with _roots.heap.scope_context:
                            try:
                                value_531 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("PerformanceMark", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7246_51bf5d24ae_531 = _roots.bind(_Cell(value_531))
                            finally:
                                _roots.heap.poll()
                            value_533 = _roots.keep(local_t2p_l7246_51bf5d24ae_531)
                            value_534 = _roots.keep(value_533)
                        value_535 = _Cell(value_534)
                        _roots.operands[-1].append(value_535)
                        with _roots.heap.scope_context:
                            try:
                                value_536 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("PerformanceMeasure", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7247_80ada56a8c_536 = _roots.bind(_Cell(value_536))
                            finally:
                                _roots.heap.poll()
                            value_538 = _roots.keep(local_t2p_l7247_80ada56a8c_536)
                            value_539 = _roots.keep(value_538)
                        value_540 = _Cell(value_539)
                        _roots.operands[-1].append(value_540)
                        with _roots.heap.scope_context:
                            try:
                                value_541 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("PerformanceObserver", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7248_0654b6ec94_541 = _roots.bind(_Cell(value_541))
                            finally:
                                _roots.heap.poll()
                            value_543 = _roots.keep(local_t2p_l7248_0654b6ec94_541)
                            value_544 = _roots.keep(value_543)
                        value_545 = _Cell(value_544)
                        _roots.operands[-1].append(value_545)
                        with _roots.heap.scope_context:
                            try:
                                value_546 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("PerformanceObserverEntryList", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7249_dd361b0902_546 = _roots.bind(_Cell(value_546))
                            finally:
                                _roots.heap.poll()
                            value_548 = _roots.keep(local_t2p_l7249_dd361b0902_546)
                            value_549 = _roots.keep(value_548)
                        value_550 = _Cell(value_549)
                        _roots.operands[-1].append(value_550)
                        with _roots.heap.scope_context:
                            try:
                                value_551 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("PerformanceResourceTiming", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7250_5e32d59d6a_551 = _roots.bind(_Cell(value_551))
                            finally:
                                _roots.heap.poll()
                            value_553 = _roots.keep(local_t2p_l7250_5e32d59d6a_551)
                            value_554 = _roots.keep(value_553)
                        value_555 = _Cell(value_554)
                        _roots.operands[-1].append(value_555)
                        with _roots.heap.scope_context:
                            try:
                                value_556 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("performance", False, True, True, False, True, "", "get performance", 0.0, "function get() {\n      if (check !== undefined) {\n        FunctionPrototypeCall(check, this);\n      }\n      if (setterCalled) {\n        return value;\n      }\n      mod ??= require(id);\n      value ??= mod[key];\n      return value;\n    }", True, "set performance", 1.0, "function set(val) {\n      setterCalled = true;\n      value = val;\n    }", True)
                                local_t2p_l7251_46f243a554_556 = _roots.bind(_Cell(value_556))
                            finally:
                                _roots.heap.poll()
                            value_558 = _roots.keep(local_t2p_l7251_46f243a554_556)
                            value_559 = _roots.keep(value_558)
                        value_560 = _Cell(value_559)
                        _roots.operands[-1].append(value_560)
                        with _roots.heap.scope_context:
                            try:
                                value_561 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("fetch", False, True, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7252_063b238aa4_561 = _roots.bind(_Cell(value_561))
                            finally:
                                _roots.heap.poll()
                            value_563 = _roots.keep(local_t2p_l7252_063b238aa4_561)
                            value_564 = _roots.keep(value_563)
                        value_565 = _Cell(value_564)
                        _roots.operands[-1].append(value_565)
                        with _roots.heap.scope_context:
                            try:
                                value_566 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("FormData", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7253_8e8901ebb7_566 = _roots.bind(_Cell(value_566))
                            finally:
                                _roots.heap.poll()
                            value_568 = _roots.keep(local_t2p_l7253_8e8901ebb7_566)
                            value_569 = _roots.keep(value_568)
                        value_570 = _Cell(value_569)
                        _roots.operands[-1].append(value_570)
                        with _roots.heap.scope_context:
                            try:
                                value_571 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Headers", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7254_57e72759bc_571 = _roots.bind(_Cell(value_571))
                            finally:
                                _roots.heap.poll()
                            value_573 = _roots.keep(local_t2p_l7254_57e72759bc_571)
                            value_574 = _roots.keep(value_573)
                        value_575 = _Cell(value_574)
                        _roots.operands[-1].append(value_575)
                        with _roots.heap.scope_context:
                            try:
                                value_576 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Request", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7255_729445c99b_576 = _roots.bind(_Cell(value_576))
                            finally:
                                _roots.heap.poll()
                            value_578 = _roots.keep(local_t2p_l7255_729445c99b_576)
                            value_579 = _roots.keep(value_578)
                        value_580 = _Cell(value_579)
                        _roots.operands[-1].append(value_580)
                        with _roots.heap.scope_context:
                            try:
                                value_581 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Response", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7256_5bff1ac437_581 = _roots.bind(_Cell(value_581))
                            finally:
                                _roots.heap.poll()
                            value_583 = _roots.keep(local_t2p_l7256_5bff1ac437_581)
                            value_584 = _roots.keep(value_583)
                        value_585 = _Cell(value_584)
                        _roots.operands[-1].append(value_585)
                        with _roots.heap.scope_context:
                            try:
                                value_586 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("MessageEvent", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7257_d65b9a01a2_586 = _roots.bind(_Cell(value_586))
                            finally:
                                _roots.heap.poll()
                            value_588 = _roots.keep(local_t2p_l7257_d65b9a01a2_586)
                            value_589 = _roots.keep(value_588)
                        value_590 = _Cell(value_589)
                        _roots.operands[-1].append(value_590)
                        with _roots.heap.scope_context:
                            try:
                                value_591 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("WebSocket", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7258_ca285fa293_591 = _roots.bind(_Cell(value_591))
                            finally:
                                _roots.heap.poll()
                            value_593 = _roots.keep(local_t2p_l7258_ca285fa293_591)
                            value_594 = _roots.keep(value_593)
                        value_595 = _Cell(value_594)
                        _roots.operands[-1].append(value_595)
                        with _roots.heap.scope_context:
                            try:
                                value_596 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Iterator", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7259_bd2cf03bec_596 = _roots.bind(_Cell(value_596))
                            finally:
                                _roots.heap.poll()
                            value_598 = _roots.keep(local_t2p_l7259_bd2cf03bec_596)
                            value_599 = _roots.keep(value_598)
                        value_600 = _Cell(value_599)
                        _roots.operands[-1].append(value_600)
                        with _roots.heap.scope_context:
                            try:
                                value_601 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("SharedArrayBuffer", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7260_63d9e0d993_601 = _roots.bind(_Cell(value_601))
                            finally:
                                _roots.heap.poll()
                            value_603 = _roots.keep(local_t2p_l7260_63d9e0d993_601)
                            value_604 = _roots.keep(value_603)
                        value_605 = _Cell(value_604)
                        _roots.operands[-1].append(value_605)
                        with _roots.heap.scope_context:
                            try:
                                value_606 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("WebAssembly", False, False, True, True, False, "object", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7261_8d9415314b_606 = _roots.bind(_Cell(value_606))
                            finally:
                                _roots.heap.poll()
                            value_608 = _roots.keep(local_t2p_l7261_8d9415314b_606)
                            value_609 = _roots.keep(value_608)
                        value_610 = _Cell(value_609)
                        _roots.operands[-1].append(value_610)
                        with _roots.heap.scope_context:
                            try:
                                value_611 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Navigator", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7262_120001cf2f_611 = _roots.bind(_Cell(value_611))
                            finally:
                                _roots.heap.poll()
                            value_613 = _roots.keep(local_t2p_l7262_120001cf2f_611)
                            value_614 = _roots.keep(value_613)
                        value_615 = _Cell(value_614)
                        _roots.operands[-1].append(value_615)
                        with _roots.heap.scope_context:
                            try:
                                value_616 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("navigator", False, True, True, False, True, "", "get navigator", 0.0, "function get() {\n      if (check !== undefined) {\n        FunctionPrototypeCall(check, this);\n      }\n      if (setterCalled) {\n        return value;\n      }\n      mod ??= require(id);\n      value ??= mod[key];\n      return value;\n    }", True, "", 0.0, "", False)
                                local_t2p_l7263_41ff29cd31_616 = _roots.bind(_Cell(value_616))
                            finally:
                                _roots.heap.poll()
                            value_618 = _roots.keep(local_t2p_l7263_41ff29cd31_616)
                            value_619 = _roots.keep(value_618)
                        value_620 = _Cell(value_619)
                        _roots.operands[-1].append(value_620)
                        with _roots.heap.scope_context:
                            try:
                                value_621 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("crypto", False, True, True, False, True, "", "get crypto", 0.0, "function get() {\n      if (check !== undefined) {\n        FunctionPrototypeCall(check, this);\n      }\n      if (setterCalled) {\n        return value;\n      }\n      mod ??= require(id);\n      value ??= mod[key];\n      return value;\n    }", True, "", 0.0, "", False)
                                local_t2p_l7264_53893b7d15_621 = _roots.bind(_Cell(value_621))
                            finally:
                                _roots.heap.poll()
                            value_623 = _roots.keep(local_t2p_l7264_53893b7d15_621)
                            value_624 = _roots.keep(value_623)
                        value_625 = _Cell(value_624)
                        _roots.operands[-1].append(value_625)
                        with _roots.heap.scope_context:
                            try:
                                value_626 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("Crypto", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7265_372b13b8b5_626 = _roots.bind(_Cell(value_626))
                            finally:
                                _roots.heap.poll()
                            value_628 = _roots.keep(local_t2p_l7265_372b13b8b5_626)
                            value_629 = _roots.keep(value_628)
                        value_630 = _Cell(value_629)
                        _roots.operands[-1].append(value_630)
                        with _roots.heap.scope_context:
                            try:
                                value_631 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("CryptoKey", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7266_55502363cb_631 = _roots.bind(_Cell(value_631))
                            finally:
                                _roots.heap.poll()
                            value_633 = _roots.keep(local_t2p_l7266_55502363cb_631)
                            value_634 = _roots.keep(value_633)
                        value_635 = _Cell(value_634)
                        _roots.operands[-1].append(value_635)
                        with _roots.heap.scope_context:
                            try:
                                value_636 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("SubtleCrypto", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7267_864b2534c9_636 = _roots.bind(_Cell(value_636))
                            finally:
                                _roots.heap.poll()
                            value_638 = _roots.keep(local_t2p_l7267_864b2534c9_636)
                            value_639 = _roots.keep(value_638)
                        value_640 = _Cell(value_639)
                        _roots.operands[-1].append(value_640)
                        with _roots.heap.scope_context:
                            try:
                                value_641 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("CustomEvent", False, False, True, True, False, "function", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7268_9840790f4c_641 = _roots.bind(_Cell(value_641))
                            finally:
                                _roots.heap.poll()
                            value_643 = _roots.keep(local_t2p_l7268_9840790f4c_641)
                            value_644 = _roots.keep(value_643)
                        value_645 = _Cell(value_644)
                        _roots.operands[-1].append(value_645)
                        with _roots.heap.scope_context:
                            try:
                                value_646 = Type_t2p_rt_global_metadata_ts_GlobalNativePr_8a7e361289("toStringTag", True, False, True, False, False, "string", "", 0.0, "", False, "", 0.0, "", False)
                                local_t2p_l7269_d1d20a450f_646 = _roots.bind(_Cell(value_646))
                            finally:
                                _roots.heap.poll()
                            value_648 = _roots.keep(local_t2p_l7269_d1d20a450f_646)
                            value_649 = _roots.keep(value_648)
                        value_650 = _Cell(value_649)
                        _roots.operands[-1].append(value_650)
                        value_651 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250, value_255, value_260, value_265, value_270, value_275, value_280, value_285, value_290, value_295, value_300, value_305, value_310, value_315, value_320, value_325, value_330, value_335, value_340, value_345, value_350, value_355, value_360, value_365, value_370, value_375, value_380, value_385, value_390, value_395, value_400, value_405, value_410, value_415, value_420, value_425, value_430, value_435, value_440, value_445, value_450, value_455, value_460, value_465, value_470, value_475, value_480, value_485, value_490, value_495, value_500, value_505, value_510, value_515, value_520, value_525, value_530, value_535, value_540, value_545, value_550, value_555, value_560, value_565, value_570, value_575, value_580, value_585, value_590, value_595, value_600, value_605, value_610, value_615, value_620, value_625, value_630, value_635, value_640, value_645, value_650], 130))
                        local_t2p_l7270_b74047fc11_651 = _roots.bind(_Cell(value_651))
                    value_653 = _roots.keep(local_t2p_l7270_b74047fc11_651)
                    value_654 = _roots.keep(value_653)
                _roots.operands[0].append(value_654)
                return value_654
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_global_metadata_ts_t2p_inert_stat_2d07becd64(state) -> None:
    "Generated function: fn_t2p_rt_global_metadata_ts_t2p_inert_stat_2d07becd64"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
