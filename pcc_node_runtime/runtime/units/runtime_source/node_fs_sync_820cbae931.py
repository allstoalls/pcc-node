# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_fs_sync_ts_Descriptor_2500___199c37699f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356636363733356637333739366536333566373437335f73343436353733363337323639373037343666373235663332333533303330"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_fd_8bd574fdb0(self):
        return self._cell(0)

    @property
    def _slot_file_3b9c358f36(self):
        return self._cell(1)

class Type_t2p_rt_node_fs_sync_ts_ObservedValue_200_8e18e0b39b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356636363733356637333739366536333566373437335f733466363237333635373237363635363435363631366337353635356633323330333033343337"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_electron_88b1deea6a(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

_linked_fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397 = False
def fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state) -> None:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397"
    global _linked_fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397, unit_73e301235121, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                value_2 = value_1 != "macos"
                if value_2:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("t2p: Node filesystem error provider is not qualified on this platform")
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                        _roots.operands[-1].append(value_4)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c = False
def fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, local_t2p_l15142_2a4acebbbe_0, local_t2p_l15143_d4fe8a00c1_1, local_t2p_l15144_a2597c401a_2, local_t2p_l15145_71612a2ae9_3):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c"
    global _linked_fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c, unit_17d8b380b5d6, unit_4140921543a1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        _linked_fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c = True
    with state._heap.frame(state, (local_t2p_l15142_2a4acebbbe_0, local_t2p_l15143_d4fe8a00c1_1, local_t2p_l15144_a2597c401a_2, local_t2p_l15145_71612a2ae9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15142_2a4acebbbe_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l15144_a2597c401a_2.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l15143_d4fe8a00c1_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15145_71612a2ae9_3.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, value_6, value_8, value_10, value_12, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_allocate_2912____ea3d5409f8(state, local_t2p_l15146_4a26dd5247_0) -> float:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_allocate_2912____ea3d5409f8"
    with state._heap.frame(state, (local_t2p_l15146_4a26dd5247_0,)) as _roots:
        try:
            try:
                local_t2p_l15147_cbf0ef2e00_1 = 3.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = True
                        finally:
                            _roots.heap.poll()
                        if not value_3:
                            break
                        try:
                            try:
                                local_t2p_l15148_60fc4b5480_3 = False
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l15149_7d60747189_4 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_6 = local_t2p_l15149_7d60747189_4
                                            value_7 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                            if value_7 is None:
                                                raise PortableFault(1, None)
                                            value_8 = value_7.get()
                                            value_9 = len(value_8.cells)
                                            value_10 = int(value_9) & ((1 << 64) - 1)
                                            value_11 = float(value_10)
                                            value_12 = value_6 < value_11
                                            value_13 = value_12
                                        finally:
                                            _roots.heap.poll()
                                        if not value_13:
                                            break
                                        try:
                                            def value_14():
                                                nonlocal local_t2p_l15147_cbf0ef2e00_1, local_t2p_l15148_60fc4b5480_3, local_t2p_l15149_7d60747189_4
                                                with _roots.heap.statement_context:
                                                    value_15 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                                    _roots.operands[-1].append(value_15)
                                                    if value_15 is None:
                                                        raise PortableFault(1, None)
                                                    value_16 = value_15.get()
                                                    _roots.operands[-1].append(value_16)
                                                    value_17 = local_t2p_l15149_7d60747189_4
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
                                                    value_23 = local_t2p_l15147_cbf0ef2e00_1
                                                    value_24 = value_22 == value_23
                                                    if value_24:
                                                        try:
                                                            local_t2p_l15148_60fc4b5480_3 = True
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                            value_14()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_25():
                                                nonlocal local_t2p_l15147_cbf0ef2e00_1, local_t2p_l15148_60fc4b5480_3, local_t2p_l15149_7d60747189_4
                                                try:
                                                    value_26 = local_t2p_l15149_7d60747189_4
                                                    value_27 = value_26 + 1.0
                                                    local_t2p_l15149_7d60747189_4 = value_27
                                                finally:
                                                    _roots.heap.poll()
                                            value_25()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_28 = local_t2p_l15148_60fc4b5480_3
                                value_29 = _roots.keep(not (value_28))
                                if value_29:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
                            try:
                                value_30 = local_t2p_l15147_cbf0ef2e00_1
                                value_31 = value_30 + 1.0
                                local_t2p_l15147_cbf0ef2e00_1 = value_31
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
                value_32 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                with _roots.heap.scope_context:
                    try:
                        value_34 = local_t2p_l15147_cbf0ef2e00_1
                        value_35 = local_t2p_l15146_4a26dd5247_0.get()
                        value_36 = Type_t2p_rt_node_fs_sync_ts_Descriptor_2500___199c37699f(value_34, value_35)
                        local_t2p_l15150_48d0a01004_36 = _roots.bind(_Cell(value_36))
                    finally:
                        _roots.heap.poll()
                    value_38 = _roots.keep(local_t2p_l15150_48d0a01004_36)
                    value_39 = _roots.keep(value_38)
                value_40 = _roots.keep(value_33.capacity)
                try:
                    value_33.cells.append(_Cell(value_39))
                    value_41 = _roots.keep(len(value_33.cells))
                    value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                    if value_33.capacity != value_40:
                        value_33.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_42 = local_t2p_l15147_cbf0ef2e00_1
                return value_42
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_nodeOpenSyncCall__f3eb8bf632 = False
def fn_t2p_rt_node_fs_sync_ts_nodeOpenSyncCall__f3eb8bf632(state, local_t2p_l15151_fbea70fe11_0, local_t2p_l15152_4f373c7bb8_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_nodeOpenSyncCall__f3eb8bf632"
    global _linked_fn_t2p_rt_node_fs_sync_ts_nodeOpenSyncCall__f3eb8bf632, unit_17d8b380b5d6, unit_232313f05355, unit_74a4c8d757c9, unit_767dd32693a4, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_fs_sync_ts_nodeOpenSyncCall__f3eb8bf632:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_fs_sync_ts_nodeOpenSyncCall__f3eb8bf632 = True
    with state._heap.frame(state, (local_t2p_l15151_fbea70fe11_0, local_t2p_l15152_4f373c7bb8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15152_4f373c7bb8_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_7)
                local_t2p_l15153_57642ce418_8 = value_8
            with _roots.heap.statement_context:
                value_10 = local_t2p_l15152_4f373c7bb8_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(1.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_exclusiveFlags_b158355569(state, value_14)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l15152_4f373c7bb8_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(2.0)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(438.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358(state, value_20, value_21)
                local_t2p_l15154_1854101ff3_22 = value_22
            with _roots.heap.statement_context:
                value_24 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                value_25 = local_t2p_l15153_57642ce418_8
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l15154_1854101ff3_22
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_08e27aca0b(state, value_26, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l15155_6abfbc90fb_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l15155_6abfbc90fb_29.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                value_34 = value_33 != ""
                if value_34:
                    with _roots.heap.statement_context:
                        value_35 = local_t2p_l15155_6abfbc90fb_29.get()
                        _roots.operands[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell("open")
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l15153_57642ce418_8
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(True)
                        _roots.operands[-1].append(value_42)
                        value_43 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_38, value_39, value_41, value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_44)
                        _roots.operands[-1].append(value_45)
                        _roots.operands[0].append(value_45)
                        return value_45
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_46 = local_t2p_l15155_6abfbc90fb_29.get()
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        value_48 = (value_47._fields[9].get() if value_47._addressed & (1 << 9) else value_47._fields[9])
                        value_49 = local_t2p_l15155_6abfbc90fb_29.get()
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        value_51 = (value_50._fields[10].get() if value_50._addressed & (1 << 10) else value_50._fields[10])
                        value_52 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_48, value_51)
                        local_t2p_l15156_0cecb63993_52 = _roots.bind(_Cell(value_52))
                    finally:
                        _roots.heap.poll()
                    value_54 = _roots.keep(local_t2p_l15156_0cecb63993_52)
                    value_55 = _roots.keep(value_54)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = fn_t2p_rt_node_fs_sync_ts_allocate_2912____ea3d5409f8(state, value_56)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_58)
                _roots.operands[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb = False
def fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb(state, local_t2p_l15157_07e2952de0_0) -> float:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb"
    global _linked_fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb, unit_4d89f1d7a209, unit_74a4c8d757c9, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb = True
    with state._heap.frame(state, (local_t2p_l15157_07e2952de0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15157_07e2952de0_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 3
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_7)
                        value_8 = local_t2p_l15157_07e2952de0_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_10)
                        value_12 = "The \"fd\" argument must be of type number. Received " + value_11
                        value_13 = value_12 + ""
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, value_6, value_7, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_16)
                        _roots.operands[-1].append(value_17)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_18 = local_t2p_l15157_07e2952de0_0.get()
                if value_18.tag != 3:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                local_t2p_l15158_90bf9f06f1_19 = value_19
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_21 = local_t2p_l15158_90bf9f06f1_19
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_integral_1495__f3e6553839(state, value_22)
                value_24 = _roots.keep(not (value_23))
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l15157_07e2952de0_0.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_30)
                        value_32 = "The value of \"fd\" is out of range. It must be an integer. Received " + value_31
                        value_33 = value_32 + ""
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, value_26, value_27, value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_36)
                        _roots.operands[-1].append(value_37)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l15158_90bf9f06f1_19
                value_39 = value_38 < 0.0
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l15158_90bf9f06f1_19
                    value_42 = value_41 > 2147483647.0
                    value_40 = value_42
                if value_40:
                    with _roots.heap.statement_context:
                        value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_45)
                        value_46 = local_t2p_l15157_07e2952de0_0.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_48)
                        value_50 = "The value of \"fd\" is out of range. It must be >= 0 && <= 2147483647. Received " + value_49
                        value_51 = value_50 + ""
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, value_44, value_45, value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_54)
                        _roots.operands[-1].append(value_55)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_56 = local_t2p_l15158_90bf9f06f1_19
                return value_56
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_nodeCloseSyncCall_72534a7e75 = False
def fn_t2p_rt_node_fs_sync_ts_nodeCloseSyncCall_72534a7e75(state, local_t2p_l15159_891c0f2fd2_0, local_t2p_l15160_83b3c354fe_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_nodeCloseSyncCall_72534a7e75"
    global _linked_fn_t2p_rt_node_fs_sync_ts_nodeCloseSyncCall_72534a7e75, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_fs_sync_ts_nodeCloseSyncCall_72534a7e75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_fs_sync_ts_nodeCloseSyncCall_72534a7e75 = True
    with state._heap.frame(state, (local_t2p_l15159_891c0f2fd2_0, local_t2p_l15160_83b3c354fe_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15160_83b3c354fe_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb(state, value_7)
                local_t2p_l15161_033aedd7a7_8 = value_8
            try:
                value_10 = -(1.0)
                local_t2p_l15162_40ab18fe7d_10 = value_10
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15163_e5a7247a8d_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l15163_e5a7247a8d_11
                            value_14 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            _roots.heap.poll()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_21 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l15163_e5a7247a8d_11
                                value_24 = _roots.keep(value_23)
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_22.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_22.cells[value_25].get()
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                value_29 = local_t2p_l15161_033aedd7a7_8
                                value_30 = value_28 == value_29
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l15163_e5a7247a8d_11
                                        local_t2p_l15162_40ab18fe7d_10 = value_31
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
                                value_32 = local_t2p_l15163_e5a7247a8d_11
                                value_33 = value_32 + 1.0
                                local_t2p_l15163_e5a7247a8d_11 = value_33
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_34 = local_t2p_l15162_40ab18fe7d_10
                value_35 = value_34 < 0.0
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l15161_033aedd7a7_8
                        value_37 = value_36 < 3.0
                        if value_37:
                            with _roots.heap.statement_context:
                                value_38 = _Cell("t2p: closing a standard stream descriptor requires its native process stream protocol")
                                _roots.operands[-1].append(value_38)
                                value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                                _roots.operands[-1].append(value_39)
                                _roots.operands[0].append(value_39)
                                return value_39
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_40 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
                    with _roots.heap.statement_context:
                        value_41 = _Cell("EBADF")
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell("close")
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell("")
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(False)
                        _roots.operands[-1].append(value_44)
                        value_45 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_41, value_42, value_43, value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_46)
                        _roots.operands[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
                else:
                    pass
            try:
                value_48 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = local_t2p_l15162_40ab18fe7d_10
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 64) - 1)
                if value_52 < 0 or value_52 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_53 = value_49.cells[value_52].get()
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                local_t2p_l15164_50527741b8_55 = _roots.bind(_Cell(value_55))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_57 = _Vector([], 0)
                        local_t2p_l15165_510be89f78_57 = _roots.bind(_Cell(value_57))
                    finally:
                        _roots.heap.poll()
                    value_59 = _roots.keep(local_t2p_l15165_510be89f78_57)
                    value_60 = _roots.keep(value_59)
                local_t2p_l15166_c07e0cdaf0_60 = _roots.bind(_Cell(value_60))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15167_80e77a1a67_61 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_63 = local_t2p_l15167_80e77a1a67_61
                            value_64 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            value_66 = len(value_65.cells)
                            value_67 = int(value_66) & ((1 << 64) - 1)
                            value_68 = float(value_67)
                            value_69 = value_63 < value_68
                            value_70 = value_69
                        finally:
                            _roots.heap.poll()
                        if not value_70:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_71 = local_t2p_l15167_80e77a1a67_61
                                value_72 = local_t2p_l15162_40ab18fe7d_10
                                value_73 = value_71 != value_72
                                if value_73:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l15166_c07e0cdaf0_60.get()
                                        _roots.operands[-1].append(value_74)
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _roots.operands[-1].append(value_75)
                                        value_76 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                        _roots.operands[-1].append(value_76)
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        _roots.operands[-1].append(value_77)
                                        value_78 = local_t2p_l15167_80e77a1a67_61
                                        value_79 = _roots.keep(value_78)
                                        if math.isnan(value_79):
                                            value_79 = 0
                                        elif math.isinf(value_79):
                                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                        else:
                                            value_79 = int(value_79)
                                        value_80 = int(value_79) & ((1 << 64) - 1)
                                        if value_80 < 0 or value_80 >= len(value_77.cells):
                                            raise PortableFault(1, None)
                                        value_81 = value_77.cells[value_80].get()
                                        _roots.operands[-1].append(value_81)
                                        value_82 = _roots.keep(value_75.capacity)
                                        try:
                                            value_75.cells.append(_Cell(value_81))
                                            value_83 = _roots.keep(len(value_75.cells))
                                            value_75.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                                            if value_75.capacity != value_82:
                                                value_75.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_84 = local_t2p_l15167_80e77a1a67_61
                                value_85 = value_84 + 1.0
                                local_t2p_l15167_80e77a1a67_61 = value_85
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_86 = local_t2p_l15166_c07e0cdaf0_60.get()
                state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.value = value_86
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_87 = local_t2p_l15164_50527741b8_55.get()
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_b0d766b7db(state, value_88)
                _roots.operands[-1].append(value_89)
                local_t2p_l15168_0eb448da89_89 = _roots.bind(_Cell(value_89))
            with _roots.heap.statement_context:
                value_91 = local_t2p_l15168_0eb448da89_89.get()
                _roots.operands[-1].append(value_91)
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91.get()
                _roots.operands[-1].append(value_92)
                value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                value_94 = value_93 != ""
                if value_94:
                    with _roots.heap.statement_context:
                        value_95 = local_t2p_l15168_0eb448da89_89.get()
                        _roots.operands[-1].append(value_95)
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        _roots.operands[-1].append(value_96)
                        value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                        value_98 = _Cell(value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = _Cell("close")
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell("")
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(False)
                        _roots.operands[-1].append(value_101)
                        value_102 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_98, value_99, value_100, value_101)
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
                value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_105)
                _roots.operands[0].append(value_105)
                return value_105
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_retryable_5222____7479f4b1fb(state, local_t2p_l15169_f340632602_0) -> bool:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_retryable_5222____7479f4b1fb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l15169_f340632602_0.get()
            value_3 = value_2 == "EBUSY"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l15169_f340632602_0.get()
                value_6 = value_5 == "EMFILE"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l15169_f340632602_0.get()
                value_9 = value_8 == "ENFILE"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l15169_f340632602_0.get()
                value_12 = value_11 == "ENOTEMPTY"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l15169_f340632602_0.get()
                value_15 = value_14 == "EPERM"
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l15169_f340632602_0, _leaf_result))

def fn_t2p_rt_node_fs_sync_ts_notEmpty_5356____5c3279519a(state, local_t2p_l15170_bc4dda2350_0) -> bool:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_notEmpty_5356____5c3279519a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l15170_bc4dda2350_0.get()
            value_3 = value_2 == "ENOTEMPTY"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l15170_bc4dda2350_0.get()
                value_6 = value_5 == "EEXIST"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l15170_bc4dda2350_0.get()
                value_9 = value_8 == "EPERM"
                value_7 = value_9
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l15170_bc4dda2350_0, _leaf_result))

