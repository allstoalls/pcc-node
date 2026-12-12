# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_path_ts_PathBinding_482____ed14415b2b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356637303631373436383566373437335f73353036313734363834323639366536343639366536373566333433383332"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

_linked_fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88 = False
def fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88(state, local_t2p_l14180_99fbb1d439_0, local_t2p_l14181_2638bf386a_1) -> str:
    "Generated function: fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88"
    global _linked_fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88 = True
    with state._heap.frame(state, (local_t2p_l14180_99fbb1d439_0, local_t2p_l14181_2638bf386a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14180_99fbb1d439_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l14180_99fbb1d439_0.get()
                        if value_6.tag != 4:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        return value_7
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("ERR_INVALID_ARG_TYPE")
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l14181_2638bf386a_1.get()
                value_12 = "The \"" + value_11
                value_13 = value_12 + "\" argument must be of type string. Received "
                value_14 = local_t2p_l14180_99fbb1d439_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_16)
                value_18 = value_13 + value_17
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_9, value_10, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_21)
                _roots.operands[-1].append(value_22)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7 = False
def fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7(state, local_t2p_l14182_52da97f325_0, local_t2p_l14183_0bc6ef61bb_1):
    "Generated function: fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7"
    global _linked_fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7, unit_3617b08e3fdb, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_afafec92a2a5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_3617b08e3fdb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7 = True
    with state._heap.frame(state, (local_t2p_l14182_52da97f325_0, local_t2p_l14183_0bc6ef61bb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14182_52da97f325_0.get()
                value_4 = value_3 == "join"
                if value_4:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_5 = _Vector([], 0)
                                    local_t2p_l14184_e4cea56cc9_5 = _roots.bind(_Cell(value_5))
                                finally:
                                    _roots.heap.poll()
                                value_7 = _roots.keep(local_t2p_l14184_e4cea56cc9_5)
                                value_8 = _roots.keep(value_7)
                            local_t2p_l14185_052812cce0_8 = _roots.bind(_Cell(value_8))
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l14186_94ef5b3527_9 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_11 = local_t2p_l14186_94ef5b3527_9
                                        value_12 = local_t2p_l14183_0bc6ef61bb_1.get()
                                        if value_12 is None:
                                            raise PortableFault(1, None)
                                        value_13 = value_12.get()
                                        value_14 = len(value_13.cells)
                                        value_15 = int(value_14) & ((1 << 64) - 1)
                                        value_16 = float(value_15)
                                        value_17 = value_11 < value_16
                                        value_18 = value_17
                                    finally:
                                        _roots.heap.poll()
                                    if not value_18:
                                        break
                                    try:
                                        def value_19():
                                            nonlocal local_t2p_l14186_94ef5b3527_9
                                            with _roots.heap.statement_context:
                                                value_20 = local_t2p_l14185_052812cce0_8.get()
                                                _roots.operands[-1].append(value_20)
                                                if value_20 is None:
                                                    raise PortableFault(1, None)
                                                value_21 = value_20.get()
                                                _roots.operands[-1].append(value_21)
                                                value_22 = local_t2p_l14183_0bc6ef61bb_1.get()
                                                _roots.operands[-1].append(value_22)
                                                if value_22 is None:
                                                    raise PortableFault(1, None)
                                                value_23 = value_22.get()
                                                _roots.operands[-1].append(value_23)
                                                value_24 = local_t2p_l14186_94ef5b3527_9
                                                value_25 = _roots.keep(value_24)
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
                                                _roots.operands[-1].append(value_27)
                                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                                _roots.operands[-1].append(value_28)
                                                value_29 = _Cell(value_28)
                                                _roots.operands[-1].append(value_29)
                                                value_30 = _Cell("path")
                                                _roots.operands[-1].append(value_30)
                                                value_31 = fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88(state, value_29, value_30)
                                                value_32 = _roots.keep(value_21.capacity)
                                                try:
                                                    value_21.cells.append(_Cell(value_31))
                                                    value_33 = _roots.keep(len(value_21.cells))
                                                    value_21.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                                    if value_21.capacity != value_32:
                                                        value_21.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_19()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_34():
                                            nonlocal local_t2p_l14186_94ef5b3527_9
                                            try:
                                                value_35 = local_t2p_l14186_94ef5b3527_9
                                                value_36 = value_35 + 1.0
                                                local_t2p_l14186_94ef5b3527_9 = value_36
                                            finally:
                                                _roots.heap.poll()
                                        value_34()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_37 = local_t2p_l14185_052812cce0_8.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixJoin_913____78f1cbabce(state, value_38)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_40)
                            _roots.operands[-1].append(value_41)
                            _roots.operands[0].append(value_41)
                            return value_41
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l14182_52da97f325_0.get()
                value_43 = value_42 == "resolve"
                if value_43:
                    try:
                        local_t2p_l14187_4b548a8a42_43 = ""
                    finally:
                        _roots.heap.poll()
                    try:
                        local_t2p_l14188_f0cb637260_44 = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        try:
                            value_46 = local_t2p_l14183_0bc6ef61bb_1.get()
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_48 = len(value_47.cells)
                            value_49 = int(value_48) & ((1 << 64) - 1)
                            value_50 = float(value_49)
                            value_51 = value_50 - 1.0
                            local_t2p_l14189_c0a4e641ba_51 = value_51
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_53 = local_t2p_l14189_c0a4e641ba_51
                                    value_54 = value_53 >= 0.0
                                    value_55 = value_54
                                    if value_54:
                                        value_56 = local_t2p_l14188_f0cb637260_44
                                        value_57 = not (value_56)
                                        value_55 = value_57
                                    value_58 = value_55
                                finally:
                                    _roots.heap.poll()
                                if not value_58:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_59 = local_t2p_l14183_0bc6ef61bb_1.get()
                                        _roots.operands[-1].append(value_59)
                                        if value_59 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.get()
                                        _roots.operands[-1].append(value_60)
                                        value_61 = local_t2p_l14189_c0a4e641ba_51
                                        value_62 = _roots.keep(value_61)
                                        if math.isnan(value_62):
                                            value_62 = 0
                                        elif math.isinf(value_62):
                                            value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                        else:
                                            value_62 = int(value_62)
                                        value_63 = int(value_62) & ((1 << 64) - 1)
                                        if value_63 < 0 or value_63 >= len(value_60.cells):
                                            raise PortableFault(1, None)
                                        value_64 = value_60.cells[value_63].get()
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                        _roots.operands[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _roots.operands[-1].append(value_66)
                                        def value_67():
                                            nonlocal local_t2p_l14187_4b548a8a42_43, local_t2p_l14188_f0cb637260_44, local_t2p_l14189_c0a4e641ba_51
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_68 = local_t2p_l14189_c0a4e641ba_51
                                                    local_t2p_l14190_62a22cedac_68 = value_68
                                                finally:
                                                    _roots.heap.poll()
                                                value_70 = local_t2p_l14190_62a22cedac_68
                                                value_71 = value_70 == 0.0
                                                if value_71:
                                                    value_72 = "0"
                                                else:
                                                    value_73 = local_t2p_l14190_62a22cedac_68
                                                    value_74 = _roots.keep(_t2p_float_text(value_73, 64, "Decimal"))
                                                    value_72 = value_74
                                                value_75 = _roots.keep(value_72)
                                            return value_75
                                        value_76 = _roots.keep(value_67())
                                        value_77 = "paths[" + value_76
                                        value_78 = value_77 + "]"
                                        value_79 = _Cell(value_78)
                                        _roots.operands[-1].append(value_79)
                                        value_80 = fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88(state, value_66, value_79)
                                        local_t2p_l14191_c81a748437_80 = value_80
                                    with _roots.heap.statement_context:
                                        value_82 = local_t2p_l14191_c81a748437_80
                                        value_83 = value_82 != ""
                                        if value_83:
                                            def value_84():
                                                nonlocal local_t2p_l14187_4b548a8a42_43, local_t2p_l14188_f0cb637260_44, local_t2p_l14189_c0a4e641ba_51, local_t2p_l14191_c81a748437_80
                                                try:
                                                    value_85 = local_t2p_l14191_c81a748437_80
                                                    value_86 = value_85 + "/"
                                                    value_87 = local_t2p_l14187_4b548a8a42_43
                                                    value_88 = value_86 + value_87
                                                    local_t2p_l14187_4b548a8a42_43 = value_88
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_89 = local_t2p_l14191_c81a748437_80
                                                    value_90 = _Cell(value_89)
                                                    _roots.operands[-1].append(value_90)
                                                    value_91 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixIsAbsolute_133_cf55f9e88d(state, value_90)
                                                    local_t2p_l14188_f0cb637260_44 = value_91
                                            value_84()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_92 = local_t2p_l14189_c0a4e641ba_51
                                        value_93 = value_92 - 1.0
                                        local_t2p_l14189_c0a4e641ba_51 = value_93
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    with _roots.heap.statement_context:
                        value_94 = local_t2p_l14188_f0cb637260_44
                        value_95 = _roots.keep(not (value_94))
                        if value_95:
                            with _roots.heap.statement_context:
                                value_96 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                                local_t2p_l14192_39c02823f5_96 = value_96
                            with _roots.heap.statement_context:
                                value_98 = local_t2p_l14192_39c02823f5_96
                                value_99 = value_98 != "macos"
                                value_100 = value_99
                                if value_99:
                                    value_101 = local_t2p_l14192_39c02823f5_96
                                    value_102 = value_101 != "linux"
                                    value_100 = value_102
                                if value_100:
                                    with _roots.heap.statement_context:
                                        value_103 = _Cell("t2p: POSIX resolve needs its executing-provider cwd conversion")
                                        _roots.operands[-1].append(value_103)
                                        value_104 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_103)
                                        _roots.operands[-1].append(value_104)
                                        _roots.operands[0].append(value_104)
                                        return value_104
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_105 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessWorkin_3018eeaac2(state)
                                value_106 = value_105 + "/"
                                value_107 = local_t2p_l14187_4b548a8a42_43
                                value_108 = value_106 + value_107
                                local_t2p_l14187_4b548a8a42_43 = value_108
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_109 = local_t2p_l14187_4b548a8a42_43
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        value_111 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba(state, value_110)
                        value_112 = _Cell(value_111)
                        _roots.operands[-1].append(value_112)
                        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_112)
                        _roots.operands[-1].append(value_113)
                        _roots.operands[0].append(value_113)
                        return value_113
                else:
                    pass
            with _roots.heap.statement_context:
                value_114 = local_t2p_l14182_52da97f325_0.get()
                value_115 = value_114 == "basename"
                if value_115:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_116 = local_t2p_l14183_0bc6ef61bb_1.get()
                            _roots.operands[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _roots.operands[-1].append(value_117)
                            value_118 = _Cell(1.0)
                            _roots.operands[-1].append(value_118)
                            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_117, value_118)
                            _roots.operands[-1].append(value_119)
                            local_t2p_l14193_47bfea09b1_119 = _roots.bind(_Cell(value_119))
                        with _roots.heap.statement_context:
                            value_121 = local_t2p_l14193_47bfea09b1_119.get()
                            _roots.operands[-1].append(value_121)
                            value_122 = _storage._read_tag_37f69ecb266d05(value_121, _roots.operands[-1])
                            value_123 = value_122 == 0
                            if value_123:
                                value_124 = ""
                            else:
                                value_125 = local_t2p_l14193_47bfea09b1_119.get()
                                _roots.operands[-1].append(value_125)
                                value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                                _roots.operands[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _roots.operands[-1].append(value_127)
                                value_128 = _Cell("suffix")
                                _roots.operands[-1].append(value_128)
                                value_129 = fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88(state, value_127, value_128)
                                value_124 = value_129
                            local_t2p_l14194_1de6b6b4c5_129 = value_124
                        with _roots.heap.statement_context:
                            value_131 = local_t2p_l14183_0bc6ef61bb_1.get()
                            _roots.operands[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _roots.operands[-1].append(value_132)
                            value_133 = _Cell(0.0)
                            _roots.operands[-1].append(value_133)
                            value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_132, value_133)
                            _roots.operands[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _roots.operands[-1].append(value_135)
                            value_136 = _Cell("path")
                            _roots.operands[-1].append(value_136)
                            value_137 = fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88(state, value_135, value_136)
                            value_138 = _Cell(value_137)
                            _roots.operands[-1].append(value_138)
                            value_139 = local_t2p_l14194_1de6b6b4c5_129
                            value_140 = _Cell(value_139)
                            _roots.operands[-1].append(value_140)
                            value_141 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixBasename_2151__2635dbfc00(state, value_138, value_140)
                            value_142 = _Cell(value_141)
                            _roots.operands[-1].append(value_142)
                            value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_142)
                            _roots.operands[-1].append(value_143)
                            _roots.operands[0].append(value_143)
                            return value_143
                else:
                    pass
            with _roots.heap.statement_context:
                value_144 = local_t2p_l14183_0bc6ef61bb_1.get()
                _roots.operands[-1].append(value_144)
                value_145 = _Cell(value_144)
                _roots.operands[-1].append(value_145)
                value_146 = _Cell(0.0)
                _roots.operands[-1].append(value_146)
                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_145, value_146)
                _roots.operands[-1].append(value_147)
                value_148 = _Cell(value_147)
                _roots.operands[-1].append(value_148)
                value_149 = _Cell("path")
                _roots.operands[-1].append(value_149)
                value_150 = fn_t2p_rt_node_path_ts_pathString_561____fd8c35ae88(state, value_148, value_149)
                local_t2p_l14195_1cf4fcd1a7_150 = value_150
            with _roots.heap.statement_context:
                value_152 = local_t2p_l14182_52da97f325_0.get()
                value_153 = value_152 == "normalize"
                if value_153:
                    with _roots.heap.statement_context:
                        value_154 = local_t2p_l14195_1cf4fcd1a7_150
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        value_156 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257(state, value_155)
                        value_157 = _Cell(value_156)
                        _roots.operands[-1].append(value_157)
                        value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_157)
                        _roots.operands[-1].append(value_158)
                        _roots.operands[0].append(value_158)
                        return value_158
                else:
                    pass
            with _roots.heap.statement_context:
                value_159 = local_t2p_l14182_52da97f325_0.get()
                value_160 = value_159 == "dirname"
                if value_160:
                    with _roots.heap.statement_context:
                        value_161 = local_t2p_l14195_1cf4fcd1a7_150
                        value_162 = _Cell(value_161)
                        _roots.operands[-1].append(value_162)
                        value_163 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixDirname_1828___6d372a3a82(state, value_162)
                        value_164 = _Cell(value_163)
                        _roots.operands[-1].append(value_164)
                        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_164)
                        _roots.operands[-1].append(value_165)
                        _roots.operands[0].append(value_165)
                        return value_165
                else:
                    pass
            with _roots.heap.statement_context:
                value_166 = local_t2p_l14182_52da97f325_0.get()
                value_167 = value_166 == "extname"
                if value_167:
                    with _roots.heap.statement_context:
                        value_168 = local_t2p_l14195_1cf4fcd1a7_150
                        value_169 = _Cell(value_168)
                        _roots.operands[-1].append(value_169)
                        value_170 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143(state, value_169)
                        value_171 = _Cell(value_170)
                        _roots.operands[-1].append(value_171)
                        value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_171)
                        _roots.operands[-1].append(value_172)
                        _roots.operands[0].append(value_172)
                        return value_172
                else:
                    pass
            with _roots.heap.statement_context:
                value_173 = local_t2p_l14182_52da97f325_0.get()
                value_174 = value_173 == "isAbsolute"
                if value_174:
                    with _roots.heap.statement_context:
                        value_175 = local_t2p_l14195_1cf4fcd1a7_150
                        value_176 = _Cell(value_175)
                        _roots.operands[-1].append(value_176)
                        value_177 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixIsAbsolute_133_cf55f9e88d(state, value_176)
                        value_178 = _Cell(value_177)
                        _roots.operands[-1].append(value_178)
                        value_179 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_178)
                        _roots.operands[-1].append(value_179)
                        _roots.operands[0].append(value_179)
                        return value_179
                else:
                    pass
            with _roots.heap.statement_context:
                value_180 = local_t2p_l14182_52da97f325_0.get()
                value_181 = "t2p: Node POSIX path operation needs its source runtime: " + value_180
                value_182 = _Cell(value_181)
                _roots.operands[-1].append(value_182)
                value_183 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_182)
                _roots.operands[-1].append(value_183)
                _roots.operands[0].append(value_183)
                return value_183
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_path_ts_jsNodePathBinding_21_4aeed7d893 = False
def fn_t2p_rt_node_path_ts_jsNodePathBinding_21_4aeed7d893(state, local_t2p_l14196_fab498dc82_0, local_t2p_l14197_c723b88eb6_1):
    "Generated function: fn_t2p_rt_node_path_ts_jsNodePathBinding_21_4aeed7d893"
    global _linked_fn_t2p_rt_node_path_ts_jsNodePathBinding_21_4aeed7d893, unit_4064865d87da, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_path_ts_jsNodePathBinding_21_4aeed7d893:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_metadata_c42f35b660 as unit_4064865d87da
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_path_ts_jsNodePathBinding_21_4aeed7d893 = True
    with state._heap.frame(state, (local_t2p_l14196_fab498dc82_0, local_t2p_l14197_c723b88eb6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14197_c723b88eb6_1.get()
                value_4 = _roots.keep(not (value_3))
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                        local_t2p_l14198_939df351e3_5 = value_5
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l14198_939df351e3_5
                        value_8 = value_7 != "macos"
                        value_9 = value_8
                        if value_8:
                            value_10 = local_t2p_l14198_939df351e3_5
                            value_11 = value_10 != "linux"
                            value_9 = value_11
                        if value_9:
                            with _roots.heap.statement_context:
                                value_12 = _Cell("t2p: default node:path requires its non-POSIX platform profile")
                                _roots.operands[-1].append(value_12)
                                value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                                _roots.operands[-1].append(value_13)
                                _roots.operands[0].append(value_13)
                                return value_13
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14196_fab498dc82_0.get()
                value_15 = value_14 == "sep"
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("/")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l14196_fab498dc82_0.get()
                value_19 = value_18 == "delimiter"
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = _Cell(":")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_20)
                        _roots.operands[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14199_4cac26862d_21 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l14199_4cac26862d_21
                            value_24 = state.global_t2p_rt_node_path_ts_values_528____6ef50e0d78.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_23 < value_28
                            value_30 = value_29
                        finally:
                            _roots.heap.poll()
                        if not value_30:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_31 = state.global_t2p_rt_node_path_ts_values_528____6ef50e0d78.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l14199_4cac26862d_21
                                value_34 = _roots.keep(value_33)
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                value_39 = local_t2p_l14196_fab498dc82_0.get()
                                value_40 = value_38 == value_39
                                if value_40:
                                    try:
                                        value_41 = state.global_t2p_rt_node_path_ts_values_528____6ef50e0d78.get()
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        value_43 = local_t2p_l14199_4cac26862d_21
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
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                        _roots.operands[0].append(value_49)
                                        return value_49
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
                                value_50 = local_t2p_l14199_4cac26862d_21
                                value_51 = value_50 + 1.0
                                local_t2p_l14199_4cac26862d_21 = value_51
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14200_464ce5572b_51 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_53 = local_t2p_l14200_464ce5572b_51
                            value_54 = state.global_t2p_rt_node_path_metadata_ts_nodePathMet_a4766a2a16.get()
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            value_56 = len(value_55.cells)
                            value_57 = int(value_56) & ((1 << 64) - 1)
                            value_58 = float(value_57)
                            value_59 = value_53 < value_58
                            value_60 = value_59
                        finally:
                            _roots.heap.poll()
                        if not value_60:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_61 = state.global_t2p_rt_node_path_metadata_ts_nodePathMet_a4766a2a16.get()
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    value_63 = local_t2p_l14200_464ce5572b_51
                                    value_64 = value_63
                                    if math.isnan(value_64):
                                        value_64 = 0
                                    elif math.isinf(value_64):
                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                    else:
                                        value_64 = int(value_64)
                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                    if value_65 < 0 or value_65 >= len(value_62.cells):
                                        raise PortableFault(1, None)
                                    value_66 = value_62.cells[value_65].get()
                                    local_t2p_l14201_62e90d41b1_66 = _roots.bind(_Cell(value_66))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_68 = local_t2p_l14201_62e90d41b1_66.get()
                                    _roots.operands[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                                    value_71 = local_t2p_l14196_fab498dc82_0.get()
                                    value_72 = value_70 != value_71
                                    if value_72:
                                        def value_73():
                                            nonlocal local_t2p_l14200_464ce5572b_51
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_73()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_74 = local_t2p_l14201_62e90d41b1_66.get()
                                    _roots.operands[-1].append(value_74)
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    _roots.operands[-1].append(value_75)
                                    value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                                    value_77 = _Cell(value_76)
                                    _roots.operands[-1].append(value_77)
                                    value_78 = local_t2p_l14201_62e90d41b1_66.get()
                                    _roots.operands[-1].append(value_78)
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    _roots.operands[-1].append(value_79)
                                    value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                                    value_81 = _Cell(value_80)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = local_t2p_l14201_62e90d41b1_66.get()
                                    _roots.operands[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _roots.operands[-1].append(value_83)
                                    value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = local_t2p_l14201_62e90d41b1_66.get()
                                    _roots.operands[-1].append(value_86)
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _roots.operands[-1].append(value_87)
                                    value_88 = (value_87._fields[4].get() if value_87._addressed & (1 << 4) else value_87._fields[4])
                                    value_89 = _Cell(value_88)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(True)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = local_t2p_l14196_fab498dc82_0.get()
                                    value_92 = _Cell(value_91)
                                    _roots.operands[-1].append(value_92)
                                    def value_93(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_t2p_rt_node_path_ts_t2p_static_fn_2751___50400b8fd2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_94 = capture0.get()
                                            value_95 = _Cell(value_94)
                                            return value_93(value_95)
                                        return _Function(fn_t2p_rt_node_path_ts_t2p_static_fn_2751___50400b8fd2, invoke, clone, state._function_code(fn_t2p_rt_node_path_ts_t2p_static_fn_2751___50400b8fd2), (state, capture0,))
                                    value_96 = _roots.keep(value_93(value_92))
                                    value_97 = _Cell(value_96)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_77, value_81, value_85, value_89, value_90, value_97)
                                    _roots.operands[-1].append(value_98)
                                    local_t2p_l14202_f639a8149e_98 = _roots.bind(_Cell(value_98))
                                with _roots.heap.statement_context:
                                    value_100 = local_t2p_l14202_f639a8149e_98.get()
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _storage._read_tag_37f69ecb266d05(value_100, _roots.operands[-1])
                                    value_102 = value_101 == 6
                                    if value_102:
                                        def value_103():
                                            nonlocal local_t2p_l14200_464ce5572b_51
                                            try:
                                                value_104 = None
                                                try:
                                                    value_106 = local_t2p_l14202_f639a8149e_98.get()
                                                    if value_106.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_107 = value_106._read(0)
                                                    if value_107 is None:
                                                        raise PortableFault(1, None)
                                                    value_108 = value_107.get()
                                                    value_105 = value_108
                                                except PortableFault as value_109:
                                                    value_104 = value_109
                                                    value_105 = None
                                                value_110 = local_t2p_l14196_fab498dc82_0.get()
                                                value_111 = "node:path." + value_110
                                                value_112 = value_111 + " requires its original nonconstructor diagnostic"
                                                if value_104 is not None:
                                                    raise value_104
                                                value_105._cell(2).value = value_112
                                            finally:
                                                _roots.heap.poll()
                                        value_103()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_113 = state.global_t2p_rt_node_path_ts_values_528____6ef50e0d78.get()
                                    _roots.operands[-1].append(value_113)
                                    if value_113 is None:
                                        raise PortableFault(1, None)
                                    value_114 = value_113.get()
                                    _roots.operands[-1].append(value_114)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_115 = local_t2p_l14196_fab498dc82_0.get()
                                            value_116 = local_t2p_l14202_f639a8149e_98.get()
                                            value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                                            value_118 = Type_t2p_rt_node_path_ts_PathBinding_482____ed14415b2b(value_115, value_117)
                                            local_t2p_l14203_5f8b79741b_118 = _roots.bind(_Cell(value_118))
                                        finally:
                                            _roots.heap.poll()
                                        value_120 = _roots.keep(local_t2p_l14203_5f8b79741b_118)
                                        value_121 = _roots.keep(value_120)
                                    value_122 = _roots.keep(value_114.capacity)
                                    try:
                                        value_114.cells.append(_Cell(value_121))
                                        value_123 = _roots.keep(len(value_114.cells))
                                        value_114.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                                        if value_114.capacity != value_122:
                                            value_114.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                try:
                                    value_124 = local_t2p_l14202_f639a8149e_98.get()
                                    value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                    _roots.operands[0].append(value_125)
                                    return value_125
                                finally:
                                    _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_126 = local_t2p_l14200_464ce5572b_51
                                value_127 = value_126 + 1.0
                                local_t2p_l14200_464ce5572b_51 = value_127
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_128 = local_t2p_l14196_fab498dc82_0.get()
                value_129 = "t2p: missing native Node path callable metadata: " + value_128
                value_130 = _Cell(value_129)
                _roots.operands[-1].append(value_130)
                value_131 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_130)
                _roots.operands[-1].append(value_131)
                _roots.operands[0].append(value_131)
                return value_131
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_path_ts_t2p_static_fn_2751___50400b8fd2(state, local_t2p_l14204_509f23c537_0, local_t2p_l14205_a76b48ba7a_1, local_t2p_l14206_ffaad01709_2, local_t2p_l14207_fb5fed17e1_3, local_t2p_l14208_931b8812ba_4):
    "Generated function: fn_t2p_rt_node_path_ts_t2p_static_fn_2751___50400b8fd2"
    with state._heap.frame(state, (local_t2p_l14204_509f23c537_0, local_t2p_l14205_a76b48ba7a_1, local_t2p_l14206_ffaad01709_2, local_t2p_l14207_fb5fed17e1_3, local_t2p_l14208_931b8812ba_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l14204_509f23c537_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14208_931b8812ba_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_path_ts_values_528___initial_d70ee95b95(state):
    "Generated function: fn_t2p_rt_node_path_ts_values_528___initial_d70ee95b95"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45864_c04d23f83b_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45864_c04d23f83b_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_path_ts_t2p_u7432705f72745f6_b5dd755da3(state):
    "Generated function: fn_t2p_rt_node_path_ts_t2p_u7432705f72745f6_b5dd755da3"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_path_ts_values_528___initial_d70ee95b95(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
