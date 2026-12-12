# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663636373335663633366636653733373436313665373437333566366436353734363136343631373436313566373437335f7334653666363436353436363936633635373337393733373436353664343336663665373337343631366537343566333133313332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(2)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(3)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(4)

def fn_t2p_rt_node_fs_constants_metadata_ts_nod_6f3dea24de(state) -> bool:
    "Generated function: fn_t2p_rt_node_fs_constants_metadata_ts_nod_6f3dea24de"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = True
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fs_constants_metadata_ts_nod_d267d0a726(state):
    "Generated function: fn_t2p_rt_node_fs_constants_metadata_ts_nod_d267d0a726"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_FS_SYMLINK_DIR", 1.0, True, False, False)
                                local_t2p_l45975_548587fcf6_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l45975_548587fcf6_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_FS_SYMLINK_JUNCTION", 2.0, True, False, False)
                                local_t2p_l45976_4303ac3a8e_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l45976_4303ac3a8e_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_RDONLY", 0.0, True, False, False)
                                local_t2p_l45977_43fafdbcf1_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l45977_43fafdbcf1_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_WRONLY", 1.0, True, False, False)
                                local_t2p_l45978_bed1607e8e_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l45978_bed1607e8e_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_RDWR", 2.0, True, False, False)
                                local_t2p_l45979_aa444f3eb8_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l45979_aa444f3eb8_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_DIRENT_UNKNOWN", 0.0, True, False, False)
                                local_t2p_l45980_faac3585b3_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l45980_faac3585b3_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_DIRENT_FILE", 1.0, True, False, False)
                                local_t2p_l45981_cc6ff76f20_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l45981_cc6ff76f20_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_DIRENT_DIR", 2.0, True, False, False)
                                local_t2p_l45982_7e26c89490_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l45982_7e26c89490_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_DIRENT_LINK", 3.0, True, False, False)
                                local_t2p_l45983_14a3d09f10_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l45983_14a3d09f10_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_DIRENT_FIFO", 4.0, True, False, False)
                                local_t2p_l45984_44abef5717_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l45984_44abef5717_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_DIRENT_SOCKET", 5.0, True, False, False)
                                local_t2p_l45985_2819c3194a_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l45985_2819c3194a_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_DIRENT_CHAR", 6.0, True, False, False)
                                local_t2p_l45986_9dc847360e_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l45986_9dc847360e_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_DIRENT_BLOCK", 7.0, True, False, False)
                                local_t2p_l45987_3f2aaf5293_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l45987_3f2aaf5293_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IFMT", 61440.0, True, False, False)
                                local_t2p_l45988_57383849b3_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l45988_57383849b3_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IFREG", 32768.0, True, False, False)
                                local_t2p_l45989_c6ac7b93da_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l45989_c6ac7b93da_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IFDIR", 16384.0, True, False, False)
                                local_t2p_l45990_17df1eeec2_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l45990_17df1eeec2_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IFCHR", 8192.0, True, False, False)
                                local_t2p_l45991_ab88c321c3_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l45991_ab88c321c3_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IFBLK", 24576.0, True, False, False)
                                local_t2p_l45992_5146cd0175_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l45992_5146cd0175_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IFIFO", 4096.0, True, False, False)
                                local_t2p_l45993_8c5a7ad27e_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l45993_8c5a7ad27e_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IFLNK", 40960.0, True, False, False)
                                local_t2p_l45994_ad6046e300_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l45994_ad6046e300_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IFSOCK", 49152.0, True, False, False)
                                local_t2p_l45995_61d6d5d2b3_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l45995_61d6d5d2b3_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_CREAT", 512.0, True, False, False)
                                local_t2p_l45996_c3a4851508_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l45996_c3a4851508_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_EXCL", 2048.0, True, False, False)
                                local_t2p_l45997_6b69168d6d_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l45997_6b69168d6d_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_FS_O_FILEMAP", 0.0, True, False, False)
                                local_t2p_l45998_fdfc0d2970_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l45998_fdfc0d2970_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_NOCTTY", 131072.0, True, False, False)
                                local_t2p_l45999_e7421d6391_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l45999_e7421d6391_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_TRUNC", 1024.0, True, False, False)
                                local_t2p_l46000_9322d9b98e_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l46000_9322d9b98e_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_APPEND", 8.0, True, False, False)
                                local_t2p_l46001_d95d2b5fb2_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l46001_d95d2b5fb2_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_DIRECTORY", 1048576.0, True, False, False)
                                local_t2p_l46002_89bd50844d_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l46002_89bd50844d_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_NOFOLLOW", 256.0, True, False, False)
                                local_t2p_l46003_45f3782cbe_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l46003_45f3782cbe_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_SYNC", 128.0, True, False, False)
                                local_t2p_l46004_f9e32d6d24_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l46004_f9e32d6d24_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_DSYNC", 4194304.0, True, False, False)
                                local_t2p_l46005_5e45aef4ee_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l46005_5e45aef4ee_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_SYMLINK", 2097152.0, True, False, False)
                                local_t2p_l46006_8860c819dd_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l46006_8860c819dd_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("O_NONBLOCK", 4.0, True, False, False)
                                local_t2p_l46007_9d0adc4c74_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l46007_9d0adc4c74_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IRWXU", 448.0, True, False, False)
                                local_t2p_l46008_c6ea661f63_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l46008_c6ea661f63_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IRUSR", 256.0, True, False, False)
                                local_t2p_l46009_1a665c82b3_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l46009_1a665c82b3_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IWUSR", 128.0, True, False, False)
                                local_t2p_l46010_9825b46ad3_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l46010_9825b46ad3_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IXUSR", 64.0, True, False, False)
                                local_t2p_l46011_7a5aa43285_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l46011_7a5aa43285_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IRWXG", 56.0, True, False, False)
                                local_t2p_l46012_b2906d4090_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l46012_b2906d4090_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IRGRP", 32.0, True, False, False)
                                local_t2p_l46013_69869ac024_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l46013_69869ac024_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IWGRP", 16.0, True, False, False)
                                local_t2p_l46014_27a600f037_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l46014_27a600f037_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IXGRP", 8.0, True, False, False)
                                local_t2p_l46015_ca10402611_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l46015_ca10402611_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IRWXO", 7.0, True, False, False)
                                local_t2p_l46016_bfdff49329_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l46016_bfdff49329_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IROTH", 4.0, True, False, False)
                                local_t2p_l46017_326bfa375c_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l46017_326bfa375c_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IWOTH", 2.0, True, False, False)
                                local_t2p_l46018_ac3d36c400_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l46018_ac3d36c400_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("S_IXOTH", 1.0, True, False, False)
                                local_t2p_l46019_5dd3477df5_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l46019_5dd3477df5_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("F_OK", 0.0, True, False, False)
                                local_t2p_l46020_c73ffae8c2_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l46020_c73ffae8c2_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("R_OK", 4.0, True, False, False)
                                local_t2p_l46021_ec1be0a680_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l46021_ec1be0a680_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("W_OK", 2.0, True, False, False)
                                local_t2p_l46022_ccb272ff0c_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l46022_ccb272ff0c_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("X_OK", 1.0, True, False, False)
                                local_t2p_l46023_fee3105c26_241 = _roots.bind(_Cell(value_241))
                            finally:
                                _roots.heap.poll()
                            value_243 = _roots.keep(local_t2p_l46023_fee3105c26_241)
                            value_244 = _roots.keep(value_243)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_FS_COPYFILE_EXCL", 1.0, True, False, False)
                                local_t2p_l46024_9e536ded4a_246 = _roots.bind(_Cell(value_246))
                            finally:
                                _roots.heap.poll()
                            value_248 = _roots.keep(local_t2p_l46024_9e536ded4a_246)
                            value_249 = _roots.keep(value_248)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        with _roots.heap.scope_context:
                            try:
                                value_251 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("COPYFILE_EXCL", 1.0, True, False, False)
                                local_t2p_l46025_8d1b621295_251 = _roots.bind(_Cell(value_251))
                            finally:
                                _roots.heap.poll()
                            value_253 = _roots.keep(local_t2p_l46025_8d1b621295_251)
                            value_254 = _roots.keep(value_253)
                        value_255 = _Cell(value_254)
                        _roots.operands[-1].append(value_255)
                        with _roots.heap.scope_context:
                            try:
                                value_256 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_FS_COPYFILE_FICLONE", 2.0, True, False, False)
                                local_t2p_l46026_1665db843d_256 = _roots.bind(_Cell(value_256))
                            finally:
                                _roots.heap.poll()
                            value_258 = _roots.keep(local_t2p_l46026_1665db843d_256)
                            value_259 = _roots.keep(value_258)
                        value_260 = _Cell(value_259)
                        _roots.operands[-1].append(value_260)
                        with _roots.heap.scope_context:
                            try:
                                value_261 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("COPYFILE_FICLONE", 2.0, True, False, False)
                                local_t2p_l46027_03f52d028e_261 = _roots.bind(_Cell(value_261))
                            finally:
                                _roots.heap.poll()
                            value_263 = _roots.keep(local_t2p_l46027_03f52d028e_261)
                            value_264 = _roots.keep(value_263)
                        value_265 = _Cell(value_264)
                        _roots.operands[-1].append(value_265)
                        with _roots.heap.scope_context:
                            try:
                                value_266 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("UV_FS_COPYFILE_FICLONE_FORCE", 4.0, True, False, False)
                                local_t2p_l46028_0cf760d185_266 = _roots.bind(_Cell(value_266))
                            finally:
                                _roots.heap.poll()
                            value_268 = _roots.keep(local_t2p_l46028_0cf760d185_266)
                            value_269 = _roots.keep(value_268)
                        value_270 = _Cell(value_269)
                        _roots.operands[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = Type_t2p_rt_node_fs_constants_metadata_ts_Nod_f349799421("COPYFILE_FICLONE_FORCE", 4.0, True, False, False)
                                local_t2p_l46029_6017e1b368_271 = _roots.bind(_Cell(value_271))
                            finally:
                                _roots.heap.poll()
                            value_273 = _roots.keep(local_t2p_l46029_6017e1b368_271)
                            value_274 = _roots.keep(value_273)
                        value_275 = _Cell(value_274)
                        _roots.operands[-1].append(value_275)
                        value_276 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250, value_255, value_260, value_265, value_270, value_275], 55))
                        local_t2p_l46030_f927d481d1_276 = _roots.bind(_Cell(value_276))
                    value_278 = _roots.keep(local_t2p_l46030_f927d481d1_276)
                    value_279 = _roots.keep(value_278)
                _roots.operands[0].append(value_279)
                return value_279
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_constants_metadata_ts_t2p_fc29feda3c(state) -> bool:
    "Generated function: fn_t2p_rt_node_fs_constants_metadata_ts_t2p_fc29feda3c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_constants_metadata_ts_nod_6f3dea24de(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_constants_metadata_ts_t2p_78f00a5df9(state):
    "Generated function: fn_t2p_rt_node_fs_constants_metadata_ts_t2p_78f00a5df9"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_constants_metadata_ts_nod_d267d0a726(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
