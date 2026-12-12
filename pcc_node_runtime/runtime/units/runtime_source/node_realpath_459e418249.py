# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_realpath_ts_SeenLink_1156____7e50af946b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566373236353631366337303631373436383566373437335f733533363536353665346336393665366235663331333133353336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_deviceLow_cb839a1b57(self):
        return self._cell(0)

    @property
    def _slot_deviceHigh_e806bf58a0(self):
        return self._cell(1)

    @property
    def _slot_inodeLow_6e24672d71(self):
        return self._cell(2)

    @property
    def _slot_inodeHigh_0eac2b1ba0(self):
        return self._cell(3)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(4)

_linked_fn_t2p_rt_node_realpath_ts_key_1340____34962fde6f = False
def fn_t2p_rt_node_realpath_ts_key_1340____34962fde6f(state):
    "Generated function: fn_t2p_rt_node_realpath_ts_key_1340____34962fde6f"
    global _linked_fn_t2p_rt_node_realpath_ts_key_1340____34962fde6f, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node_realpath_ts_key_1340____34962fde6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node_realpath_ts_key_1340____34962fde6f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_realpath_ts_cacheSymbol_1253_d389f58ff1.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f(state)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_8 = _Cell("realpathCacheKey")
                                _roots.operands[-1].append(value_8)
                                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_8)
                                _roots.operands[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = _roots.keep(_Vector([value_10], 1))
                                local_t2p_l15067_c38fef5de7_11 = _roots.bind(_Cell(value_11))
                            value_13 = _roots.keep(local_t2p_l15067_c38fef5de7_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_5, value_7, value_15)
                        _roots.operands[-1].append(value_16)
                        state.global_t2p_rt_node_realpath_ts_cacheSymbol_1253_d389f58ff1.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_realpath_ts_cacheSymbol_1253_d389f58ff1.value, value_16)
                else:
                    pass
            try:
                value_17 = state.global_t2p_rt_node_realpath_ts_cacheSymbol_1253_d389f58ff1.get()
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[0].append(value_18)
                return value_18
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f = False
def fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f(state, local_t2p_l15068_75e6879e50_0) -> str:
    "Generated function: fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f"
    global _linked_fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f, unit_73e301235121, unit_c81cdb2f98dd
    if not _linked_fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c81cdb2f98dd
        _linked_fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f = True
    with state._heap.frame(state, (local_t2p_l15068_75e6879e50_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("resolve")
                _roots.operands[-1].append(value_2)
                value_3 = local_t2p_l15068_75e6879e50_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_c81cdb2f98dd.fn_t2p_rt_node_path_ts_jsNodePathCall_829___89096ce9c7(state, value_2, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l15069_760d4b9264_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15069_760d4b9264_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 4
                if value_9:
                    try:
                        value_10 = local_t2p_l15069_760d4b9264_5.get()
                        if value_10.tag != 4:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        return value_11
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = _Cell("t2p: POSIX resolve returned no String")
                _roots.operands[-1].append(value_12)
                value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                _roots.operands[-1].append(value_13)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_realpath_ts_kind_1693____94fe68b0b6(state, local_t2p_l15070_ea0a71810d_0) -> float:
    "Generated function: fn_t2p_rt_node_realpath_ts_kind_1693____94fe68b0b6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l15070_ea0a71810d_0.get()
            if 65536.0 == 0.0:
                value_3 = float('nan')
            else:
                try:
                    value_3 = math.fmod(value_2, 65536.0)
                except ValueError:
                    value_3 = float('nan')
            value_4 = local_t2p_l15070_ea0a71810d_0.get()
            if 4096.0 == 0.0:
                value_5 = float('nan')
            else:
                try:
                    value_5 = math.fmod(value_4, 4096.0)
                except ValueError:
                    value_5 = float('nan')
            value_6 = value_3 - value_5
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l15070_ea0a71810d_0, _leaf_result))

def fn_t2p_rt_node_realpath_ts_same_1757____c06981da81(state, local_t2p_l15071_44cbb2dd0e_0, local_t2p_l15072_59d47c5724_1) -> bool:
    "Generated function: fn_t2p_rt_node_realpath_ts_same_1757____c06981da81"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l15071_44cbb2dd0e_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
            value_6 = local_t2p_l15072_59d47c5724_1.get()
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6.get()
            value_8 = (value_7._fields[10].get() if value_7._addressed & (1 << 10) else value_7._fields[10])
            value_9 = value_5 == value_8
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l15071_44cbb2dd0e_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = local_t2p_l15072_59d47c5724_1.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[11].get() if value_15._addressed & (1 << 11) else value_15._fields[11])
                value_17 = value_13 == value_16
                value_10 = value_17
            value_18 = value_10
            if value_10:
                value_19 = local_t2p_l15071_44cbb2dd0e_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                value_22 = local_t2p_l15072_59d47c5724_1.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[12].get() if value_23._addressed & (1 << 12) else value_23._fields[12])
                value_25 = value_21 == value_24
                value_18 = value_25
            value_26 = value_18
            if value_18:
                value_27 = local_t2p_l15071_44cbb2dd0e_0.get()
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                value_30 = local_t2p_l15072_59d47c5724_1.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[13].get() if value_31._addressed & (1 << 13) else value_31._fields[13])
                value_33 = value_29 == value_32
                value_26 = value_33
            _leaf_result = value_26
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l15071_44cbb2dd0e_0, local_t2p_l15072_59d47c5724_1, _leaf_result))

