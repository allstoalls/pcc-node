# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_rename_metadata_ts_nodeRenam_6f4b15487f(state) -> str:
    "Generated function: fn_t2p_rt_node_rename_metadata_ts_nodeRenam_6f4b15487f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "async function rename(oldPath, newPath) {\n  oldPath = getValidatedPath(oldPath, 'oldPath');\n  newPath = getValidatedPath(newPath, 'newPath');\n  return await PromisePrototypeThen(\n    binding.rename(oldPath, newPath, kUsePromises),\n    undefined,\n    handleErrorFromBinding,\n  );\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_node_rename_metadata_ts_nodeRenam_e8916ba219 = False
def fn_t2p_rt_node_rename_metadata_ts_nodeRenam_e8916ba219(state):
    "Generated function: fn_t2p_rt_node_rename_metadata_ts_nodeRenam_e8916ba219"
    global _linked_fn_t2p_rt_node_rename_metadata_ts_nodeRenam_e8916ba219, unit_bfd4cc96ab69
    if not _linked_fn_t2p_rt_node_rename_metadata_ts_nodeRenam_e8916ba219:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_metadata_6bc1da8b8e as unit_bfd4cc96ab69
        _linked_fn_t2p_rt_node_rename_metadata_ts_nodeRenam_e8916ba219 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = -(7.0)
                                value_2 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("E2BIG", value_1, "argument list too long")
                                local_t2p_l45889_edc5abaa31_2 = _roots.bind(_Cell(value_2))
                            finally:
                                _roots.heap.poll()
                            value_4 = _roots.keep(local_t2p_l45889_edc5abaa31_2)
                            value_5 = _roots.keep(value_4)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        with _roots.heap.scope_context:
                            try:
                                value_7 = -(13.0)
                                value_8 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EACCES", value_7, "permission denied")
                                local_t2p_l45890_2c57e064d7_8 = _roots.bind(_Cell(value_8))
                            finally:
                                _roots.heap.poll()
                            value_10 = _roots.keep(local_t2p_l45890_2c57e064d7_8)
                            value_11 = _roots.keep(value_10)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        with _roots.heap.scope_context:
                            try:
                                value_13 = -(48.0)
                                value_14 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EADDRINUSE", value_13, "address already in use")
                                local_t2p_l45891_d4cee9c642_14 = _roots.bind(_Cell(value_14))
                            finally:
                                _roots.heap.poll()
                            value_16 = _roots.keep(local_t2p_l45891_d4cee9c642_14)
                            value_17 = _roots.keep(value_16)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = -(49.0)
                                value_20 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EADDRNOTAVAIL", value_19, "address not available")
                                local_t2p_l45892_f2e70f72f1_20 = _roots.bind(_Cell(value_20))
                            finally:
                                _roots.heap.poll()
                            value_22 = _roots.keep(local_t2p_l45892_f2e70f72f1_20)
                            value_23 = _roots.keep(value_22)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = -(47.0)
                                value_26 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAFNOSUPPORT", value_25, "address family not supported")
                                local_t2p_l45893_623f4ecad5_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l45893_623f4ecad5_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = -(35.0)
                                value_32 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAGAIN", value_31, "resource temporarily unavailable")
                                local_t2p_l45894_5f1910941b_32 = _roots.bind(_Cell(value_32))
                            finally:
                                _roots.heap.poll()
                            value_34 = _roots.keep(local_t2p_l45894_5f1910941b_32)
                            value_35 = _roots.keep(value_34)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        with _roots.heap.scope_context:
                            try:
                                value_37 = -(3000.0)
                                value_38 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_ADDRFAMILY", value_37, "address family not supported")
                                local_t2p_l45895_13dbd88759_38 = _roots.bind(_Cell(value_38))
                            finally:
                                _roots.heap.poll()
                            value_40 = _roots.keep(local_t2p_l45895_13dbd88759_38)
                            value_41 = _roots.keep(value_40)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        with _roots.heap.scope_context:
                            try:
                                value_43 = -(3001.0)
                                value_44 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_AGAIN", value_43, "temporary failure")
                                local_t2p_l45896_4e494c95d8_44 = _roots.bind(_Cell(value_44))
                            finally:
                                _roots.heap.poll()
                            value_46 = _roots.keep(local_t2p_l45896_4e494c95d8_44)
                            value_47 = _roots.keep(value_46)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        with _roots.heap.scope_context:
                            try:
                                value_49 = -(3002.0)
                                value_50 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_BADFLAGS", value_49, "bad ai_flags value")
                                local_t2p_l45897_7b0d590292_50 = _roots.bind(_Cell(value_50))
                            finally:
                                _roots.heap.poll()
                            value_52 = _roots.keep(local_t2p_l45897_7b0d590292_50)
                            value_53 = _roots.keep(value_52)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        with _roots.heap.scope_context:
                            try:
                                value_55 = -(3013.0)
                                value_56 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_BADHINTS", value_55, "invalid value for hints")
                                local_t2p_l45898_a1f0c82ca9_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l45898_a1f0c82ca9_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = -(3003.0)
                                value_62 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_CANCELED", value_61, "request canceled")
                                local_t2p_l45899_f14188999d_62 = _roots.bind(_Cell(value_62))
                            finally:
                                _roots.heap.poll()
                            value_64 = _roots.keep(local_t2p_l45899_f14188999d_62)
                            value_65 = _roots.keep(value_64)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        with _roots.heap.scope_context:
                            try:
                                value_67 = -(3004.0)
                                value_68 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_FAIL", value_67, "permanent failure")
                                local_t2p_l45900_7971ee5ab0_68 = _roots.bind(_Cell(value_68))
                            finally:
                                _roots.heap.poll()
                            value_70 = _roots.keep(local_t2p_l45900_7971ee5ab0_68)
                            value_71 = _roots.keep(value_70)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        with _roots.heap.scope_context:
                            try:
                                value_73 = -(3005.0)
                                value_74 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_FAMILY", value_73, "ai_family not supported")
                                local_t2p_l45901_a08d85e4b0_74 = _roots.bind(_Cell(value_74))
                            finally:
                                _roots.heap.poll()
                            value_76 = _roots.keep(local_t2p_l45901_a08d85e4b0_74)
                            value_77 = _roots.keep(value_76)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        with _roots.heap.scope_context:
                            try:
                                value_79 = -(3006.0)
                                value_80 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_MEMORY", value_79, "out of memory")
                                local_t2p_l45902_b8a3762393_80 = _roots.bind(_Cell(value_80))
                            finally:
                                _roots.heap.poll()
                            value_82 = _roots.keep(local_t2p_l45902_b8a3762393_80)
                            value_83 = _roots.keep(value_82)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        with _roots.heap.scope_context:
                            try:
                                value_85 = -(3007.0)
                                value_86 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_NODATA", value_85, "no address")
                                local_t2p_l45903_d3571f3c26_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l45903_d3571f3c26_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = -(3008.0)
                                value_92 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_NONAME", value_91, "unknown node or service")
                                local_t2p_l45904_ac2033b229_92 = _roots.bind(_Cell(value_92))
                            finally:
                                _roots.heap.poll()
                            value_94 = _roots.keep(local_t2p_l45904_ac2033b229_92)
                            value_95 = _roots.keep(value_94)
                        value_96 = _Cell(value_95)
                        _roots.operands[-1].append(value_96)
                        with _roots.heap.scope_context:
                            try:
                                value_97 = -(3009.0)
                                value_98 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_OVERFLOW", value_97, "argument buffer overflow")
                                local_t2p_l45905_59dca07a22_98 = _roots.bind(_Cell(value_98))
                            finally:
                                _roots.heap.poll()
                            value_100 = _roots.keep(local_t2p_l45905_59dca07a22_98)
                            value_101 = _roots.keep(value_100)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        with _roots.heap.scope_context:
                            try:
                                value_103 = -(3014.0)
                                value_104 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_PROTOCOL", value_103, "resolved protocol is unknown")
                                local_t2p_l45906_3e7723eccd_104 = _roots.bind(_Cell(value_104))
                            finally:
                                _roots.heap.poll()
                            value_106 = _roots.keep(local_t2p_l45906_3e7723eccd_104)
                            value_107 = _roots.keep(value_106)
                        value_108 = _Cell(value_107)
                        _roots.operands[-1].append(value_108)
                        with _roots.heap.scope_context:
                            try:
                                value_109 = -(3010.0)
                                value_110 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_SERVICE", value_109, "service not available for socket type")
                                local_t2p_l45907_8f5d36bc25_110 = _roots.bind(_Cell(value_110))
                            finally:
                                _roots.heap.poll()
                            value_112 = _roots.keep(local_t2p_l45907_8f5d36bc25_110)
                            value_113 = _roots.keep(value_112)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        with _roots.heap.scope_context:
                            try:
                                value_115 = -(3011.0)
                                value_116 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EAI_SOCKTYPE", value_115, "socket type not supported")
                                local_t2p_l45908_e01a0c2616_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l45908_e01a0c2616_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = -(37.0)
                                value_122 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EALREADY", value_121, "connection already in progress")
                                local_t2p_l45909_318ff56820_122 = _roots.bind(_Cell(value_122))
                            finally:
                                _roots.heap.poll()
                            value_124 = _roots.keep(local_t2p_l45909_318ff56820_122)
                            value_125 = _roots.keep(value_124)
                        value_126 = _Cell(value_125)
                        _roots.operands[-1].append(value_126)
                        with _roots.heap.scope_context:
                            try:
                                value_127 = -(9.0)
                                value_128 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EBADF", value_127, "bad file descriptor")
                                local_t2p_l45910_54d518499d_128 = _roots.bind(_Cell(value_128))
                            finally:
                                _roots.heap.poll()
                            value_130 = _roots.keep(local_t2p_l45910_54d518499d_128)
                            value_131 = _roots.keep(value_130)
                        value_132 = _Cell(value_131)
                        _roots.operands[-1].append(value_132)
                        with _roots.heap.scope_context:
                            try:
                                value_133 = -(16.0)
                                value_134 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EBUSY", value_133, "resource busy or locked")
                                local_t2p_l45911_2bc0369feb_134 = _roots.bind(_Cell(value_134))
                            finally:
                                _roots.heap.poll()
                            value_136 = _roots.keep(local_t2p_l45911_2bc0369feb_134)
                            value_137 = _roots.keep(value_136)
                        value_138 = _Cell(value_137)
                        _roots.operands[-1].append(value_138)
                        with _roots.heap.scope_context:
                            try:
                                value_139 = -(89.0)
                                value_140 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ECANCELED", value_139, "operation canceled")
                                local_t2p_l45912_8d65d69088_140 = _roots.bind(_Cell(value_140))
                            finally:
                                _roots.heap.poll()
                            value_142 = _roots.keep(local_t2p_l45912_8d65d69088_140)
                            value_143 = _roots.keep(value_142)
                        value_144 = _Cell(value_143)
                        _roots.operands[-1].append(value_144)
                        with _roots.heap.scope_context:
                            try:
                                value_145 = -(4080.0)
                                value_146 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ECHARSET", value_145, "invalid Unicode character")
                                local_t2p_l45913_76509f58df_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l45913_76509f58df_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = -(53.0)
                                value_152 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ECONNABORTED", value_151, "software caused connection abort")
                                local_t2p_l45914_8484177b20_152 = _roots.bind(_Cell(value_152))
                            finally:
                                _roots.heap.poll()
                            value_154 = _roots.keep(local_t2p_l45914_8484177b20_152)
                            value_155 = _roots.keep(value_154)
                        value_156 = _Cell(value_155)
                        _roots.operands[-1].append(value_156)
                        with _roots.heap.scope_context:
                            try:
                                value_157 = -(61.0)
                                value_158 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ECONNREFUSED", value_157, "connection refused")
                                local_t2p_l45915_ae6d3910ec_158 = _roots.bind(_Cell(value_158))
                            finally:
                                _roots.heap.poll()
                            value_160 = _roots.keep(local_t2p_l45915_ae6d3910ec_158)
                            value_161 = _roots.keep(value_160)
                        value_162 = _Cell(value_161)
                        _roots.operands[-1].append(value_162)
                        with _roots.heap.scope_context:
                            try:
                                value_163 = -(54.0)
                                value_164 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ECONNRESET", value_163, "connection reset by peer")
                                local_t2p_l45916_fef3d7df73_164 = _roots.bind(_Cell(value_164))
                            finally:
                                _roots.heap.poll()
                            value_166 = _roots.keep(local_t2p_l45916_fef3d7df73_164)
                            value_167 = _roots.keep(value_166)
                        value_168 = _Cell(value_167)
                        _roots.operands[-1].append(value_168)
                        with _roots.heap.scope_context:
                            try:
                                value_169 = -(39.0)
                                value_170 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EDESTADDRREQ", value_169, "destination address required")
                                local_t2p_l45917_e394b895aa_170 = _roots.bind(_Cell(value_170))
                            finally:
                                _roots.heap.poll()
                            value_172 = _roots.keep(local_t2p_l45917_e394b895aa_170)
                            value_173 = _roots.keep(value_172)
                        value_174 = _Cell(value_173)
                        _roots.operands[-1].append(value_174)
                        with _roots.heap.scope_context:
                            try:
                                value_175 = -(17.0)
                                value_176 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EEXIST", value_175, "file already exists")
                                local_t2p_l45918_d62f76630d_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l45918_d62f76630d_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = -(14.0)
                                value_182 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EFAULT", value_181, "bad address in system call argument")
                                local_t2p_l45919_b47bbe6e95_182 = _roots.bind(_Cell(value_182))
                            finally:
                                _roots.heap.poll()
                            value_184 = _roots.keep(local_t2p_l45919_b47bbe6e95_182)
                            value_185 = _roots.keep(value_184)
                        value_186 = _Cell(value_185)
                        _roots.operands[-1].append(value_186)
                        with _roots.heap.scope_context:
                            try:
                                value_187 = -(27.0)
                                value_188 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EFBIG", value_187, "file too large")
                                local_t2p_l45920_2a2a1171f0_188 = _roots.bind(_Cell(value_188))
                            finally:
                                _roots.heap.poll()
                            value_190 = _roots.keep(local_t2p_l45920_2a2a1171f0_188)
                            value_191 = _roots.keep(value_190)
                        value_192 = _Cell(value_191)
                        _roots.operands[-1].append(value_192)
                        with _roots.heap.scope_context:
                            try:
                                value_193 = -(79.0)
                                value_194 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EFTYPE", value_193, "inappropriate file type or format")
                                local_t2p_l45921_285cf3877c_194 = _roots.bind(_Cell(value_194))
                            finally:
                                _roots.heap.poll()
                            value_196 = _roots.keep(local_t2p_l45921_285cf3877c_194)
                            value_197 = _roots.keep(value_196)
                        value_198 = _Cell(value_197)
                        _roots.operands[-1].append(value_198)
                        with _roots.heap.scope_context:
                            try:
                                value_199 = -(64.0)
                                value_200 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EHOSTDOWN", value_199, "host is down")
                                local_t2p_l45922_40788d1579_200 = _roots.bind(_Cell(value_200))
                            finally:
                                _roots.heap.poll()
                            value_202 = _roots.keep(local_t2p_l45922_40788d1579_200)
                            value_203 = _roots.keep(value_202)
                        value_204 = _Cell(value_203)
                        _roots.operands[-1].append(value_204)
                        with _roots.heap.scope_context:
                            try:
                                value_205 = -(65.0)
                                value_206 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EHOSTUNREACH", value_205, "host is unreachable")
                                local_t2p_l45923_0d70567b10_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l45923_0d70567b10_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = -(92.0)
                                value_212 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EILSEQ", value_211, "illegal byte sequence")
                                local_t2p_l45924_be7279d23b_212 = _roots.bind(_Cell(value_212))
                            finally:
                                _roots.heap.poll()
                            value_214 = _roots.keep(local_t2p_l45924_be7279d23b_212)
                            value_215 = _roots.keep(value_214)
                        value_216 = _Cell(value_215)
                        _roots.operands[-1].append(value_216)
                        with _roots.heap.scope_context:
                            try:
                                value_217 = -(4.0)
                                value_218 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EINTR", value_217, "interrupted system call")
                                local_t2p_l45925_5bc988ed51_218 = _roots.bind(_Cell(value_218))
                            finally:
                                _roots.heap.poll()
                            value_220 = _roots.keep(local_t2p_l45925_5bc988ed51_218)
                            value_221 = _roots.keep(value_220)
                        value_222 = _Cell(value_221)
                        _roots.operands[-1].append(value_222)
                        with _roots.heap.scope_context:
                            try:
                                value_223 = -(22.0)
                                value_224 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EINVAL", value_223, "invalid argument")
                                local_t2p_l45926_0fb5ec3ebd_224 = _roots.bind(_Cell(value_224))
                            finally:
                                _roots.heap.poll()
                            value_226 = _roots.keep(local_t2p_l45926_0fb5ec3ebd_224)
                            value_227 = _roots.keep(value_226)
                        value_228 = _Cell(value_227)
                        _roots.operands[-1].append(value_228)
                        with _roots.heap.scope_context:
                            try:
                                value_229 = -(5.0)
                                value_230 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EIO", value_229, "i/o error")
                                local_t2p_l45927_5b902fa4c9_230 = _roots.bind(_Cell(value_230))
                            finally:
                                _roots.heap.poll()
                            value_232 = _roots.keep(local_t2p_l45927_5b902fa4c9_230)
                            value_233 = _roots.keep(value_232)
                        value_234 = _Cell(value_233)
                        _roots.operands[-1].append(value_234)
                        with _roots.heap.scope_context:
                            try:
                                value_235 = -(56.0)
                                value_236 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EISCONN", value_235, "socket is already connected")
                                local_t2p_l45928_fcffd6bc86_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l45928_fcffd6bc86_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = -(21.0)
                                value_242 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EISDIR", value_241, "illegal operation on a directory")
                                local_t2p_l45929_1e7ec87127_242 = _roots.bind(_Cell(value_242))
                            finally:
                                _roots.heap.poll()
                            value_244 = _roots.keep(local_t2p_l45929_1e7ec87127_242)
                            value_245 = _roots.keep(value_244)
                        value_246 = _Cell(value_245)
                        _roots.operands[-1].append(value_246)
                        with _roots.heap.scope_context:
                            try:
                                value_247 = -(62.0)
                                value_248 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ELOOP", value_247, "too many symbolic links encountered")
                                local_t2p_l45930_796030b120_248 = _roots.bind(_Cell(value_248))
                            finally:
                                _roots.heap.poll()
                            value_250 = _roots.keep(local_t2p_l45930_796030b120_248)
                            value_251 = _roots.keep(value_250)
                        value_252 = _Cell(value_251)
                        _roots.operands[-1].append(value_252)
                        with _roots.heap.scope_context:
                            try:
                                value_253 = -(24.0)
                                value_254 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EMFILE", value_253, "too many open files")
                                local_t2p_l45931_f9e3b41881_254 = _roots.bind(_Cell(value_254))
                            finally:
                                _roots.heap.poll()
                            value_256 = _roots.keep(local_t2p_l45931_f9e3b41881_254)
                            value_257 = _roots.keep(value_256)
                        value_258 = _Cell(value_257)
                        _roots.operands[-1].append(value_258)
                        with _roots.heap.scope_context:
                            try:
                                value_259 = -(31.0)
                                value_260 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EMLINK", value_259, "too many links")
                                local_t2p_l45932_46953fe2d6_260 = _roots.bind(_Cell(value_260))
                            finally:
                                _roots.heap.poll()
                            value_262 = _roots.keep(local_t2p_l45932_46953fe2d6_260)
                            value_263 = _roots.keep(value_262)
                        value_264 = _Cell(value_263)
                        _roots.operands[-1].append(value_264)
                        with _roots.heap.scope_context:
                            try:
                                value_265 = -(40.0)
                                value_266 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EMSGSIZE", value_265, "message too long")
                                local_t2p_l45933_02a334d1c1_266 = _roots.bind(_Cell(value_266))
                            finally:
                                _roots.heap.poll()
                            value_268 = _roots.keep(local_t2p_l45933_02a334d1c1_266)
                            value_269 = _roots.keep(value_268)
                        value_270 = _Cell(value_269)
                        _roots.operands[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = -(63.0)
                                value_272 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENAMETOOLONG", value_271, "name too long")
                                local_t2p_l45934_f4de079041_272 = _roots.bind(_Cell(value_272))
                            finally:
                                _roots.heap.poll()
                            value_274 = _roots.keep(local_t2p_l45934_f4de079041_272)
                            value_275 = _roots.keep(value_274)
                        value_276 = _Cell(value_275)
                        _roots.operands[-1].append(value_276)
                        with _roots.heap.scope_context:
                            try:
                                value_277 = -(50.0)
                                value_278 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENETDOWN", value_277, "network is down")
                                local_t2p_l45935_99e7693669_278 = _roots.bind(_Cell(value_278))
                            finally:
                                _roots.heap.poll()
                            value_280 = _roots.keep(local_t2p_l45935_99e7693669_278)
                            value_281 = _roots.keep(value_280)
                        value_282 = _Cell(value_281)
                        _roots.operands[-1].append(value_282)
                        with _roots.heap.scope_context:
                            try:
                                value_283 = -(51.0)
                                value_284 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENETUNREACH", value_283, "network is unreachable")
                                local_t2p_l45936_b3e84ce82d_284 = _roots.bind(_Cell(value_284))
                            finally:
                                _roots.heap.poll()
                            value_286 = _roots.keep(local_t2p_l45936_b3e84ce82d_284)
                            value_287 = _roots.keep(value_286)
                        value_288 = _Cell(value_287)
                        _roots.operands[-1].append(value_288)
                        with _roots.heap.scope_context:
                            try:
                                value_289 = -(23.0)
                                value_290 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENFILE", value_289, "file table overflow")
                                local_t2p_l45937_bf6e2e0e1f_290 = _roots.bind(_Cell(value_290))
                            finally:
                                _roots.heap.poll()
                            value_292 = _roots.keep(local_t2p_l45937_bf6e2e0e1f_290)
                            value_293 = _roots.keep(value_292)
                        value_294 = _Cell(value_293)
                        _roots.operands[-1].append(value_294)
                        with _roots.heap.scope_context:
                            try:
                                value_295 = -(55.0)
                                value_296 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOBUFS", value_295, "no buffer space available")
                                local_t2p_l45938_d1b2d7f5ce_296 = _roots.bind(_Cell(value_296))
                            finally:
                                _roots.heap.poll()
                            value_298 = _roots.keep(local_t2p_l45938_d1b2d7f5ce_296)
                            value_299 = _roots.keep(value_298)
                        value_300 = _Cell(value_299)
                        _roots.operands[-1].append(value_300)
                        with _roots.heap.scope_context:
                            try:
                                value_301 = -(96.0)
                                value_302 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENODATA", value_301, "no data available")
                                local_t2p_l45939_3e4d97b95a_302 = _roots.bind(_Cell(value_302))
                            finally:
                                _roots.heap.poll()
                            value_304 = _roots.keep(local_t2p_l45939_3e4d97b95a_302)
                            value_305 = _roots.keep(value_304)
                        value_306 = _Cell(value_305)
                        _roots.operands[-1].append(value_306)
                        with _roots.heap.scope_context:
                            try:
                                value_307 = -(19.0)
                                value_308 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENODEV", value_307, "no such device")
                                local_t2p_l45940_639cd48b7d_308 = _roots.bind(_Cell(value_308))
                            finally:
                                _roots.heap.poll()
                            value_310 = _roots.keep(local_t2p_l45940_639cd48b7d_308)
                            value_311 = _roots.keep(value_310)
                        value_312 = _Cell(value_311)
                        _roots.operands[-1].append(value_312)
                        with _roots.heap.scope_context:
                            try:
                                value_313 = -(2.0)
                                value_314 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOENT", value_313, "no such file or directory")
                                local_t2p_l45941_f916748d4f_314 = _roots.bind(_Cell(value_314))
                            finally:
                                _roots.heap.poll()
                            value_316 = _roots.keep(local_t2p_l45941_f916748d4f_314)
                            value_317 = _roots.keep(value_316)
                        value_318 = _Cell(value_317)
                        _roots.operands[-1].append(value_318)
                        with _roots.heap.scope_context:
                            try:
                                value_319 = -(8.0)
                                value_320 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOEXEC", value_319, "exec format error")
                                local_t2p_l45942_1922c94973_320 = _roots.bind(_Cell(value_320))
                            finally:
                                _roots.heap.poll()
                            value_322 = _roots.keep(local_t2p_l45942_1922c94973_320)
                            value_323 = _roots.keep(value_322)
                        value_324 = _Cell(value_323)
                        _roots.operands[-1].append(value_324)
                        with _roots.heap.scope_context:
                            try:
                                value_325 = -(12.0)
                                value_326 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOMEM", value_325, "not enough memory")
                                local_t2p_l45943_d20b187814_326 = _roots.bind(_Cell(value_326))
                            finally:
                                _roots.heap.poll()
                            value_328 = _roots.keep(local_t2p_l45943_d20b187814_326)
                            value_329 = _roots.keep(value_328)
                        value_330 = _Cell(value_329)
                        _roots.operands[-1].append(value_330)
                        with _roots.heap.scope_context:
                            try:
                                value_331 = -(4056.0)
                                value_332 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENONET", value_331, "machine is not on the network")
                                local_t2p_l45944_d44a6896d2_332 = _roots.bind(_Cell(value_332))
                            finally:
                                _roots.heap.poll()
                            value_334 = _roots.keep(local_t2p_l45944_d44a6896d2_332)
                            value_335 = _roots.keep(value_334)
                        value_336 = _Cell(value_335)
                        _roots.operands[-1].append(value_336)
                        with _roots.heap.scope_context:
                            try:
                                value_337 = -(42.0)
                                value_338 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOPROTOOPT", value_337, "protocol not available")
                                local_t2p_l45945_5ddeb1bec9_338 = _roots.bind(_Cell(value_338))
                            finally:
                                _roots.heap.poll()
                            value_340 = _roots.keep(local_t2p_l45945_5ddeb1bec9_338)
                            value_341 = _roots.keep(value_340)
                        value_342 = _Cell(value_341)
                        _roots.operands[-1].append(value_342)
                        with _roots.heap.scope_context:
                            try:
                                value_343 = -(28.0)
                                value_344 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOSPC", value_343, "no space left on device")
                                local_t2p_l45946_445d293bfa_344 = _roots.bind(_Cell(value_344))
                            finally:
                                _roots.heap.poll()
                            value_346 = _roots.keep(local_t2p_l45946_445d293bfa_344)
                            value_347 = _roots.keep(value_346)
                        value_348 = _Cell(value_347)
                        _roots.operands[-1].append(value_348)
                        with _roots.heap.scope_context:
                            try:
                                value_349 = -(78.0)
                                value_350 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOSYS", value_349, "function not implemented")
                                local_t2p_l45947_86b359dbac_350 = _roots.bind(_Cell(value_350))
                            finally:
                                _roots.heap.poll()
                            value_352 = _roots.keep(local_t2p_l45947_86b359dbac_350)
                            value_353 = _roots.keep(value_352)
                        value_354 = _Cell(value_353)
                        _roots.operands[-1].append(value_354)
                        with _roots.heap.scope_context:
                            try:
                                value_355 = -(57.0)
                                value_356 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOTCONN", value_355, "socket is not connected")
                                local_t2p_l45948_bd68855c4d_356 = _roots.bind(_Cell(value_356))
                            finally:
                                _roots.heap.poll()
                            value_358 = _roots.keep(local_t2p_l45948_bd68855c4d_356)
                            value_359 = _roots.keep(value_358)
                        value_360 = _Cell(value_359)
                        _roots.operands[-1].append(value_360)
                        with _roots.heap.scope_context:
                            try:
                                value_361 = -(20.0)
                                value_362 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOTDIR", value_361, "not a directory")
                                local_t2p_l45949_ee11f28239_362 = _roots.bind(_Cell(value_362))
                            finally:
                                _roots.heap.poll()
                            value_364 = _roots.keep(local_t2p_l45949_ee11f28239_362)
                            value_365 = _roots.keep(value_364)
                        value_366 = _Cell(value_365)
                        _roots.operands[-1].append(value_366)
                        with _roots.heap.scope_context:
                            try:
                                value_367 = -(66.0)
                                value_368 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOTEMPTY", value_367, "directory not empty")
                                local_t2p_l45950_18ea0f13b0_368 = _roots.bind(_Cell(value_368))
                            finally:
                                _roots.heap.poll()
                            value_370 = _roots.keep(local_t2p_l45950_18ea0f13b0_368)
                            value_371 = _roots.keep(value_370)
                        value_372 = _Cell(value_371)
                        _roots.operands[-1].append(value_372)
                        with _roots.heap.scope_context:
                            try:
                                value_373 = -(38.0)
                                value_374 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOTSOCK", value_373, "socket operation on non-socket")
                                local_t2p_l45951_6edd0d246a_374 = _roots.bind(_Cell(value_374))
                            finally:
                                _roots.heap.poll()
                            value_376 = _roots.keep(local_t2p_l45951_6edd0d246a_374)
                            value_377 = _roots.keep(value_376)
                        value_378 = _Cell(value_377)
                        _roots.operands[-1].append(value_378)
                        with _roots.heap.scope_context:
                            try:
                                value_379 = -(45.0)
                                value_380 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOTSUP", value_379, "operation not supported on socket")
                                local_t2p_l45952_4fafa04918_380 = _roots.bind(_Cell(value_380))
                            finally:
                                _roots.heap.poll()
                            value_382 = _roots.keep(local_t2p_l45952_4fafa04918_380)
                            value_383 = _roots.keep(value_382)
                        value_384 = _Cell(value_383)
                        _roots.operands[-1].append(value_384)
                        with _roots.heap.scope_context:
                            try:
                                value_385 = -(25.0)
                                value_386 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOTTY", value_385, "inappropriate ioctl for device")
                                local_t2p_l45953_1d5be829ff_386 = _roots.bind(_Cell(value_386))
                            finally:
                                _roots.heap.poll()
                            value_388 = _roots.keep(local_t2p_l45953_1d5be829ff_386)
                            value_389 = _roots.keep(value_388)
                        value_390 = _Cell(value_389)
                        _roots.operands[-1].append(value_390)
                        with _roots.heap.scope_context:
                            try:
                                value_391 = -(6.0)
                                value_392 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENXIO", value_391, "no such device or address")
                                local_t2p_l45954_47630090a4_392 = _roots.bind(_Cell(value_392))
                            finally:
                                _roots.heap.poll()
                            value_394 = _roots.keep(local_t2p_l45954_47630090a4_392)
                            value_395 = _roots.keep(value_394)
                        value_396 = _Cell(value_395)
                        _roots.operands[-1].append(value_396)
                        with _roots.heap.scope_context:
                            try:
                                value_397 = -(4095.0)
                                value_398 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EOF", value_397, "end of file")
                                local_t2p_l45955_c1bd8adcaa_398 = _roots.bind(_Cell(value_398))
                            finally:
                                _roots.heap.poll()
                            value_400 = _roots.keep(local_t2p_l45955_c1bd8adcaa_398)
                            value_401 = _roots.keep(value_400)
                        value_402 = _Cell(value_401)
                        _roots.operands[-1].append(value_402)
                        with _roots.heap.scope_context:
                            try:
                                value_403 = -(84.0)
                                value_404 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EOVERFLOW", value_403, "value too large for defined data type")
                                local_t2p_l45956_d87fdaa27a_404 = _roots.bind(_Cell(value_404))
                            finally:
                                _roots.heap.poll()
                            value_406 = _roots.keep(local_t2p_l45956_d87fdaa27a_404)
                            value_407 = _roots.keep(value_406)
                        value_408 = _Cell(value_407)
                        _roots.operands[-1].append(value_408)
                        with _roots.heap.scope_context:
                            try:
                                value_409 = -(1.0)
                                value_410 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EPERM", value_409, "operation not permitted")
                                local_t2p_l45957_d93de2ca2c_410 = _roots.bind(_Cell(value_410))
                            finally:
                                _roots.heap.poll()
                            value_412 = _roots.keep(local_t2p_l45957_d93de2ca2c_410)
                            value_413 = _roots.keep(value_412)
                        value_414 = _Cell(value_413)
                        _roots.operands[-1].append(value_414)
                        with _roots.heap.scope_context:
                            try:
                                value_415 = -(32.0)
                                value_416 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EPIPE", value_415, "broken pipe")
                                local_t2p_l45958_ebac32f3d4_416 = _roots.bind(_Cell(value_416))
                            finally:
                                _roots.heap.poll()
                            value_418 = _roots.keep(local_t2p_l45958_ebac32f3d4_416)
                            value_419 = _roots.keep(value_418)
                        value_420 = _Cell(value_419)
                        _roots.operands[-1].append(value_420)
                        with _roots.heap.scope_context:
                            try:
                                value_421 = -(100.0)
                                value_422 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EPROTO", value_421, "protocol error")
                                local_t2p_l45959_6540392200_422 = _roots.bind(_Cell(value_422))
                            finally:
                                _roots.heap.poll()
                            value_424 = _roots.keep(local_t2p_l45959_6540392200_422)
                            value_425 = _roots.keep(value_424)
                        value_426 = _Cell(value_425)
                        _roots.operands[-1].append(value_426)
                        with _roots.heap.scope_context:
                            try:
                                value_427 = -(43.0)
                                value_428 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EPROTONOSUPPORT", value_427, "protocol not supported")
                                local_t2p_l45960_41d2f6757a_428 = _roots.bind(_Cell(value_428))
                            finally:
                                _roots.heap.poll()
                            value_430 = _roots.keep(local_t2p_l45960_41d2f6757a_428)
                            value_431 = _roots.keep(value_430)
                        value_432 = _Cell(value_431)
                        _roots.operands[-1].append(value_432)
                        with _roots.heap.scope_context:
                            try:
                                value_433 = -(41.0)
                                value_434 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EPROTOTYPE", value_433, "protocol wrong type for socket")
                                local_t2p_l45961_1815904a40_434 = _roots.bind(_Cell(value_434))
                            finally:
                                _roots.heap.poll()
                            value_436 = _roots.keep(local_t2p_l45961_1815904a40_434)
                            value_437 = _roots.keep(value_436)
                        value_438 = _Cell(value_437)
                        _roots.operands[-1].append(value_438)
                        with _roots.heap.scope_context:
                            try:
                                value_439 = -(34.0)
                                value_440 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ERANGE", value_439, "result too large")
                                local_t2p_l45962_fcde8f5c2d_440 = _roots.bind(_Cell(value_440))
                            finally:
                                _roots.heap.poll()
                            value_442 = _roots.keep(local_t2p_l45962_fcde8f5c2d_440)
                            value_443 = _roots.keep(value_442)
                        value_444 = _Cell(value_443)
                        _roots.operands[-1].append(value_444)
                        with _roots.heap.scope_context:
                            try:
                                value_445 = -(4030.0)
                                value_446 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EREMOTEIO", value_445, "remote I/O error")
                                local_t2p_l45963_036691aecb_446 = _roots.bind(_Cell(value_446))
                            finally:
                                _roots.heap.poll()
                            value_448 = _roots.keep(local_t2p_l45963_036691aecb_446)
                            value_449 = _roots.keep(value_448)
                        value_450 = _Cell(value_449)
                        _roots.operands[-1].append(value_450)
                        with _roots.heap.scope_context:
                            try:
                                value_451 = -(30.0)
                                value_452 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EROFS", value_451, "read-only file system")
                                local_t2p_l45964_5b7d260eda_452 = _roots.bind(_Cell(value_452))
                            finally:
                                _roots.heap.poll()
                            value_454 = _roots.keep(local_t2p_l45964_5b7d260eda_452)
                            value_455 = _roots.keep(value_454)
                        value_456 = _Cell(value_455)
                        _roots.operands[-1].append(value_456)
                        with _roots.heap.scope_context:
                            try:
                                value_457 = -(58.0)
                                value_458 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ESHUTDOWN", value_457, "cannot send after transport endpoint shutdown")
                                local_t2p_l45965_91b75ee205_458 = _roots.bind(_Cell(value_458))
                            finally:
                                _roots.heap.poll()
                            value_460 = _roots.keep(local_t2p_l45965_91b75ee205_458)
                            value_461 = _roots.keep(value_460)
                        value_462 = _Cell(value_461)
                        _roots.operands[-1].append(value_462)
                        with _roots.heap.scope_context:
                            try:
                                value_463 = -(44.0)
                                value_464 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ESOCKTNOSUPPORT", value_463, "socket type not supported")
                                local_t2p_l45966_da0939bf6a_464 = _roots.bind(_Cell(value_464))
                            finally:
                                _roots.heap.poll()
                            value_466 = _roots.keep(local_t2p_l45966_da0939bf6a_464)
                            value_467 = _roots.keep(value_466)
                        value_468 = _Cell(value_467)
                        _roots.operands[-1].append(value_468)
                        with _roots.heap.scope_context:
                            try:
                                value_469 = -(29.0)
                                value_470 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ESPIPE", value_469, "invalid seek")
                                local_t2p_l45967_7b06cf05a2_470 = _roots.bind(_Cell(value_470))
                            finally:
                                _roots.heap.poll()
                            value_472 = _roots.keep(local_t2p_l45967_7b06cf05a2_470)
                            value_473 = _roots.keep(value_472)
                        value_474 = _Cell(value_473)
                        _roots.operands[-1].append(value_474)
                        with _roots.heap.scope_context:
                            try:
                                value_475 = -(3.0)
                                value_476 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ESRCH", value_475, "no such process")
                                local_t2p_l45968_49d0cb6015_476 = _roots.bind(_Cell(value_476))
                            finally:
                                _roots.heap.poll()
                            value_478 = _roots.keep(local_t2p_l45968_49d0cb6015_476)
                            value_479 = _roots.keep(value_478)
                        value_480 = _Cell(value_479)
                        _roots.operands[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = -(60.0)
                                value_482 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ETIMEDOUT", value_481, "connection timed out")
                                local_t2p_l45969_2e542289ba_482 = _roots.bind(_Cell(value_482))
                            finally:
                                _roots.heap.poll()
                            value_484 = _roots.keep(local_t2p_l45969_2e542289ba_482)
                            value_485 = _roots.keep(value_484)
                        value_486 = _Cell(value_485)
                        _roots.operands[-1].append(value_486)
                        with _roots.heap.scope_context:
                            try:
                                value_487 = -(26.0)
                                value_488 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ETXTBSY", value_487, "text file is busy")
                                local_t2p_l45970_e308433066_488 = _roots.bind(_Cell(value_488))
                            finally:
                                _roots.heap.poll()
                            value_490 = _roots.keep(local_t2p_l45970_e308433066_488)
                            value_491 = _roots.keep(value_490)
                        value_492 = _Cell(value_491)
                        _roots.operands[-1].append(value_492)
                        with _roots.heap.scope_context:
                            try:
                                value_493 = -(4023.0)
                                value_494 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EUNATCH", value_493, "protocol driver not attached")
                                local_t2p_l45971_de2fad3b37_494 = _roots.bind(_Cell(value_494))
                            finally:
                                _roots.heap.poll()
                            value_496 = _roots.keep(local_t2p_l45971_de2fad3b37_494)
                            value_497 = _roots.keep(value_496)
                        value_498 = _Cell(value_497)
                        _roots.operands[-1].append(value_498)
                        with _roots.heap.scope_context:
                            try:
                                value_499 = -(18.0)
                                value_500 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EXDEV", value_499, "cross-device link not permitted")
                                local_t2p_l45972_e010cc23ea_500 = _roots.bind(_Cell(value_500))
                            finally:
                                _roots.heap.poll()
                            value_502 = _roots.keep(local_t2p_l45972_e010cc23ea_500)
                            value_503 = _roots.keep(value_502)
                        value_504 = _Cell(value_503)
                        _roots.operands[-1].append(value_504)
                        with _roots.heap.scope_context:
                            try:
                                value_505 = -(4094.0)
                                value_506 = unit_bfd4cc96ab69.Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("UNKNOWN", value_505, "unknown error")
                                local_t2p_l45973_3c603bcfd7_506 = _roots.bind(_Cell(value_506))
                            finally:
                                _roots.heap.poll()
                            value_508 = _roots.keep(local_t2p_l45973_3c603bcfd7_506)
                            value_509 = _roots.keep(value_508)
                        value_510 = _Cell(value_509)
                        _roots.operands[-1].append(value_510)
                        value_511 = _roots.keep(_Vector([value_6, value_12, value_18, value_24, value_30, value_36, value_42, value_48, value_54, value_60, value_66, value_72, value_78, value_84, value_90, value_96, value_102, value_108, value_114, value_120, value_126, value_132, value_138, value_144, value_150, value_156, value_162, value_168, value_174, value_180, value_186, value_192, value_198, value_204, value_210, value_216, value_222, value_228, value_234, value_240, value_246, value_252, value_258, value_264, value_270, value_276, value_282, value_288, value_294, value_300, value_306, value_312, value_318, value_324, value_330, value_336, value_342, value_348, value_354, value_360, value_366, value_372, value_378, value_384, value_390, value_396, value_402, value_408, value_414, value_420, value_426, value_432, value_438, value_444, value_450, value_456, value_462, value_468, value_474, value_480, value_486, value_492, value_498, value_504, value_510], 85))
                        local_t2p_l45974_b59c98ebb4_511 = _roots.bind(_Cell(value_511))
                    value_513 = _roots.keep(local_t2p_l45974_b59c98ebb4_511)
                    value_514 = _roots.keep(value_513)
                _roots.operands[0].append(value_514)
                return value_514
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rename_metadata_ts_t2p_u7432_308e3fc40f(state) -> str:
    "Generated function: fn_t2p_rt_node_rename_metadata_ts_t2p_u7432_308e3fc40f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_rename_metadata_ts_nodeRenam_6f4b15487f(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rename_metadata_ts_t2p_u7432_de0747519f(state):
    "Generated function: fn_t2p_rt_node_rename_metadata_ts_t2p_u7432_de0747519f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_rename_metadata_ts_nodeRenam_e8916ba219(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