_linked_fn_t2p_rt_node_fs_sync_ts_removeDirectory_5_5751196300 = False
def fn_t2p_rt_node_fs_sync_ts_removeDirectory_5_5751196300(state, local_t2p_l15171_cf82a30ae7_0, local_t2p_l15172_d5e69c3c85_1, local_t2p_l15173_ab8a0bd2ee_2, local_t2p_l15174_1527154553_3) -> None:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_removeDirectory_5_5751196300"
    global _linked_fn_t2p_rt_node_fs_sync_ts_removeDirectory_5_5751196300, unit_73e301235121, unit_767dd32693a4, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_fs_sync_ts_removeDirectory_5_5751196300:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_fs_sync_ts_removeDirectory_5_5751196300 = True
    with state._heap.frame(state, (local_t2p_l15171_cf82a30ae7_0, local_t2p_l15172_d5e69c3c85_1, local_t2p_l15173_ab8a0bd2ee_2, local_t2p_l15174_1527154553_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15171_cf82a30ae7_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_d91696d6e9(state, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l15175_eea1fae662_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l15175_eea1fae662_7.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                value_12 = value_11 == ""
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l15175_eea1fae662_7.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    value_17 = value_16 == "ENOENT"
                    value_13 = value_17
                if value_13:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l15175_eea1fae662_7.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = fn_t2p_rt_node_fs_sync_ts_notEmpty_5356____5c3279519a(state, value_21)
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("t2p: rmSync directory traversal requires the original readdir protocol")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                        _roots.operands[-1].append(value_24)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l15173_ab8a0bd2ee_2.get()
                value_26 = value_25 != ""
                if value_26:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l15173_ab8a0bd2ee_2.get()
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l15174_1527154553_3.get()
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l15171_cf82a30ae7_0.get()
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(True)
                        _roots.operands[-1].append(value_33)
                        value_34 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_28, value_30, value_32, value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_35)
                        _roots.operands[-1].append(value_36)
                else:
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l15175_eea1fae662_7.get()
                        _roots.operands[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell("rmdir")
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l15171_cf82a30ae7_0.get()
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(True)
                        _roots.operands[-1].append(value_44)
                        value_45 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_40, value_41, value_43, value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_46)
                        _roots.operands[-1].append(value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_rimraf_6231____0fc0ade57f = False
def fn_t2p_rt_node_fs_sync_ts_rimraf_6231____0fc0ade57f(state, local_t2p_l15176_a7ba61d596_0, local_t2p_l15177_234c035ecb_1) -> None:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_rimraf_6231____0fc0ade57f"
    global _linked_fn_t2p_rt_node_fs_sync_ts_rimraf_6231____0fc0ade57f, unit_73e301235121, unit_767dd32693a4, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_fs_sync_ts_rimraf_6231____0fc0ade57f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_fs_sync_ts_rimraf_6231____0fc0ade57f = True
    with state._heap.frame(state, (local_t2p_l15176_a7ba61d596_0, local_t2p_l15177_234c035ecb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15176_a7ba61d596_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_551e9b08bb(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l15178_54c5489415_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15178_54c5489415_5.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 == "ENOENT"
                if value_10:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l15178_54c5489415_5.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_13 == ""
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l15178_54c5489415_5.get()
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                    value_19 = value_18 == 1.0
                    value_15 = value_19
                if value_15:
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l15176_a7ba61d596_0.get()
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l15177_234c035ecb_1.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("")
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("")
                        _roots.operands[-1].append(value_25)
                        value_26 = fn_t2p_rt_node_fs_sync_ts_removeDirectory_5_5751196300(state, value_21, value_23, value_24, value_25)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l15176_a7ba61d596_0.get()
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_87c5b1a95f(state, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l15179_72e7f6f843_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l15179_72e7f6f843_29.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                value_34 = value_33 == ""
                value_35 = value_34
                if not value_34:
                    value_36 = local_t2p_l15179_72e7f6f843_29.get()
                    _roots.operands[-1].append(value_36)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _roots.operands[-1].append(value_37)
                    value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                    value_39 = value_38 == "ENOENT"
                    value_35 = value_39
                if value_35:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l15179_72e7f6f843_29.get()
                _roots.operands[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _roots.operands[-1].append(value_41)
                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = fn_t2p_rt_node_fs_sync_ts_retryable_5222____7479f4b1fb(state, value_43)
                value_45 = value_44
                if value_44:
                    value_46 = local_t2p_l15177_234c035ecb_1.get()
                    _roots.operands[-1].append(value_46)
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _roots.operands[-1].append(value_47)
                    value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                    value_49 = value_48 > 0.0
                    value_45 = value_49
                value_50 = value_45
                if value_45:
                    value_51 = local_t2p_l15177_234c035ecb_1.get()
                    _roots.operands[-1].append(value_51)
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    _roots.operands[-1].append(value_52)
                    value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                    value_54 = value_53 > 0.0
                    value_50 = value_54
                if value_50:
                    with _roots.heap.statement_context:
                        value_55 = _Cell("t2p: rmSync retry delay requires the original synchronous sleep protocol")
                        _roots.operands[-1].append(value_55)
                        value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_55)
                        _roots.operands[-1].append(value_56)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_57 = local_t2p_l15179_72e7f6f843_29.get()
                _roots.operands[-1].append(value_57)
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _roots.operands[-1].append(value_58)
                value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                value_60 = value_59 == "EPERM"
                value_61 = value_60
                if not value_60:
                    value_62 = local_t2p_l15179_72e7f6f843_29.get()
                    _roots.operands[-1].append(value_62)
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    _roots.operands[-1].append(value_63)
                    value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                    value_65 = value_64 == "EISDIR"
                    value_61 = value_65
                if value_61:
                    with _roots.heap.statement_context:
                        value_66 = local_t2p_l15176_a7ba61d596_0.get()
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = local_t2p_l15177_234c035ecb_1.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l15179_72e7f6f843_29.get()
                        _roots.operands[-1].append(value_70)
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell("unlink")
                        _roots.operands[-1].append(value_74)
                        value_75 = fn_t2p_rt_node_fs_sync_ts_removeDirectory_5_5751196300(state, value_67, value_69, value_73, value_74)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l15179_72e7f6f843_29.get()
                _roots.operands[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _roots.operands[-1].append(value_77)
                value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell("unlink")
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l15176_a7ba61d596_0.get()
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(True)
                _roots.operands[-1].append(value_83)
                value_84 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_79, value_80, value_82, value_83)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_85)
                _roots.operands[-1].append(value_86)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_nodeRmSyncCall_70_7babc9845d = False
def fn_t2p_rt_node_fs_sync_ts_nodeRmSyncCall_70_7babc9845d(state, local_t2p_l15180_70db812f5f_0, local_t2p_l15181_d165e1077c_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_nodeRmSyncCall_70_7babc9845d"
    global _linked_fn_t2p_rt_node_fs_sync_ts_nodeRmSyncCall_70_7babc9845d, unit_17d8b380b5d6, unit_38d48aa66776, unit_44b38b5183ab, unit_767dd32693a4, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3
    if not _linked_fn_t2p_rt_node_fs_sync_ts_nodeRmSyncCall_70_7babc9845d:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rm_metadata_d64216be16 as unit_38d48aa66776
        from pcc_node_runtime.runtime.units.runtime_source import node_rm_2e30c2922d as unit_44b38b5183ab
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        _linked_fn_t2p_rt_node_fs_sync_ts_nodeRmSyncCall_70_7babc9845d = True
    with state._heap.frame(state, (local_t2p_l15180_70db812f5f_0, local_t2p_l15181_d165e1077c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15181_d165e1077c_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_7)
                local_t2p_l15182_9869b36610_8 = value_8
            with _roots.heap.statement_context:
                value_10 = local_t2p_l15181_d165e1077c_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(1.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_44b38b5183ab.fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb(state, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l15183_7f00d9c537_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l15183_7f00d9c537_15.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                value_21 = _roots.keep(not (value_20))
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l15183_7f00d9c537_15.get()
                    _roots.operands[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                    value_26 = _roots.keep(not (value_25))
                    value_22 = value_26
                if value_22:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_27 = local_t2p_l15182_9869b36610_8
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_551e9b08bb(state, value_28)
                            _roots.operands[-1].append(value_29)
                            local_t2p_l15184_1d874b11c4_29 = _roots.bind(_Cell(value_29))
                        with _roots.heap.statement_context:
                            value_31 = local_t2p_l15184_1d874b11c4_29.get()
                            _roots.operands[-1].append(value_31)
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                            value_34 = value_33 != ""
                            if value_34:
                                with _roots.heap.statement_context:
                                    value_35 = local_t2p_l15183_7f00d9c537_15.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                                    value_38 = value_37
                                    if value_37:
                                        value_39 = local_t2p_l15184_1d874b11c4_29.get()
                                        _roots.operands[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _roots.operands[-1].append(value_40)
                                        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                        value_42 = value_41 == "ENOENT"
                                        value_38 = value_42
                                    value_43 = _roots.keep(not (value_38))
                                    if value_43:
                                        def value_44():
                                            nonlocal local_t2p_l15182_9869b36610_8
                                            with _roots.heap.statement_context:
                                                value_45 = local_t2p_l15184_1d874b11c4_29.get()
                                                _roots.operands[-1].append(value_45)
                                                if value_45 is None:
                                                    raise PortableFault(1, None)
                                                value_46 = value_45.get()
                                                _roots.operands[-1].append(value_46)
                                                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                                value_48 = _Cell(value_47)
                                                _roots.operands[-1].append(value_48)
                                                value_49 = _Cell("lstat")
                                                _roots.operands[-1].append(value_49)
                                                value_50 = local_t2p_l15182_9869b36610_8
                                                value_51 = _Cell(value_50)
                                                _roots.operands[-1].append(value_51)
                                                value_52 = _Cell(True)
                                                _roots.operands[-1].append(value_52)
                                                value_53 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_48, value_49, value_51, value_52)
                                                _roots.operands[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _roots.operands[-1].append(value_54)
                                                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_54)
                                                _roots.operands[-1].append(value_55)
                                                raise _Return(value_55)
                                        value_44()
                                    else:
                                        pass
                            else:
                                with _roots.heap.statement_context:
                                    value_56 = local_t2p_l15184_1d874b11c4_29.get()
                                    _roots.operands[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                    value_59 = value_58 == 1.0
                                    value_60 = value_59
                                    if value_59:
                                        value_61 = local_t2p_l15183_7f00d9c537_15.get()
                                        _roots.operands[-1].append(value_61)
                                        if value_61 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.get()
                                        _roots.operands[-1].append(value_62)
                                        value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                                        value_64 = _roots.keep(not (value_63))
                                        value_60 = value_64
                                    if value_60:
                                        def value_65():
                                            nonlocal local_t2p_l15182_9869b36610_8
                                            with _roots.heap.statement_context:
                                                value_66 = _Cell("ERR_FS_EISDIR")
                                                _roots.operands[-1].append(value_66)
                                                value_67 = _Cell("Path is a directory")
                                                _roots.operands[-1].append(value_67)
                                                value_68 = _Cell("EISDIR")
                                                _roots.operands[-1].append(value_68)
                                                value_69 = _Cell("is a directory")
                                                _roots.operands[-1].append(value_69)
                                                value_70 = local_t2p_l15182_9869b36610_8
                                                value_71 = _Cell(value_70)
                                                _roots.operands[-1].append(value_71)
                                                value_72 = _Cell("rm")
                                                _roots.operands[-1].append(value_72)
                                                value_73 = state.global_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_4ee3faa869.get()
                                                value_74 = _Cell(value_73)
                                                _roots.operands[-1].append(value_74)
                                                value_75 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6(state, value_66, value_67, value_68, value_69, value_71, value_72, value_74)
                                                _roots.operands[-1].append(value_75)
                                                value_76 = _Cell(value_75)
                                                _roots.operands[-1].append(value_76)
                                                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_76)
                                                _roots.operands[-1].append(value_77)
                                                raise _Return(value_77)
                                        value_65()
                                    else:
                                        pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = local_t2p_l15182_9869b36610_8
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = local_t2p_l15183_7f00d9c537_15.get()
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = fn_t2p_rt_node_fs_sync_ts_rimraf_6231____0fc0ade57f(state, value_79, value_81)
            with _roots.heap.statement_context:
                value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_83)
                _roots.operands[0].append(value_83)
                return value_83
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d = False
def fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d(state, local_t2p_l15185_d8bf1bc18e_0, local_t2p_l15186_a5a57b9e73_1) -> None:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d"
    global _linked_fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d, unit_17d8b380b5d6, unit_73e301235121
    if not _linked_fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d = True
    with state._heap.frame(state, (local_t2p_l15185_d8bf1bc18e_0, local_t2p_l15186_a5a57b9e73_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15185_d8bf1bc18e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l15185_d8bf1bc18e_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 4:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    value_9 = _Cell(value_8)
                    _roots.operands[-1].append(value_9)
                    value_10 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_b48f3fa3fa(state, value_9)
                    value_6 = value_10
                if value_6:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l15186_a5a57b9e73_1.get()
                        value_12 = "t2p: original Electron ASAR " + value_11
                        value_13 = value_12 + " is not admitted"
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                        _roots.operands[-1].append(value_15)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_electronOpenSyncC_09938146be = False
def fn_t2p_rt_node_fs_sync_ts_electronOpenSyncC_09938146be(state, local_t2p_l15187_9988d85a5e_0, local_t2p_l15188_afb8317b6b_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_electronOpenSyncC_09938146be"
    global _linked_fn_t2p_rt_node_fs_sync_ts_electronOpenSyncC_09938146be, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_fs_sync_ts_electronOpenSyncC_09938146be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_fs_sync_ts_electronOpenSyncC_09938146be = True
    with state._heap.frame(state, (local_t2p_l15187_9988d85a5e_0, local_t2p_l15188_afb8317b6b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15188_afb8317b6b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("openSync")
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d(state, value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l15187_9988d85a5e_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15188_afb8317b6b_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_node_fs_sync_ts_nodeOpenSyncCall__f3eb8bf632(state, value_12, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_electronRmSyncCal_4fe111bbcd = False
def fn_t2p_rt_node_fs_sync_ts_electronRmSyncCal_4fe111bbcd(state, local_t2p_l15189_bdc78e1374_0, local_t2p_l15190_cbf7b7ce66_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_electronRmSyncCal_4fe111bbcd"
    global _linked_fn_t2p_rt_node_fs_sync_ts_electronRmSyncCal_4fe111bbcd, unit_17d8b380b5d6, unit_38d48aa66776, unit_44b38b5183ab, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3
    if not _linked_fn_t2p_rt_node_fs_sync_ts_electronRmSyncCal_4fe111bbcd:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rm_metadata_d64216be16 as unit_38d48aa66776
        from pcc_node_runtime.runtime.units.runtime_source import node_rm_2e30c2922d as unit_44b38b5183ab
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        _linked_fn_t2p_rt_node_fs_sync_ts_electronRmSyncCal_4fe111bbcd = True
    with state._heap.frame(state, (local_t2p_l15189_bdc78e1374_0, local_t2p_l15190_cbf7b7ce66_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15190_cbf7b7ce66_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l15191_3e7d3fde76_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15190_cbf7b7ce66_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(1.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_44b38b5183ab.fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb(state, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l15192_7b38694131_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l15192_7b38694131_13.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                value_19 = _roots.keep(not (value_18))
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l15192_7b38694131_13.get()
                    _roots.operands[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    value_24 = _roots.keep(not (value_23))
                    value_20 = value_24
                if value_20:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_25 = local_t2p_l15191_3e7d3fde76_6.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell("lstatSync")
                            _roots.operands[-1].append(value_28)
                            value_29 = fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d(state, value_27, value_28)
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l15191_3e7d3fde76_6.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_32)
                            local_t2p_l15193_6d03d0855f_33 = value_33
                        with _roots.heap.statement_context:
                            value_35 = local_t2p_l15193_6d03d0855f_33
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_551e9b08bb(state, value_36)
                            _roots.operands[-1].append(value_37)
                            local_t2p_l15194_e957087e2f_37 = _roots.bind(_Cell(value_37))
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l15194_e957087e2f_37.get()
                            _roots.operands[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _roots.operands[-1].append(value_40)
                            value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                            value_42 = value_41 != ""
                            if value_42:
                                with _roots.heap.statement_context:
                                    value_43 = local_t2p_l15192_7b38694131_13.get()
                                    _roots.operands[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _roots.operands[-1].append(value_44)
                                    value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                                    value_46 = value_45
                                    if value_45:
                                        value_47 = local_t2p_l15194_e957087e2f_37.get()
                                        _roots.operands[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _roots.operands[-1].append(value_48)
                                        value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                        value_50 = value_49 == "ENOENT"
                                        value_46 = value_50
                                    value_51 = _roots.keep(not (value_46))
                                    if value_51:
                                        def value_52():
                                            nonlocal local_t2p_l15193_6d03d0855f_33
                                            with _roots.heap.statement_context:
                                                value_53 = local_t2p_l15194_e957087e2f_37.get()
                                                _roots.operands[-1].append(value_53)
                                                if value_53 is None:
                                                    raise PortableFault(1, None)
                                                value_54 = value_53.get()
                                                _roots.operands[-1].append(value_54)
                                                value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                                                value_56 = _Cell(value_55)
                                                _roots.operands[-1].append(value_56)
                                                value_57 = _Cell("lstat")
                                                _roots.operands[-1].append(value_57)
                                                value_58 = local_t2p_l15193_6d03d0855f_33
                                                value_59 = _Cell(value_58)
                                                _roots.operands[-1].append(value_59)
                                                value_60 = _Cell(True)
                                                _roots.operands[-1].append(value_60)
                                                value_61 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_56, value_57, value_59, value_60)
                                                _roots.operands[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _roots.operands[-1].append(value_62)
                                                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_62)
                                                _roots.operands[-1].append(value_63)
                                                raise _Return(value_63)
                                        value_52()
                                    else:
                                        pass
                            else:
                                with _roots.heap.statement_context:
                                    value_64 = local_t2p_l15194_e957087e2f_37.get()
                                    _roots.operands[-1].append(value_64)
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                                    value_67 = value_66 == 1.0
                                    value_68 = value_67
                                    if value_67:
                                        value_69 = local_t2p_l15192_7b38694131_13.get()
                                        _roots.operands[-1].append(value_69)
                                        if value_69 is None:
                                            raise PortableFault(1, None)
                                        value_70 = value_69.get()
                                        _roots.operands[-1].append(value_70)
                                        value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                        value_72 = _roots.keep(not (value_71))
                                        value_68 = value_72
                                    if value_68:
                                        def value_73():
                                            nonlocal local_t2p_l15193_6d03d0855f_33
                                            with _roots.heap.statement_context:
                                                value_74 = _Cell("ERR_FS_EISDIR")
                                                _roots.operands[-1].append(value_74)
                                                value_75 = _Cell("Path is a directory")
                                                _roots.operands[-1].append(value_75)
                                                value_76 = _Cell("EISDIR")
                                                _roots.operands[-1].append(value_76)
                                                value_77 = _Cell("is a directory")
                                                _roots.operands[-1].append(value_77)
                                                value_78 = local_t2p_l15193_6d03d0855f_33
                                                value_79 = _Cell(value_78)
                                                _roots.operands[-1].append(value_79)
                                                value_80 = _Cell("rm")
                                                _roots.operands[-1].append(value_80)
                                                value_81 = state.global_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_4ee3faa869.get()
                                                value_82 = _Cell(value_81)
                                                _roots.operands[-1].append(value_82)
                                                value_83 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6(state, value_74, value_75, value_76, value_77, value_79, value_80, value_82)
                                                _roots.operands[-1].append(value_83)
                                                value_84 = _Cell(value_83)
                                                _roots.operands[-1].append(value_84)
                                                value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_84)
                                                _roots.operands[-1].append(value_85)
                                                raise _Return(value_85)
                                        value_73()
                                    else:
                                        pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l15191_3e7d3fde76_6.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_88)
                local_t2p_l15195_7fe35ca3cb_89 = value_89
            with _roots.heap.statement_context:
                value_91 = local_t2p_l15195_7fe35ca3cb_89
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_551e9b08bb(state, value_92)
                _roots.operands[-1].append(value_93)
                local_t2p_l15196_b96754a45d_93 = _roots.bind(_Cell(value_93))
            with _roots.heap.statement_context:
                value_95 = local_t2p_l15196_b96754a45d_93.get()
                _roots.operands[-1].append(value_95)
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _roots.operands[-1].append(value_96)
                value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                value_98 = value_97 == "ENOENT"
                value_99 = value_98
                if not value_98:
                    value_100 = local_t2p_l15196_b96754a45d_93.get()
                    _roots.operands[-1].append(value_100)
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    _roots.operands[-1].append(value_101)
                    value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
                    value_103 = value_102 == "ENOTDIR"
                    value_99 = value_103
                if value_99:
                    with _roots.heap.statement_context:
                        value_104 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_104)
                        _roots.operands[0].append(value_104)
                        return value_104
                else:
                    pass
            with _roots.heap.statement_context:
                value_105 = local_t2p_l15196_b96754a45d_93.get()
                _roots.operands[-1].append(value_105)
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _roots.operands[-1].append(value_106)
                value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                value_108 = value_107 != ""
                if value_108:
                    with _roots.heap.statement_context:
                        value_109 = local_t2p_l15196_b96754a45d_93.get()
                        _roots.operands[-1].append(value_109)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _roots.operands[-1].append(value_110)
                        value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                        value_112 = "t2p: Electron rmSync native failure " + value_111
                        value_113 = value_112 + " requires its std::filesystem error profile"
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_114)
                        _roots.operands[-1].append(value_115)
                        _roots.operands[0].append(value_115)
                        return value_115
                else:
                    pass
            try:
                value_116 = local_t2p_l15196_b96754a45d_93.get()
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                value_118 = (value_117._fields[3].get() if value_117._addressed & (1 << 3) else value_117._fields[3])
                value_119 = value_118 == 1.0
                local_t2p_l15197_0344e466e3_119 = value_119
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_121 = local_t2p_l15197_0344e466e3_119
                if value_121:
                    value_123 = local_t2p_l15195_7fe35ca3cb_89
                    value_124 = _Cell(value_123)
                    _roots.operands[-1].append(value_124)
                    value_125 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_d91696d6e9(state, value_124)
                    _roots.operands[-1].append(value_125)
                    value_122 = value_125
                else:
                    value_126 = local_t2p_l15195_7fe35ca3cb_89
                    value_127 = _Cell(value_126)
                    _roots.operands[-1].append(value_127)
                    value_128 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_87c5b1a95f(state, value_127)
                    _roots.operands[-1].append(value_128)
                    value_122 = value_128
                local_t2p_l15198_853d25440e_128 = _roots.bind(_Cell(value_122))
            with _roots.heap.statement_context:
                value_130 = local_t2p_l15198_853d25440e_128.get()
                _roots.operands[-1].append(value_130)
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130.get()
                _roots.operands[-1].append(value_131)
                value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                value_133 = value_132 == ""
                value_134 = value_133
                if not value_133:
                    value_135 = local_t2p_l15198_853d25440e_128.get()
                    _roots.operands[-1].append(value_135)
                    if value_135 is None:
                        raise PortableFault(1, None)
                    value_136 = value_135.get()
                    _roots.operands[-1].append(value_136)
                    value_137 = (value_136._fields[1].get() if value_136._addressed & (1 << 1) else value_136._fields[1])
                    value_138 = value_137 == "ENOENT"
                    value_134 = value_138
                if value_134:
                    with _roots.heap.statement_context:
                        value_139 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_139)
                        _roots.operands[0].append(value_139)
                        return value_139
                else:
                    pass
            with _roots.heap.statement_context:
                value_140 = local_t2p_l15197_0344e466e3_119
                value_141 = value_140
                if value_140:
                    value_142 = local_t2p_l15198_853d25440e_128.get()
                    _roots.operands[-1].append(value_142)
                    if value_142 is None:
                        raise PortableFault(1, None)
                    value_143 = value_142.get()
                    _roots.operands[-1].append(value_143)
                    value_144 = (value_143._fields[1].get() if value_143._addressed & (1 << 1) else value_143._fields[1])
                    value_145 = value_144 == "ENOTEMPTY"
                    value_146 = value_145
                    if not value_145:
                        value_147 = local_t2p_l15198_853d25440e_128.get()
                        _roots.operands[-1].append(value_147)
                        if value_147 is None:
                            raise PortableFault(1, None)
                        value_148 = value_147.get()
                        _roots.operands[-1].append(value_148)
                        value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                        value_150 = value_149 == "EEXIST"
                        value_146 = value_150
                    value_141 = value_146
                if value_141:
                    with _roots.heap.statement_context:
                        value_151 = _Cell("t2p: Electron rmSync directory traversal requires the original native remove_all protocol")
                        _roots.operands[-1].append(value_151)
                        value_152 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_151)
                        _roots.operands[-1].append(value_152)
                        _roots.operands[0].append(value_152)
                        return value_152
                else:
                    pass
            with _roots.heap.statement_context:
                value_153 = local_t2p_l15198_853d25440e_128.get()
                _roots.operands[-1].append(value_153)
                if value_153 is None:
                    raise PortableFault(1, None)
                value_154 = value_153.get()
                _roots.operands[-1].append(value_154)
                value_155 = (value_154._fields[1].get() if value_154._addressed & (1 << 1) else value_154._fields[1])
                value_156 = "t2p: Electron rmSync native failure " + value_155
                value_157 = value_156 + " requires its std::filesystem error profile"
                value_158 = _Cell(value_157)
                _roots.operands[-1].append(value_158)
                value_159 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_158)
                _roots.operands[-1].append(value_159)
                _roots.operands[0].append(value_159)
                return value_159
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_jsElectronFsSyncB_f5641f3612 = False
def fn_t2p_rt_node_fs_sync_ts_jsElectronFsSyncB_f5641f3612(state, local_t2p_l15199_d6be01c0bf_0):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_jsElectronFsSyncB_f5641f3612"
    global _linked_fn_t2p_rt_node_fs_sync_ts_jsElectronFsSyncB_f5641f3612, unit_4f3e60b91c08, unit_73e301235121, unit_8ab35e16a526, unit_8bbb157562b1, unit_ad166812bac0
    if not _linked_fn_t2p_rt_node_fs_sync_ts_jsElectronFsSyncB_f5641f3612:
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_stats_5a9926b478 as unit_4f3e60b91c08
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_realpath_459e418249 as unit_8ab35e16a526
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_sync_metadata_aab6bb9ff4 as unit_ad166812bac0
        _linked_fn_t2p_rt_node_fs_sync_ts_jsElectronFsSyncB_f5641f3612 = True
    with state._heap.frame(state, (local_t2p_l15199_d6be01c0bf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15199_d6be01c0bf_0.get()
                value_3 = value_2 == "lstatSync"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = _Cell(True)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_4f3e60b91c08.fn_t2p_rt_node_fs_stats_ts_jsNodeLstatBindi_653085aca5(state, value_4)
                        _roots.operands[-1].append(value_5)
                        _roots.operands[0].append(value_5)
                        return value_5
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15199_d6be01c0bf_0.get()
                value_7 = value_6 == "realpathSync"
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell(True)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_8ab35e16a526.fn_t2p_rt_node_realpath_ts_jsNodeRealpathBi_8c3f62292a(state, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l15199_d6be01c0bf_0.get()
                value_11 = value_10 == "existsSync"
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l15199_d6be01c0bf_0.get()
                    value_14 = value_13 == "fsyncSync"
                    value_12 = value_14
                value_15 = value_12
                if not value_12:
                    value_16 = local_t2p_l15199_d6be01c0bf_0.get()
                    value_17 = value_16 == "unlinkSync"
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l15199_d6be01c0bf_0.get()
                    value_20 = value_19 == "mkdirSync"
                    value_18 = value_20
                value_21 = value_18
                if not value_18:
                    value_22 = local_t2p_l15199_d6be01c0bf_0.get()
                    value_23 = value_22 == "writeFileSync"
                    value_21 = value_23
                value_24 = value_21
                if not value_21:
                    value_25 = local_t2p_l15199_d6be01c0bf_0.get()
                    value_26 = value_25 == "writeSync"
                    value_24 = value_26
                value_27 = value_24
                if not value_24:
                    value_28 = local_t2p_l15199_d6be01c0bf_0.get()
                    value_29 = value_28 == "readFileSync"
                    value_27 = value_29
                if value_27:
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l15199_d6be01c0bf_0.get()
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(True)
                        _roots.operands[-1].append(value_32)
                        value_33 = fn_t2p_rt_node_fs_sync_ts_observedBinding_2_527b52af27(state, value_31, value_32)
                        _roots.operands[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l15199_d6be01c0bf_0.get()
                value_35 = value_34 == "appendFileSync"
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = _Cell(True)
                        _roots.operands[-1].append(value_36)
                        value_37 = fn_t2p_rt_node_fs_sync_ts_appendBinding_196_dd98bdb72a(state, value_36)
                        _roots.operands[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l15199_d6be01c0bf_0.get()
                value_39 = value_38 == "openSync"
                if value_39:
                    with _roots.heap.statement_context:
                        value_40 = state.global_t2p_rt_node_fs_sync_ts_electronOpenValue_7eb1913524.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                        value_42 = value_41 == 0
                        if value_42:
                            with _roots.heap.statement_context:
                                value_43 = _Cell("func")
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(0.0)
                                _roots.operands[-1].append(value_44)
                                value_45 = state.global_t2p_rt_node_fs_sync_metadata_ts_electron_ce1edd3e4b.get()
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(True)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(True)
                                _roots.operands[-1].append(value_48)
                                def value_49():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_108_3ee648d6a3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_49()
                                    return _Function(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_108_3ee648d6a3, invoke, clone, state._function_code(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_108_3ee648d6a3), (state, ))
                                value_50 = _roots.keep(value_49())
                                value_51 = _Cell(value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_43, value_44, value_46, value_47, value_48, value_51)
                                _roots.operands[-1].append(value_52)
                                state.global_t2p_rt_node_fs_sync_ts_electronOpenValue_7eb1913524.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_sync_ts_electronOpenValue_7eb1913524.value, value_52)
                        else:
                            pass
                    try:
                        value_53 = state.global_t2p_rt_node_fs_sync_ts_electronOpenValue_7eb1913524.get()
                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                        _roots.operands[0].append(value_54)
                        return value_54
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_55 = local_t2p_l15199_d6be01c0bf_0.get()
                value_56 = value_55 == "closeSync"
                if value_56:
                    with _roots.heap.statement_context:
                        value_57 = local_t2p_l15199_d6be01c0bf_0.get()
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = fn_t2p_rt_node_fs_sync_ts_jsNodeFsSyncBindi_db258e335e(state, value_58)
                        _roots.operands[-1].append(value_59)
                        _roots.operands[0].append(value_59)
                        return value_59
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l15199_d6be01c0bf_0.get()
                value_61 = value_60 == "rmSync"
                if value_61:
                    with _roots.heap.statement_context:
                        value_62 = state.global_t2p_rt_node_fs_sync_ts_electronRmValue_1_eff1563172.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._read_tag_37f69ecb266d05(value_62, _roots.operands[-1])
                        value_64 = value_63 == 0
                        if value_64:
                            with _roots.heap.statement_context:
                                value_65 = _Cell("rmSync")
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(2.0)
                                _roots.operands[-1].append(value_66)
                                value_67 = state.global_t2p_rt_node_fs_sync_metadata_ts_electron_cbc7a6ac4c.get()
                                value_68 = _Cell(value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = _Cell(True)
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell(True)
                                _roots.operands[-1].append(value_70)
                                def value_71():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_112_dc006eb6bb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_71()
                                    return _Function(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_112_dc006eb6bb, invoke, clone, state._function_code(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_112_dc006eb6bb), (state, ))
                                value_72 = _roots.keep(value_71())
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_65, value_66, value_68, value_69, value_70, value_73)
                                _roots.operands[-1].append(value_74)
                                state.global_t2p_rt_node_fs_sync_ts_electronRmValue_1_eff1563172.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_sync_ts_electronRmValue_1_eff1563172.value, value_74)
                        else:
                            pass
                    try:
                        value_75 = state.global_t2p_rt_node_fs_sync_ts_electronRmValue_1_eff1563172.get()
                        value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                        _roots.operands[0].append(value_76)
                        return value_76
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_77 = local_t2p_l15199_d6be01c0bf_0.get()
                value_78 = "t2p: Electron node:fs." + value_77
                value_79 = value_78 + " is not translated yet"
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_80)
                _roots.operands[-1].append(value_81)
                _roots.operands[0].append(value_81)
                return value_81
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_jsNodeFsSyncBindi_db258e335e = False
def fn_t2p_rt_node_fs_sync_ts_jsNodeFsSyncBindi_db258e335e(state, local_t2p_l15200_12840a5f9c_0):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_jsNodeFsSyncBindi_db258e335e"
    global _linked_fn_t2p_rt_node_fs_sync_ts_jsNodeFsSyncBindi_db258e335e, unit_4f3e60b91c08, unit_73e301235121, unit_8ab35e16a526, unit_8bbb157562b1, unit_ad166812bac0
    if not _linked_fn_t2p_rt_node_fs_sync_ts_jsNodeFsSyncBindi_db258e335e:
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_stats_5a9926b478 as unit_4f3e60b91c08
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_realpath_459e418249 as unit_8ab35e16a526
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_sync_metadata_aab6bb9ff4 as unit_ad166812bac0
        _linked_fn_t2p_rt_node_fs_sync_ts_jsNodeFsSyncBindi_db258e335e = True
    with state._heap.frame(state, (local_t2p_l15200_12840a5f9c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15200_12840a5f9c_0.get()
                value_3 = value_2 == "lstatSync"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = _Cell(False)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_4f3e60b91c08.fn_t2p_rt_node_fs_stats_ts_jsNodeLstatBindi_653085aca5(state, value_4)
                        _roots.operands[-1].append(value_5)
                        _roots.operands[0].append(value_5)
                        return value_5
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15200_12840a5f9c_0.get()
                value_7 = value_6 == "realpathSync"
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell(False)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_8ab35e16a526.fn_t2p_rt_node_realpath_ts_jsNodeRealpathBi_8c3f62292a(state, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l15200_12840a5f9c_0.get()
                value_11 = value_10 == "existsSync"
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l15200_12840a5f9c_0.get()
                    value_14 = value_13 == "fsyncSync"
                    value_12 = value_14
                value_15 = value_12
                if not value_12:
                    value_16 = local_t2p_l15200_12840a5f9c_0.get()
                    value_17 = value_16 == "unlinkSync"
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l15200_12840a5f9c_0.get()
                    value_20 = value_19 == "mkdirSync"
                    value_18 = value_20
                value_21 = value_18
                if not value_18:
                    value_22 = local_t2p_l15200_12840a5f9c_0.get()
                    value_23 = value_22 == "writeFileSync"
                    value_21 = value_23
                value_24 = value_21
                if not value_21:
                    value_25 = local_t2p_l15200_12840a5f9c_0.get()
                    value_26 = value_25 == "writeSync"
                    value_24 = value_26
                value_27 = value_24
                if not value_24:
                    value_28 = local_t2p_l15200_12840a5f9c_0.get()
                    value_29 = value_28 == "readFileSync"
                    value_27 = value_29
                if value_27:
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l15200_12840a5f9c_0.get()
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(False)
                        _roots.operands[-1].append(value_32)
                        value_33 = fn_t2p_rt_node_fs_sync_ts_observedBinding_2_527b52af27(state, value_31, value_32)
                        _roots.operands[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l15200_12840a5f9c_0.get()
                value_35 = value_34 == "appendFileSync"
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = _Cell(False)
                        _roots.operands[-1].append(value_36)
                        value_37 = fn_t2p_rt_node_fs_sync_ts_appendBinding_196_dd98bdb72a(state, value_36)
                        _roots.operands[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l15200_12840a5f9c_0.get()
                value_39 = value_38 == "openSync"
                if value_39:
                    with _roots.heap.statement_context:
                        value_40 = state.global_t2p_rt_node_fs_sync_ts_openValue_11460___c9acb86ee2.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                        value_42 = value_41 == 0
                        if value_42:
                            with _roots.heap.statement_context:
                                value_43 = _Cell("openSync")
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(3.0)
                                _roots.operands[-1].append(value_44)
                                value_45 = state.global_t2p_rt_node_fs_sync_metadata_ts_nodeOpen_74664f2039.get()
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(True)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(True)
                                _roots.operands[-1].append(value_48)
                                def value_49():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_121_303b210cdc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_49()
                                    return _Function(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_121_303b210cdc, invoke, clone, state._function_code(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_121_303b210cdc), (state, ))
                                value_50 = _roots.keep(value_49())
                                value_51 = _Cell(value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_43, value_44, value_46, value_47, value_48, value_51)
                                _roots.operands[-1].append(value_52)
                                state.global_t2p_rt_node_fs_sync_ts_openValue_11460___c9acb86ee2.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_sync_ts_openValue_11460___c9acb86ee2.value, value_52)
                        else:
                            pass
                    try:
                        value_53 = state.global_t2p_rt_node_fs_sync_ts_openValue_11460___c9acb86ee2.get()
                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                        _roots.operands[0].append(value_54)
                        return value_54
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_55 = local_t2p_l15200_12840a5f9c_0.get()
                value_56 = value_55 == "closeSync"
                if value_56:
                    with _roots.heap.statement_context:
                        value_57 = state.global_t2p_rt_node_fs_sync_ts_closeValue_11496__3daedec2fc.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _storage._read_tag_37f69ecb266d05(value_57, _roots.operands[-1])
                        value_59 = value_58 == 0
                        if value_59:
                            with _roots.heap.statement_context:
                                value_60 = _Cell("closeSync")
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(1.0)
                                _roots.operands[-1].append(value_61)
                                value_62 = state.global_t2p_rt_node_fs_sync_metadata_ts_nodeClos_2d6cac7c07.get()
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(True)
                                _roots.operands[-1].append(value_64)
                                value_65 = _Cell(True)
                                _roots.operands[-1].append(value_65)
                                def value_66():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_123_24478fefd9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_66()
                                    return _Function(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_123_24478fefd9, invoke, clone, state._function_code(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_123_24478fefd9), (state, ))
                                value_67 = _roots.keep(value_66())
                                value_68 = _Cell(value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_60, value_61, value_63, value_64, value_65, value_68)
                                _roots.operands[-1].append(value_69)
                                state.global_t2p_rt_node_fs_sync_ts_closeValue_11496__3daedec2fc.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_sync_ts_closeValue_11496__3daedec2fc.value, value_69)
                        else:
                            pass
                    try:
                        value_70 = state.global_t2p_rt_node_fs_sync_ts_closeValue_11496__3daedec2fc.get()
                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                        _roots.operands[0].append(value_71)
                        return value_71
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_72 = local_t2p_l15200_12840a5f9c_0.get()
                value_73 = value_72 == "rmSync"
                if value_73:
                    with _roots.heap.statement_context:
                        value_74 = state.global_t2p_rt_node_fs_sync_ts_rmValue_11533____945a578d43.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _storage._read_tag_37f69ecb266d05(value_74, _roots.operands[-1])
                        value_76 = value_75 == 0
                        if value_76:
                            with _roots.heap.statement_context:
                                value_77 = _Cell("rmSync")
                                _roots.operands[-1].append(value_77)
                                value_78 = _Cell(2.0)
                                _roots.operands[-1].append(value_78)
                                value_79 = state.global_t2p_rt_node_fs_sync_metadata_ts_nodeRmSy_cc5c7e6d4f.get()
                                value_80 = _Cell(value_79)
                                _roots.operands[-1].append(value_80)
                                value_81 = _Cell(True)
                                _roots.operands[-1].append(value_81)
                                value_82 = _Cell(True)
                                _roots.operands[-1].append(value_82)
                                def value_83():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_126_2064480d23(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_83()
                                    return _Function(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_126_2064480d23, invoke, clone, state._function_code(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_126_2064480d23), (state, ))
                                value_84 = _roots.keep(value_83())
                                value_85 = _Cell(value_84)
                                _roots.operands[-1].append(value_85)
                                value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_77, value_78, value_80, value_81, value_82, value_85)
                                _roots.operands[-1].append(value_86)
                                state.global_t2p_rt_node_fs_sync_ts_rmValue_11533____945a578d43.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_sync_ts_rmValue_11533____945a578d43.value, value_86)
                        else:
                            pass
                    try:
                        value_87 = state.global_t2p_rt_node_fs_sync_ts_rmValue_11533____945a578d43.get()
                        value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                        _roots.operands[0].append(value_88)
                        return value_88
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_89 = local_t2p_l15200_12840a5f9c_0.get()
                value_90 = "t2p: node:fs." + value_89
                value_91 = value_90 + " is not translated yet"
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_92)
                _roots.operands[-1].append(value_93)
                _roots.operands[0].append(value_93)
                return value_93
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_appendDefaults_12_39dde41786 = False
def fn_t2p_rt_node_fs_sync_ts_appendDefaults_12_39dde41786(state, local_t2p_l15201_4fa9878b51_0):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_appendDefaults_12_39dde41786"
    global _linked_fn_t2p_rt_node_fs_sync_ts_appendDefaults_12_39dde41786, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_fs_sync_ts_appendDefaults_12_39dde41786:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_fs_sync_ts_appendDefaults_12_39dde41786 = True
    with state._heap.frame(state, (local_t2p_l15201_4fa9878b51_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l15202_49bda3113f_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15202_49bda3113f_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: append options storage unavailable")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                        _roots.operands[0].append(value_8)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l15202_49bda3113f_2.get()
                _roots.operands[-1].append(value_9)
                if value_9.tag != 6:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("encoding")
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15201_4fa9878b51_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(True)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(True)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_11, value_12, value_15, value_16, value_17, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l15202_49bda3113f_2.get()
                _roots.operands[-1].append(value_20)
                if value_20.tag != 6:
                    raise PortableFault(1, None)
                value_21 = value_20._read(0)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("mode")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(438.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_22, value_23, value_26, value_27, value_28, value_29)
            with _roots.heap.statement_context:
                value_31 = local_t2p_l15202_49bda3113f_2.get()
                _roots.operands[-1].append(value_31)
                if value_31.tag != 6:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("flag")
                _roots.operands[-1].append(value_34)
                value_35 = _Cell("a")
                _roots.operands[-1].append(value_35)
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(True)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(True)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(True)
                _roots.operands[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_33, value_34, value_37, value_38, value_39, value_40)
            try:
                value_42 = local_t2p_l15202_49bda3113f_2.get()
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_appendOptions_131_5fd96cadc0 = False
def fn_t2p_rt_node_fs_sync_ts_appendOptions_131_5fd96cadc0(state, local_t2p_l15203_47412b394b_0):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_appendOptions_131_5fd96cadc0"
    global _linked_fn_t2p_rt_node_fs_sync_ts_appendOptions_131_5fd96cadc0, unit_73e301235121, unit_74a4c8d757c9, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_fs_sync_ts_appendOptions_131_5fd96cadc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_fs_sync_ts_appendOptions_131_5fd96cadc0 = True
    with state._heap.frame(state, (local_t2p_l15203_47412b394b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15203_47412b394b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l15203_47412b394b_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                value_9 = value_5
                if not value_5:
                    value_10 = local_t2p_l15203_47412b394b_0.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_12)
                    value_9 = value_13
                if value_9:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("utf8")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = fn_t2p_rt_node_fs_sync_ts_appendDefaults_12_39dde41786(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            try:
                value_18 = local_t2p_l15203_47412b394b_0.get()
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                local_t2p_l15204_efecd5192a_19 = _roots.bind(_Cell(value_19))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_21 = local_t2p_l15203_47412b394b_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 == 4
                if value_23:
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l15203_47412b394b_0.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = fn_t2p_rt_node_fs_sync_ts_appendDefaults_12_39dde41786(state, value_26)
                        _roots.operands[-1].append(value_27)
                        local_t2p_l15204_efecd5192a_19.value = _storage._store_37f69ecb266d05(local_t2p_l15204_efecd5192a_19.value, value_27)
                else:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l15203_47412b394b_0.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                        value_30 = value_29 != 6
                        if value_30:
                            with _roots.heap.statement_context:
                                value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell("ERR_INVALID_ARG_TYPE")
                                _roots.operands[-1].append(value_33)
                                value_34 = local_t2p_l15203_47412b394b_0.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_36)
                                value_38 = "The \"options\" argument must be one of type string or object. Received " + value_37
                                value_39 = value_38 + ""
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_32, value_33, value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_42)
                                _roots.operands[-1].append(value_43)
                                _roots.operands[0].append(value_43)
                                return value_43
                        else:
                            pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l15204_efecd5192a_19.get()
                _roots.operands[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell("encoding")
                _roots.operands[-1].append(value_47)
                value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_47)
                _roots.operands[-1].append(value_48)
                local_t2p_l15205_2c95f28a19_48 = _roots.bind(_Cell(value_48))
            with _roots.heap.statement_context:
                value_50 = local_t2p_l15205_2c95f28a19_48.get()
                _roots.operands[-1].append(value_50)
                value_51 = _storage._read_tag_37f69ecb266d05(value_50, _roots.operands[-1])
                value_52 = value_51 == 4
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l15205_2c95f28a19_48.get()
                    _roots.operands[-1].append(value_54)
                    if value_54.tag != 4:
                        raise PortableFault(1, None)
                    value_55 = value_54._read(0)
                    value_56 = value_55 == "buffer"
                    value_53 = value_56
                value_57 = _roots.keep(not (value_53))
                if value_57:
                    with _roots.heap.statement_context:
                        value_58 = local_t2p_l15204_efecd5192a_19.get()
                        _roots.operands[-1].append(value_58)
                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell("encoding")
                        _roots.operands[-1].append(value_61)
                        value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_60, value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_validEncoding__c59df79a2e(state, value_63)
                else:
                    pass
            with _roots.heap.statement_context:
                value_65 = local_t2p_l15204_efecd5192a_19.get()
                _roots.operands[-1].append(value_65)
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell("signal")
                _roots.operands[-1].append(value_68)
                value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_67, value_68)
                _roots.operands[-1].append(value_69)
                value_70 = value_69.tag
                value_71 = value_70 != 0
                if value_71:
                    with _roots.heap.statement_context:
                        value_72 = _Cell("t2p: appendFileSync AbortSignal validation requires its admitted source profile")
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_72)
                        _roots.operands[-1].append(value_73)
                        _roots.operands[0].append(value_73)
                        return value_73
                else:
                    pass
            try:
                value_74 = local_t2p_l15204_efecd5192a_19.get()
                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924 = False
def fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924(state, local_t2p_l15206_be88ececf1_0) -> bool:
    "Generated function: fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924"
    global _linked_fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924, unit_74a4c8d757c9
    if not _linked_fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924:
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        _linked_fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924 = True
    with state._heap.frame(state, (local_t2p_l15206_be88ececf1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15206_be88ececf1_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l15206_be88ececf1_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6.tag != 3:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    value_8 = _Cell(value_7)
                    _roots.operands[-1].append(value_8)
                    value_9 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_integral_1495__f3e6553839(state, value_8)
                    value_5 = value_9
                value_10 = value_5
                if value_5:
                    value_11 = local_t2p_l15206_be88ececf1_0.get()
                    _roots.operands[-1].append(value_11)
                    if value_11.tag != 3:
                        raise PortableFault(1, None)
                    value_12 = value_11._read(0)
                    value_13 = _roots.keep(-(2147483648.0))
                    value_14 = value_12 >= value_13
                    value_10 = value_14
                value_15 = value_10
                if value_10:
                    value_16 = local_t2p_l15206_be88ececf1_0.get()
                    _roots.operands[-1].append(value_16)
                    if value_16.tag != 3:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    value_18 = value_17 <= 2147483647.0
                    value_15 = value_18
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364 = False
def fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364(state, local_t2p_l15207_1b17118df5_0, local_t2p_l15208_b1bc33ca16_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364"
    global _linked_fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364, unit_232313f05355, unit_4140921543a1, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364 = True
    with state._heap.frame(state, (local_t2p_l15207_1b17118df5_0, local_t2p_l15208_b1bc33ca16_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15208_b1bc33ca16_1.get()
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l15207_1b17118df5_0.get()
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("write")
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell("")
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(False)
                        _roots.operands[-1].append(value_8)
                        value_9 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_5, value_6, value_7, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15209_b0b397c1a0_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l15209_b0b397c1a0_9
                            value_12 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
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
                            with _roots.heap.scope_context:
                                try:
                                    value_19 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = local_t2p_l15209_b0b397c1a0_9
                                    value_22 = value_21
                                    if math.isnan(value_22):
                                        value_22 = 0
                                    elif math.isinf(value_22):
                                        value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                    else:
                                        value_22 = int(value_22)
                                    value_23 = int(value_22) & ((1 << 64) - 1)
                                    if value_23 < 0 or value_23 >= len(value_20.cells):
                                        raise PortableFault(1, None)
                                    value_24 = value_20.cells[value_23].get()
                                    local_t2p_l15210_239fe7764d_24 = _roots.bind(_Cell(value_24))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_26 = local_t2p_l15210_239fe7764d_24.get()
                                    _roots.operands[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _roots.operands[-1].append(value_27)
                                    value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                    value_29 = local_t2p_l15207_1b17118df5_0.get()
                                    value_30 = value_28 != value_29
                                    if value_30:
                                        def value_31():
                                            nonlocal local_t2p_l15209_b0b397c1a0_9
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_31()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                                    _roots.operands[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _roots.operands[-1].append(value_33)
                                    value_34 = local_t2p_l15210_239fe7764d_24.get()
                                    _roots.operands[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                    value_37 = "" + value_36
                                    value_38 = value_37 + ": "
                                    value_39 = local_t2p_l15210_239fe7764d_24.get()
                                    _roots.operands[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _roots.operands[-1].append(value_40)
                                    value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                    value_42 = value_38 + value_41
                                    value_43 = value_42 + ", write"
                                    value_44 = _Cell(value_43)
                                    _roots.operands[-1].append(value_44)
                                    value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_33, value_44)
                                    _roots.operands[-1].append(value_45)
                                    local_t2p_l15211_4cfa88fe9e_45 = _roots.bind(_Cell(value_45))
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l15211_4cfa88fe9e_45.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _storage._read_tag_37f69ecb266d05(value_47, _roots.operands[-1])
                                    value_49 = value_48 != 6
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l15209_b0b397c1a0_9
                                            with _roots.heap.statement_context:
                                                value_51 = _Cell("t2p: append write error storage unavailable")
                                                _roots.operands[-1].append(value_51)
                                                value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_51)
                                                _roots.operands[-1].append(value_52)
                                                raise _Return(value_52)
                                        value_50()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_53 = local_t2p_l15211_4cfa88fe9e_45.get()
                                    _roots.operands[-1].append(value_53)
                                    if value_53.tag != 6:
                                        raise PortableFault(1, None)
                                    value_54 = value_53._read(0)
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell("errno")
                                    _roots.operands[-1].append(value_56)
                                    value_57 = local_t2p_l15210_239fe7764d_24.get()
                                    _roots.operands[-1].append(value_57)
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    _roots.operands[-1].append(value_58)
                                    value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                                    value_60 = _Cell(value_59)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(True)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(True)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(True)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_55, value_56, value_62, value_63, value_64, value_65)
                                with _roots.heap.statement_context:
                                    value_67 = local_t2p_l15211_4cfa88fe9e_45.get()
                                    _roots.operands[-1].append(value_67)
                                    if value_67.tag != 6:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _Cell("syscall")
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell("write")
                                    _roots.operands[-1].append(value_71)
                                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _roots.operands[-1].append(value_73)
                                    value_74 = _Cell(True)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _Cell(True)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _Cell(True)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_69, value_70, value_73, value_74, value_75, value_76)
                                with _roots.heap.statement_context:
                                    value_78 = local_t2p_l15211_4cfa88fe9e_45.get()
                                    _roots.operands[-1].append(value_78)
                                    if value_78.tag != 6:
                                        raise PortableFault(1, None)
                                    value_79 = value_78._read(0)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _roots.operands[-1].append(value_80)
                                    value_81 = _Cell("code")
                                    _roots.operands[-1].append(value_81)
                                    value_82 = local_t2p_l15210_239fe7764d_24.get()
                                    _roots.operands[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _roots.operands[-1].append(value_83)
                                    value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_85)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _Cell(True)
                                    _roots.operands[-1].append(value_88)
                                    value_89 = _Cell(True)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(True)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_80, value_81, value_87, value_88, value_89, value_90)
                                try:
                                    value_92 = local_t2p_l15211_4cfa88fe9e_45.get()
                                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                    _roots.operands[0].append(value_93)
                                    return value_93
                                finally:
                                    _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_94 = local_t2p_l15209_b0b397c1a0_9
                                value_95 = value_94 + 1.0
                                local_t2p_l15209_b0b397c1a0_9 = value_95
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_96 = _Cell("t2p: append write error is outside its native catalog")
                _roots.operands[-1].append(value_96)
                value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_96)
                _roots.operands[-1].append(value_97)
                _roots.operands[0].append(value_97)
                return value_97
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd = False
def fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd(state, local_t2p_l15212_f3bb6f2ed7_0, local_t2p_l15213_82af9122db_1, local_t2p_l15214_138efbec1e_2):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd"
    global _linked_fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_767dd32693a4, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd = True
    with state._heap.frame(state, (local_t2p_l15212_f3bb6f2ed7_0, local_t2p_l15213_82af9122db_1, local_t2p_l15214_138efbec1e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15212_f3bb6f2ed7_0.get()
                value_5 = value_4 < 0.0
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l15214_138efbec1e_2.get()
                        if value_6:
                            with _roots.heap.statement_context:
                                value_7 = _Cell("EBADF")
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(True)
                                _roots.operands[-1].append(value_8)
                                value_9 = fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364(state, value_7, value_8)
                                _roots.operands[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_10)
                                _roots.operands[-1].append(value_11)
                        else:
                            with _roots.heap.statement_context:
                                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                                _roots.operands[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell("ERR_OUT_OF_RANGE")
                                _roots.operands[-1].append(value_14)
                                value_15 = local_t2p_l15212_f3bb6f2ed7_0.get()
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_18)
                                value_20 = "The value of \"fd\" is out of range. It must be >= 0 && <= 2147483647. Received " + value_19
                                value_21 = value_20 + ""
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, value_13, value_14, value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_24)
                                _roots.operands[-1].append(value_25)
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15215_390702c930_25 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l15215_390702c930_25
                            value_28 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            _roots.heap.poll()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_35 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                _roots.operands[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l15215_390702c930_25
                                value_38 = _roots.keep(value_37)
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
                                _roots.operands[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                value_43 = local_t2p_l15212_f3bb6f2ed7_0.get()
                                value_44 = value_42 == value_43
                                if value_44:
                                    try:
                                        value_45 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        value_47 = local_t2p_l15215_390702c930_25
                                        value_48 = value_47
                                        if math.isnan(value_48):
                                            value_48 = 0
                                        elif math.isinf(value_48):
                                            value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                        else:
                                            value_48 = int(value_48)
                                        value_49 = int(value_48) & ((1 << 64) - 1)
                                        if value_49 < 0 or value_49 >= len(value_46.cells):
                                            raise PortableFault(1, None)
                                        value_50 = value_46.cells[value_49].get()
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                                        _roots.operands[0].append(value_52)
                                        return value_52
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
                                value_53 = local_t2p_l15215_390702c930_25
                                value_54 = value_53 + 1.0
                                local_t2p_l15215_390702c930_25 = value_54
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_55 = local_t2p_l15212_f3bb6f2ed7_0.get()
                value_56 = value_55 >= 0.0
                value_57 = value_56
                if value_56:
                    value_58 = local_t2p_l15212_f3bb6f2ed7_0.get()
                    value_59 = value_58 <= 2.0
                    value_57 = value_59
                if value_57:
                    with _roots.heap.statement_context:
                        value_60 = _Cell("t2p: append to standard streams requires the original stream protocol")
                        _roots.operands[-1].append(value_60)
                        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_60)
                        _roots.operands[-1].append(value_61)
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l15213_82af9122db_1.get()
                value_63 = value_62 == "write"
                if value_63:
                    with _roots.heap.statement_context:
                        value_64 = _Cell("EBADF")
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l15214_138efbec1e_2.get()
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364(state, value_64, value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_68)
                        _roots.operands[-1].append(value_69)
                else:
                    with _roots.heap.statement_context:
                        value_70 = _Cell("EBADF")
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l15213_82af9122db_1.get()
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell("")
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(False)
                        _roots.operands[-1].append(value_74)
                        value_75 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_70, value_72, value_73, value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_76)
                        _roots.operands[-1].append(value_77)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_78 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(0.0, 0.0)
                        local_t2p_l15216_3d62bed1a5_78 = _roots.bind(_Cell(value_78))
                    finally:
                        _roots.heap.poll()
                    value_80 = _roots.keep(local_t2p_l15216_3d62bed1a5_78)
                    value_81 = _roots.keep(value_80)
                _roots.operands[0].append(value_81)
                return value_81
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_appendFileCall_15_9433f1a525 = False
def fn_t2p_rt_node_fs_sync_ts_appendFileCall_15_9433f1a525(state, local_t2p_l15217_21ce9b080a_0, local_t2p_l15218_292a35014b_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_appendFileCall_15_9433f1a525"
    global _linked_fn_t2p_rt_node_fs_sync_ts_appendFileCall_15_9433f1a525, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_fs_sync_ts_appendFileCall_15_9433f1a525:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_fs_sync_ts_appendFileCall_15_9433f1a525 = True
    with state._heap.frame(state, (local_t2p_l15217_21ce9b080a_0, local_t2p_l15218_292a35014b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15217_21ce9b080a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l15219_dc9a363e27_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15217_21ce9b080a_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(1.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l15220_e8c7ba6abf_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l15217_21ce9b080a_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(2.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_rt_node_fs_sync_ts_appendOptions_131_5fd96cadc0(state, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l15221_5ed3f5d9ea_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_20)
                local_t2p_l15222_66c7c896b3_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l15221_5ed3f5d9ea_18.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInStart_221770____f9bde8282e(state, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l15223_dd8b1347e1_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                while True:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l15223_dd8b1347e1_25.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsForInNext_225572____5f7225dcd0(state, value_29)
                        value_31 = value_30
                    if not value_31:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l15223_dd8b1347e1_25.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForInValue_226148____6dce54d554(state, value_34)
                                _roots.operands[-1].append(value_35)
                                local_t2p_l15224_7070586de9_35 = _roots.bind(_Cell(value_35))
                            with _roots.heap.statement_context:
                                value_37 = local_t2p_l15224_7070586de9_35.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                                value_39 = value_38 != 4
                                if value_39:
                                    with _roots.heap.statement_context:
                                        value_40 = _Cell("t2p: append option enumeration key unavailable")
                                        _roots.operands[-1].append(value_40)
                                        value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_40)
                                        _roots.operands[-1].append(value_41)
                                        _roots.operands[0].append(value_41)
                                        return value_41
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_42 = local_t2p_l15222_66c7c896b3_20.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = local_t2p_l15224_7070586de9_35.get()
                                _roots.operands[-1].append(value_45)
                                if value_45.tag != 4:
                                    raise PortableFault(1, None)
                                value_46 = value_45._read(0)
                                value_47 = _Cell(value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = local_t2p_l15221_5ed3f5d9ea_18.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                value_51 = local_t2p_l15224_7070586de9_35.get()
                                _roots.operands[-1].append(value_51)
                                if value_51.tag != 4:
                                    raise PortableFault(1, None)
                                value_52 = value_51._read(0)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_50, value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_44, value_47, value_55)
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
                value_57 = local_t2p_l15222_66c7c896b3_20.get()
                _roots.operands[-1].append(value_57)
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell("flag")
                _roots.operands[-1].append(value_60)
                value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_59, value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_62)
                value_64 = _roots.keep(not (value_63))
                value_65 = value_64
                if not value_64:
                    value_66 = local_t2p_l15219_dc9a363e27_6.get()
                    _roots.operands[-1].append(value_66)
                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                    _roots.operands[-1].append(value_67)
                    value_68 = _Cell(value_67)
                    _roots.operands[-1].append(value_68)
                    value_69 = fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924(state, value_68)
                    value_65 = value_69
                if value_65:
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l15222_66c7c896b3_20.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell("flag")
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell("a")
                        _roots.operands[-1].append(value_74)
                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_72, value_73, value_76)
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = local_t2p_l15219_dc9a363e27_6.get()
                _roots.operands[-1].append(value_78)
                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l15220_e8c7ba6abf_11.get()
                _roots.operands[-1].append(value_81)
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = local_t2p_l15222_66c7c896b3_20.get()
                _roots.operands[-1].append(value_84)
                value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = fn_t2p_rt_node_fs_sync_ts_appendOptions_131_5fd96cadc0(state, value_86)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = local_t2p_l15218_292a35014b_1.get()
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell("appendFileSync")
                _roots.operands[-1].append(value_91)
                value_92 = fn_t2p_rt_node_fs_sync_ts_writeFileNormaliz_407d07184a(state, value_80, value_83, value_88, value_90, value_91)
                _roots.operands[-1].append(value_92)
                _roots.operands[0].append(value_92)
                return value_92
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_writeFileNormaliz_407d07184a = False
def fn_t2p_rt_node_fs_sync_ts_writeFileNormaliz_407d07184a(state, local_t2p_l15225_8da425c4c8_0, local_t2p_l15226_024d78c015_1, local_t2p_l15227_e95bedc4e8_2, local_t2p_l15228_ecff2a21a8_3, local_t2p_l15229_37b2492917_4):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_writeFileNormaliz_407d07184a"
    global _linked_fn_t2p_rt_node_fs_sync_ts_writeFileNormaliz_407d07184a, unit_17d8b380b5d6, unit_73e301235121, unit_74a4c8d757c9, unit_767dd32693a4, unit_8216e04c66d9, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_fs_sync_ts_writeFileNormaliz_407d07184a:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_fs_sync_ts_writeFileNormaliz_407d07184a = True
    with state._heap.frame(state, (local_t2p_l15225_8da425c4c8_0, local_t2p_l15226_024d78c015_1, local_t2p_l15227_e95bedc4e8_2, local_t2p_l15228_ecff2a21a8_3, local_t2p_l15229_37b2492917_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15227_e95bedc4e8_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("flush")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l15230_8072575d86_10 = _roots.bind(_Cell(value_10))
            try:
                local_t2p_l15231_f522b98fd1_11 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_13 = local_t2p_l15230_8072575d86_10.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 != 0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l15230_8072575d86_10.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                    value_19 = value_18 != 1
                    value_16 = value_19
                if value_16:
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l15230_8072575d86_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                        value_22 = value_21 != 2
                        if value_22:
                            with _roots.heap.statement_context:
                                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell("ERR_INVALID_ARG_TYPE")
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l15230_8072575d86_10.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_28)
                                value_30 = "The \"options.flush\" property must be of type boolean. Received " + value_29
                                value_31 = value_30 + ""
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_24, value_25, value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_34)
                                _roots.operands[-1].append(value_35)
                                raise _Return(value_35)
                        else:
                            pass
                    try:
                        value_36 = local_t2p_l15230_8072575d86_10.get()
                        if value_36.tag != 2:
                            raise PortableFault(1, None)
                        value_37 = value_36._read(0)
                        local_t2p_l15231_f522b98fd1_11 = value_37
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l15227_e95bedc4e8_2.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("flag")
                _roots.operands[-1].append(value_41)
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_40, value_41)
                _roots.operands[-1].append(value_42)
                local_t2p_l15232_f6c3d64aea_42 = _roots.bind(_Cell(value_42))
            with _roots.heap.statement_context:
                value_44 = local_t2p_l15232_f6c3d64aea_42.get()
                _roots.operands[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_46)
                if value_47:
                    value_49 = local_t2p_l15232_f6c3d64aea_42.get()
                    _roots.operands[-1].append(value_49)
                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                    _roots.operands[-1].append(value_50)
                    value_48 = value_50
                else:
                    value_51 = _Cell("w")
                    _roots.operands[-1].append(value_51)
                    value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_51)
                    _roots.operands[-1].append(value_52)
                    value_48 = value_52
                local_t2p_l15233_019a849e63_52 = _roots.bind(_Cell(value_48))
            try:
                local_t2p_l15234_c158ca3357_53 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_55 = local_t2p_l15226_024d78c015_1.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                value_57 = value_56 == 4
                if value_57:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_58 = local_t2p_l15227_e95bedc4e8_2.get()
                            _roots.operands[-1].append(value_58)
                            value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                            _roots.operands[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell("encoding")
                            _roots.operands[-1].append(value_61)
                            value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_60, value_61)
                            _roots.operands[-1].append(value_62)
                            local_t2p_l15235_d83bef793c_62 = _roots.bind(_Cell(value_62))
                        try:
                            value_64 = local_t2p_l15235_d83bef793c_62.get()
                            value_65 = _storage._read_tag_37f69ecb266d05(value_64, None)
                            value_66 = value_65 == 4
                            value_67 = value_66
                            if value_66:
                                value_68 = local_t2p_l15235_d83bef793c_62.get()
                                if value_68.tag != 4:
                                    raise PortableFault(1, None)
                                value_69 = value_68._read(0)
                                value_70 = value_69 == "utf8"
                                value_67 = value_70
                            local_t2p_l15234_c158ca3357_53 = value_67
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_71 = local_t2p_l15234_c158ca3357_53
                            value_72 = _roots.keep(not (value_71))
                            if value_72:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_73 = local_t2p_l15227_e95bedc4e8_2.get()
                                        _roots.operands[-1].append(value_73)
                                        value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                                        _roots.operands[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _roots.operands[-1].append(value_75)
                                        value_76 = _Cell("encoding")
                                        _roots.operands[-1].append(value_76)
                                        value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_75, value_76)
                                        _roots.operands[-1].append(value_77)
                                        local_t2p_l15236_69ade468d3_77 = _roots.bind(_Cell(value_77))
                                    try:
                                        value_79 = local_t2p_l15236_69ade468d3_77.get()
                                        value_80 = _storage._read_tag_37f69ecb266d05(value_79, None)
                                        value_81 = value_80 == 4
                                        value_82 = value_81
                                        if value_81:
                                            value_83 = local_t2p_l15236_69ade468d3_77.get()
                                            if value_83.tag != 4:
                                                raise PortableFault(1, None)
                                            value_84 = value_83._read(0)
                                            value_85 = value_84 == "utf-8"
                                            value_82 = value_85
                                        local_t2p_l15234_c158ca3357_53 = value_82
                                    finally:
                                        _roots.heap.poll()
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l15226_024d78c015_1.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._read_tag_37f69ecb266d05(value_86, _roots.operands[-1])
                value_88 = value_87 != 4
                if value_88:
                    with _roots.heap.statement_context:
                        value_89 = local_t2p_l15226_024d78c015_1.get()
                        _roots.operands[-1].append(value_89)
                        value_90 = _storage._read_tag_37f69ecb266d05(value_89, _roots.operands[-1])
                        value_91 = value_90 == 6
                        value_92 = value_91
                        if value_91:
                            value_93 = local_t2p_l15226_024d78c015_1.get()
                            _roots.operands[-1].append(value_93)
                            value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                            _roots.operands[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _roots.operands[-1].append(value_95)
                            value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_95)
                            value_97 = _roots.keep(not (value_96))
                            value_92 = value_97
                        if value_92:
                            with _roots.heap.statement_context:
                                value_98 = local_t2p_l15229_37b2492917_4.get()
                                value_99 = "t2p: " + value_98
                                value_100 = value_99 + " binary data requires the original Buffer/TypedArray profile"
                                value_101 = _Cell(value_100)
                                _roots.operands[-1].append(value_101)
                                value_102 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_101)
                                _roots.operands[-1].append(value_102)
                                raise _Return(value_102)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_103 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_105)
                        value_106 = local_t2p_l15226_024d78c015_1.get()
                        _roots.operands[-1].append(value_106)
                        value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                        _roots.operands[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _roots.operands[-1].append(value_108)
                        value_109 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_108)
                        value_110 = "The \"data\" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received " + value_109
                        value_111 = value_110 + ""
                        value_112 = _Cell(value_111)
                        _roots.operands[-1].append(value_112)
                        value_113 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_104, value_105, value_112)
                        _roots.operands[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_114)
                        _roots.operands[-1].append(value_115)
                        raise _Return(value_115)
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l15234_c158ca3357_53
                value_117 = _roots.keep(not (value_116))
                if value_117:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_118 = local_t2p_l15227_e95bedc4e8_2.get()
                            _roots.operands[-1].append(value_118)
                            value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                            _roots.operands[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _roots.operands[-1].append(value_120)
                            value_121 = _Cell("encoding")
                            _roots.operands[-1].append(value_121)
                            value_122 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_120, value_121)
                            _roots.operands[-1].append(value_122)
                            local_t2p_l15237_4464847d1a_122 = _roots.bind(_Cell(value_122))
                        with _roots.heap.statement_context:
                            value_124 = local_t2p_l15237_4464847d1a_122.get()
                            _roots.operands[-1].append(value_124)
                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                            _roots.operands[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _roots.operands[-1].append(value_126)
                            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_126)
                            value_128 = value_127
                            if value_127:
                                value_129 = local_t2p_l15237_4464847d1a_122.get()
                                _roots.operands[-1].append(value_129)
                                value_130 = _storage._read_tag_37f69ecb266d05(value_129, _roots.operands[-1])
                                value_131 = value_130 == 4
                                value_132 = value_131
                                if value_131:
                                    value_133 = local_t2p_l15237_4464847d1a_122.get()
                                    _roots.operands[-1].append(value_133)
                                    if value_133.tag != 4:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._read(0)
                                    value_135 = _Cell(value_134)
                                    _roots.operands[-1].append(value_135)
                                    value_136 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, value_135)
                                    value_137 = value_136 == "utf8"
                                    value_138 = value_137
                                    if not value_137:
                                        value_139 = local_t2p_l15237_4464847d1a_122.get()
                                        _roots.operands[-1].append(value_139)
                                        if value_139.tag != 4:
                                            raise PortableFault(1, None)
                                        value_140 = value_139._read(0)
                                        value_141 = _Cell(value_140)
                                        _roots.operands[-1].append(value_141)
                                        value_142 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, value_141)
                                        value_143 = value_142 == "utf-8"
                                        value_138 = value_143
                                    value_132 = value_138
                                value_144 = _roots.keep(not (value_132))
                                value_128 = value_144
                            if value_128:
                                with _roots.heap.statement_context:
                                    value_145 = local_t2p_l15237_4464847d1a_122.get()
                                    _roots.operands[-1].append(value_145)
                                    value_146 = _storage._read_tag_37f69ecb266d05(value_145, _roots.operands[-1])
                                    value_147 = value_146 == 4
                                    value_148 = value_147
                                    if value_147:
                                        value_149 = local_t2p_l15237_4464847d1a_122.get()
                                        _roots.operands[-1].append(value_149)
                                        if value_149.tag != 4:
                                            raise PortableFault(1, None)
                                        value_150 = value_149._read(0)
                                        value_151 = value_150 == "buffer"
                                        value_148 = value_151
                                    if value_148:
                                        def value_152():
                                            nonlocal local_t2p_l15231_f522b98fd1_11, local_t2p_l15234_c158ca3357_53
                                            with _roots.heap.statement_context:
                                                value_153 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                                _roots.operands[-1].append(value_153)
                                                value_154 = _Cell(value_153)
                                                _roots.operands[-1].append(value_154)
                                                value_155 = _Cell("ERR_UNKNOWN_ENCODING")
                                                _roots.operands[-1].append(value_155)
                                                value_156 = _Cell("Unknown encoding: buffer")
                                                _roots.operands[-1].append(value_156)
                                                value_157 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_154, value_155, value_156)
                                                _roots.operands[-1].append(value_157)
                                                value_158 = _Cell(value_157)
                                                _roots.operands[-1].append(value_158)
                                                value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_158)
                                                _roots.operands[-1].append(value_159)
                                                raise _Return(value_159)
                                        value_152()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_160 = local_t2p_l15229_37b2492917_4.get()
                                    value_161 = "t2p: " + value_160
                                    value_162 = value_161 + " encoding requires its original codec"
                                    value_163 = _Cell(value_162)
                                    _roots.operands[-1].append(value_163)
                                    value_164 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_163)
                                    _roots.operands[-1].append(value_164)
                                    raise _Return(value_164)
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_165 = local_t2p_l15225_8da425c4c8_0.get()
                _roots.operands[-1].append(value_165)
                value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                _roots.operands[-1].append(value_166)
                value_167 = _Cell(value_166)
                _roots.operands[-1].append(value_167)
                value_168 = fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924(state, value_167)
                local_t2p_l15238_9026b90abc_168 = value_168
            try:
                local_t2p_l15239_ffce8b75c0_169 = ""
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l15240_8af0ecf037_170 = "a"
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l15241_6e824e9e22_171 = 438.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_173 = local_t2p_l15234_c158ca3357_53
                value_174 = _roots.keep(not (value_173))
                value_175 = value_174
                if value_174:
                    value_176 = local_t2p_l15238_9026b90abc_168
                    value_177 = _roots.keep(not (value_176))
                    value_175 = value_177
                if value_175:
                    value_179 = local_t2p_l15227_e95bedc4e8_2.get()
                    _roots.operands[-1].append(value_179)
                    value_180 = _storage._copy_37f69ecb266d05(value_179, False)
                    _roots.operands[-1].append(value_180)
                    value_181 = _Cell(value_180)
                    _roots.operands[-1].append(value_181)
                    value_182 = _Cell("mode")
                    _roots.operands[-1].append(value_182)
                    value_183 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_181, value_182)
                    _roots.operands[-1].append(value_183)
                    value_178 = value_183
                else:
                    value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_184)
                    value_178 = value_184
                local_t2p_l15242_480dfd5546_184 = _roots.bind(_Cell(value_178))
            with _roots.heap.statement_context:
                value_186 = local_t2p_l15238_9026b90abc_168
                value_187 = _roots.keep(not (value_186))
                if value_187:
                    with _roots.heap.statement_context:
                        value_188 = local_t2p_l15228_ecff2a21a8_3.get()
                        if value_188:
                            with _roots.heap.statement_context:
                                value_189 = local_t2p_l15225_8da425c4c8_0.get()
                                _roots.operands[-1].append(value_189)
                                value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                                _roots.operands[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _roots.operands[-1].append(value_191)
                                value_192 = local_t2p_l15229_37b2492917_4.get()
                                value_193 = _Cell(value_192)
                                _roots.operands[-1].append(value_193)
                                value_194 = fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d(state, value_191, value_193)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_195 = local_t2p_l15225_8da425c4c8_0.get()
                        _roots.operands[-1].append(value_195)
                        value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                        _roots.operands[-1].append(value_196)
                        value_197 = _Cell(value_196)
                        _roots.operands[-1].append(value_197)
                        value_198 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_197)
                        local_t2p_l15239_ffce8b75c0_169 = value_198
                else:
                    pass
            with _roots.heap.statement_context:
                value_199 = local_t2p_l15234_c158ca3357_53
                value_200 = value_199
                if not value_199:
                    value_201 = local_t2p_l15238_9026b90abc_168
                    value_202 = _roots.keep(not (value_201))
                    value_200 = value_202
                if value_200:
                    with _roots.heap.statement_context:
                        value_203 = local_t2p_l15233_019a849e63_52.get()
                        _roots.operands[-1].append(value_203)
                        value_204 = _storage._copy_37f69ecb266d05(value_203, False)
                        _roots.operands[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        value_206 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_bd34220764(state, value_205)
                        local_t2p_l15240_8af0ecf037_170 = value_206
                    with _roots.heap.statement_context:
                        value_207 = local_t2p_l15234_c158ca3357_53
                        if value_207:
                            value_209 = local_t2p_l15227_e95bedc4e8_2.get()
                            _roots.operands[-1].append(value_209)
                            value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                            _roots.operands[-1].append(value_210)
                            value_211 = _Cell(value_210)
                            _roots.operands[-1].append(value_211)
                            value_212 = _Cell("mode")
                            _roots.operands[-1].append(value_212)
                            value_213 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_211, value_212)
                            _roots.operands[-1].append(value_213)
                            value_208 = value_213
                        else:
                            value_214 = local_t2p_l15242_480dfd5546_184.get()
                            _roots.operands[-1].append(value_214)
                            value_215 = _storage._copy_37f69ecb266d05(value_214, False)
                            _roots.operands[-1].append(value_215)
                            value_208 = value_215
                        value_216 = _Cell(value_208)
                        _roots.operands[-1].append(value_216)
                        value_217 = _Cell(438.0)
                        _roots.operands[-1].append(value_217)
                        value_218 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358(state, value_216, value_217)
                        local_t2p_l15241_6e824e9e22_171 = value_218
                else:
                    pass
            with _roots.heap.statement_context:
                value_219 = local_t2p_l15226_024d78c015_1.get()
                _roots.operands[-1].append(value_219)
                if value_219.tag != 4:
                    raise PortableFault(1, None)
                value_220 = value_219._read(0)
                value_221 = _Cell(value_220)
                _roots.operands[-1].append(value_221)
                value_222 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_221)
                _roots.operands[-1].append(value_222)
                local_t2p_l15243_848c41f9b6_222 = _roots.bind(_Cell(value_222))
            with _roots.heap.statement_context:
                value_224 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_225 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(0.0, 0.0)
                        local_t2p_l15244_a694d185f4_225 = _roots.bind(_Cell(value_225))
                    finally:
                        _roots.heap.poll()
                    value_227 = _roots.keep(local_t2p_l15244_a694d185f4_225)
                    value_228 = _roots.keep(value_227)
                local_t2p_l15245_35eb08ef78_228 = _roots.bind(_Cell(value_228))
            with _roots.heap.statement_context:
                value_230 = local_t2p_l15238_9026b90abc_168
                value_231 = _roots.keep(not (value_230))
                if value_231:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_232 = local_t2p_l15239_ffce8b75c0_169
                            value_233 = _Cell(value_232)
                            _roots.operands[-1].append(value_233)
                            value_234 = local_t2p_l15241_6e824e9e22_171
                            value_235 = _Cell(value_234)
                            _roots.operands[-1].append(value_235)
                            value_236 = local_t2p_l15240_8af0ecf037_170
                            value_237 = _Cell(value_236)
                            _roots.operands[-1].append(value_237)
                            value_238 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_003608c025(state, value_233, value_235, value_237)
                            _roots.operands[-1].append(value_238)
                            local_t2p_l15246_7addb31966_238 = _roots.bind(_Cell(value_238))
                        with _roots.heap.statement_context:
                            value_240 = local_t2p_l15246_7addb31966_238.get()
                            _roots.operands[-1].append(value_240)
                            if value_240 is None:
                                raise PortableFault(1, None)
                            value_241 = value_240.get()
                            _roots.operands[-1].append(value_241)
                            value_242 = (value_241._fields[1].get() if value_241._addressed & (1 << 1) else value_241._fields[1])
                            value_243 = value_242 != ""
                            if value_243:
                                with _roots.heap.statement_context:
                                    value_244 = local_t2p_l15246_7addb31966_238.get()
                                    _roots.operands[-1].append(value_244)
                                    if value_244 is None:
                                        raise PortableFault(1, None)
                                    value_245 = value_244.get()
                                    _roots.operands[-1].append(value_245)
                                    value_246 = (value_245._fields[1].get() if value_245._addressed & (1 << 1) else value_245._fields[1])
                                    value_247 = _Cell(value_246)
                                    _roots.operands[-1].append(value_247)
                                    value_248 = _Cell("open")
                                    _roots.operands[-1].append(value_248)
                                    value_249 = local_t2p_l15239_ffce8b75c0_169
                                    value_250 = _Cell(value_249)
                                    _roots.operands[-1].append(value_250)
                                    value_251 = _Cell(True)
                                    _roots.operands[-1].append(value_251)
                                    value_252 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_247, value_248, value_250, value_251)
                                    _roots.operands[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _roots.operands[-1].append(value_253)
                                    value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_253)
                                    _roots.operands[-1].append(value_254)
                                    raise _Return(value_254)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_255 = local_t2p_l15246_7addb31966_238.get()
                                    if value_255 is None:
                                        raise PortableFault(1, None)
                                    value_256 = value_255.get()
                                    value_257 = (value_256._fields[9].get() if value_256._addressed & (1 << 9) else value_256._fields[9])
                                    value_258 = local_t2p_l15246_7addb31966_238.get()
                                    if value_258 is None:
                                        raise PortableFault(1, None)
                                    value_259 = value_258.get()
                                    value_260 = (value_259._fields[10].get() if value_259._addressed & (1 << 10) else value_259._fields[10])
                                    value_261 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_257, value_260)
                                    local_t2p_l15247_44b9d5d9eb_261 = _roots.bind(_Cell(value_261))
                                finally:
                                    _roots.heap.poll()
                                value_263 = _roots.keep(local_t2p_l15247_44b9d5d9eb_261)
                                value_264 = _roots.keep(value_263)
                            local_t2p_l15245_35eb08ef78_228.value = value_264
                else:
                    pass
            with _roots.heap.statement_context:
                value_265 = _roots.keep(None)
                try:
                    try:
                        try:
                            local_t2p_l15248_d57812e047_266 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_268 = local_t2p_l15248_d57812e047_266
                                    value_269 = local_t2p_l15243_848c41f9b6_222.get()
                                    if value_269 is None:
                                        raise PortableFault(1, None)
                                    value_270 = value_269.get()
                                    value_271 = len(value_270.cells)
                                    value_272 = int(value_271) & ((1 << 64) - 1)
                                    value_273 = float(value_272)
                                    value_274 = value_268 < value_273
                                    value_275 = value_274
                                finally:
                                    _roots.heap.poll()
                                if not value_275:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_276 = local_t2p_l15238_9026b90abc_168
                                            value_277 = value_276
                                            if value_276:
                                                value_278 = local_t2p_l15225_8da425c4c8_0.get()
                                                _roots.operands[-1].append(value_278)
                                                value_279 = _storage._read_tag_37f69ecb266d05(value_278, _roots.operands[-1])
                                                value_280 = value_279 == 3
                                                value_277 = value_280
                                            if value_277:
                                                def value_281():
                                                    nonlocal local_t2p_l15231_f522b98fd1_11, local_t2p_l15234_c158ca3357_53, local_t2p_l15238_9026b90abc_168, local_t2p_l15239_ffce8b75c0_169, local_t2p_l15240_8af0ecf037_170, local_t2p_l15241_6e824e9e22_171, local_t2p_l15248_d57812e047_266
                                                    with _roots.heap.statement_context:
                                                        value_282 = local_t2p_l15225_8da425c4c8_0.get()
                                                        _roots.operands[-1].append(value_282)
                                                        if value_282.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_283 = value_282._read(0)
                                                        value_284 = _Cell(value_283)
                                                        _roots.operands[-1].append(value_284)
                                                        value_285 = _Cell("write")
                                                        _roots.operands[-1].append(value_285)
                                                        value_286 = local_t2p_l15234_c158ca3357_53
                                                        value_287 = _Cell(value_286)
                                                        _roots.operands[-1].append(value_287)
                                                        value_288 = fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd(state, value_284, value_285, value_287)
                                                        _roots.operands[-1].append(value_288)
                                                        local_t2p_l15245_35eb08ef78_228.value = value_288
                                                value_281()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_289 = local_t2p_l15245_35eb08ef78_228.get()
                                            _roots.operands[-1].append(value_289)
                                            value_290 = _Cell(value_289)
                                            _roots.operands[-1].append(value_290)
                                            value_291 = local_t2p_l15243_848c41f9b6_222.get()
                                            _roots.operands[-1].append(value_291)
                                            value_292 = _Cell(value_291)
                                            _roots.operands[-1].append(value_292)
                                            value_293 = local_t2p_l15248_d57812e047_266
                                            value_294 = _Cell(value_293)
                                            _roots.operands[-1].append(value_294)
                                            value_295 = local_t2p_l15243_848c41f9b6_222.get()
                                            _roots.operands[-1].append(value_295)
                                            if value_295 is None:
                                                raise PortableFault(1, None)
                                            value_296 = value_295.get()
                                            _roots.operands[-1].append(value_296)
                                            value_297 = _roots.keep(len(value_296.cells))
                                            value_298 = int(value_297) & ((1 << 64) - 1)
                                            value_299 = float(value_298)
                                            value_300 = local_t2p_l15248_d57812e047_266
                                            value_301 = value_299 - value_300
                                            value_302 = _Cell(value_301)
                                            _roots.operands[-1].append(value_302)
                                            value_303 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_d8d51b4202(state, value_290, value_292, value_294, value_302)
                                            _roots.operands[-1].append(value_303)
                                            local_t2p_l15249_dc7a6b93f0_303 = _roots.bind(_Cell(value_303))
                                        with _roots.heap.statement_context:
                                            value_305 = local_t2p_l15249_dc7a6b93f0_303.get()
                                            _roots.operands[-1].append(value_305)
                                            if value_305 is None:
                                                raise PortableFault(1, None)
                                            value_306 = value_305.get()
                                            _roots.operands[-1].append(value_306)
                                            value_307 = (value_306._fields[1].get() if value_306._addressed & (1 << 1) else value_306._fields[1])
                                            value_308 = value_307 != ""
                                            if value_308:
                                                def value_309():
                                                    nonlocal local_t2p_l15231_f522b98fd1_11, local_t2p_l15234_c158ca3357_53, local_t2p_l15238_9026b90abc_168, local_t2p_l15239_ffce8b75c0_169, local_t2p_l15240_8af0ecf037_170, local_t2p_l15241_6e824e9e22_171, local_t2p_l15248_d57812e047_266
                                                    with _roots.heap.statement_context:
                                                        value_310 = local_t2p_l15249_dc7a6b93f0_303.get()
                                                        _roots.operands[-1].append(value_310)
                                                        if value_310 is None:
                                                            raise PortableFault(1, None)
                                                        value_311 = value_310.get()
                                                        _roots.operands[-1].append(value_311)
                                                        value_312 = (value_311._fields[1].get() if value_311._addressed & (1 << 1) else value_311._fields[1])
                                                        value_313 = _Cell(value_312)
                                                        _roots.operands[-1].append(value_313)
                                                        value_314 = local_t2p_l15234_c158ca3357_53
                                                        value_315 = _Cell(value_314)
                                                        _roots.operands[-1].append(value_315)
                                                        value_316 = fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364(state, value_313, value_315)
                                                        _roots.operands[-1].append(value_316)
                                                        value_317 = _Cell(value_316)
                                                        _roots.operands[-1].append(value_317)
                                                        value_318 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_317)
                                                        _roots.operands[-1].append(value_318)
                                                        raise _Return(value_318)
                                                value_309()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_319 = local_t2p_l15249_dc7a6b93f0_303.get()
                                            _roots.operands[-1].append(value_319)
                                            if value_319 is None:
                                                raise PortableFault(1, None)
                                            value_320 = value_319.get()
                                            _roots.operands[-1].append(value_320)
                                            value_321 = (value_320._fields[3].get() if value_320._addressed & (1 << 3) else value_320._fields[3])
                                            value_322 = value_321 <= 0.0
                                            value_323 = value_322
                                            if not value_322:
                                                value_324 = local_t2p_l15249_dc7a6b93f0_303.get()
                                                _roots.operands[-1].append(value_324)
                                                if value_324 is None:
                                                    raise PortableFault(1, None)
                                                value_325 = value_324.get()
                                                _roots.operands[-1].append(value_325)
                                                value_326 = (value_325._fields[3].get() if value_325._addressed & (1 << 3) else value_325._fields[3])
                                                value_327 = local_t2p_l15243_848c41f9b6_222.get()
                                                _roots.operands[-1].append(value_327)
                                                if value_327 is None:
                                                    raise PortableFault(1, None)
                                                value_328 = value_327.get()
                                                _roots.operands[-1].append(value_328)
                                                value_329 = _roots.keep(len(value_328.cells))
                                                value_330 = int(value_329) & ((1 << 64) - 1)
                                                value_331 = float(value_330)
                                                value_332 = local_t2p_l15248_d57812e047_266
                                                value_333 = value_331 - value_332
                                                value_334 = value_326 > value_333
                                                value_323 = value_334
                                            if value_323:
                                                def value_335():
                                                    nonlocal local_t2p_l15231_f522b98fd1_11, local_t2p_l15234_c158ca3357_53, local_t2p_l15238_9026b90abc_168, local_t2p_l15239_ffce8b75c0_169, local_t2p_l15240_8af0ecf037_170, local_t2p_l15241_6e824e9e22_171, local_t2p_l15248_d57812e047_266
                                                    with _roots.heap.statement_context:
                                                        value_336 = _Cell("t2p: native append write progress is invalid")
                                                        _roots.operands[-1].append(value_336)
                                                        value_337 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_336)
                                                        _roots.operands[-1].append(value_337)
                                                        raise _Return(value_337)
                                                value_335()
                                            else:
                                                pass
                                        try:
                                            value_338 = local_t2p_l15248_d57812e047_266
                                            value_339 = local_t2p_l15249_dc7a6b93f0_303.get()
                                            if value_339 is None:
                                                raise PortableFault(1, None)
                                            value_340 = value_339.get()
                                            value_341 = (value_340._fields[3].get() if value_340._addressed & (1 << 3) else value_340._fields[3])
                                            value_342 = value_338 + value_341
                                            local_t2p_l15248_d57812e047_266 = value_342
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
                            value_343 = local_t2p_l15231_f522b98fd1_11
                            value_344 = value_343
                            if value_343:
                                value_345 = local_t2p_l15234_c158ca3357_53
                                value_346 = _roots.keep(not (value_345))
                                value_344 = value_346
                            if value_344:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_347 = local_t2p_l15238_9026b90abc_168
                                        value_348 = value_347
                                        if value_347:
                                            value_349 = local_t2p_l15225_8da425c4c8_0.get()
                                            _roots.operands[-1].append(value_349)
                                            value_350 = _storage._read_tag_37f69ecb266d05(value_349, _roots.operands[-1])
                                            value_351 = value_350 == 3
                                            value_348 = value_351
                                        if value_348:
                                            def value_352():
                                                nonlocal local_t2p_l15231_f522b98fd1_11, local_t2p_l15234_c158ca3357_53, local_t2p_l15238_9026b90abc_168, local_t2p_l15239_ffce8b75c0_169, local_t2p_l15240_8af0ecf037_170, local_t2p_l15241_6e824e9e22_171, local_t2p_l15248_d57812e047_266
                                                with _roots.heap.statement_context:
                                                    value_353 = local_t2p_l15225_8da425c4c8_0.get()
                                                    _roots.operands[-1].append(value_353)
                                                    if value_353.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_354 = value_353._read(0)
                                                    value_355 = _Cell(value_354)
                                                    _roots.operands[-1].append(value_355)
                                                    value_356 = _Cell("fsync")
                                                    _roots.operands[-1].append(value_356)
                                                    value_357 = _Cell(False)
                                                    _roots.operands[-1].append(value_357)
                                                    value_358 = fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd(state, value_355, value_356, value_357)
                                                    _roots.operands[-1].append(value_358)
                                                    local_t2p_l15245_35eb08ef78_228.value = value_358
                                            value_352()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_359 = local_t2p_l15245_35eb08ef78_228.get()
                                        _roots.operands[-1].append(value_359)
                                        value_360 = _Cell(value_359)
                                        _roots.operands[-1].append(value_360)
                                        value_361 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a6bcedfee7(state, value_360)
                                        _roots.operands[-1].append(value_361)
                                        local_t2p_l15250_168a728b02_361 = _roots.bind(_Cell(value_361))
                                    with _roots.heap.statement_context:
                                        value_363 = local_t2p_l15250_168a728b02_361.get()
                                        _roots.operands[-1].append(value_363)
                                        if value_363 is None:
                                            raise PortableFault(1, None)
                                        value_364 = value_363.get()
                                        _roots.operands[-1].append(value_364)
                                        value_365 = (value_364._fields[1].get() if value_364._addressed & (1 << 1) else value_364._fields[1])
                                        value_366 = value_365 != ""
                                        if value_366:
                                            def value_367():
                                                nonlocal local_t2p_l15231_f522b98fd1_11, local_t2p_l15234_c158ca3357_53, local_t2p_l15238_9026b90abc_168, local_t2p_l15239_ffce8b75c0_169, local_t2p_l15240_8af0ecf037_170, local_t2p_l15241_6e824e9e22_171, local_t2p_l15248_d57812e047_266
                                                with _roots.heap.statement_context:
                                                    value_368 = local_t2p_l15250_168a728b02_361.get()
                                                    _roots.operands[-1].append(value_368)
                                                    if value_368 is None:
                                                        raise PortableFault(1, None)
                                                    value_369 = value_368.get()
                                                    _roots.operands[-1].append(value_369)
                                                    value_370 = (value_369._fields[1].get() if value_369._addressed & (1 << 1) else value_369._fields[1])
                                                    value_371 = _Cell(value_370)
                                                    _roots.operands[-1].append(value_371)
                                                    value_372 = _Cell("fsync")
                                                    _roots.operands[-1].append(value_372)
                                                    value_373 = _Cell("")
                                                    _roots.operands[-1].append(value_373)
                                                    value_374 = _Cell(False)
                                                    _roots.operands[-1].append(value_374)
                                                    value_375 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_371, value_372, value_373, value_374)
                                                    _roots.operands[-1].append(value_375)
                                                    value_376 = _Cell(value_375)
                                                    _roots.operands[-1].append(value_376)
                                                    value_377 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_376)
                                                    _roots.operands[-1].append(value_377)
                                                    raise _Return(value_377)
                                            value_367()
                                        else:
                                            pass
                            else:
                                pass
                    except _Thrown as value_266:
                        raise
                except BaseException as value_266:
                    value_265 = value_266
                if not isinstance(value_265, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_265):
                            with _roots.heap.statement_context:
                                value_378 = local_t2p_l15238_9026b90abc_168
                                value_379 = _roots.keep(not (value_378))
                                if value_379:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_380 = local_t2p_l15245_35eb08ef78_228.get()
                                            _roots.operands[-1].append(value_380)
                                            value_381 = _Cell(value_380)
                                            _roots.operands[-1].append(value_381)
                                            value_382 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_b0d766b7db(state, value_381)
                                            _roots.operands[-1].append(value_382)
                                            local_t2p_l15251_8c19430968_382 = _roots.bind(_Cell(value_382))
                                        with _roots.heap.statement_context:
                                            value_384 = local_t2p_l15251_8c19430968_382.get()
                                            _roots.operands[-1].append(value_384)
                                            if value_384 is None:
                                                raise PortableFault(1, None)
                                            value_385 = value_384.get()
                                            _roots.operands[-1].append(value_385)
                                            value_386 = (value_385._fields[1].get() if value_385._addressed & (1 << 1) else value_385._fields[1])
                                            value_387 = value_386 != ""
                                            if value_387:
                                                def value_388():
                                                    nonlocal local_t2p_l15231_f522b98fd1_11, local_t2p_l15234_c158ca3357_53, local_t2p_l15238_9026b90abc_168, local_t2p_l15239_ffce8b75c0_169, local_t2p_l15240_8af0ecf037_170, local_t2p_l15241_6e824e9e22_171
                                                    with _roots.heap.statement_context:
                                                        value_389 = local_t2p_l15251_8c19430968_382.get()
                                                        _roots.operands[-1].append(value_389)
                                                        if value_389 is None:
                                                            raise PortableFault(1, None)
                                                        value_390 = value_389.get()
                                                        _roots.operands[-1].append(value_390)
                                                        value_391 = (value_390._fields[1].get() if value_390._addressed & (1 << 1) else value_390._fields[1])
                                                        value_392 = _Cell(value_391)
                                                        _roots.operands[-1].append(value_392)
                                                        value_393 = _Cell("close")
                                                        _roots.operands[-1].append(value_393)
                                                        value_394 = _Cell("")
                                                        _roots.operands[-1].append(value_394)
                                                        value_395 = _Cell(False)
                                                        _roots.operands[-1].append(value_395)
                                                        value_396 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_392, value_393, value_394, value_395)
                                                        _roots.operands[-1].append(value_396)
                                                        value_397 = _Cell(value_396)
                                                        _roots.operands[-1].append(value_397)
                                                        value_398 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_397)
                                                        _roots.operands[-1].append(value_398)
                                                value_388()
                                            else:
                                                pass
                                else:
                                    pass
                    except BaseException as value_266:
                        value_265 = value_266
                if value_265 is not None:
                    raise value_265
            with _roots.heap.statement_context:
                value_399 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_399)
                raise _Return(value_399)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_appendBinding_196_dd98bdb72a = False
def fn_t2p_rt_node_fs_sync_ts_appendBinding_196_dd98bdb72a(state, local_t2p_l15252_8982afbbf3_0):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_appendBinding_196_dd98bdb72a"
    global _linked_fn_t2p_rt_node_fs_sync_ts_appendBinding_196_dd98bdb72a, unit_61740b3cc901, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_appendBinding_196_dd98bdb72a:
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_append_metadata_501b35bf14 as unit_61740b3cc901
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_appendBinding_196_dd98bdb72a = True
    with state._heap.frame(state, (local_t2p_l15252_8982afbbf3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15252_8982afbbf3_0.get()
                if value_2:
                    value_4 = state.global_t2p_rt_node_fs_sync_ts_electronAppendVal_7be6379d83.get()
                    _roots.operands[-1].append(value_4)
                    value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                    _roots.operands[-1].append(value_5)
                    value_3 = value_5
                else:
                    value_6 = state.global_t2p_rt_node_fs_sync_ts_appendValue_19560_196f5efff6.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                    _roots.operands[-1].append(value_7)
                    value_3 = value_7
                local_t2p_l15253_f8adb679cd_7 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l15253_f8adb679cd_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("appendFileSync")
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(3.0)
                        _roots.operands[-1].append(value_13)
                        value_14 = state.global_t2p_rt_node_fs_append_metadata_ts_nodeAp_b7d2c3bf4c.get()
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(True)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(True)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l15252_8982afbbf3_0.get()
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        def value_20(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_198_f019d12126(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                return value_20(value_22)
                            return _Function(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_198_f019d12126, invoke, clone, state._function_code(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_198_f019d12126), (state, capture0,))
                        value_23 = _roots.keep(value_20(value_19))
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_12, value_13, value_15, value_16, value_17, value_24)
                        _roots.operands[-1].append(value_25)
                        local_t2p_l15253_f8adb679cd_7.value = _storage._store_37f69ecb266d05(local_t2p_l15253_f8adb679cd_7.value, value_25)
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l15252_8982afbbf3_0.get()
                        if value_26:
                            try:
                                value_27 = local_t2p_l15253_f8adb679cd_7.get()
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                state.global_t2p_rt_node_fs_sync_ts_electronAppendVal_7be6379d83.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_sync_ts_electronAppendVal_7be6379d83.value, value_28)
                            finally:
                                _roots.heap.poll()
                        else:
                            try:
                                value_29 = local_t2p_l15253_f8adb679cd_7.get()
                                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                state.global_t2p_rt_node_fs_sync_ts_appendValue_19560_196f5efff6.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_fs_sync_ts_appendValue_19560_196f5efff6.value, value_30)
                            finally:
                                _roots.heap.poll()
                else:
                    pass
            try:
                value_31 = local_t2p_l15253_f8adb679cd_7.get()
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[0].append(value_32)
                return value_32
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_existsSyncCall_20_a35f520f57 = False
def fn_t2p_rt_node_fs_sync_ts_existsSyncCall_20_a35f520f57(state, local_t2p_l15254_68af68c106_0, local_t2p_l15255_18df342704_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_existsSyncCall_20_a35f520f57"
    global _linked_fn_t2p_rt_node_fs_sync_ts_existsSyncCall_20_a35f520f57, unit_17d8b380b5d6, unit_73e301235121, unit_767dd32693a4, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_fs_sync_ts_existsSyncCall_20_a35f520f57:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_fs_sync_ts_existsSyncCall_20_a35f520f57 = True
    with state._heap.frame(state, (local_t2p_l15254_68af68c106_0, local_t2p_l15255_18df342704_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15254_68af68c106_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l15256_6a25efac11_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l15256_6a25efac11_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 6
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: existsSync Buffer/URL/object validation requires its original path protocol")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l15256_6a25efac11_7.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 != 4
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = _Cell(False)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_17)
                        _roots.operands[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l15256_6a25efac11_7.get()
                        if value_19.tag != 4:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        value_21 = value_20.encode('utf-16-le')
                        def value_22(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_23 = value_22(value_21)
                        local_t2p_l15257_bcd9199433_23 = _roots.bind(_Cell(value_23))
                    finally:
                        _roots.heap.poll()
                    value_25 = _roots.keep(local_t2p_l15257_bcd9199433_23)
                    value_26 = _roots.keep(value_25)
                local_t2p_l15258_9b4ddf8274_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15259_fbff032a2a_27 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_29 = local_t2p_l15259_fbff032a2a_27
                            value_30 = local_t2p_l15258_9b4ddf8274_26.get()
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = len(value_31.cells)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            value_34 = float(value_33)
                            value_35 = value_29 < value_34
                            value_36 = value_35
                        finally:
                            _roots.heap.poll()
                        if not value_36:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_37 = local_t2p_l15258_9b4ddf8274_26.get()
                                _roots.operands[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l15259_fbff032a2a_27
                                value_40 = _roots.keep(value_39)
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_42 = value_38.cells[value_41].get()
                                value_43 = value_42 == 0.0
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_44 = _Cell(False)
                                        _roots.operands[-1].append(value_44)
                                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_44)
                                        _roots.operands[-1].append(value_45)
                                        _roots.operands[0].append(value_45)
                                        return value_45
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_46 = local_t2p_l15259_fbff032a2a_27
                                value_47 = value_46 + 1.0
                                local_t2p_l15259_fbff032a2a_27 = value_47
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_48 = local_t2p_l15255_18df342704_1.get()
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l15256_6a25efac11_7.get()
                    _roots.operands[-1].append(value_50)
                    if value_50.tag != 4:
                        raise PortableFault(1, None)
                    value_51 = value_50._read(0)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_b48f3fa3fa(state, value_52)
                    value_49 = value_53
                if value_49:
                    with _roots.heap.statement_context:
                        value_54 = _Cell("t2p: Electron existsSync ASAR lookup requires its archive provider")
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_54)
                        _roots.operands[-1].append(value_55)
                        _roots.operands[0].append(value_55)
                        return value_55
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = local_t2p_l15256_6a25efac11_7.get()
                _roots.operands[-1].append(value_56)
                if value_56.tag != 4:
                    raise PortableFault(1, None)
                value_57 = value_56._read(0)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(0.0)
                _roots.operands[-1].append(value_59)
                value_60 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_e2576f83d8(state, value_58, value_59)
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                value_63 = value_62 == ""
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_64)
                _roots.operands[-1].append(value_65)
                _roots.operands[0].append(value_65)
                return value_65
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_fsyncSyncCall_207_8d23de64f1 = False
def fn_t2p_rt_node_fs_sync_ts_fsyncSyncCall_207_8d23de64f1(state, local_t2p_l15260_acfcd6de7b_0):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_fsyncSyncCall_207_8d23de64f1"
    global _linked_fn_t2p_rt_node_fs_sync_ts_fsyncSyncCall_207_8d23de64f1, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_fs_sync_ts_fsyncSyncCall_207_8d23de64f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_fs_sync_ts_fsyncSyncCall_207_8d23de64f1 = True
    with state._heap.frame(state, (local_t2p_l15260_acfcd6de7b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15260_acfcd6de7b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(0.0)
                _roots.operands[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb(state, value_6)
                local_t2p_l15261_eaf0d74acd_7 = value_7
            with _roots.heap.statement_context:
                value_9 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15262_9cf2f28855_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l15262_9cf2f28855_9
                            value_12 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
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
                            with _roots.heap.statement_context:
                                value_19 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l15262_9cf2f28855_9
                                value_22 = _roots.keep(value_21)
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                value_27 = local_t2p_l15261_eaf0d74acd_7
                                value_28 = value_26 == value_27
                                if value_28:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_29 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                            _roots.operands[-1].append(value_29)
                                            if value_29 is None:
                                                raise PortableFault(1, None)
                                            value_30 = value_29.get()
                                            _roots.operands[-1].append(value_30)
                                            value_31 = local_t2p_l15262_9cf2f28855_9
                                            value_32 = _roots.keep(value_31)
                                            if math.isnan(value_32):
                                                value_32 = 0
                                            elif math.isinf(value_32):
                                                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                            else:
                                                value_32 = int(value_32)
                                            value_33 = int(value_32) & ((1 << 64) - 1)
                                            if value_33 < 0 or value_33 >= len(value_30.cells):
                                                raise PortableFault(1, None)
                                            value_34 = value_30.cells[value_33].get()
                                            _roots.operands[-1].append(value_34)
                                            if value_34 is None:
                                                raise PortableFault(1, None)
                                            value_35 = value_34.get()
                                            _roots.operands[-1].append(value_35)
                                            value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                                            _roots.operands[-1].append(value_36)
                                            value_37 = _Cell(value_36)
                                            _roots.operands[-1].append(value_37)
                                            value_38 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a6bcedfee7(state, value_37)
                                            _roots.operands[-1].append(value_38)
                                            local_t2p_l15263_e627c34d7f_38 = _roots.bind(_Cell(value_38))
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l15263_e627c34d7f_38.get()
                                            _roots.operands[-1].append(value_40)
                                            if value_40 is None:
                                                raise PortableFault(1, None)
                                            value_41 = value_40.get()
                                            _roots.operands[-1].append(value_41)
                                            value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                            value_43 = value_42 != ""
                                            if value_43:
                                                def value_44():
                                                    nonlocal local_t2p_l15261_eaf0d74acd_7, local_t2p_l15262_9cf2f28855_9
                                                    with _roots.heap.statement_context:
                                                        value_45 = local_t2p_l15263_e627c34d7f_38.get()
                                                        _roots.operands[-1].append(value_45)
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        _roots.operands[-1].append(value_46)
                                                        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                                        value_48 = _Cell(value_47)
                                                        _roots.operands[-1].append(value_48)
                                                        value_49 = _Cell("fsync")
                                                        _roots.operands[-1].append(value_49)
                                                        value_50 = _Cell("")
                                                        _roots.operands[-1].append(value_50)
                                                        value_51 = _Cell(False)
                                                        _roots.operands[-1].append(value_51)
                                                        value_52 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_48, value_49, value_50, value_51)
                                                        _roots.operands[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _roots.operands[-1].append(value_53)
                                                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_53)
                                                        _roots.operands[-1].append(value_54)
                                                        raise _Return(value_54)
                                                value_44()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_55)
                                            _roots.operands[0].append(value_55)
                                            return value_55
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_56 = local_t2p_l15262_9cf2f28855_9
                                value_57 = value_56 + 1.0
                                local_t2p_l15262_9cf2f28855_9 = value_57
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_58 = local_t2p_l15261_eaf0d74acd_7
                value_59 = value_58 < 3.0
                if value_59:
                    with _roots.heap.statement_context:
                        value_60 = _Cell("t2p: fsync of a standard stream descriptor requires its native stream protocol")
                        _roots.operands[-1].append(value_60)
                        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_60)
                        _roots.operands[-1].append(value_61)
                        _roots.operands[0].append(value_61)
                        return value_61
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = _Cell("EBADF")
                _roots.operands[-1].append(value_62)
                value_63 = _Cell("fsync")
                _roots.operands[-1].append(value_63)
                value_64 = _Cell("")
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(False)
                _roots.operands[-1].append(value_65)
                value_66 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_62, value_63, value_64, value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_67)
                _roots.operands[-1].append(value_68)
                _roots.operands[0].append(value_68)
                return value_68
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_unlinkSyncCall_21_d04e45f7c8 = False
def fn_t2p_rt_node_fs_sync_ts_unlinkSyncCall_21_d04e45f7c8(state, local_t2p_l15264_3c413ba4d1_0, local_t2p_l15265_3ddf1f2ac3_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_unlinkSyncCall_21_d04e45f7c8"
    global _linked_fn_t2p_rt_node_fs_sync_ts_unlinkSyncCall_21_d04e45f7c8, unit_17d8b380b5d6, unit_767dd32693a4, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_fs_sync_ts_unlinkSyncCall_21_d04e45f7c8:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_fs_sync_ts_unlinkSyncCall_21_d04e45f7c8 = True
    with state._heap.frame(state, (local_t2p_l15264_3c413ba4d1_0, local_t2p_l15265_3ddf1f2ac3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15264_3c413ba4d1_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l15266_fe1e6aeacc_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15265_3ddf1f2ac3_1.get()
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l15266_fe1e6aeacc_6.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("unlinkSync")
                        _roots.operands[-1].append(value_12)
                        value_13 = fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d(state, value_11, value_12)
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l15266_fe1e6aeacc_6.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_16)
                local_t2p_l15267_a822c206ff_17 = value_17
            with _roots.heap.statement_context:
                value_19 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l15267_a822c206ff_17
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_87c5b1a95f(state, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l15268_ff5a5494e2_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l15268_ff5a5494e2_22.get()
                _roots.operands[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _roots.operands[-1].append(value_25)
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                value_27 = value_26 != ""
                if value_27:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l15268_ff5a5494e2_22.get()
                        _roots.operands[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell("unlink")
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l15267_a822c206ff_17
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(True)
                        _roots.operands[-1].append(value_35)
                        value_36 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_31, value_32, value_34, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_37)
                        _roots.operands[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_observedBinding_2_527b52af27 = False
def fn_t2p_rt_node_fs_sync_ts_observedBinding_2_527b52af27(state, local_t2p_l15269_c856369689_0, local_t2p_l15270_2a9fc14f10_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_observedBinding_2_527b52af27"
    global _linked_fn_t2p_rt_node_fs_sync_ts_observedBinding_2_527b52af27, unit_1a29f43084bd, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_observedBinding_2_527b52af27:
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_observe_metadata_a0c81c114b as unit_1a29f43084bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_observedBinding_2_527b52af27 = True
    with state._heap.frame(state, (local_t2p_l15269_c856369689_0, local_t2p_l15270_2a9fc14f10_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15271_2acda9a667_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l15271_2acda9a667_2
                            value_5 = state.global_t2p_rt_node_fs_sync_ts_observedValues_20_523b4be406.get()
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
                                value_12 = state.global_t2p_rt_node_fs_sync_ts_observedValues_20_523b4be406.get()
                                _roots.operands[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l15271_2acda9a667_2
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
                                _roots.operands[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                value_20 = local_t2p_l15269_c856369689_0.get()
                                value_21 = value_19 == value_20
                                value_22 = value_21
                                if value_21:
                                    value_23 = state.global_t2p_rt_node_fs_sync_ts_observedValues_20_523b4be406.get()
                                    _roots.operands[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _roots.operands[-1].append(value_24)
                                    value_25 = local_t2p_l15271_2acda9a667_2
                                    value_26 = _roots.keep(value_25)
                                    if math.isnan(value_26):
                                        value_26 = 0
                                    elif math.isinf(value_26):
                                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                    else:
                                        value_26 = int(value_26)
                                    value_27 = int(value_26) & ((1 << 64) - 1)
                                    if value_27 < 0 or value_27 >= len(value_24.cells):
                                        raise PortableFault(1, None)
                                    value_28 = value_24.cells[value_27].get()
                                    _roots.operands[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _roots.operands[-1].append(value_29)
                                    value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                                    value_31 = local_t2p_l15270_2a9fc14f10_1.get()
                                    value_32 = value_30 == value_31
                                    value_22 = value_32
                                if value_22:
                                    try:
                                        value_33 = state.global_t2p_rt_node_fs_sync_ts_observedValues_20_523b4be406.get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l15271_2acda9a667_2
                                        value_36 = value_35
                                        if math.isnan(value_36):
                                            value_36 = 0
                                        elif math.isinf(value_36):
                                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                        else:
                                            value_36 = int(value_36)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        if value_37 < 0 or value_37 >= len(value_34.cells):
                                            raise PortableFault(1, None)
                                        value_38 = value_34.cells[value_37].get()
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                        _roots.operands[0].append(value_41)
                                        return value_41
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
                                value_42 = local_t2p_l15271_2acda9a667_2
                                value_43 = value_42 + 1.0
                                local_t2p_l15271_2acda9a667_2 = value_43
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_44 = local_t2p_l15270_2a9fc14f10_1.get()
                if value_44:
                    value_46 = state.global_t2p_rt_node_fs_observe_metadata_ts_elect_9b646d4f2f.get()
                    _roots.operands[-1].append(value_46)
                    value_45 = value_46
                else:
                    value_47 = state.global_t2p_rt_node_fs_observe_metadata_ts_nodeF_49ef5ea943.get()
                    _roots.operands[-1].append(value_47)
                    value_45 = value_47
                local_t2p_l15272_ede5e68c92_47 = _roots.bind(_Cell(value_45))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15273_2a4984a6db_48 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_50 = local_t2p_l15273_2a4984a6db_48
                            value_51 = local_t2p_l15272_ede5e68c92_47.get()
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            value_53 = len(value_52.cells)
                            value_54 = int(value_53) & ((1 << 64) - 1)
                            value_55 = float(value_54)
                            value_56 = value_50 < value_55
                            value_57 = value_56
                        finally:
                            _roots.heap.poll()
                        if not value_57:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_58 = local_t2p_l15272_ede5e68c92_47.get()
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    value_60 = local_t2p_l15273_2a4984a6db_48
                                    value_61 = value_60
                                    if math.isnan(value_61):
                                        value_61 = 0
                                    elif math.isinf(value_61):
                                        value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                    else:
                                        value_61 = int(value_61)
                                    value_62 = int(value_61) & ((1 << 64) - 1)
                                    if value_62 < 0 or value_62 >= len(value_59.cells):
                                        raise PortableFault(1, None)
                                    value_63 = value_59.cells[value_62].get()
                                    local_t2p_l15274_d2a0e77334_63 = _roots.bind(_Cell(value_63))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_65 = local_t2p_l15274_d2a0e77334_63.get()
                                    _roots.operands[-1].append(value_65)
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    _roots.operands[-1].append(value_66)
                                    value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                    value_68 = local_t2p_l15269_c856369689_0.get()
                                    value_69 = value_67 != value_68
                                    if value_69:
                                        def value_70():
                                            nonlocal local_t2p_l15273_2a4984a6db_48
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_70()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_71 = local_t2p_l15274_d2a0e77334_63.get()
                                    _roots.operands[-1].append(value_71)
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    _roots.operands[-1].append(value_72)
                                    value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                                    value_74 = _Cell(value_73)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = local_t2p_l15274_d2a0e77334_63.get()
                                    _roots.operands[-1].append(value_75)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    _roots.operands[-1].append(value_76)
                                    value_77 = (value_76._fields[2].get() if value_76._addressed & (1 << 2) else value_76._fields[2])
                                    value_78 = _Cell(value_77)
                                    _roots.operands[-1].append(value_78)
                                    value_79 = local_t2p_l15274_d2a0e77334_63.get()
                                    _roots.operands[-1].append(value_79)
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _roots.operands[-1].append(value_80)
                                    value_81 = (value_80._fields[3].get() if value_80._addressed & (1 << 3) else value_80._fields[3])
                                    value_82 = _Cell(value_81)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = local_t2p_l15274_d2a0e77334_63.get()
                                    _roots.operands[-1].append(value_83)
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    _roots.operands[-1].append(value_84)
                                    value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
                                    value_86 = _Cell(value_85)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(True)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = local_t2p_l15269_c856369689_0.get()
                                    value_89 = _Cell(value_88)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = local_t2p_l15270_2a9fc14f10_1.get()
                                    value_91 = _Cell(value_90)
                                    _roots.operands[-1].append(value_91)
                                    def value_92(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_93 = capture0.get()
                                            value_94 = _Cell(value_93)
                                            value_95 = capture1.get()
                                            value_96 = _Cell(value_95)
                                            return value_92(value_94, value_96)
                                        return _Function(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909, invoke, clone, state._function_code(fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909), (state, capture0, capture1,))
                                    value_97 = _roots.keep(value_92(value_89, value_91))
                                    value_98 = _Cell(value_97)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_74, value_78, value_82, value_86, value_87, value_98)
                                    _roots.operands[-1].append(value_99)
                                    local_t2p_l15275_09544cfbc4_99 = _roots.bind(_Cell(value_99))
                                with _roots.heap.statement_context:
                                    value_101 = state.global_t2p_rt_node_fs_sync_ts_observedValues_20_523b4be406.get()
                                    _roots.operands[-1].append(value_101)
                                    if value_101 is None:
                                        raise PortableFault(1, None)
                                    value_102 = value_101.get()
                                    _roots.operands[-1].append(value_102)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_103 = local_t2p_l15269_c856369689_0.get()
                                            value_104 = local_t2p_l15270_2a9fc14f10_1.get()
                                            value_105 = local_t2p_l15275_09544cfbc4_99.get()
                                            value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                            value_107 = Type_t2p_rt_node_fs_sync_ts_ObservedValue_200_8e18e0b39b(value_103, value_104, value_106)
                                            local_t2p_l15276_d6a0247f45_107 = _roots.bind(_Cell(value_107))
                                        finally:
                                            _roots.heap.poll()
                                        value_109 = _roots.keep(local_t2p_l15276_d6a0247f45_107)
                                        value_110 = _roots.keep(value_109)
                                    value_111 = _roots.keep(value_102.capacity)
                                    try:
                                        value_102.cells.append(_Cell(value_110))
                                        value_112 = _roots.keep(len(value_102.cells))
                                        value_102.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                                        if value_102.capacity != value_111:
                                            value_102.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                try:
                                    value_113 = local_t2p_l15275_09544cfbc4_99.get()
                                    value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                                    _roots.operands[0].append(value_114)
                                    return value_114
                                finally:
                                    _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_115 = local_t2p_l15273_2a4984a6db_48
                                value_116 = value_115 + 1.0
                                local_t2p_l15273_2a4984a6db_48 = value_116
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_117 = local_t2p_l15269_c856369689_0.get()
                value_118 = "t2p: synchronous filesystem callable metadata unavailable: " + value_117
                value_119 = _Cell(value_118)
                _roots.operands[-1].append(value_119)
                value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_119)
                _roots.operands[-1].append(value_120)
                _roots.operands[0].append(value_120)
                return value_120
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_writeSyncCall_229_4af0b8ee3c = False
def fn_t2p_rt_node_fs_sync_ts_writeSyncCall_229_4af0b8ee3c(state, local_t2p_l15277_56d68302cf_0):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_writeSyncCall_229_4af0b8ee3c"
    global _linked_fn_t2p_rt_node_fs_sync_ts_writeSyncCall_229_4af0b8ee3c, unit_232313f05355, unit_73e301235121, unit_74a4c8d757c9, unit_767dd32693a4, unit_8216e04c66d9, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_fs_sync_ts_writeSyncCall_229_4af0b8ee3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_fs_sync_ts_writeSyncCall_229_4af0b8ee3c = True
    with state._heap.frame(state, (local_t2p_l15277_56d68302cf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15277_56d68302cf_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(1.0)
                _roots.operands[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l15278_3566d7a46a_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15278_3566d7a46a_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 4
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l15278_3566d7a46a_5.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                        value_12 = value_11 == 6
                        if value_12:
                            with _roots.heap.statement_context:
                                value_13 = _Cell("t2p: writeSync binary data requires its ArrayBuffer view protocol")
                                _roots.operands[-1].append(value_13)
                                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                                _roots.operands[-1].append(value_14)
                                _roots.operands[0].append(value_14)
                                return value_14
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l15278_3566d7a46a_5.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_20)
                        value_22 = "The \"buffer\" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received " + value_21
                        value_23 = value_22 + ""
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_16, value_17, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l15277_56d68302cf_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(2.0)
                _roots.operands[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_29, value_30)
                _roots.operands[-1].append(value_31)
                local_t2p_l15279_3216f25f2b_31 = _roots.bind(_Cell(value_31))
            with _roots.heap.statement_context:
                value_33 = local_t2p_l15277_56d68302cf_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(3.0)
                _roots.operands[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_34, value_35)
                _roots.operands[-1].append(value_36)
                local_t2p_l15280_fe354ea058_36 = _roots.bind(_Cell(value_36))
            with _roots.heap.statement_context:
                value_38 = local_t2p_l15279_3216f25f2b_31.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._read_tag_37f69ecb266d05(value_38, _roots.operands[-1])
                value_40 = value_39 != 0
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l15279_3216f25f2b_31.get()
                    _roots.operands[-1].append(value_42)
                    value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                    value_44 = value_43 != 1
                    value_41 = value_44
                if value_41:
                    with _roots.heap.statement_context:
                        value_45 = _Cell("t2p: positioned writeSync requires its native offset operation")
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_45)
                        _roots.operands[-1].append(value_46)
                        _roots.operands[0].append(value_46)
                        return value_46
                else:
                    pass
            with _roots.heap.statement_context:
                value_47 = local_t2p_l15280_fe354ea058_36.get()
                _roots.operands[-1].append(value_47)
                value_48 = _storage._read_tag_37f69ecb266d05(value_47, _roots.operands[-1])
                value_49 = value_48 != 0
                value_50 = value_49
                if value_49:
                    value_51 = local_t2p_l15280_fe354ea058_36.get()
                    _roots.operands[-1].append(value_51)
                    value_52 = _storage._read_tag_37f69ecb266d05(value_51, _roots.operands[-1])
                    value_53 = value_52 == 4
                    value_54 = value_53
                    if value_53:
                        value_55 = local_t2p_l15280_fe354ea058_36.get()
                        _roots.operands[-1].append(value_55)
                        if value_55.tag != 4:
                            raise PortableFault(1, None)
                        value_56 = value_55._read(0)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, value_57)
                        value_59 = value_58 == "utf8"
                        value_60 = value_59
                        if not value_59:
                            value_61 = local_t2p_l15280_fe354ea058_36.get()
                            _roots.operands[-1].append(value_61)
                            if value_61.tag != 4:
                                raise PortableFault(1, None)
                            value_62 = value_61._read(0)
                            value_63 = _Cell(value_62)
                            _roots.operands[-1].append(value_63)
                            value_64 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, value_63)
                            value_65 = value_64 == "utf-8"
                            value_60 = value_65
                        value_54 = value_60
                    value_66 = _roots.keep(not (value_54))
                    value_50 = value_66
                if value_50:
                    with _roots.heap.statement_context:
                        value_67 = _Cell("t2p: writeSync encoding requires its original codec")
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_67)
                        _roots.operands[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
                else:
                    pass
            with _roots.heap.statement_context:
                value_69 = local_t2p_l15277_56d68302cf_0.get()
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(0.0)
                _roots.operands[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_70, value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = fn_t2p_rt_node_fs_sync_ts_descriptorNumber__7771c06dcb(state, value_73)
                local_t2p_l15281_51621da84a_74 = value_74
            with _roots.heap.statement_context:
                value_76 = local_t2p_l15278_3566d7a46a_5.get()
                _roots.operands[-1].append(value_76)
                if value_76.tag != 4:
                    raise PortableFault(1, None)
                value_77 = value_76._read(0)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_78)
                _roots.operands[-1].append(value_79)
                local_t2p_l15282_1de0530a8e_79 = _roots.bind(_Cell(value_79))
            with _roots.heap.statement_context:
                value_81 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                value_82 = local_t2p_l15281_51621da84a_74
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell("write")
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(False)
                _roots.operands[-1].append(value_85)
                value_86 = fn_t2p_rt_node_fs_sync_ts_appendDescriptor__3ec99539fd(state, value_83, value_84, value_85)
                _roots.operands[-1].append(value_86)
                local_t2p_l15283_bc1c62276a_86 = _roots.bind(_Cell(value_86))
            with _roots.heap.statement_context:
                value_88 = local_t2p_l15283_bc1c62276a_86.get()
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = local_t2p_l15282_1de0530a8e_79.get()
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(0.0)
                _roots.operands[-1].append(value_92)
                value_93 = local_t2p_l15282_1de0530a8e_79.get()
                _roots.operands[-1].append(value_93)
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                _roots.operands[-1].append(value_94)
                value_95 = _roots.keep(len(value_94.cells))
                value_96 = int(value_95) & ((1 << 64) - 1)
                value_97 = float(value_96)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_d8d51b4202(state, value_89, value_91, value_92, value_98)
                _roots.operands[-1].append(value_99)
                local_t2p_l15284_df6c8dd9a6_99 = _roots.bind(_Cell(value_99))
            with _roots.heap.statement_context:
                value_101 = local_t2p_l15284_df6c8dd9a6_99.get()
                _roots.operands[-1].append(value_101)
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                _roots.operands[-1].append(value_102)
                value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                value_104 = value_103 != ""
                if value_104:
                    with _roots.heap.statement_context:
                        value_105 = local_t2p_l15284_df6c8dd9a6_99.get()
                        _roots.operands[-1].append(value_105)
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105.get()
                        _roots.operands[-1].append(value_106)
                        value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                        value_108 = _Cell(value_107)
                        _roots.operands[-1].append(value_108)
                        value_109 = _Cell(False)
                        _roots.operands[-1].append(value_109)
                        value_110 = fn_t2p_rt_node_fs_sync_ts_appendWriteError__d8182df364(state, value_108, value_109)
                        _roots.operands[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _roots.operands[-1].append(value_111)
                        value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_111)
                        _roots.operands[-1].append(value_112)
                        _roots.operands[0].append(value_112)
                        return value_112
                else:
                    pass
            with _roots.heap.statement_context:
                value_113 = local_t2p_l15284_df6c8dd9a6_99.get()
                _roots.operands[-1].append(value_113)
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113.get()
                _roots.operands[-1].append(value_114)
                value_115 = (value_114._fields[3].get() if value_114._addressed & (1 << 3) else value_114._fields[3])
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_116)
                _roots.operands[-1].append(value_117)
                _roots.operands[0].append(value_117)
                return value_117
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_readFileSyncCall__cb4b1e62b4 = False
def fn_t2p_rt_node_fs_sync_ts_readFileSyncCall__cb4b1e62b4(state, local_t2p_l15285_c7d1550363_0, local_t2p_l15286_2b81a49a41_1):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_readFileSyncCall__cb4b1e62b4"
    global _linked_fn_t2p_rt_node_fs_sync_ts_readFileSyncCall__cb4b1e62b4, unit_17d8b380b5d6, unit_73e301235121, unit_74a4c8d757c9, unit_767dd32693a4, unit_8216e04c66d9, unit_898a9f7f16b7, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_fs_sync_ts_readFileSyncCall__cb4b1e62b4:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_node_runtime.runtime.units.runtime_source import node_write_options_6dc6e0aa5d as unit_898a9f7f16b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_fs_sync_ts_readFileSyncCall__cb4b1e62b4 = True
    with state._heap.frame(state, (local_t2p_l15285_c7d1550363_0, local_t2p_l15286_2b81a49a41_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15285_c7d1550363_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l15287_b4a47d0d11_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15286_2b81a49a41_1.get()
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l15287_b4a47d0d11_6.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("readFileSync")
                        _roots.operands[-1].append(value_12)
                        value_13 = fn_t2p_rt_node_fs_sync_ts_outsideArchive_78_badfa1507d(state, value_11, value_12)
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_14)
                local_t2p_l15288_9d51cdf3d8_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l15288_9d51cdf3d8_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 != 6
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("t2p: readFileSync options storage unavailable")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_19)
                        _roots.operands[-1].append(value_20)
                        raise _Return(value_20)
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l15288_9d51cdf3d8_14.get()
                _roots.operands[-1].append(value_21)
                if value_21.tag != 6:
                    raise PortableFault(1, None)
                value_22 = value_21._read(0)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("flag")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("r")
                _roots.operands[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(True)
                _roots.operands[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_23, value_24, value_27, value_28, value_29, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l15285_c7d1550363_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(1.0)
                _roots.operands[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_33, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l15288_9d51cdf3d8_14.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell("readFileSync")
                _roots.operands[-1].append(value_40)
                value_41 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00(state, value_36, value_39, value_40)
                _roots.operands[-1].append(value_41)
                local_t2p_l15289_dc58c27f15_41 = _roots.bind(_Cell(value_41))
            with _roots.heap.statement_context:
                value_43 = local_t2p_l15289_dc58c27f15_41.get()
                _roots.operands[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell("encoding")
                _roots.operands[-1].append(value_46)
                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_45, value_46)
                _roots.operands[-1].append(value_47)
                local_t2p_l15290_93bd300859_47 = _roots.bind(_Cell(value_47))
            try:
                value_49 = local_t2p_l15290_93bd300859_47.get()
                value_50 = _storage._read_tag_37f69ecb266d05(value_49, None)
                value_51 = value_50 == 4
                value_52 = value_51
                if value_51:
                    value_53 = local_t2p_l15290_93bd300859_47.get()
                    if value_53.tag != 4:
                        raise PortableFault(1, None)
                    value_54 = value_53._read(0)
                    value_55 = value_54 == "utf8"
                    value_52 = value_55
                local_t2p_l15291_dce2e54b92_55 = value_52
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_57 = local_t2p_l15291_dce2e54b92_55
                value_58 = _roots.keep(not (value_57))
                if value_58:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_59 = local_t2p_l15289_dc58c27f15_41.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell("encoding")
                            _roots.operands[-1].append(value_62)
                            value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                            _roots.operands[-1].append(value_63)
                            local_t2p_l15292_ebd223692b_63 = _roots.bind(_Cell(value_63))
                        try:
                            value_65 = local_t2p_l15292_ebd223692b_63.get()
                            value_66 = _storage._read_tag_37f69ecb266d05(value_65, None)
                            value_67 = value_66 == 4
                            value_68 = value_67
                            if value_67:
                                value_69 = local_t2p_l15292_ebd223692b_63.get()
                                if value_69.tag != 4:
                                    raise PortableFault(1, None)
                                value_70 = value_69._read(0)
                                value_71 = value_70 == "utf-8"
                                value_68 = value_71
                            local_t2p_l15291_dce2e54b92_55 = value_68
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_72 = local_t2p_l15291_dce2e54b92_55
                value_73 = _roots.keep(not (value_72))
                if value_73:
                    with _roots.heap.statement_context:
                        value_74 = _Cell("t2p: readFileSync requires its admitted lowercase UTF8 String path; Buffer and other dispatches remain separate")
                        _roots.operands[-1].append(value_74)
                        value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_74)
                        _roots.operands[-1].append(value_75)
                        raise _Return(value_75)
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l15287_b4a47d0d11_6.get()
                _roots.operands[-1].append(value_76)
                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = fn_t2p_rt_node_fs_sync_ts_isDescriptor_1389_5827ae5924(state, value_78)
                local_t2p_l15293_9b9c6dd26d_79 = value_79
            try:
                local_t2p_l15294_efa7dbf69b_80 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_82 = local_t2p_l15293_9b9c6dd26d_79
                value_83 = _roots.keep(not (value_82))
                if value_83:
                    with _roots.heap.statement_context:
                        value_84 = local_t2p_l15287_b4a47d0d11_6.get()
                        _roots.operands[-1].append(value_84)
                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_86)
                        local_t2p_l15294_efa7dbf69b_80 = value_87
                else:
                    pass
            with _roots.heap.statement_context:
                value_88 = local_t2p_l15289_dc58c27f15_41.get()
                _roots.operands[-1].append(value_88)
                value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell("flag")
                _roots.operands[-1].append(value_91)
                value_92 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_90, value_91)
                _roots.operands[-1].append(value_92)
                local_t2p_l15295_43ed907b35_92 = _roots.bind(_Cell(value_92))
            with _roots.heap.statement_context:
                value_94 = local_t2p_l15295_43ed907b35_92.get()
                _roots.operands[-1].append(value_94)
                value_95 = _storage._read_tag_37f69ecb266d05(value_94, _roots.operands[-1])
                value_96 = value_95 == 0
                value_97 = value_96
                if not value_96:
                    value_98 = local_t2p_l15295_43ed907b35_92.get()
                    _roots.operands[-1].append(value_98)
                    value_99 = _storage._read_tag_37f69ecb266d05(value_98, _roots.operands[-1])
                    value_100 = value_99 == 1
                    value_97 = value_100
                if value_97:
                    value_101 = "r"
                else:
                    value_102 = local_t2p_l15295_43ed907b35_92.get()
                    _roots.operands[-1].append(value_102)
                    value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                    _roots.operands[-1].append(value_103)
                    value_104 = _Cell(value_103)
                    _roots.operands[-1].append(value_104)
                    value_105 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_bd34220764(state, value_104)
                    value_101 = value_105
                local_t2p_l15296_36caea7474_105 = value_101
            with _roots.heap.statement_context:
                value_107 = fn_t2p_rt_node_fs_sync_ts_start_2609____e36be6e397(state)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_108 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(0.0, 0.0)
                        local_t2p_l15297_75e7a1592d_108 = _roots.bind(_Cell(value_108))
                    finally:
                        _roots.heap.poll()
                    value_110 = _roots.keep(local_t2p_l15297_75e7a1592d_108)
                    value_111 = _roots.keep(value_110)
                local_t2p_l15298_c024ee8005_111 = _roots.bind(_Cell(value_111))
            with _roots.heap.statement_context:
                value_113 = local_t2p_l15293_9b9c6dd26d_79
                if value_113:
                    with _roots.heap.statement_context:
                        value_114 = local_t2p_l15287_b4a47d0d11_6.get()
                        _roots.operands[-1].append(value_114)
                        value_115 = _storage._read_tag_37f69ecb266d05(value_114, _roots.operands[-1])
                        value_116 = value_115 == 3
                        if value_116:
                            value_118 = local_t2p_l15287_b4a47d0d11_6.get()
                            _roots.operands[-1].append(value_118)
                            if value_118.tag != 3:
                                raise PortableFault(1, None)
                            value_119 = value_118._read(0)
                            value_117 = value_119
                        else:
                            value_117 = 0.0
                        local_t2p_l15299_f2ca427a61_119 = value_117
                    try:
                        local_t2p_l15300_67d8ce9c61_120 = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l15301_5fac24f3ba_121 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_123 = local_t2p_l15301_5fac24f3ba_121
                                    value_124 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    value_126 = len(value_125.cells)
                                    value_127 = int(value_126) & ((1 << 64) - 1)
                                    value_128 = float(value_127)
                                    value_129 = value_123 < value_128
                                    value_130 = value_129
                                finally:
                                    _roots.heap.poll()
                                if not value_130:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_131 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                        _roots.operands[-1].append(value_131)
                                        if value_131 is None:
                                            raise PortableFault(1, None)
                                        value_132 = value_131.get()
                                        _roots.operands[-1].append(value_132)
                                        value_133 = local_t2p_l15301_5fac24f3ba_121
                                        value_134 = _roots.keep(value_133)
                                        if math.isnan(value_134):
                                            value_134 = 0
                                        elif math.isinf(value_134):
                                            value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                        else:
                                            value_134 = int(value_134)
                                        value_135 = int(value_134) & ((1 << 64) - 1)
                                        if value_135 < 0 or value_135 >= len(value_132.cells):
                                            raise PortableFault(1, None)
                                        value_136 = value_132.cells[value_135].get()
                                        _roots.operands[-1].append(value_136)
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136.get()
                                        _roots.operands[-1].append(value_137)
                                        value_138 = (value_137._fields[0].get() if value_137._addressed & (1 << 0) else value_137._fields[0])
                                        value_139 = local_t2p_l15299_f2ca427a61_119
                                        value_140 = value_138 == value_139
                                        if value_140:
                                            def value_141():
                                                nonlocal local_t2p_l15291_dce2e54b92_55, local_t2p_l15293_9b9c6dd26d_79, local_t2p_l15294_efa7dbf69b_80, local_t2p_l15296_36caea7474_105, local_t2p_l15299_f2ca427a61_119, local_t2p_l15300_67d8ce9c61_120, local_t2p_l15301_5fac24f3ba_121
                                                try:
                                                    value_142 = state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.get()
                                                    if value_142 is None:
                                                        raise PortableFault(1, None)
                                                    value_143 = value_142.get()
                                                    value_144 = local_t2p_l15301_5fac24f3ba_121
                                                    value_145 = value_144
                                                    if math.isnan(value_145):
                                                        value_145 = 0
                                                    elif math.isinf(value_145):
                                                        value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                                                    else:
                                                        value_145 = int(value_145)
                                                    value_146 = int(value_145) & ((1 << 64) - 1)
                                                    if value_146 < 0 or value_146 >= len(value_143.cells):
                                                        raise PortableFault(1, None)
                                                    value_147 = value_143.cells[value_146].get()
                                                    if value_147 is None:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147.get()
                                                    value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                                                    local_t2p_l15298_c024ee8005_111.value = value_149
                                                finally:
                                                    _roots.heap.poll()
                                                try:
                                                    local_t2p_l15300_67d8ce9c61_120 = True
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
                                        value_150 = local_t2p_l15301_5fac24f3ba_121
                                        value_151 = value_150 + 1.0
                                        local_t2p_l15301_5fac24f3ba_121 = value_151
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    with _roots.heap.statement_context:
                        value_152 = local_t2p_l15300_67d8ce9c61_120
                        value_153 = _roots.keep(not (value_152))
                        if value_153:
                            with _roots.heap.statement_context:
                                value_154 = local_t2p_l15299_f2ca427a61_119
                                value_155 = value_154 >= 0.0
                                value_156 = value_155
                                if value_155:
                                    value_157 = local_t2p_l15299_f2ca427a61_119
                                    value_158 = value_157 < 3.0
                                    value_156 = value_158
                                if value_156:
                                    with _roots.heap.statement_context:
                                        value_159 = _Cell("t2p: readFileSync standard descriptors require their stream protocol")
                                        _roots.operands[-1].append(value_159)
                                        value_160 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_159)
                                        _roots.operands[-1].append(value_160)
                                        raise _Return(value_160)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_161 = _Cell("EBADF")
                                _roots.operands[-1].append(value_161)
                                value_162 = _Cell("read")
                                _roots.operands[-1].append(value_162)
                                value_163 = _Cell("")
                                _roots.operands[-1].append(value_163)
                                value_164 = _Cell(False)
                                _roots.operands[-1].append(value_164)
                                value_165 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_161, value_162, value_163, value_164)
                                _roots.operands[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _roots.operands[-1].append(value_166)
                                value_167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_166)
                                _roots.operands[-1].append(value_167)
                                raise _Return(value_167)
                        else:
                            pass
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_168 = local_t2p_l15294_efa7dbf69b_80
                            value_169 = _Cell(value_168)
                            _roots.operands[-1].append(value_169)
                            value_170 = _Cell(438.0)
                            _roots.operands[-1].append(value_170)
                            value_171 = local_t2p_l15296_36caea7474_105
                            value_172 = _Cell(value_171)
                            _roots.operands[-1].append(value_172)
                            value_173 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_003608c025(state, value_169, value_170, value_172)
                            _roots.operands[-1].append(value_173)
                            local_t2p_l15302_dc0ac5abc7_173 = _roots.bind(_Cell(value_173))
                        with _roots.heap.statement_context:
                            value_175 = local_t2p_l15302_dc0ac5abc7_173.get()
                            _roots.operands[-1].append(value_175)
                            if value_175 is None:
                                raise PortableFault(1, None)
                            value_176 = value_175.get()
                            _roots.operands[-1].append(value_176)
                            value_177 = (value_176._fields[1].get() if value_176._addressed & (1 << 1) else value_176._fields[1])
                            value_178 = value_177 != ""
                            if value_178:
                                with _roots.heap.statement_context:
                                    value_179 = local_t2p_l15302_dc0ac5abc7_173.get()
                                    _roots.operands[-1].append(value_179)
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.get()
                                    _roots.operands[-1].append(value_180)
                                    value_181 = (value_180._fields[1].get() if value_180._addressed & (1 << 1) else value_180._fields[1])
                                    value_182 = _Cell(value_181)
                                    _roots.operands[-1].append(value_182)
                                    value_183 = _Cell("open")
                                    _roots.operands[-1].append(value_183)
                                    value_184 = local_t2p_l15294_efa7dbf69b_80
                                    value_185 = _Cell(value_184)
                                    _roots.operands[-1].append(value_185)
                                    value_186 = _Cell(True)
                                    _roots.operands[-1].append(value_186)
                                    value_187 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_182, value_183, value_185, value_186)
                                    _roots.operands[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _roots.operands[-1].append(value_188)
                                    value_189 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_188)
                                    _roots.operands[-1].append(value_189)
                                    raise _Return(value_189)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_190 = local_t2p_l15302_dc0ac5abc7_173.get()
                                    if value_190 is None:
                                        raise PortableFault(1, None)
                                    value_191 = value_190.get()
                                    value_192 = (value_191._fields[9].get() if value_191._addressed & (1 << 9) else value_191._fields[9])
                                    value_193 = local_t2p_l15302_dc0ac5abc7_173.get()
                                    if value_193 is None:
                                        raise PortableFault(1, None)
                                    value_194 = value_193.get()
                                    value_195 = (value_194._fields[10].get() if value_194._addressed & (1 << 10) else value_194._fields[10])
                                    value_196 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_192, value_195)
                                    local_t2p_l15303_0ad6e8c792_196 = _roots.bind(_Cell(value_196))
                                finally:
                                    _roots.heap.poll()
                                value_198 = _roots.keep(local_t2p_l15303_0ad6e8c792_196)
                                value_199 = _roots.keep(value_198)
                            local_t2p_l15298_c024ee8005_111.value = value_199
            with _roots.heap.statement_context:
                value_200 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            try:
                                local_t2p_l15304_34680097f0_201 = ""
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_203 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a(state)
                                _roots.operands[-1].append(value_203)
                                local_t2p_l15305_fdfc90a23f_203 = _roots.bind(_Cell(value_203))
                            with _roots.heap.statement_context:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_205 = True
                                        finally:
                                            _roots.heap.poll()
                                        if not value_205:
                                            break
                                        try:
                                            def value_206():
                                                nonlocal local_t2p_l15291_dce2e54b92_55, local_t2p_l15293_9b9c6dd26d_79, local_t2p_l15294_efa7dbf69b_80, local_t2p_l15296_36caea7474_105, local_t2p_l15304_34680097f0_201
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_207 = local_t2p_l15298_c024ee8005_111.get()
                                                        _roots.operands[-1].append(value_207)
                                                        value_208 = _Cell(value_207)
                                                        _roots.operands[-1].append(value_208)
                                                        value_209 = _Cell(8192.0)
                                                        _roots.operands[-1].append(value_209)
                                                        value_210 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_d4f1981e76(state, value_208, value_209)
                                                        _roots.operands[-1].append(value_210)
                                                        local_t2p_l15306_8770384f3f_210 = _roots.bind(_Cell(value_210))
                                                    with _roots.heap.statement_context:
                                                        value_212 = local_t2p_l15306_8770384f3f_210.get()
                                                        _roots.operands[-1].append(value_212)
                                                        if value_212 is None:
                                                            raise PortableFault(1, None)
                                                        value_213 = value_212.get()
                                                        _roots.operands[-1].append(value_213)
                                                        value_214 = (value_213._fields[1].get() if value_213._addressed & (1 << 1) else value_213._fields[1])
                                                        value_215 = value_214 != ""
                                                        if value_215:
                                                            with _roots.heap.statement_context:
                                                                value_216 = local_t2p_l15306_8770384f3f_210.get()
                                                                _roots.operands[-1].append(value_216)
                                                                if value_216 is None:
                                                                    raise PortableFault(1, None)
                                                                value_217 = value_216.get()
                                                                _roots.operands[-1].append(value_217)
                                                                value_218 = (value_217._fields[1].get() if value_217._addressed & (1 << 1) else value_217._fields[1])
                                                                value_219 = _Cell(value_218)
                                                                _roots.operands[-1].append(value_219)
                                                                value_220 = _Cell("read")
                                                                _roots.operands[-1].append(value_220)
                                                                value_221 = _Cell("")
                                                                _roots.operands[-1].append(value_221)
                                                                value_222 = _Cell(False)
                                                                _roots.operands[-1].append(value_222)
                                                                value_223 = fn_t2p_rt_node_fs_sync_ts_hostError_2752____b0deb6b71c(state, value_219, value_220, value_221, value_222)
                                                                _roots.operands[-1].append(value_223)
                                                                value_224 = _Cell(value_223)
                                                                _roots.operands[-1].append(value_224)
                                                                value_225 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_224)
                                                                _roots.operands[-1].append(value_225)
                                                                raise _Return(value_225)
                                                        else:
                                                            pass
                                                    try:
                                                        value_226 = local_t2p_l15306_8770384f3f_210.get()
                                                        if value_226 is None:
                                                            raise PortableFault(1, None)
                                                        value_227 = value_226.get()
                                                        value_228 = (value_227._fields[3].get() if value_227._addressed & (1 << 3) else value_227._fields[3])
                                                        value_229 = value_228 == 0.0
                                                        local_t2p_l15307_32a3a05327_229 = value_229
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_231 = local_t2p_l15304_34680097f0_201
                                                        value_232 = local_t2p_l15305_fdfc90a23f_203.get()
                                                        _roots.operands[-1].append(value_232)
                                                        value_233 = _Cell(value_232)
                                                        _roots.operands[-1].append(value_233)
                                                        value_234 = local_t2p_l15306_8770384f3f_210.get()
                                                        _roots.operands[-1].append(value_234)
                                                        if value_234 is None:
                                                            raise PortableFault(1, None)
                                                        value_235 = value_234.get()
                                                        _roots.operands[-1].append(value_235)
                                                        value_236 = (value_235._fields[9].get() if value_235._addressed & (1 << 9) else value_235._fields[9])
                                                        _roots.operands[-1].append(value_236)
                                                        value_237 = _Cell(value_236)
                                                        _roots.operands[-1].append(value_237)
                                                        value_238 = local_t2p_l15307_32a3a05327_229
                                                        value_239 = _Cell(value_238)
                                                        _roots.operands[-1].append(value_239)
                                                        value_240 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9(state, value_233, value_237, value_239)
                                                        value_241 = value_231 + value_240
                                                        local_t2p_l15304_34680097f0_201 = value_241
                                                    with _roots.heap.statement_context:
                                                        value_242 = local_t2p_l15307_32a3a05327_229
                                                        if value_242:
                                                            with _roots.heap.statement_context:
                                                                value_243 = local_t2p_l15304_34680097f0_201
                                                                value_244 = _Cell(value_243)
                                                                _roots.operands[-1].append(value_244)
                                                                value_245 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_244)
                                                                _roots.operands[-1].append(value_245)
                                                                raise _Return(value_245)
                                                        else:
                                                            pass
                                            value_206()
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
                    except _Thrown as value_201:
                        raise
                except BaseException as value_201:
                    value_200 = value_201
                if not isinstance(value_200, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_200):
                            with _roots.heap.statement_context:
                                value_246 = local_t2p_l15293_9b9c6dd26d_79
                                value_247 = _roots.keep(not (value_246))
                                if value_247:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_248 = local_t2p_l15298_c024ee8005_111.get()
                                            _roots.operands[-1].append(value_248)
                                            value_249 = _Cell(value_248)
                                            _roots.operands[-1].append(value_249)
                                            value_250 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_b0d766b7db(state, value_249)
                                            _roots.operands[-1].append(value_250)
                                            local_t2p_l15308_b7cad90401_250 = _roots.bind(_Cell(value_250))
                                        with _roots.heap.statement_context:
                                            value_252 = local_t2p_l15308_b7cad90401_250.get()
                                            _roots.operands[-1].append(value_252)
                                            if value_252 is None:
                                                raise PortableFault(1, None)
                                            value_253 = value_252.get()
                                            _roots.operands[-1].append(value_253)
                                            value_254 = (value_253._fields[1].get() if value_253._addressed & (1 << 1) else value_253._fields[1])
                                            value_255 = value_254 != ""
                                            if value_255:
                                                def value_256():
                                                    nonlocal local_t2p_l15291_dce2e54b92_55, local_t2p_l15293_9b9c6dd26d_79, local_t2p_l15294_efa7dbf69b_80, local_t2p_l15296_36caea7474_105
                                                    with _roots.heap.statement_context:
                                                        value_257 = _Cell("t2p: readFileSync native close assertion requires its fatal-host profile")
                                                        _roots.operands[-1].append(value_257)
                                                        value_258 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_257)
                                                        _roots.operands[-1].append(value_258)
                                                value_256()
                                            else:
                                                pass
                                else:
                                    pass
                    except BaseException as value_201:
                        value_200 = value_201
                if value_200 is not None:
                    raise value_200
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_108_3ee648d6a3(state, local_t2p_l15309_6cb3647a3c_0, local_t2p_l15310_925cd4fbd6_1, local_t2p_l15311_29193ef3d1_2, local_t2p_l15312_95f25eec69_3):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_108_3ee648d6a3"
    with state._heap.frame(state, (local_t2p_l15309_6cb3647a3c_0, local_t2p_l15310_925cd4fbd6_1, local_t2p_l15311_29193ef3d1_2, local_t2p_l15312_95f25eec69_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15311_29193ef3d1_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15312_95f25eec69_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fs_sync_ts_electronOpenSyncC_09938146be(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_112_dc006eb6bb(state, local_t2p_l15313_db4088e46e_0, local_t2p_l15314_e23da487d7_1, local_t2p_l15315_3fcf9d23f2_2, local_t2p_l15316_f65dfa23fe_3):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_112_dc006eb6bb"
    with state._heap.frame(state, (local_t2p_l15313_db4088e46e_0, local_t2p_l15314_e23da487d7_1, local_t2p_l15315_3fcf9d23f2_2, local_t2p_l15316_f65dfa23fe_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15315_3fcf9d23f2_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15316_f65dfa23fe_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fs_sync_ts_electronRmSyncCal_4fe111bbcd(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_121_303b210cdc(state, local_t2p_l15317_05dd83c0eb_0, local_t2p_l15318_ed40563614_1, local_t2p_l15319_6d9bb76b27_2, local_t2p_l15320_284c14370d_3):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_121_303b210cdc"
    with state._heap.frame(state, (local_t2p_l15317_05dd83c0eb_0, local_t2p_l15318_ed40563614_1, local_t2p_l15319_6d9bb76b27_2, local_t2p_l15320_284c14370d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15319_6d9bb76b27_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15320_284c14370d_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fs_sync_ts_nodeOpenSyncCall__f3eb8bf632(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_123_24478fefd9(state, local_t2p_l15321_9a52ac1e32_0, local_t2p_l15322_a36d5bb4d3_1, local_t2p_l15323_fa927a1dd3_2, local_t2p_l15324_ebcc639288_3):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_123_24478fefd9"
    with state._heap.frame(state, (local_t2p_l15321_9a52ac1e32_0, local_t2p_l15322_a36d5bb4d3_1, local_t2p_l15323_fa927a1dd3_2, local_t2p_l15324_ebcc639288_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15323_fa927a1dd3_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15324_ebcc639288_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fs_sync_ts_nodeCloseSyncCall_72534a7e75(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_126_2064480d23(state, local_t2p_l15325_f3d36927cd_0, local_t2p_l15326_2d5266c3ec_1, local_t2p_l15327_59590cfaa0_2, local_t2p_l15328_c9bf0e0489_3):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_126_2064480d23"
    with state._heap.frame(state, (local_t2p_l15325_f3d36927cd_0, local_t2p_l15326_2d5266c3ec_1, local_t2p_l15327_59590cfaa0_2, local_t2p_l15328_c9bf0e0489_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15327_59590cfaa0_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15328_c9bf0e0489_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fs_sync_ts_nodeRmSyncCall_70_7babc9845d(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_198_f019d12126(state, local_t2p_l15329_0db41454cb_0, local_t2p_l15330_243929b819_1, local_t2p_l15331_c823d5ab27_2, local_t2p_l15332_b6f2f02150_3, local_t2p_l15333_04a8c2b273_4):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_198_f019d12126"
    with state._heap.frame(state, (local_t2p_l15329_0db41454cb_0, local_t2p_l15330_243929b819_1, local_t2p_l15331_c823d5ab27_2, local_t2p_l15332_b6f2f02150_3, local_t2p_l15333_04a8c2b273_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15333_04a8c2b273_4.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15329_0db41454cb_0.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fs_sync_ts_appendFileCall_15_9433f1a525(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909 = False
def fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909(state, local_t2p_l15334_54258c8410_0, local_t2p_l15335_fa41283b66_1, local_t2p_l15336_d08ad5cbe3_2, local_t2p_l15337_cfdab88bc0_3, local_t2p_l15338_b63731aa9a_4, local_t2p_l15339_f8f80ca517_5):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909"
    global _linked_fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909, unit_73e301235121, unit_82c885428133, unit_898a9f7f16b7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_mkdir_sync_d885162b82 as unit_82c885428133
        from pcc_node_runtime.runtime.units.runtime_source import node_write_options_6dc6e0aa5d as unit_898a9f7f16b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_fs_sync_ts_t2p_static_fn_220_b504fab909 = True
    with state._heap.frame(state, (local_t2p_l15334_54258c8410_0, local_t2p_l15335_fa41283b66_1, local_t2p_l15336_d08ad5cbe3_2, local_t2p_l15337_cfdab88bc0_3, local_t2p_l15338_b63731aa9a_4, local_t2p_l15339_f8f80ca517_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15334_54258c8410_0.get()
                value_8 = value_7 == "existsSync"
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l15335_fa41283b66_1.get()
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = fn_t2p_rt_node_fs_sync_ts_existsSyncCall_20_a35f520f57(state, value_10, value_12)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l15334_54258c8410_0.get()
                value_15 = value_14 == "fsyncSync"
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = fn_t2p_rt_node_fs_sync_ts_fsyncSyncCall_207_8d23de64f1(state, value_17)
                        _roots.operands[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l15334_54258c8410_0.get()
                value_20 = value_19 == "unlinkSync"
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l15335_fa41283b66_1.get()
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = fn_t2p_rt_node_fs_sync_ts_unlinkSyncCall_21_d04e45f7c8(state, value_22, value_24)
                        _roots.operands[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l15334_54258c8410_0.get()
                value_27 = value_26 == "mkdirSync"
                if value_27:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_82c885428133.fn_t2p_rt_node_mkdir_sync_ts_nodeMkdirSyncC_e1f12f4341(state, value_29)
                        _roots.operands[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
                else:
                    pass
            with _roots.heap.statement_context:
                value_31 = local_t2p_l15334_54258c8410_0.get()
                value_32 = value_31 == "writeFileSync"
                if value_32:
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(0.0)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_34, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(1.0)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_39, value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(2.0)
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_44, value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeWriteOp_cdaaa1642f(state, value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = local_t2p_l15335_fa41283b66_1.get()
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell("writeFileSync")
                        _roots.operands[-1].append(value_52)
                        value_53 = fn_t2p_rt_node_fs_sync_ts_writeFileNormaliz_407d07184a(state, value_37, value_42, value_49, value_51, value_52)
                        _roots.operands[-1].append(value_53)
                        _roots.operands[0].append(value_53)
                        return value_53
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l15334_54258c8410_0.get()
                value_55 = value_54 == "writeSync"
                if value_55:
                    with _roots.heap.statement_context:
                        value_56 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = fn_t2p_rt_node_fs_sync_ts_writeSyncCall_229_4af0b8ee3c(state, value_57)
                        _roots.operands[-1].append(value_58)
                        _roots.operands[0].append(value_58)
                        return value_58
                else:
                    pass
            with _roots.heap.statement_context:
                value_59 = local_t2p_l15334_54258c8410_0.get()
                value_60 = value_59 == "readFileSync"
                if value_60:
                    with _roots.heap.statement_context:
                        value_61 = local_t2p_l15339_f8f80ca517_5.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l15335_fa41283b66_1.get()
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = fn_t2p_rt_node_fs_sync_ts_readFileSyncCall__cb4b1e62b4(state, value_62, value_64)
                        _roots.operands[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l15334_54258c8410_0.get()
                value_67 = "t2p: synchronous filesystem operation needs its source runtime: " + value_66
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_68)
                _roots.operands[-1].append(value_69)
                _roots.operands[0].append(value_69)
                return value_69
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_descriptors_2572__9c254a5977(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_descriptors_2572__9c254a5977"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46294_4082d2a60b_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46294_4082d2a60b_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_sync_ts_electronOpenValue_144ee2330b = False
def fn_t2p_rt_node_fs_sync_ts_electronOpenValue_144ee2330b(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_electronOpenValue_144ee2330b"
    global _linked_fn_t2p_rt_node_fs_sync_ts_electronOpenValue_144ee2330b, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_electronOpenValue_144ee2330b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_electronOpenValue_144ee2330b = True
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

_linked_fn_t2p_rt_node_fs_sync_ts_electronRmValue_1_2dc4d2ad11 = False
def fn_t2p_rt_node_fs_sync_ts_electronRmValue_1_2dc4d2ad11(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_electronRmValue_1_2dc4d2ad11"
    global _linked_fn_t2p_rt_node_fs_sync_ts_electronRmValue_1_2dc4d2ad11, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_electronRmValue_1_2dc4d2ad11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_electronRmValue_1_2dc4d2ad11 = True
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

_linked_fn_t2p_rt_node_fs_sync_ts_openValue_11460___5882bfb25e = False
def fn_t2p_rt_node_fs_sync_ts_openValue_11460___5882bfb25e(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_openValue_11460___5882bfb25e"
    global _linked_fn_t2p_rt_node_fs_sync_ts_openValue_11460___5882bfb25e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_openValue_11460___5882bfb25e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_openValue_11460___5882bfb25e = True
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

_linked_fn_t2p_rt_node_fs_sync_ts_closeValue_11496__9ddbdba576 = False
def fn_t2p_rt_node_fs_sync_ts_closeValue_11496__9ddbdba576(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_closeValue_11496__9ddbdba576"
    global _linked_fn_t2p_rt_node_fs_sync_ts_closeValue_11496__9ddbdba576, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_closeValue_11496__9ddbdba576:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_closeValue_11496__9ddbdba576 = True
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

_linked_fn_t2p_rt_node_fs_sync_ts_rmValue_11533___i_e87f09755c = False
def fn_t2p_rt_node_fs_sync_ts_rmValue_11533___i_e87f09755c(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_rmValue_11533___i_e87f09755c"
    global _linked_fn_t2p_rt_node_fs_sync_ts_rmValue_11533___i_e87f09755c, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_rmValue_11533___i_e87f09755c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_rmValue_11533___i_e87f09755c = True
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

_linked_fn_t2p_rt_node_fs_sync_ts_appendValue_19560_214804983a = False
def fn_t2p_rt_node_fs_sync_ts_appendValue_19560_214804983a(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_appendValue_19560_214804983a"
    global _linked_fn_t2p_rt_node_fs_sync_ts_appendValue_19560_214804983a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_appendValue_19560_214804983a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_appendValue_19560_214804983a = True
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

_linked_fn_t2p_rt_node_fs_sync_ts_electronAppendVal_983fb82546 = False
def fn_t2p_rt_node_fs_sync_ts_electronAppendVal_983fb82546(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_electronAppendVal_983fb82546"
    global _linked_fn_t2p_rt_node_fs_sync_ts_electronAppendVal_983fb82546, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fs_sync_ts_electronAppendVal_983fb82546:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fs_sync_ts_electronAppendVal_983fb82546 = True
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

def fn_t2p_rt_node_fs_sync_ts_observedValues_20_2af1262f16(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_observedValues_20_2af1262f16"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46295_f8a8b165be_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46295_f8a8b165be_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_460cbad57e(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_460cbad57e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_descriptors_2572__9c254a5977(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_3f7831b26f(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_3f7831b26f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_electronOpenValue_144ee2330b(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_c02878e90d(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_c02878e90d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_electronRmValue_1_2dc4d2ad11(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_e0cc425fba(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_e0cc425fba"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_openValue_11460___5882bfb25e(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_68986ed6a5(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_68986ed6a5"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_closeValue_11496__9ddbdba576(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_da03e2f501(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_da03e2f501"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_rmValue_11533___i_e87f09755c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_c5d8382c18(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_c5d8382c18"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_appendValue_19560_214804983a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_512a4b5efe(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_512a4b5efe"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_electronAppendVal_983fb82546(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_1bc2c1308d(state):
    "Generated function: fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_1bc2c1308d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_sync_ts_observedValues_20_2af1262f16(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