_linked_fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3 = False
def fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3(state, local_t2p_l15073_e5b50cca11_0, local_t2p_l15074_bb3694e0b4_1, local_t2p_l15075_2da0ee1415_2):
    "Generated function: fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3"
    global _linked_fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3, unit_17d8b380b5d6, unit_4140921543a1, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3 = True
    with state._heap.frame(state, (local_t2p_l15073_e5b50cca11_0, local_t2p_l15074_bb3694e0b4_1, local_t2p_l15075_2da0ee1415_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l15073_e5b50cca11_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15074_bb3694e0b4_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15075_2da0ee1415_2.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, value_5, value_7, value_9, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_realpath_ts_nodeRealpathSync_dac3db4179 = False
def fn_t2p_rt_node_realpath_ts_nodeRealpathSync_dac3db4179(state, local_t2p_l15076_426ed3be5c_0, local_t2p_l15077_6283c4f2c3_1):
    "Generated function: fn_t2p_rt_node_realpath_ts_nodeRealpathSync_dac3db4179"
    global _linked_fn_t2p_rt_node_realpath_ts_nodeRealpathSync_dac3db4179, unit_17d8b380b5d6, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_74a4c8d757c9, unit_767dd32693a4, unit_8216e04c66d9, unit_898a9f7f16b7, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_afafec92a2a5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_realpath_ts_nodeRealpathSync_dac3db4179:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_node_runtime.runtime.units.runtime_source import node_write_options_6dc6e0aa5d as unit_898a9f7f16b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_realpath_ts_nodeRealpathSync_dac3db4179 = True
    with state._heap.frame(state, (local_t2p_l15076_426ed3be5c_0, local_t2p_l15077_6283c4f2c3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15076_426ed3be5c_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l15078_4bad728f23_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15077_6283c4f2c3_1.get()
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l15078_4bad728f23_6.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                    value_12 = value_11 == 6
                    value_13 = value_12
                    if not value_12:
                        value_14 = local_t2p_l15078_4bad728f23_6.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                        value_16 = value_15 == 4
                        value_17 = value_16
                        if value_16:
                            value_18 = local_t2p_l15078_4bad728f23_6.get()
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
                        value_22 = _Cell("t2p: Electron realpathSync ASAR/Buffer/URL input requires its original protocol")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l15076_426ed3be5c_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_30, value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("realpathSync")
                _roots.operands[-1].append(value_37)
                value_38 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00(state, value_28, value_36, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l15079_75a6cdaf71_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                value_40 = local_t2p_l15078_4bad728f23_6.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                value_42 = value_41 == 6
                if value_42:
                    with _roots.heap.statement_context:
                        value_43 = _Cell("t2p: realpathSync object/URL/Buffer conversion requires its original protocol")
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_43)
                        _roots.operands[-1].append(value_44)
                        _roots.operands[0].append(value_44)
                        return value_44
                else:
                    pass
            with _roots.heap.statement_context:
                value_45 = local_t2p_l15078_4bad728f23_6.get()
                _roots.operands[-1].append(value_45)
                value_46 = _storage._read_tag_37f69ecb266d05(value_45, _roots.operands[-1])
                value_47 = value_46 == 4
                if value_47:
                    value_49 = local_t2p_l15078_4bad728f23_6.get()
                    _roots.operands[-1].append(value_49)
                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                    _roots.operands[-1].append(value_50)
                    value_48 = value_50
                else:
                    value_51 = local_t2p_l15078_4bad728f23_6.get()
                    _roots.operands[-1].append(value_51)
                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                    _roots.operands[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _roots.operands[-1].append(value_53)
                    value_54 = _Cell("")
                    _roots.operands[-1].append(value_54)
                    value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = _Cell(value_55)
                    _roots.operands[-1].append(value_56)
                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_53, value_56)
                    _roots.operands[-1].append(value_57)
                    value_48 = value_57
                local_t2p_l15080_4ba1778f36_57 = _roots.bind(_Cell(value_48))
            with _roots.heap.statement_context:
                value_59 = local_t2p_l15080_4ba1778f36_57.get()
                _roots.operands[-1].append(value_59)
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_61)
                local_t2p_l15081_949dbd6ece_62 = value_62
            with _roots.heap.statement_context:
                value_64 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                value_65 = value_64 != "macos"
                if value_65:
                    with _roots.heap.statement_context:
                        value_66 = _Cell("t2p: realpathSync requires its qualified executing platform")
                        _roots.operands[-1].append(value_66)
                        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_66)
                        _roots.operands[-1].append(value_67)
                        _roots.operands[0].append(value_67)
                        return value_67
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_68 = local_t2p_l15081_949dbd6ece_62
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = _roots.keep(_Vector([value_71], 1))
                        local_t2p_l15082_1e8816fb10_72 = _roots.bind(_Cell(value_72))
                    value_74 = _roots.keep(local_t2p_l15082_1e8816fb10_72)
                    value_75 = _roots.keep(value_74)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f(state, value_76)
                local_t2p_l15083_4477312fc4_77 = value_77
            with _roots.heap.statement_context:
                value_79 = local_t2p_l15079_75a6cdaf71_38.get()
                _roots.operands[-1].append(value_79)
                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = fn_t2p_rt_node_realpath_ts_key_1340____34962fde6f(state)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_81, value_83)
                _roots.operands[-1].append(value_84)
                local_t2p_l15084_b43a32394f_84 = _roots.bind(_Cell(value_84))
            with _roots.heap.statement_context:
                value_86 = local_t2p_l15084_b43a32394f_84.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._read_tag_37f69ecb266d05(value_86, _roots.operands[-1])
                value_88 = value_87 != 0
                value_89 = value_88
                if value_88:
                    value_90 = local_t2p_l15084_b43a32394f_84.get()
                    _roots.operands[-1].append(value_90)
                    value_91 = _storage._read_tag_37f69ecb266d05(value_90, _roots.operands[-1])
                    value_92 = value_91 != 1
                    value_89 = value_92
                if value_89:
                    with _roots.heap.statement_context:
                        value_93 = _Cell("t2p: realpathSync external cache objects require their original protocol")
                        _roots.operands[-1].append(value_93)
                        value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_93)
                        _roots.operands[-1].append(value_94)
                        _roots.operands[0].append(value_94)
                        return value_94
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_95 = _Vector([], 0)
                        local_t2p_l15085_2178d7b8a1_95 = _roots.bind(_Cell(value_95))
                    finally:
                        _roots.heap.poll()
                    value_97 = _roots.keep(local_t2p_l15085_2178d7b8a1_95)
                    value_98 = _roots.keep(value_97)
                local_t2p_l15086_ab416436d1_98 = _roots.bind(_Cell(value_98))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_100 = _Vector([], 0)
                        local_t2p_l15087_ec7ac0aba0_100 = _roots.bind(_Cell(value_100))
                    finally:
                        _roots.heap.poll()
                    value_102 = _roots.keep(local_t2p_l15087_ec7ac0aba0_100)
                    value_103 = _roots.keep(value_102)
                local_t2p_l15088_f6bf496a88_103 = _roots.bind(_Cell(value_103))
            try:
                local_t2p_l15089_0af2b1347b_104 = "/"
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l15090_3ec0563839_105 = 1.0
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l15091_606351b221_106 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    with _roots.heap.statement_context:
                        value_108 = local_t2p_l15090_3ec0563839_105
                        with _roots.heap.scope_context:
                            try:
                                value_109 = local_t2p_l15083_4477312fc4_77
                                value_110 = value_109.encode('utf-16-le')
                                def value_111(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_112 = value_111(value_110)
                                local_t2p_l15092_944aea3923_112 = _roots.bind(_Cell(value_112))
                            finally:
                                _roots.heap.poll()
                            value_114 = _roots.keep(local_t2p_l15092_944aea3923_112)
                            value_115 = _roots.keep(value_114)
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        _roots.operands[-1].append(value_116)
                        value_117 = _roots.keep(len(value_116.cells))
                        value_118 = int(value_117) & ((1 << 64) - 1)
                        value_119 = float(value_118)
                        value_120 = value_108 < value_119
                        value_121 = value_120
                    if not value_121:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_122 = local_t2p_l15083_4477312fc4_77
                                        value_123 = value_122.encode('utf-16-le')
                                        def value_124(raw):
                                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                        value_125 = value_124(value_123)
                                        local_t2p_l15093_a40e8b73d3_125 = _roots.bind(_Cell(value_125))
                                    finally:
                                        _roots.heap.poll()
                                    value_127 = _roots.keep(local_t2p_l15093_a40e8b73d3_125)
                                    value_128 = _roots.keep(value_127)
                                local_t2p_l15094_522c634b4d_128 = _roots.bind(_Cell(value_128))
                            try:
                                value_130 = local_t2p_l15089_0af2b1347b_104
                                local_t2p_l15095_c538a5ae3e_130 = value_130
                            finally:
                                _roots.heap.poll()
                            try:
                                value_132 = -(1.0)
                                local_t2p_l15096_afa39c090a_132 = value_132
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                try:
                                    value_134 = local_t2p_l15090_3ec0563839_105
                                    local_t2p_l15097_381aa160df_134 = value_134
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_136 = local_t2p_l15097_381aa160df_134
                                            value_137 = local_t2p_l15094_522c634b4d_128.get()
                                            if value_137 is None:
                                                raise PortableFault(1, None)
                                            value_138 = value_137.get()
                                            value_139 = len(value_138.cells)
                                            value_140 = int(value_139) & ((1 << 64) - 1)
                                            value_141 = float(value_140)
                                            value_142 = value_136 < value_141
                                            value_143 = value_142
                                        finally:
                                            _roots.heap.poll()
                                        if not value_143:
                                            break
                                        try:
                                            def value_144():
                                                nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15097_381aa160df_134
                                                with _roots.heap.statement_context:
                                                    value_145 = local_t2p_l15094_522c634b4d_128.get()
                                                    _roots.operands[-1].append(value_145)
                                                    if value_145 is None:
                                                        raise PortableFault(1, None)
                                                    value_146 = value_145.get()
                                                    _roots.operands[-1].append(value_146)
                                                    value_147 = local_t2p_l15097_381aa160df_134
                                                    value_148 = _roots.keep(value_147)
                                                    if math.isnan(value_148):
                                                        value_148 = 0
                                                    elif math.isinf(value_148):
                                                        value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                                    else:
                                                        value_148 = int(value_148)
                                                    value_149 = int(value_148) & ((1 << 64) - 1)
                                                    if value_149 < 0 or value_149 >= len(value_146.cells):
                                                        raise PortableFault(1, None)
                                                    value_150 = value_146.cells[value_149].get()
                                                    value_151 = value_150 == 47.0
                                                    if value_151:
                                                        try:
                                                            value_152 = local_t2p_l15097_381aa160df_134
                                                            local_t2p_l15096_afa39c090a_132 = value_152
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_144()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_153():
                                                nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15097_381aa160df_134
                                                try:
                                                    value_154 = local_t2p_l15097_381aa160df_134
                                                    value_155 = value_154 + 1.0
                                                    local_t2p_l15097_381aa160df_134 = value_155
                                                finally:
                                                    _roots.heap.poll()
                                            value_153()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                local_t2p_l15098_ce562912a9_155 = ""
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_157 = local_t2p_l15096_afa39c090a_132
                                value_158 = value_157 < 0.0
                                if value_158:
                                    with _roots.heap.statement_context:
                                        value_159 = local_t2p_l15094_522c634b4d_128.get()
                                        _roots.operands[-1].append(value_159)
                                        if value_159 is None:
                                            raise PortableFault(1, None)
                                        value_160 = value_159.get()
                                        _roots.operands[-1].append(value_160)
                                        value_161 = local_t2p_l15090_3ec0563839_105
                                        value_162 = _roots.keep(value_161)
                                        if math.isnan(value_162):
                                            value_162 = 0
                                        elif math.isinf(value_162):
                                            value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                        else:
                                            value_162 = int(value_162)
                                        value_163 = int(value_162) & ((1 << 64) - 1)
                                        value_164 = local_t2p_l15094_522c634b4d_128.get()
                                        _roots.operands[-1].append(value_164)
                                        if value_164 is None:
                                            raise PortableFault(1, None)
                                        value_165 = value_164.get()
                                        _roots.operands[-1].append(value_165)
                                        value_166 = _roots.keep(len(value_165.cells))
                                        value_167 = int(value_166) & ((1 << 64) - 1)
                                        value_168 = float(value_167)
                                        value_169 = _roots.keep(value_168)
                                        if math.isnan(value_169):
                                            value_169 = 0
                                        elif math.isinf(value_169):
                                            value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                        else:
                                            value_169 = int(value_169)
                                        value_170 = int(value_169) & ((1 << 64) - 1)
                                        if value_163 < 0 or value_170 < value_163 or value_170 > len(value_160.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_171 = _roots.keep(bytearray())
                                        for value_172 in range(value_163, value_170):
                                            value_173 = _roots.keep(value_160.cells[value_172].get())
                                            if not (0 <= value_173 <= 65535) or int(value_173) != value_173:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_174 = _roots.keep(int(value_173))
                                            value_171.append(value_174 & 255)
                                            value_171.append(value_174 >> 8)
                                        try:
                                            value_175 = value_171.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        local_t2p_l15099_669c3d96ab_175 = value_175
                                    try:
                                        value_177 = local_t2p_l15089_0af2b1347b_104
                                        value_178 = local_t2p_l15099_669c3d96ab_175
                                        value_179 = value_177 + value_178
                                        local_t2p_l15089_0af2b1347b_104 = value_179
                                    finally:
                                        _roots.heap.poll()
                                    try:
                                        value_180 = local_t2p_l15095_c538a5ae3e_130
                                        value_181 = local_t2p_l15099_669c3d96ab_175
                                        value_182 = value_180 + value_181
                                        local_t2p_l15098_ce562912a9_155 = value_182
                                    finally:
                                        _roots.heap.poll()
                                    try:
                                        value_183 = local_t2p_l15094_522c634b4d_128.get()
                                        if value_183 is None:
                                            raise PortableFault(1, None)
                                        value_184 = value_183.get()
                                        value_185 = len(value_184.cells)
                                        value_186 = int(value_185) & ((1 << 64) - 1)
                                        value_187 = float(value_186)
                                        local_t2p_l15090_3ec0563839_105 = value_187
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    with _roots.heap.statement_context:
                                        value_188 = local_t2p_l15089_0af2b1347b_104
                                        value_189 = local_t2p_l15094_522c634b4d_128.get()
                                        _roots.operands[-1].append(value_189)
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_190 = value_189.get()
                                        _roots.operands[-1].append(value_190)
                                        value_191 = local_t2p_l15090_3ec0563839_105
                                        value_192 = _roots.keep(value_191)
                                        if math.isnan(value_192):
                                            value_192 = 0
                                        elif math.isinf(value_192):
                                            value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                        else:
                                            value_192 = int(value_192)
                                        value_193 = int(value_192) & ((1 << 64) - 1)
                                        value_194 = local_t2p_l15096_afa39c090a_132
                                        value_195 = value_194 + 1.0
                                        value_196 = _roots.keep(value_195)
                                        if math.isnan(value_196):
                                            value_196 = 0
                                        elif math.isinf(value_196):
                                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                        else:
                                            value_196 = int(value_196)
                                        value_197 = int(value_196) & ((1 << 64) - 1)
                                        if value_193 < 0 or value_197 < value_193 or value_197 > len(value_190.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_198 = _roots.keep(bytearray())
                                        for value_199 in range(value_193, value_197):
                                            value_200 = _roots.keep(value_190.cells[value_199].get())
                                            if not (0 <= value_200 <= 65535) or int(value_200) != value_200:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_201 = _roots.keep(int(value_200))
                                            value_198.append(value_201 & 255)
                                            value_198.append(value_201 >> 8)
                                        try:
                                            value_202 = value_198.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_203 = value_188 + value_202
                                        local_t2p_l15089_0af2b1347b_104 = value_203
                                    with _roots.heap.statement_context:
                                        value_204 = local_t2p_l15095_c538a5ae3e_130
                                        value_205 = local_t2p_l15094_522c634b4d_128.get()
                                        _roots.operands[-1].append(value_205)
                                        if value_205 is None:
                                            raise PortableFault(1, None)
                                        value_206 = value_205.get()
                                        _roots.operands[-1].append(value_206)
                                        value_207 = local_t2p_l15090_3ec0563839_105
                                        value_208 = _roots.keep(value_207)
                                        if math.isnan(value_208):
                                            value_208 = 0
                                        elif math.isinf(value_208):
                                            value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                                        else:
                                            value_208 = int(value_208)
                                        value_209 = int(value_208) & ((1 << 64) - 1)
                                        value_210 = local_t2p_l15096_afa39c090a_132
                                        value_211 = _roots.keep(value_210)
                                        if math.isnan(value_211):
                                            value_211 = 0
                                        elif math.isinf(value_211):
                                            value_211 = ((1 << 64) - 1) if value_211 > 0 else 0
                                        else:
                                            value_211 = int(value_211)
                                        value_212 = int(value_211) & ((1 << 64) - 1)
                                        if value_209 < 0 or value_212 < value_209 or value_212 > len(value_206.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_213 = _roots.keep(bytearray())
                                        for value_214 in range(value_209, value_212):
                                            value_215 = _roots.keep(value_206.cells[value_214].get())
                                            if not (0 <= value_215 <= 65535) or int(value_215) != value_215:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_216 = _roots.keep(int(value_215))
                                            value_213.append(value_216 & 255)
                                            value_213.append(value_216 >> 8)
                                        try:
                                            value_217 = value_213.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_218 = value_204 + value_217
                                        local_t2p_l15098_ce562912a9_155 = value_218
                                    try:
                                        value_219 = local_t2p_l15096_afa39c090a_132
                                        value_220 = value_219 + 1.0
                                        local_t2p_l15090_3ec0563839_105 = value_220
                                    finally:
                                        _roots.heap.poll()
                            try:
                                local_t2p_l15100_2d55a08385_220 = False
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l15101_dec9c75029_221 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_223 = local_t2p_l15101_dec9c75029_221
                                            value_224 = local_t2p_l15086_ab416436d1_98.get()
                                            if value_224 is None:
                                                raise PortableFault(1, None)
                                            value_225 = value_224.get()
                                            value_226 = len(value_225.cells)
                                            value_227 = int(value_226) & ((1 << 64) - 1)
                                            value_228 = float(value_227)
                                            value_229 = value_223 < value_228
                                            value_230 = value_229
                                        finally:
                                            _roots.heap.poll()
                                        if not value_230:
                                            break
                                        try:
                                            def value_231():
                                                nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15098_ce562912a9_155, local_t2p_l15100_2d55a08385_220, local_t2p_l15101_dec9c75029_221
                                                with _roots.heap.statement_context:
                                                    value_232 = local_t2p_l15086_ab416436d1_98.get()
                                                    _roots.operands[-1].append(value_232)
                                                    if value_232 is None:
                                                        raise PortableFault(1, None)
                                                    value_233 = value_232.get()
                                                    _roots.operands[-1].append(value_233)
                                                    value_234 = local_t2p_l15101_dec9c75029_221
                                                    value_235 = _roots.keep(value_234)
                                                    if math.isnan(value_235):
                                                        value_235 = 0
                                                    elif math.isinf(value_235):
                                                        value_235 = ((1 << 64) - 1) if value_235 > 0 else 0
                                                    else:
                                                        value_235 = int(value_235)
                                                    value_236 = int(value_235) & ((1 << 64) - 1)
                                                    if value_236 < 0 or value_236 >= len(value_233.cells):
                                                        raise PortableFault(1, None)
                                                    value_237 = value_233.cells[value_236].get()
                                                    value_238 = local_t2p_l15098_ce562912a9_155
                                                    value_239 = value_237 == value_238
                                                    if value_239:
                                                        try:
                                                            local_t2p_l15100_2d55a08385_220 = True
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                            value_231()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_240():
                                                nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15098_ce562912a9_155, local_t2p_l15100_2d55a08385_220, local_t2p_l15101_dec9c75029_221
                                                try:
                                                    value_241 = local_t2p_l15101_dec9c75029_221
                                                    value_242 = value_241 + 1.0
                                                    local_t2p_l15101_dec9c75029_221 = value_242
                                                finally:
                                                    _roots.heap.poll()
                                            value_240()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_243 = local_t2p_l15100_2d55a08385_220
                                if value_243:
                                    with _roots.heap.statement_context:
                                        value_244 = local_t2p_l15091_606351b221_106
                                        value_245 = _Cell(value_244)
                                        _roots.operands[-1].append(value_245)
                                        value_246 = fn_t2p_rt_node_realpath_ts_kind_1693____94fe68b0b6(state, value_245)
                                        value_247 = value_246 == 4096.0
                                        value_248 = value_247
                                        if not value_247:
                                            value_249 = local_t2p_l15091_606351b221_106
                                            value_250 = _Cell(value_249)
                                            _roots.operands[-1].append(value_250)
                                            value_251 = fn_t2p_rt_node_realpath_ts_kind_1693____94fe68b0b6(state, value_250)
                                            value_252 = value_251 == 49152.0
                                            value_248 = value_252
                                        if value_248:
                                            def value_253():
                                                nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15098_ce562912a9_155, local_t2p_l15100_2d55a08385_220
                                                with _roots.heap.statement_context:
                                                    raise _Break()
                                            value_253()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_254 = local_t2p_l15098_ce562912a9_155
                                value_255 = _Cell(value_254)
                                _roots.operands[-1].append(value_255)
                                value_256 = _Cell(False)
                                _roots.operands[-1].append(value_256)
                                value_257 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_df0e45e171(state, value_255, value_256)
                                _roots.operands[-1].append(value_257)
                                local_t2p_l15102_048e9ed9e0_257 = _roots.bind(_Cell(value_257))
                            with _roots.heap.statement_context:
                                value_259 = local_t2p_l15102_048e9ed9e0_257.get()
                                _roots.operands[-1].append(value_259)
                                if value_259 is None:
                                    raise PortableFault(1, None)
                                value_260 = value_259.get()
                                _roots.operands[-1].append(value_260)
                                value_261 = (value_260._fields[1].get() if value_260._addressed & (1 << 1) else value_260._fields[1])
                                value_262 = value_261 != ""
                                if value_262:
                                    with _roots.heap.statement_context:
                                        value_263 = local_t2p_l15102_048e9ed9e0_257.get()
                                        _roots.operands[-1].append(value_263)
                                        if value_263 is None:
                                            raise PortableFault(1, None)
                                        value_264 = value_263.get()
                                        _roots.operands[-1].append(value_264)
                                        value_265 = (value_264._fields[1].get() if value_264._addressed & (1 << 1) else value_264._fields[1])
                                        value_266 = _Cell(value_265)
                                        _roots.operands[-1].append(value_266)
                                        value_267 = local_t2p_l15098_ce562912a9_155
                                        value_268 = _Cell(value_267)
                                        _roots.operands[-1].append(value_268)
                                        value_269 = _Cell("lstat")
                                        _roots.operands[-1].append(value_269)
                                        value_270 = fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3(state, value_266, value_268, value_269)
                                        _roots.operands[-1].append(value_270)
                                        _roots.operands[0].append(value_270)
                                        return value_270
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_271 = local_t2p_l15102_048e9ed9e0_257.get()
                                _roots.operands[-1].append(value_271)
                                if value_271 is None:
                                    raise PortableFault(1, None)
                                value_272 = value_271.get()
                                _roots.operands[-1].append(value_272)
                                value_273 = (value_272._fields[9].get() if value_272._addressed & (1 << 9) else value_272._fields[9])
                                value_274 = _Cell(value_273)
                                _roots.operands[-1].append(value_274)
                                value_275 = fn_t2p_rt_node_realpath_ts_kind_1693____94fe68b0b6(state, value_274)
                                value_276 = value_275 != 40960.0
                                if value_276:
                                    with _roots.heap.statement_context:
                                        value_277 = local_t2p_l15086_ab416436d1_98.get()
                                        _roots.operands[-1].append(value_277)
                                        if value_277 is None:
                                            raise PortableFault(1, None)
                                        value_278 = value_277.get()
                                        _roots.operands[-1].append(value_278)
                                        value_279 = local_t2p_l15098_ce562912a9_155
                                        value_280 = _roots.keep(value_278.capacity)
                                        try:
                                            value_278.cells.append(_Cell(value_279))
                                            value_281 = _roots.keep(len(value_278.cells))
                                            value_278.capacity = value_280 if value_281 <= value_280 else max(value_281, max(1, value_280 * 2))
                                            if value_278.capacity != value_280:
                                                value_278.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            try:
                                local_t2p_l15103_5c964a56b5_281 = ""
                            finally:
                                _roots.heap.poll()
                            try:
                                local_t2p_l15104_0c728f78ef_282 = False
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l15105_012bb600e7_283 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_285 = local_t2p_l15105_012bb600e7_283
                                            value_286 = local_t2p_l15088_f6bf496a88_103.get()
                                            if value_286 is None:
                                                raise PortableFault(1, None)
                                            value_287 = value_286.get()
                                            value_288 = len(value_287.cells)
                                            value_289 = int(value_288) & ((1 << 64) - 1)
                                            value_290 = float(value_289)
                                            value_291 = value_285 < value_290
                                            value_292 = value_291
                                        finally:
                                            _roots.heap.poll()
                                        if not value_292:
                                            break
                                        try:
                                            def value_293():
                                                nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15098_ce562912a9_155, local_t2p_l15100_2d55a08385_220, local_t2p_l15103_5c964a56b5_281, local_t2p_l15104_0c728f78ef_282, local_t2p_l15105_012bb600e7_283
                                                with _roots.heap.statement_context:
                                                    value_294 = local_t2p_l15088_f6bf496a88_103.get()
                                                    _roots.operands[-1].append(value_294)
                                                    if value_294 is None:
                                                        raise PortableFault(1, None)
                                                    value_295 = value_294.get()
                                                    _roots.operands[-1].append(value_295)
                                                    value_296 = local_t2p_l15105_012bb600e7_283
                                                    value_297 = _roots.keep(value_296)
                                                    if math.isnan(value_297):
                                                        value_297 = 0
                                                    elif math.isinf(value_297):
                                                        value_297 = ((1 << 64) - 1) if value_297 > 0 else 0
                                                    else:
                                                        value_297 = int(value_297)
                                                    value_298 = int(value_297) & ((1 << 64) - 1)
                                                    if value_298 < 0 or value_298 >= len(value_295.cells):
                                                        raise PortableFault(1, None)
                                                    value_299 = value_295.cells[value_298].get()
                                                    _roots.operands[-1].append(value_299)
                                                    value_300 = _Cell(value_299)
                                                    _roots.operands[-1].append(value_300)
                                                    value_301 = local_t2p_l15102_048e9ed9e0_257.get()
                                                    _roots.operands[-1].append(value_301)
                                                    value_302 = _Cell(value_301)
                                                    _roots.operands[-1].append(value_302)
                                                    value_303 = fn_t2p_rt_node_realpath_ts_same_1757____c06981da81(state, value_300, value_302)
                                                    if value_303:
                                                        try:
                                                            value_304 = local_t2p_l15088_f6bf496a88_103.get()
                                                            if value_304 is None:
                                                                raise PortableFault(1, None)
                                                            value_305 = value_304.get()
                                                            value_306 = local_t2p_l15105_012bb600e7_283
                                                            value_307 = value_306
                                                            if math.isnan(value_307):
                                                                value_307 = 0
                                                            elif math.isinf(value_307):
                                                                value_307 = ((1 << 64) - 1) if value_307 > 0 else 0
                                                            else:
                                                                value_307 = int(value_307)
                                                            value_308 = int(value_307) & ((1 << 64) - 1)
                                                            if value_308 < 0 or value_308 >= len(value_305.cells):
                                                                raise PortableFault(1, None)
                                                            value_309 = value_305.cells[value_308].get()
                                                            if value_309 is None:
                                                                raise PortableFault(1, None)
                                                            value_310 = value_309.get()
                                                            value_311 = (value_310._fields[4].get() if value_310._addressed & (1 << 4) else value_310._fields[4])
                                                            local_t2p_l15103_5c964a56b5_281 = value_311
                                                        finally:
                                                            _roots.heap.poll()
                                                        try:
                                                            local_t2p_l15104_0c728f78ef_282 = True
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_293()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_312():
                                                nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15098_ce562912a9_155, local_t2p_l15100_2d55a08385_220, local_t2p_l15103_5c964a56b5_281, local_t2p_l15104_0c728f78ef_282, local_t2p_l15105_012bb600e7_283
                                                try:
                                                    value_313 = local_t2p_l15105_012bb600e7_283
                                                    value_314 = value_313 + 1.0
                                                    local_t2p_l15105_012bb600e7_283 = value_314
                                                finally:
                                                    _roots.heap.poll()
                                            value_312()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_315 = local_t2p_l15104_0c728f78ef_282
                                value_316 = _roots.keep(not (value_315))
                                if value_316:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_317 = local_t2p_l15098_ce562912a9_155
                                            value_318 = _Cell(value_317)
                                            _roots.operands[-1].append(value_318)
                                            value_319 = _Cell(True)
                                            _roots.operands[-1].append(value_319)
                                            value_320 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_df0e45e171(state, value_318, value_319)
                                            _roots.operands[-1].append(value_320)
                                            local_t2p_l15106_63f49a606e_320 = _roots.bind(_Cell(value_320))
                                        with _roots.heap.statement_context:
                                            value_322 = local_t2p_l15106_63f49a606e_320.get()
                                            _roots.operands[-1].append(value_322)
                                            if value_322 is None:
                                                raise PortableFault(1, None)
                                            value_323 = value_322.get()
                                            _roots.operands[-1].append(value_323)
                                            value_324 = (value_323._fields[1].get() if value_323._addressed & (1 << 1) else value_323._fields[1])
                                            value_325 = value_324 != ""
                                            if value_325:
                                                def value_326():
                                                    nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15098_ce562912a9_155, local_t2p_l15100_2d55a08385_220, local_t2p_l15103_5c964a56b5_281, local_t2p_l15104_0c728f78ef_282
                                                    with _roots.heap.statement_context:
                                                        value_327 = local_t2p_l15106_63f49a606e_320.get()
                                                        _roots.operands[-1].append(value_327)
                                                        if value_327 is None:
                                                            raise PortableFault(1, None)
                                                        value_328 = value_327.get()
                                                        _roots.operands[-1].append(value_328)
                                                        value_329 = (value_328._fields[1].get() if value_328._addressed & (1 << 1) else value_328._fields[1])
                                                        value_330 = _Cell(value_329)
                                                        _roots.operands[-1].append(value_330)
                                                        value_331 = local_t2p_l15098_ce562912a9_155
                                                        value_332 = _Cell(value_331)
                                                        _roots.operands[-1].append(value_332)
                                                        value_333 = _Cell("stat")
                                                        _roots.operands[-1].append(value_333)
                                                        value_334 = fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3(state, value_330, value_332, value_333)
                                                        _roots.operands[-1].append(value_334)
                                                        raise _Return(value_334)
                                                value_326()
                                            else:
                                                pass
                                        try:
                                            value_335 = local_t2p_l15106_63f49a606e_320.get()
                                            if value_335 is None:
                                                raise PortableFault(1, None)
                                            value_336 = value_335.get()
                                            value_337 = (value_336._fields[9].get() if value_336._addressed & (1 << 9) else value_336._fields[9])
                                            local_t2p_l15091_606351b221_106 = value_337
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_338 = local_t2p_l15098_ce562912a9_155
                                            value_339 = _Cell(value_338)
                                            _roots.operands[-1].append(value_339)
                                            value_340 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_dcd0278e36(state, value_339)
                                            _roots.operands[-1].append(value_340)
                                            local_t2p_l15107_9d99087141_340 = _roots.bind(_Cell(value_340))
                                        with _roots.heap.statement_context:
                                            value_342 = local_t2p_l15107_9d99087141_340.get()
                                            _roots.operands[-1].append(value_342)
                                            if value_342 is None:
                                                raise PortableFault(1, None)
                                            value_343 = value_342.get()
                                            _roots.operands[-1].append(value_343)
                                            value_344 = (value_343._fields[1].get() if value_343._addressed & (1 << 1) else value_343._fields[1])
                                            value_345 = value_344 != ""
                                            if value_345:
                                                def value_346():
                                                    nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15098_ce562912a9_155, local_t2p_l15100_2d55a08385_220, local_t2p_l15103_5c964a56b5_281, local_t2p_l15104_0c728f78ef_282
                                                    with _roots.heap.statement_context:
                                                        value_347 = local_t2p_l15107_9d99087141_340.get()
                                                        _roots.operands[-1].append(value_347)
                                                        if value_347 is None:
                                                            raise PortableFault(1, None)
                                                        value_348 = value_347.get()
                                                        _roots.operands[-1].append(value_348)
                                                        value_349 = (value_348._fields[1].get() if value_348._addressed & (1 << 1) else value_348._fields[1])
                                                        value_350 = _Cell(value_349)
                                                        _roots.operands[-1].append(value_350)
                                                        value_351 = local_t2p_l15098_ce562912a9_155
                                                        value_352 = _Cell(value_351)
                                                        _roots.operands[-1].append(value_352)
                                                        value_353 = _Cell("readlink")
                                                        _roots.operands[-1].append(value_353)
                                                        value_354 = fn_t2p_rt_node_realpath_ts_fail_1934____9b312a41a3(state, value_350, value_352, value_353)
                                                        _roots.operands[-1].append(value_354)
                                                        raise _Return(value_354)
                                                value_346()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_355 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a(state)
                                            _roots.operands[-1].append(value_355)
                                            value_356 = _Cell(value_355)
                                            _roots.operands[-1].append(value_356)
                                            value_357 = local_t2p_l15107_9d99087141_340.get()
                                            _roots.operands[-1].append(value_357)
                                            if value_357 is None:
                                                raise PortableFault(1, None)
                                            value_358 = value_357.get()
                                            _roots.operands[-1].append(value_358)
                                            value_359 = (value_358._fields[9].get() if value_358._addressed & (1 << 9) else value_358._fields[9])
                                            _roots.operands[-1].append(value_359)
                                            value_360 = _Cell(value_359)
                                            _roots.operands[-1].append(value_360)
                                            value_361 = _Cell(True)
                                            _roots.operands[-1].append(value_361)
                                            value_362 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9(state, value_356, value_360, value_361)
                                            local_t2p_l15103_5c964a56b5_281 = value_362
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_363 = local_t2p_l15095_c538a5ae3e_130
                                        value_364 = _Cell(value_363)
                                        _roots.operands[-1].append(value_364)
                                        value_365 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_364)
                                        _roots.operands[-1].append(value_365)
                                        value_366 = _Cell(value_365)
                                        _roots.operands[-1].append(value_366)
                                        value_367 = local_t2p_l15103_5c964a56b5_281
                                        value_368 = _Cell(value_367)
                                        _roots.operands[-1].append(value_368)
                                        value_369 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_368)
                                        _roots.operands[-1].append(value_369)
                                        value_370 = _Cell(value_369)
                                        _roots.operands[-1].append(value_370)
                                        value_371 = _roots.keep(_Vector([value_366, value_370], 2))
                                        local_t2p_l15108_9ee46c9419_371 = _roots.bind(_Cell(value_371))
                                    value_373 = _roots.keep(local_t2p_l15108_9ee46c9419_371)
                                    value_374 = _roots.keep(value_373)
                                value_375 = _Cell(value_374)
                                _roots.operands[-1].append(value_375)
                                value_376 = fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f(state, value_375)
                                local_t2p_l15109_e7d03a51e3_376 = value_376
                            with _roots.heap.statement_context:
                                value_378 = local_t2p_l15104_0c728f78ef_282
                                value_379 = _roots.keep(not (value_378))
                                if value_379:
                                    with _roots.heap.statement_context:
                                        value_380 = local_t2p_l15088_f6bf496a88_103.get()
                                        _roots.operands[-1].append(value_380)
                                        if value_380 is None:
                                            raise PortableFault(1, None)
                                        value_381 = value_380.get()
                                        _roots.operands[-1].append(value_381)
                                        def value_382():
                                            nonlocal local_t2p_l15081_949dbd6ece_62, local_t2p_l15083_4477312fc4_77, local_t2p_l15089_0af2b1347b_104, local_t2p_l15090_3ec0563839_105, local_t2p_l15091_606351b221_106, local_t2p_l15095_c538a5ae3e_130, local_t2p_l15096_afa39c090a_132, local_t2p_l15098_ce562912a9_155, local_t2p_l15100_2d55a08385_220, local_t2p_l15103_5c964a56b5_281, local_t2p_l15104_0c728f78ef_282, local_t2p_l15109_e7d03a51e3_376
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_383 = local_t2p_l15102_048e9ed9e0_257.get()
                                                    if value_383 is None:
                                                        raise PortableFault(1, None)
                                                    value_384 = value_383.get()
                                                    value_385 = (value_384._fields[10].get() if value_384._addressed & (1 << 10) else value_384._fields[10])
                                                    value_386 = local_t2p_l15102_048e9ed9e0_257.get()
                                                    if value_386 is None:
                                                        raise PortableFault(1, None)
                                                    value_387 = value_386.get()
                                                    value_388 = (value_387._fields[11].get() if value_387._addressed & (1 << 11) else value_387._fields[11])
                                                    value_389 = local_t2p_l15102_048e9ed9e0_257.get()
                                                    if value_389 is None:
                                                        raise PortableFault(1, None)
                                                    value_390 = value_389.get()
                                                    value_391 = (value_390._fields[12].get() if value_390._addressed & (1 << 12) else value_390._fields[12])
                                                    value_392 = local_t2p_l15102_048e9ed9e0_257.get()
                                                    if value_392 is None:
                                                        raise PortableFault(1, None)
                                                    value_393 = value_392.get()
                                                    value_394 = (value_393._fields[13].get() if value_393._addressed & (1 << 13) else value_393._fields[13])
                                                    value_395 = local_t2p_l15103_5c964a56b5_281
                                                    value_396 = Type_t2p_rt_node_realpath_ts_SeenLink_1156____7e50af946b(value_385, value_388, value_391, value_394, value_395)
                                                    local_t2p_l15110_51f56c495a_396 = _roots.bind(_Cell(value_396))
                                                finally:
                                                    _roots.heap.poll()
                                                value_398 = _roots.keep(local_t2p_l15110_51f56c495a_396)
                                                value_399 = _roots.keep(value_398)
                                            return value_399
                                        value_400 = _roots.keep(value_382())
                                        value_401 = _roots.keep(value_381.capacity)
                                        try:
                                            value_381.cells.append(_Cell(value_400))
                                            value_402 = _roots.keep(len(value_381.cells))
                                            value_381.capacity = value_401 if value_402 <= value_401 else max(value_402, max(1, value_401 * 2))
                                            if value_381.capacity != value_401:
                                                value_381.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_403 = local_t2p_l15094_522c634b4d_128.get()
                                _roots.operands[-1].append(value_403)
                                if value_403 is None:
                                    raise PortableFault(1, None)
                                value_404 = value_403.get()
                                _roots.operands[-1].append(value_404)
                                value_405 = local_t2p_l15090_3ec0563839_105
                                value_406 = _roots.keep(value_405)
                                if math.isnan(value_406):
                                    value_406 = 0
                                elif math.isinf(value_406):
                                    value_406 = ((1 << 64) - 1) if value_406 > 0 else 0
                                else:
                                    value_406 = int(value_406)
                                value_407 = int(value_406) & ((1 << 64) - 1)
                                value_408 = local_t2p_l15094_522c634b4d_128.get()
                                _roots.operands[-1].append(value_408)
                                if value_408 is None:
                                    raise PortableFault(1, None)
                                value_409 = value_408.get()
                                _roots.operands[-1].append(value_409)
                                value_410 = _roots.keep(len(value_409.cells))
                                value_411 = int(value_410) & ((1 << 64) - 1)
                                value_412 = float(value_411)
                                value_413 = _roots.keep(value_412)
                                if math.isnan(value_413):
                                    value_413 = 0
                                elif math.isinf(value_413):
                                    value_413 = ((1 << 64) - 1) if value_413 > 0 else 0
                                else:
                                    value_413 = int(value_413)
                                value_414 = int(value_413) & ((1 << 64) - 1)
                                if value_407 < 0 or value_414 < value_407 or value_414 > len(value_404.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_415 = _roots.keep(bytearray())
                                for value_416 in range(value_407, value_414):
                                    value_417 = _roots.keep(value_404.cells[value_416].get())
                                    if not (0 <= value_417 <= 65535) or int(value_417) != value_417:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_418 = _roots.keep(int(value_417))
                                    value_415.append(value_418 & 255)
                                    value_415.append(value_418 >> 8)
                                try:
                                    value_419 = value_415.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                local_t2p_l15111_4632a8a772_419 = value_419
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_421 = local_t2p_l15109_e7d03a51e3_376
                                        value_422 = _Cell(value_421)
                                        _roots.operands[-1].append(value_422)
                                        value_423 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_422)
                                        _roots.operands[-1].append(value_423)
                                        value_424 = _Cell(value_423)
                                        _roots.operands[-1].append(value_424)
                                        value_425 = local_t2p_l15111_4632a8a772_419
                                        value_426 = _Cell(value_425)
                                        _roots.operands[-1].append(value_426)
                                        value_427 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_426)
                                        _roots.operands[-1].append(value_427)
                                        value_428 = _Cell(value_427)
                                        _roots.operands[-1].append(value_428)
                                        value_429 = _roots.keep(_Vector([value_424, value_428], 2))
                                        local_t2p_l15112_7354bdd321_429 = _roots.bind(_Cell(value_429))
                                    value_431 = _roots.keep(local_t2p_l15112_7354bdd321_429)
                                    value_432 = _roots.keep(value_431)
                                value_433 = _Cell(value_432)
                                _roots.operands[-1].append(value_433)
                                value_434 = fn_t2p_rt_node_realpath_ts_resolve_1504____51c7a3334f(state, value_433)
                                local_t2p_l15083_4477312fc4_77 = value_434
                            try:
                                local_t2p_l15089_0af2b1347b_104 = "/"
                            finally:
                                _roots.heap.poll()
                            try:
                                local_t2p_l15090_3ec0563839_105 = 1.0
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
                value_435 = local_t2p_l15079_75a6cdaf71_38.get()
                _roots.operands[-1].append(value_435)
                value_436 = _storage._copy_37f69ecb266d05(value_435, False)
                _roots.operands[-1].append(value_436)
                value_437 = _Cell(value_436)
                _roots.operands[-1].append(value_437)
                value_438 = _Cell("encoding")
                _roots.operands[-1].append(value_438)
                value_439 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_437, value_438)
                _roots.operands[-1].append(value_439)
                value_440 = _Cell(value_439)
                _roots.operands[-1].append(value_440)
                value_441 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_440)
                value_442 = _roots.keep(not (value_441))
                if value_442:
                    with _roots.heap.statement_context:
                        value_443 = local_t2p_l15083_4477312fc4_77
                        value_444 = _Cell(value_443)
                        _roots.operands[-1].append(value_444)
                        value_445 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_444)
                        _roots.operands[-1].append(value_445)
                        _roots.operands[0].append(value_445)
                        return value_445
                else:
                    pass
            with _roots.heap.statement_context:
                value_446 = local_t2p_l15079_75a6cdaf71_38.get()
                _roots.operands[-1].append(value_446)
                value_447 = _storage._copy_37f69ecb266d05(value_446, False)
                _roots.operands[-1].append(value_447)
                value_448 = _Cell(value_447)
                _roots.operands[-1].append(value_448)
                value_449 = _Cell("encoding")
                _roots.operands[-1].append(value_449)
                value_450 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_448, value_449)
                _roots.operands[-1].append(value_450)
                local_t2p_l15113_c9cd064087_450 = _roots.bind(_Cell(value_450))
            with _roots.heap.statement_context:
                value_452 = local_t2p_l15113_c9cd064087_450.get()
                _roots.operands[-1].append(value_452)
                value_453 = _storage._read_tag_37f69ecb266d05(value_452, _roots.operands[-1])
                value_454 = value_453 == 4
                value_455 = value_454
                if value_454:
                    value_456 = local_t2p_l15113_c9cd064087_450.get()
                    _roots.operands[-1].append(value_456)
                    if value_456.tag != 4:
                        raise PortableFault(1, None)
                    value_457 = value_456._read(0)
                    value_458 = value_457 == "utf8"
                    value_455 = value_458
                if value_455:
                    with _roots.heap.statement_context:
                        value_459 = local_t2p_l15083_4477312fc4_77
                        value_460 = _Cell(value_459)
                        _roots.operands[-1].append(value_460)
                        value_461 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_460)
                        _roots.operands[-1].append(value_461)
                        _roots.operands[0].append(value_461)
                        return value_461
                else:
                    pass
            with _roots.heap.statement_context:
                value_462 = local_t2p_l15079_75a6cdaf71_38.get()
                _roots.operands[-1].append(value_462)
                value_463 = _storage._copy_37f69ecb266d05(value_462, False)
                _roots.operands[-1].append(value_463)
                value_464 = _Cell(value_463)
                _roots.operands[-1].append(value_464)
                value_465 = _Cell("encoding")
                _roots.operands[-1].append(value_465)
                value_466 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_464, value_465)
                _roots.operands[-1].append(value_466)
                local_t2p_l15114_0b70e9eff3_466 = _roots.bind(_Cell(value_466))
            with _roots.heap.statement_context:
                value_468 = local_t2p_l15114_0b70e9eff3_466.get()
                _roots.operands[-1].append(value_468)
                value_469 = _storage._read_tag_37f69ecb266d05(value_468, _roots.operands[-1])
                value_470 = value_469 == 4
                value_471 = value_470
                if value_470:
                    value_472 = local_t2p_l15114_0b70e9eff3_466.get()
                    _roots.operands[-1].append(value_472)
                    if value_472.tag != 4:
                        raise PortableFault(1, None)
                    value_473 = value_472._read(0)
                    value_474 = value_473 == "buffer"
                    value_471 = value_474
                if value_471:
                    with _roots.heap.statement_context:
                        value_475 = _Cell("t2p: realpathSync Buffer results require their source binary protocol")
                        _roots.operands[-1].append(value_475)
                        value_476 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_475)
                        _roots.operands[-1].append(value_476)
                        _roots.operands[0].append(value_476)
                        return value_476
                else:
                    pass
            with _roots.heap.statement_context:
                value_477 = local_t2p_l15079_75a6cdaf71_38.get()
                _roots.operands[-1].append(value_477)
                value_478 = _storage._copy_37f69ecb266d05(value_477, False)
                _roots.operands[-1].append(value_478)
                value_479 = _Cell(value_478)
                _roots.operands[-1].append(value_479)
                value_480 = _Cell("encoding")
                _roots.operands[-1].append(value_480)
                value_481 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_479, value_480)
                _roots.operands[-1].append(value_481)
                local_t2p_l15115_167e487434_481 = _roots.bind(_Cell(value_481))
            with _roots.heap.statement_context:
                value_483 = local_t2p_l15115_167e487434_481.get()
                _roots.operands[-1].append(value_483)
                value_484 = _storage._read_tag_37f69ecb266d05(value_483, _roots.operands[-1])
                value_485 = value_484 == 0
                if value_485:
                    with _roots.heap.statement_context:
                        value_486 = local_t2p_l15083_4477312fc4_77
                        value_487 = _Cell(value_486)
                        _roots.operands[-1].append(value_487)
                        value_488 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_487)
                        _roots.operands[-1].append(value_488)
                        _roots.operands[0].append(value_488)
                        return value_488
                else:
                    pass
            with _roots.heap.statement_context:
                value_489 = local_t2p_l15115_167e487434_481.get()
                _roots.operands[-1].append(value_489)
                value_490 = _storage._read_tag_37f69ecb266d05(value_489, _roots.operands[-1])
                value_491 = value_490 == 4
                value_492 = value_491
                if value_491:
                    value_493 = local_t2p_l15115_167e487434_481.get()
                    _roots.operands[-1].append(value_493)
                    if value_493.tag != 4:
                        raise PortableFault(1, None)
                    value_494 = value_493._read(0)
                    value_495 = _Cell(value_494)
                    _roots.operands[-1].append(value_495)
                    value_496 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, value_495)
                    value_497 = value_496 == "utf8"
                    value_498 = value_497
                    if not value_497:
                        value_499 = local_t2p_l15115_167e487434_481.get()
                        _roots.operands[-1].append(value_499)
                        if value_499.tag != 4:
                            raise PortableFault(1, None)
                        value_500 = value_499._read(0)
                        value_501 = _Cell(value_500)
                        _roots.operands[-1].append(value_501)
                        value_502 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, value_501)
                        value_503 = value_502 == "utf-8"
                        value_498 = value_503
                    value_492 = value_498
                if value_492:
                    with _roots.heap.statement_context:
                        value_504 = local_t2p_l15083_4477312fc4_77
                        value_505 = _Cell(value_504)
                        _roots.operands[-1].append(value_505)
                        value_506 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_505)
                        _roots.operands[-1].append(value_506)
                        _roots.operands[0].append(value_506)
                        return value_506
                else:
                    pass
            with _roots.heap.statement_context:
                value_507 = _Cell("t2p: realpathSync result encoding requires its source codec")
                _roots.operands[-1].append(value_507)
                value_508 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_507)
                _roots.operands[-1].append(value_508)
                _roots.operands[0].append(value_508)
                return value_508
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_realpath_ts_jsNodeRealpathBi_8c3f62292a = False
def fn_t2p_rt_node_realpath_ts_jsNodeRealpathBi_8c3f62292a(state, local_t2p_l15116_6305bc443f_0):
    "Generated function: fn_t2p_rt_node_realpath_ts_jsNodeRealpathBi_8c3f62292a"
    global _linked_fn_t2p_rt_node_realpath_ts_jsNodeRealpathBi_8c3f62292a, unit_44155e0f5133, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_realpath_ts_jsNodeRealpathBi_8c3f62292a:
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_stats_metadata_c20f4c4aeb as unit_44155e0f5133
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_realpath_ts_jsNodeRealpathBi_8c3f62292a = True
    with state._heap.frame(state, (local_t2p_l15116_6305bc443f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15116_6305bc443f_0.get()
                if value_2:
                    value_4 = state.global_t2p_rt_node_realpath_ts_electronValue_13_31055ff9fe.get()
                    _roots.operands[-1].append(value_4)
                    value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                    _roots.operands[-1].append(value_5)
                    value_3 = value_5
                else:
                    value_6 = state.global_t2p_rt_node_realpath_ts_nodeValue_1279___0c86a90b7e.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                    _roots.operands[-1].append(value_7)
                    value_3 = value_7
                local_t2p_l15117_72ceb8c446_7 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l15117_72ceb8c446_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                if value_11:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l15116_6305bc443f_0.get()
                            if value_12:
                                value_14 = state.global_t2p_rt_node_fs_stats_metadata_ts_electro_dd4253ccc9.get()
                                _roots.operands[-1].append(value_14)
                                value_13 = value_14
                            else:
                                value_15 = state.global_t2p_rt_node_fs_stats_metadata_ts_nodeRea_dd43bfdd6c.get()
                                _roots.operands[-1].append(value_15)
                                value_13 = value_15
                            local_t2p_l15118_fedee9a0ee_15 = _roots.bind(_Cell(value_13))
                        with _roots.heap.statement_context:
                            value_17 = local_t2p_l15118_fedee9a0ee_15.get()
                            _roots.operands[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l15118_fedee9a0ee_15.get()
                            _roots.operands[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = local_t2p_l15118_fedee9a0ee_15.get()
                            _roots.operands[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = local_t2p_l15118_fedee9a0ee_15.get()
                            _roots.operands[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(True)
                            _roots.operands[-1].append(value_33)
                            value_34 = local_t2p_l15116_6305bc443f_0.get()
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            def value_36(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_t2p_rt_node_realpath_ts_t2p_static_fn_57_3989b33084(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_37 = capture0.get()
                                    value_38 = _Cell(value_37)
                                    return value_36(value_38)
                                return _Function(fn_t2p_rt_node_realpath_ts_t2p_static_fn_57_3989b33084, invoke, clone, state._function_code(fn_t2p_rt_node_realpath_ts_t2p_static_fn_57_3989b33084), (state, capture0,))
                            value_39 = _roots.keep(value_36(value_35))
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_20, value_24, value_28, value_32, value_33, value_40)
                            _roots.operands[-1].append(value_41)
                            local_t2p_l15117_72ceb8c446_7.value = _storage._store_37f69ecb266d05(local_t2p_l15117_72ceb8c446_7.value, value_41)
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l15117_72ceb8c446_7.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                            value_44 = value_43 == 6
                            if value_44:
                                with _roots.heap.statement_context:
                                    value_45 = local_t2p_l15117_72ceb8c446_7.get()
                                    _roots.operands[-1].append(value_45)
                                    if value_45.tag != 6:
                                        raise PortableFault(1, None)
                                    value_46 = value_45._read(0)
                                    _roots.operands[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                                    _roots.operands[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _roots.operands[-1].append(value_49)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_50 = _Cell("native")
                                            _roots.operands[-1].append(value_50)
                                            value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_50)
                                            _roots.operands[-1].append(value_51)
                                            value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_52)
                                            value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_53)
                                            value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_54)
                                            value_55 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_51, value_52, value_53, value_54, False, True, True, True, "realpathSync.native"))
                                            local_t2p_l15119_cad01621b9_55 = _roots.bind(_Cell(value_55))
                                        value_57 = _roots.keep(local_t2p_l15119_cad01621b9_55)
                                        value_58 = _roots.keep(value_57)
                                    value_59 = _roots.keep(value_49.capacity)
                                    try:
                                        value_49.cells.append(_Cell(value_58))
                                        value_60 = _roots.keep(len(value_49.cells))
                                        value_49.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                                        if value_49.capacity != value_59:
                                            value_49.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_61 = local_t2p_l15116_6305bc443f_0.get()
                            if value_61:
                                try:
                                    value_62 = local_t2p_l15117_72ceb8c446_7.get()
                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                    state.global_t2p_rt_node_realpath_ts_electronValue_13_31055ff9fe.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_realpath_ts_electronValue_13_31055ff9fe.value, value_63)
                                finally:
                                    _roots.heap.poll()
                            else:
                                try:
                                    value_64 = local_t2p_l15117_72ceb8c446_7.get()
                                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                    state.global_t2p_rt_node_realpath_ts_nodeValue_1279___0c86a90b7e.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_realpath_ts_nodeValue_1279___0c86a90b7e.value, value_65)
                                finally:
                                    _roots.heap.poll()
                else:
                    pass
            try:
                value_66 = local_t2p_l15117_72ceb8c446_7.get()
                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_realpath_ts_t2p_static_fn_57_3989b33084(state, local_t2p_l15120_0c5564a159_0, local_t2p_l15121_d18c46f019_1, local_t2p_l15122_8a3f909da9_2, local_t2p_l15123_b13215608f_3, local_t2p_l15124_478fb6126f_4):
    "Generated function: fn_t2p_rt_node_realpath_ts_t2p_static_fn_57_3989b33084"
    with state._heap.frame(state, (local_t2p_l15120_0c5564a159_0, local_t2p_l15121_d18c46f019_1, local_t2p_l15122_8a3f909da9_2, local_t2p_l15123_b13215608f_3, local_t2p_l15124_478fb6126f_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15124_478fb6126f_4.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15120_0c5564a159_0.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_realpath_ts_nodeRealpathSync_dac3db4179(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_realpath_ts_cacheSymbol_1253_4ffec90ca7 = False
def fn_t2p_rt_node_realpath_ts_cacheSymbol_1253_4ffec90ca7(state):
    "Generated function: fn_t2p_rt_node_realpath_ts_cacheSymbol_1253_4ffec90ca7"
    global _linked_fn_t2p_rt_node_realpath_ts_cacheSymbol_1253_4ffec90ca7, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_realpath_ts_cacheSymbol_1253_4ffec90ca7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_realpath_ts_cacheSymbol_1253_4ffec90ca7 = True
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

_linked_fn_t2p_rt_node_realpath_ts_nodeValue_1279___7b570ec9f5 = False
def fn_t2p_rt_node_realpath_ts_nodeValue_1279___7b570ec9f5(state):
    "Generated function: fn_t2p_rt_node_realpath_ts_nodeValue_1279___7b570ec9f5"
    global _linked_fn_t2p_rt_node_realpath_ts_nodeValue_1279___7b570ec9f5, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_realpath_ts_nodeValue_1279___7b570ec9f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_realpath_ts_nodeValue_1279___7b570ec9f5 = True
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

_linked_fn_t2p_rt_node_realpath_ts_electronValue_13_afbc7ed138 = False
def fn_t2p_rt_node_realpath_ts_electronValue_13_afbc7ed138(state):
    "Generated function: fn_t2p_rt_node_realpath_ts_electronValue_13_afbc7ed138"
    global _linked_fn_t2p_rt_node_realpath_ts_electronValue_13_afbc7ed138, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_realpath_ts_electronValue_13_afbc7ed138:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_realpath_ts_electronValue_13_afbc7ed138 = True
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

def fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_c5b2863e8e(state):
    "Generated function: fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_c5b2863e8e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_realpath_ts_cacheSymbol_1253_4ffec90ca7(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_4aa270d907(state):
    "Generated function: fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_4aa270d907"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_realpath_ts_nodeValue_1279___7b570ec9f5(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_c7304e9ddb(state):
    "Generated function: fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_c7304e9ddb"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_realpath_ts_electronValue_13_afbc7ed138(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
