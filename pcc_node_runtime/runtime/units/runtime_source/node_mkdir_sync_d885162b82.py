# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2 = False
def fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2(state, local_t2p_l15125_c0d2f52264_0, local_t2p_l15126_8a32a9c49f_1):
    "Generated function: fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2"
    global _linked_fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2, unit_17d8b380b5d6, unit_4140921543a1, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2 = True
    with state._heap.frame(state, (local_t2p_l15125_c0d2f52264_0, local_t2p_l15126_8a32a9c49f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l15125_c0d2f52264_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15126_8a32a9c49f_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("mkdir")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                value_11 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, value_4, value_6, value_8, value_9, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_sync_ts_nodeMkdirSyncC_e1f12f4341 = False
def fn_t2p_rt_node_mkdir_sync_ts_nodeMkdirSyncC_e1f12f4341(state, local_t2p_l15127_618cc99b8f_0):
    "Generated function: fn_t2p_rt_node_mkdir_sync_ts_nodeMkdirSyncC_e1f12f4341"
    global _linked_fn_t2p_rt_node_mkdir_sync_ts_nodeMkdirSyncC_e1f12f4341, unit_17d8b380b5d6, unit_73e301235121, unit_74a4c8d757c9, unit_767dd32693a4, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_afafec92a2a5, unit_b469c5e5fcf3, unit_e92b6b7da90d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_mkdir_sync_ts_nodeMkdirSyncC_e1f12f4341:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_node_runtime.runtime.units.runtime_source import node_mkdir_351712caea as unit_e92b6b7da90d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_mkdir_sync_ts_nodeMkdirSyncC_e1f12f4341 = True
    with state._heap.frame(state, (local_t2p_l15127_618cc99b8f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15127_618cc99b8f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(1.0)
                _roots.operands[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l15128_bc26613057_5 = _roots.bind(_Cell(value_5))
            try:
                local_t2p_l15129_92443d90e2_6 = 511.0
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l15130_6c382a6c81_7 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_9 = local_t2p_l15128_bc26613057_5.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 3
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l15128_bc26613057_5.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                    value_15 = value_14 == 4
                    value_12 = value_15
                if value_12:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l15128_bc26613057_5.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("mode")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b(state, value_18, value_20, value_21)
                        local_t2p_l15129_92443d90e2_6 = value_22
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l15128_bc26613057_5.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_25)
                        if value_26:
                            with _roots.heap.statement_context:
                                value_27 = local_t2p_l15128_bc26613057_5.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell("recursive")
                                _roots.operands[-1].append(value_30)
                                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_29, value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = value_31.tag
                                value_33 = value_32 != 0
                                if value_33:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_34 = local_t2p_l15128_bc26613057_5.get()
                                            _roots.operands[-1].append(value_34)
                                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                            _roots.operands[-1].append(value_35)
                                            value_36 = _Cell(value_35)
                                            _roots.operands[-1].append(value_36)
                                            value_37 = _Cell("recursive")
                                            _roots.operands[-1].append(value_37)
                                            value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_36, value_37)
                                            _roots.operands[-1].append(value_38)
                                            local_t2p_l15131_9574e4a8c1_38 = _roots.bind(_Cell(value_38))
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l15131_9574e4a8c1_38.get()
                                            _roots.operands[-1].append(value_40)
                                            value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                                            value_42 = value_41 != 2
                                            if value_42:
                                                def value_43():
                                                    nonlocal local_t2p_l15129_92443d90e2_6, local_t2p_l15130_6c382a6c81_7
                                                    with _roots.heap.statement_context:
                                                        value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                                        _roots.operands[-1].append(value_44)
                                                        value_45 = _Cell(value_44)
                                                        _roots.operands[-1].append(value_45)
                                                        value_46 = _Cell("ERR_INVALID_ARG_TYPE")
                                                        _roots.operands[-1].append(value_46)
                                                        value_47 = local_t2p_l15131_9574e4a8c1_38.get()
                                                        _roots.operands[-1].append(value_47)
                                                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                                        _roots.operands[-1].append(value_48)
                                                        value_49 = _Cell(value_48)
                                                        _roots.operands[-1].append(value_49)
                                                        value_50 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_49)
                                                        value_51 = "The \"options.recursive\" property must be of type boolean. Received " + value_50
                                                        value_52 = value_51 + ""
                                                        value_53 = _Cell(value_52)
                                                        _roots.operands[-1].append(value_53)
                                                        value_54 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_45, value_46, value_53)
                                                        _roots.operands[-1].append(value_54)
                                                        value_55 = _Cell(value_54)
                                                        _roots.operands[-1].append(value_55)
                                                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_55)
                                                        _roots.operands[-1].append(value_56)
                                                        raise _Return(value_56)
                                                value_43()
                                            else:
                                                pass
                                        try:
                                            value_57 = local_t2p_l15131_9574e4a8c1_38.get()
                                            if value_57.tag != 2:
                                                raise PortableFault(1, None)
                                            value_58 = value_57._read(0)
                                            local_t2p_l15130_6c382a6c81_7 = value_58
                                        finally:
                                            _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_59 = local_t2p_l15128_bc26613057_5.get()
                                _roots.operands[-1].append(value_59)
                                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = _Cell("mode")
                                _roots.operands[-1].append(value_62)
                                value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = value_63.tag
                                value_65 = value_64 != 0
                                if value_65:
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l15128_bc26613057_5.get()
                                        _roots.operands[-1].append(value_66)
                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                        _roots.operands[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _roots.operands[-1].append(value_68)
                                        value_69 = _Cell("mode")
                                        _roots.operands[-1].append(value_69)
                                        value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_68, value_69)
                                        _roots.operands[-1].append(value_70)
                                        value_71 = _Cell(value_70)
                                        _roots.operands[-1].append(value_71)
                                        value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _roots.operands[-1].append(value_73)
                                        value_74 = _Cell("options.mode")
                                        _roots.operands[-1].append(value_74)
                                        value_75 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b(state, value_71, value_73, value_74)
                                        local_t2p_l15129_92443d90e2_6 = value_75
                                else:
                                    pass
                        else:
                            pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l15127_618cc99b8f_0.get()
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(0.0)
                _roots.operands[-1].append(value_78)
                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_77, value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_80)
                local_t2p_l15132_8d1c12f296_81 = value_81
            with _roots.heap.statement_context:
                value_83 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                value_84 = value_83 != "macos"
                if value_84:
                    with _roots.heap.statement_context:
                        value_85 = _Cell("t2p: mkdirSync requires its qualified executing-platform profile")
                        _roots.operands[-1].append(value_85)
                        value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_85)
                        _roots.operands[-1].append(value_86)
                        _roots.operands[0].append(value_86)
                        return value_86
                else:
                    pass
            with _roots.heap.statement_context:
                value_87 = local_t2p_l15130_6c382a6c81_7
                value_88 = _roots.keep(not (value_87))
                if value_88:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_89 = local_t2p_l15132_8d1c12f296_81
                            value_90 = _Cell(value_89)
                            _roots.operands[-1].append(value_90)
                            value_91 = local_t2p_l15129_92443d90e2_6
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            value_93 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_1d457941fb(state, value_90, value_92)
                            _roots.operands[-1].append(value_93)
                            local_t2p_l15133_fb2e295e39_93 = _roots.bind(_Cell(value_93))
                        with _roots.heap.statement_context:
                            value_95 = local_t2p_l15133_fb2e295e39_93.get()
                            _roots.operands[-1].append(value_95)
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95.get()
                            _roots.operands[-1].append(value_96)
                            value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                            value_98 = value_97 != ""
                            if value_98:
                                with _roots.heap.statement_context:
                                    value_99 = local_t2p_l15133_fb2e295e39_93.get()
                                    _roots.operands[-1].append(value_99)
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    _roots.operands[-1].append(value_100)
                                    value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                                    value_102 = _Cell(value_101)
                                    _roots.operands[-1].append(value_102)
                                    value_103 = local_t2p_l15132_8d1c12f296_81
                                    value_104 = _Cell(value_103)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2(state, value_102, value_104)
                                    _roots.operands[-1].append(value_105)
                                    _roots.operands[0].append(value_105)
                                    return value_105
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_106)
                            _roots.operands[0].append(value_106)
                            return value_106
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_107 = local_t2p_l15132_8d1c12f296_81
                        value_108 = _Cell(value_107)
                        value_109 = _Vector([value_108], 1)
                        local_t2p_l15134_64f2dae40d_109 = _roots.bind(_Cell(value_109))
                    finally:
                        _roots.heap.poll()
                    value_111 = _roots.keep(local_t2p_l15134_64f2dae40d_109)
                    value_112 = _roots.keep(value_111)
                local_t2p_l15135_36b0b20d67_112 = _roots.bind(_Cell(value_112))
            with _roots.heap.statement_context:
                value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_114)
                local_t2p_l15136_f5441c8215_114 = _roots.bind(_Cell(value_114))
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_116 = local_t2p_l15135_36b0b20d67_112.get()
                        if value_116 is None:
                            raise PortableFault(1, None)
                        value_117 = value_116.get()
                        value_118 = len(value_117.cells)
                        value_119 = int(value_118) & ((1 << 64) - 1)
                        value_120 = float(value_119)
                        value_121 = value_120 != 0.0
                        value_122 = value_121
                    finally:
                        _roots.heap.poll()
                    if not value_122:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_123 = local_t2p_l15135_36b0b20d67_112.get()
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_124 = value_123.get()
                                value_125 = local_t2p_l15135_36b0b20d67_112.get()
                                if value_125 is None:
                                    raise PortableFault(1, None)
                                value_126 = value_125.get()
                                value_127 = len(value_126.cells)
                                value_128 = int(value_127) & ((1 << 64) - 1)
                                value_129 = float(value_128)
                                value_130 = value_129 - 1.0
                                value_131 = value_130
                                if math.isnan(value_131):
                                    value_131 = 0
                                elif math.isinf(value_131):
                                    value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                                else:
                                    value_131 = int(value_131)
                                value_132 = int(value_131) & ((1 << 64) - 1)
                                if value_132 < 0 or value_132 >= len(value_124.cells):
                                    raise PortableFault(1, None)
                                value_133 = value_124.cells[value_132].get()
                                local_t2p_l15137_d5cff1b901_133 = value_133
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_135 = local_t2p_l15135_36b0b20d67_112.get()
                                _roots.operands[-1].append(value_135)
                                if value_135 is None:
                                    raise PortableFault(1, None)
                                value_136 = value_135.get()
                                _roots.operands[-1].append(value_136)
                                value_137 = _roots.keep(len(value_136.cells))
                                value_138 = int(value_137) & ((1 << 64) - 1)
                                value_139 = value_138 > 0
                                if value_139:
                                    with _roots.heap.statement_context:
                                        value_140 = local_t2p_l15135_36b0b20d67_112.get()
                                        _roots.operands[-1].append(value_140)
                                        value_141 = local_t2p_l15135_36b0b20d67_112.get()
                                        _roots.operands[-1].append(value_141)
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _roots.operands[-1].append(value_142)
                                        value_143 = _roots.keep(len(value_142.cells))
                                        value_144 = int(value_143) & ((1 << 64) - 1)
                                        value_145 = value_144 - 1
                                        value_146 = int(value_145) & ((1 << 64) - 1)
                                        if value_140 is None:
                                            raise PortableFault(1, None)
                                        value_147 = value_140.get()
                                        _roots.operands[-1].append(value_147)
                                        if value_146 < 0 or value_146 > len(value_147.cells):
                                            raise PortableFault(1, None)
                                        for value_148 in value_147.cells[value_146:]:
                                            value_148.clear()
                                        del value_147.cells[value_146:]
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_149 = local_t2p_l15137_d5cff1b901_133
                                value_150 = _Cell(value_149)
                                _roots.operands[-1].append(value_150)
                                value_151 = local_t2p_l15129_92443d90e2_6
                                value_152 = _Cell(value_151)
                                _roots.operands[-1].append(value_152)
                                value_153 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_1d457941fb(state, value_150, value_152)
                                _roots.operands[-1].append(value_153)
                                local_t2p_l15138_5808ded5e3_153 = _roots.bind(_Cell(value_153))
                            with _roots.heap.statement_context:
                                value_155 = local_t2p_l15138_5808ded5e3_153.get()
                                _roots.operands[-1].append(value_155)
                                if value_155 is None:
                                    raise PortableFault(1, None)
                                value_156 = value_155.get()
                                _roots.operands[-1].append(value_156)
                                value_157 = (value_156._fields[1].get() if value_156._addressed & (1 << 1) else value_156._fields[1])
                                value_158 = value_157 == ""
                                if value_158:
                                    with _roots.heap.statement_context:
                                        value_159 = local_t2p_l15136_f5441c8215_114.get()
                                        _roots.operands[-1].append(value_159)
                                        value_160 = _storage._read_tag_37f69ecb266d05(value_159, _roots.operands[-1])
                                        value_161 = value_160 == 0
                                        if value_161:
                                            def value_162():
                                                nonlocal local_t2p_l15129_92443d90e2_6, local_t2p_l15130_6c382a6c81_7, local_t2p_l15132_8d1c12f296_81, local_t2p_l15137_d5cff1b901_133
                                                with _roots.heap.statement_context:
                                                    value_163 = local_t2p_l15137_d5cff1b901_133
                                                    value_164 = _Cell(value_163)
                                                    _roots.operands[-1].append(value_164)
                                                    value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_164)
                                                    _roots.operands[-1].append(value_165)
                                                    local_t2p_l15136_f5441c8215_114.value = _storage._store_37f69ecb266d05(local_t2p_l15136_f5441c8215_114.value, value_165)
                                            value_162()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            try:
                                value_166 = local_t2p_l15138_5808ded5e3_153.get()
                                if value_166 is None:
                                    raise PortableFault(1, None)
                                value_167 = value_166.get()
                                value_168 = (value_167._fields[1].get() if value_167._addressed & (1 << 1) else value_167._fields[1])
                                local_t2p_l15139_83c28db61b_168 = value_168
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_170 = local_t2p_l15139_83c28db61b_168
                                value_171 = value_170 == "EACCES"
                                value_172 = value_171
                                if not value_171:
                                    value_173 = local_t2p_l15139_83c28db61b_168
                                    value_174 = value_173 == "ENOSPC"
                                    value_172 = value_174
                                value_175 = value_172
                                if not value_172:
                                    value_176 = local_t2p_l15139_83c28db61b_168
                                    value_177 = value_176 == "ENOTDIR"
                                    value_175 = value_177
                                value_178 = value_175
                                if not value_175:
                                    value_179 = local_t2p_l15139_83c28db61b_168
                                    value_180 = value_179 == "EPERM"
                                    value_178 = value_180
                                if value_178:
                                    with _roots.heap.statement_context:
                                        value_181 = local_t2p_l15139_83c28db61b_168
                                        value_182 = _Cell(value_181)
                                        _roots.operands[-1].append(value_182)
                                        value_183 = local_t2p_l15132_8d1c12f296_81
                                        value_184 = _Cell(value_183)
                                        _roots.operands[-1].append(value_184)
                                        value_185 = fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2(state, value_182, value_184)
                                        _roots.operands[-1].append(value_185)
                                        _roots.operands[0].append(value_185)
                                        return value_185
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_186 = local_t2p_l15139_83c28db61b_168
                                value_187 = value_186 == "ENOENT"
                                if value_187:
                                    with _roots.heap.statement_context:
                                        value_188 = local_t2p_l15137_d5cff1b901_133
                                        value_189 = _Cell(value_188)
                                        _roots.operands[-1].append(value_189)
                                        value_190 = unit_e92b6b7da90d.fn_t2p_rt_node_mkdir_ts_nodeMkdirParent_178_1e6b63b914(state, value_189)
                                        local_t2p_l15140_e75d6083f8_190 = value_190
                                    with _roots.heap.statement_context:
                                        value_192 = local_t2p_l15140_e75d6083f8_190
                                        value_193 = local_t2p_l15137_d5cff1b901_133
                                        value_194 = value_192 != value_193
                                        if value_194:
                                            def value_195():
                                                nonlocal local_t2p_l15129_92443d90e2_6, local_t2p_l15130_6c382a6c81_7, local_t2p_l15132_8d1c12f296_81, local_t2p_l15137_d5cff1b901_133, local_t2p_l15139_83c28db61b_168, local_t2p_l15140_e75d6083f8_190
                                                with _roots.heap.statement_context:
                                                    value_196 = local_t2p_l15135_36b0b20d67_112.get()
                                                    _roots.operands[-1].append(value_196)
                                                    if value_196 is None:
                                                        raise PortableFault(1, None)
                                                    value_197 = value_196.get()
                                                    _roots.operands[-1].append(value_197)
                                                    value_198 = local_t2p_l15137_d5cff1b901_133
                                                    value_199 = _roots.keep(value_197.capacity)
                                                    try:
                                                        value_197.cells.append(_Cell(value_198))
                                                        value_200 = _roots.keep(len(value_197.cells))
                                                        value_197.capacity = value_199 if value_200 <= value_199 else max(value_200, max(1, value_199 * 2))
                                                        if value_197.capacity != value_199:
                                                            value_197.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_201 = local_t2p_l15135_36b0b20d67_112.get()
                                                    _roots.operands[-1].append(value_201)
                                                    if value_201 is None:
                                                        raise PortableFault(1, None)
                                                    value_202 = value_201.get()
                                                    _roots.operands[-1].append(value_202)
                                                    value_203 = local_t2p_l15140_e75d6083f8_190
                                                    value_204 = _roots.keep(value_202.capacity)
                                                    try:
                                                        value_202.cells.append(_Cell(value_203))
                                                        value_205 = _roots.keep(len(value_202.cells))
                                                        value_202.capacity = value_204 if value_205 <= value_204 else max(value_205, max(1, value_204 * 2))
                                                        if value_202.capacity != value_204:
                                                            value_202.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    raise _Continue()
                                            value_195()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_206 = local_t2p_l15135_36b0b20d67_112.get()
                                        _roots.operands[-1].append(value_206)
                                        if value_206 is None:
                                            raise PortableFault(1, None)
                                        value_207 = value_206.get()
                                        _roots.operands[-1].append(value_207)
                                        value_208 = _roots.keep(len(value_207.cells))
                                        value_209 = int(value_208) & ((1 << 64) - 1)
                                        value_210 = float(value_209)
                                        value_211 = value_210 != 0.0
                                        if value_211:
                                            def value_212():
                                                nonlocal local_t2p_l15129_92443d90e2_6, local_t2p_l15130_6c382a6c81_7, local_t2p_l15132_8d1c12f296_81, local_t2p_l15137_d5cff1b901_133, local_t2p_l15139_83c28db61b_168, local_t2p_l15140_e75d6083f8_190
                                                with _roots.heap.statement_context:
                                                    raise _Continue()
                                            value_212()
                                        else:
                                            pass
                                    try:
                                        local_t2p_l15139_83c28db61b_168 = "EEXIST"
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_213 = local_t2p_l15137_d5cff1b901_133
                                value_214 = _Cell(value_213)
                                _roots.operands[-1].append(value_214)
                                value_215 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_47d091c8c1(state, value_214)
                                _roots.operands[-1].append(value_215)
                                local_t2p_l15141_9a8c076bfe_215 = _roots.bind(_Cell(value_215))
                            with _roots.heap.statement_context:
                                value_217 = local_t2p_l15141_9a8c076bfe_215.get()
                                _roots.operands[-1].append(value_217)
                                if value_217 is None:
                                    raise PortableFault(1, None)
                                value_218 = value_217.get()
                                _roots.operands[-1].append(value_218)
                                value_219 = (value_218._fields[1].get() if value_218._addressed & (1 << 1) else value_218._fields[1])
                                value_220 = value_219 != ""
                                if value_220:
                                    with _roots.heap.statement_context:
                                        value_221 = local_t2p_l15141_9a8c076bfe_215.get()
                                        _roots.operands[-1].append(value_221)
                                        if value_221 is None:
                                            raise PortableFault(1, None)
                                        value_222 = value_221.get()
                                        _roots.operands[-1].append(value_222)
                                        value_223 = (value_222._fields[1].get() if value_222._addressed & (1 << 1) else value_222._fields[1])
                                        value_224 = _Cell(value_223)
                                        _roots.operands[-1].append(value_224)
                                        value_225 = local_t2p_l15132_8d1c12f296_81
                                        value_226 = _Cell(value_225)
                                        _roots.operands[-1].append(value_226)
                                        value_227 = fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2(state, value_224, value_226)
                                        _roots.operands[-1].append(value_227)
                                        _roots.operands[0].append(value_227)
                                        return value_227
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_228 = local_t2p_l15141_9a8c076bfe_215.get()
                                _roots.operands[-1].append(value_228)
                                if value_228 is None:
                                    raise PortableFault(1, None)
                                value_229 = value_228.get()
                                _roots.operands[-1].append(value_229)
                                value_230 = (value_229._fields[3].get() if value_229._addressed & (1 << 3) else value_229._fields[3])
                                value_231 = value_230 != 1.0
                                if value_231:
                                    with _roots.heap.statement_context:
                                        value_232 = local_t2p_l15139_83c28db61b_168
                                        value_233 = value_232 == "EEXIST"
                                        value_234 = value_233
                                        if value_233:
                                            value_235 = local_t2p_l15135_36b0b20d67_112.get()
                                            _roots.operands[-1].append(value_235)
                                            if value_235 is None:
                                                raise PortableFault(1, None)
                                            value_236 = value_235.get()
                                            _roots.operands[-1].append(value_236)
                                            value_237 = _roots.keep(len(value_236.cells))
                                            value_238 = int(value_237) & ((1 << 64) - 1)
                                            value_239 = float(value_238)
                                            value_240 = value_239 != 0.0
                                            value_234 = value_240
                                        if value_234:
                                            value_241 = "ENOTDIR"
                                        else:
                                            value_241 = "EEXIST"
                                        value_242 = _Cell(value_241)
                                        _roots.operands[-1].append(value_242)
                                        value_243 = local_t2p_l15132_8d1c12f296_81
                                        value_244 = _Cell(value_243)
                                        _roots.operands[-1].append(value_244)
                                        value_245 = fn_t2p_rt_node_mkdir_sync_ts_failure_753____adaef5aed2(state, value_242, value_244)
                                        _roots.operands[-1].append(value_245)
                                        _roots.operands[0].append(value_245)
                                        return value_245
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
            try:
                value_246 = local_t2p_l15136_f5441c8215_114.get()
                value_247 = _storage._copy_37f69ecb266d05(value_246, False)
                _roots.operands[0].append(value_247)
                return value_247
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
