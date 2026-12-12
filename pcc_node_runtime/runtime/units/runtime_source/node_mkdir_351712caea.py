# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_mkdir_ts_State_1143____76673eeb88(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566366436623634363937323566373437335f733533373436313734363535663331333133343333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_paths_504dbd7ea9(self):
        return self._cell(0)

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(1)

    @property
    def _slot_recursive_21ce078705(self):
        return self._cell(2)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(3)

    @property
    def _slot_first_a7937b64b8(self):
        return self._cell(4)

_linked_fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281 = False
def fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281(state, local_t2p_l14793_9c8f1a6285_0):
    "Generated function: fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281"
    global _linked_fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281 = True
    with state._heap.frame(state, (local_t2p_l14793_9c8f1a6285_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l14793_9c8f1a6285_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_7 = capture0.get()
                        value_8 = value_7.clone() if value_7 is not None else None
                        value_9 = _Cell(value_8)
                        return value_6(value_9)
                    return _Function(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554, invoke, clone, state._function_code(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554), (state, capture0,))
                value_10 = _roots.keep(value_6(value_5))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_2, value_3, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e = False
def fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e(state, local_t2p_l14794_1d543f050c_0, local_t2p_l14795_ba4aaeee5e_1, local_t2p_l14796_889e9c3cd7_2) -> None:
    "Generated function: fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e"
    global _linked_fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e, unit_17d8b380b5d6, unit_4140921543a1, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e = True
    with state._heap.frame(state, (local_t2p_l14794_1d543f050c_0, local_t2p_l14795_ba4aaeee5e_1, local_t2p_l14796_889e9c3cd7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14795_ba4aaeee5e_1.get()
                value_5 = value_4 == ""
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l14794_1d543f050c_0.get()
                        _roots.operands[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                        _roots.operands[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_15 = local_t2p_l14794_1d543f050c_0.get()
                                _roots.operands[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                                if value_17:
                                    value_19 = local_t2p_l14794_1d543f050c_0.get()
                                    _roots.operands[-1].append(value_19)
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    _roots.operands[-1].append(value_20)
                                    value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                                    _roots.operands[-1].append(value_21)
                                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                    _roots.operands[-1].append(value_22)
                                    value_18 = value_22
                                else:
                                    value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_23)
                                    value_18 = value_23
                                value_24 = _Cell(value_18)
                                _roots.operands[-1].append(value_24)
                                value_25 = _roots.keep(_Vector([value_24], 1))
                                local_t2p_l14797_83dd7637e3_25 = _roots.bind(_Cell(value_25))
                            value_27 = _roots.keep(local_t2p_l14797_83dd7637e3_25)
                            value_28 = _roots.keep(value_27)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_12, value_14, value_29)
                        _roots.operands[-1].append(value_30)
                else:
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l14794_1d543f050c_0.get()
                        _roots.operands[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                        _roots.operands[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_40 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = local_t2p_l14795_ba4aaeee5e_1.get()
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = local_t2p_l14796_889e9c3cd7_2.get()
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell("mkdir")
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(True)
                                _roots.operands[-1].append(value_47)
                                value_48 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, value_41, value_43, value_45, value_46, value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = _roots.keep(_Vector([value_49], 1))
                                local_t2p_l14798_dbc7a9374e_50 = _roots.bind(_Cell(value_50))
                            value_52 = _roots.keep(local_t2p_l14798_dbc7a9374e_50)
                            value_53 = _roots.keep(value_52)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_37, value_39, value_54)
                        _roots.operands[-1].append(value_55)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_mkdir_ts_nodeMkdirParent_178_1e6b63b914(state, local_t2p_l14799_31ec93191f_0) -> str:
    "Generated function: fn_t2p_rt_node_mkdir_ts_nodeMkdirParent_178_1e6b63b914"
    with state._heap.frame(state, (local_t2p_l14799_31ec93191f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14799_31ec93191f_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l14800_e00dc6708a_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l14800_e00dc6708a_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l14801_53e981b44f_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    value_10 = local_t2p_l14801_53e981b44f_8.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_12 = len(value_11.cells)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    value_14 = float(value_13)
                    value_15 = value_14 - 1.0
                    local_t2p_l14802_198bd4a4d6_15 = value_15
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l14802_198bd4a4d6_15
                            value_18 = value_17 >= 0.0
                            value_19 = value_18
                        finally:
                            _roots.heap.poll()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l14801_53e981b44f_8.get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l14802_198bd4a4d6_15
                                value_23 = _roots.keep(value_22)
                                if math.isnan(value_23):
                                    value_23 = 0
                                elif math.isinf(value_23):
                                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                else:
                                    value_23 = int(value_23)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                if value_24 < 0 or value_24 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_25 = value_21.cells[value_24].get()
                                value_26 = value_25 == 47.0
                                if value_26:
                                    with _roots.heap.statement_context:
                                        value_27 = local_t2p_l14801_53e981b44f_8.get()
                                        _roots.operands[-1].append(value_27)
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        _roots.operands[-1].append(value_28)
                                        value_29 = _roots.keep(0.0)
                                        if math.isnan(value_29):
                                            value_29 = 0
                                        elif math.isinf(value_29):
                                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                        else:
                                            value_29 = int(value_29)
                                        value_30 = int(value_29) & ((1 << 64) - 1)
                                        value_31 = local_t2p_l14802_198bd4a4d6_15
                                        value_32 = _roots.keep(value_31)
                                        if math.isnan(value_32):
                                            value_32 = 0
                                        elif math.isinf(value_32):
                                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                        else:
                                            value_32 = int(value_32)
                                        value_33 = int(value_32) & ((1 << 64) - 1)
                                        if value_30 < 0 or value_33 < value_30 or value_33 > len(value_28.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_34 = _roots.keep(bytearray())
                                        for value_35 in range(value_30, value_33):
                                            value_36 = _roots.keep(value_28.cells[value_35].get())
                                            if not (0 <= value_36 <= 65535) or int(value_36) != value_36:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_37 = _roots.keep(int(value_36))
                                            value_34.append(value_37 & 255)
                                            value_34.append(value_37 >> 8)
                                        try:
                                            value_38 = value_34.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        return value_38
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l14802_198bd4a4d6_15
                                value_40 = value_39 - 1.0
                                local_t2p_l14802_198bd4a4d6_15 = value_40
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_41 = local_t2p_l14799_31ec93191f_0.get()
                return value_41
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_inspect_1974____bf86d598f0 = False
def fn_t2p_rt_node_mkdir_ts_inspect_1974____bf86d598f0(state, local_t2p_l14803_986aa5ff05_0, local_t2p_l14804_6ee8a19c0b_1, local_t2p_l14805_5557b32585_2) -> None:
    "Generated function: fn_t2p_rt_node_mkdir_ts_inspect_1974____bf86d598f0"
    global _linked_fn_t2p_rt_node_mkdir_ts_inspect_1974____bf86d598f0, unit_6b7758a62fb4, unit_767dd32693a4
    if not _linked_fn_t2p_rt_node_mkdir_ts_inspect_1974____bf86d598f0:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_node_mkdir_ts_inspect_1974____bf86d598f0 = True
    with state._heap.frame(state, (local_t2p_l14803_986aa5ff05_0, local_t2p_l14804_6ee8a19c0b_1, local_t2p_l14805_5557b32585_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14804_6ee8a19c0b_1.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_7e84e21589(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14803_986aa5ff05_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l14804_6ee8a19c0b_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l14805_5557b32585_2.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2083__f5985f37eb(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_14(value_16, value_18, value_20)
                    return _Function(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2083__f5985f37eb, invoke, clone, state._function_code(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2083__f5985f37eb), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_14(value_9, value_11, value_13))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, value_7, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164 = False
def fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164(state, local_t2p_l14806_15d408af50_0) -> None:
    "Generated function: fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164"
    global _linked_fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164, unit_6b7758a62fb4, unit_767dd32693a4
    if not _linked_fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164 = True
    with state._heap.frame(state, (local_t2p_l14806_15d408af50_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14806_15d408af50_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l14806_15d408af50_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("")
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("")
                        _roots.operands[-1].append(value_13)
                        value_14 = fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e(state, value_11, value_12, value_13)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_15 = local_t2p_l14806_15d408af50_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = local_t2p_l14806_15d408af50_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = value_25 - 1.0
                value_27 = value_26
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_29 = value_18.cells[value_28].get()
                local_t2p_l14807_4f7bffc7ea_29 = value_29
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_31 = local_t2p_l14806_15d408af50_0.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                _roots.operands[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _roots.operands[-1].append(value_34)
                value_35 = _roots.keep(len(value_34.cells))
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = value_36 > 0
                if value_37:
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l14806_15d408af50_0.get()
                        _roots.operands[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                        _roots.operands[-1].append(value_40)
                        value_41 = local_t2p_l14806_15d408af50_0.get()
                        _roots.operands[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                        _roots.operands[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _roots.keep(len(value_44.cells))
                        value_46 = int(value_45) & ((1 << 64) - 1)
                        value_47 = value_46 - 1
                        value_48 = int(value_47) & ((1 << 64) - 1)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_49 = value_40.get()
                        _roots.operands[-1].append(value_49)
                        if value_48 < 0 or value_48 > len(value_49.cells):
                            raise PortableFault(1, None)
                        for value_50 in value_49.cells[value_48:]:
                            value_50.clear()
                        del value_49.cells[value_48:]
                else:
                    pass
            with _roots.heap.statement_context:
                value_51 = local_t2p_l14807_4f7bffc7ea_29
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l14806_15d408af50_0.get()
                _roots.operands[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _roots.operands[-1].append(value_54)
                value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_34ea8d340a(state, value_52, value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l14806_15d408af50_0.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l14807_4f7bffc7ea_29
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                def value_63(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        return value_63(value_65, value_67)
                    return _Function(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1, invoke, clone, state._function_code(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1), (state, capture0, capture1,))
                value_68 = _roots.keep(value_63(value_60, value_62))
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, value_58, value_69)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5 = False
def fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5(state, local_t2p_l14808_8b9af89be3_0, local_t2p_l14809_83049c141b_1):
    "Generated function: fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5"
    global _linked_fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5, unit_14232b3dff1b, unit_17d8b380b5d6, unit_1939b7e81368, unit_232313f05355, unit_74a4c8d757c9, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_c5fed1039dd5, unit_d6b98c02d7a7, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5 = True
    with state._heap.frame(state, (local_t2p_l14808_8b9af89be3_0, local_t2p_l14809_83049c141b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14810_fd18388bde_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = local_t2p_l14809_83049c141b_1.get()
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _roots.operands[-1].append(value_8)
                                value_9 = _Cell(1.0)
                                _roots.operands[-1].append(value_9)
                                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                                _roots.operands[-1].append(value_10)
                                local_t2p_l14811_279180dedd_10 = _roots.bind(_Cell(value_10))
                            with _roots.heap.statement_context:
                                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_12)
                                local_t2p_l14812_87bd25563a_12 = _roots.bind(_Cell(value_12))
                            with _roots.heap.statement_context:
                                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_14)
                                local_t2p_l14813_6d3739107c_14 = _roots.bind(_Cell(value_14))
                            with _roots.heap.statement_context:
                                value_16 = local_t2p_l14811_279180dedd_10.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                                value_18 = value_17 == 3
                                value_19 = value_18
                                if not value_18:
                                    value_20 = local_t2p_l14811_279180dedd_10.get()
                                    _roots.operands[-1].append(value_20)
                                    value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                                    value_22 = value_21 == 4
                                    value_19 = value_22
                                if value_19:
                                    try:
                                        value_23 = local_t2p_l14811_279180dedd_10.get()
                                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                        local_t2p_l14813_6d3739107c_14.value = _storage._store_37f69ecb266d05(local_t2p_l14813_6d3739107c_14.value, value_24)
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    with _roots.heap.statement_context:
                                        value_25 = local_t2p_l14811_279180dedd_10.get()
                                        _roots.operands[-1].append(value_25)
                                        value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                                        value_27 = value_26 != 0
                                        value_28 = value_27
                                        if value_27:
                                            value_29 = local_t2p_l14811_279180dedd_10.get()
                                            _roots.operands[-1].append(value_29)
                                            value_30 = _storage._read_tag_37f69ecb266d05(value_29, _roots.operands[-1])
                                            value_31 = value_30 != 1
                                            value_28 = value_31
                                        if value_28:
                                            def value_32():
                                                with _roots.heap.statement_context:
                                                    value_33 = local_t2p_l14811_279180dedd_10.get()
                                                    _roots.operands[-1].append(value_33)
                                                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                                    _roots.operands[-1].append(value_34)
                                                    value_35 = _Cell(value_34)
                                                    _roots.operands[-1].append(value_35)
                                                    value_36 = _Cell("recursive")
                                                    _roots.operands[-1].append(value_36)
                                                    value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                                                    _roots.operands[-1].append(value_37)
                                                    local_t2p_l14812_87bd25563a_12.value = _storage._store_37f69ecb266d05(local_t2p_l14812_87bd25563a_12.value, value_37)
                                                with _roots.heap.statement_context:
                                                    value_38 = local_t2p_l14811_279180dedd_10.get()
                                                    _roots.operands[-1].append(value_38)
                                                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                                    _roots.operands[-1].append(value_39)
                                                    value_40 = _Cell(value_39)
                                                    _roots.operands[-1].append(value_40)
                                                    value_41 = _Cell("mode")
                                                    _roots.operands[-1].append(value_41)
                                                    value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_40, value_41)
                                                    _roots.operands[-1].append(value_42)
                                                    local_t2p_l14813_6d3739107c_14.value = _storage._store_37f69ecb266d05(local_t2p_l14813_6d3739107c_14.value, value_42)
                                            value_32()
                                        else:
                                            pass
                            with _roots.heap.statement_context:
                                value_43 = local_t2p_l14812_87bd25563a_12.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = _storage._read_tag_37f69ecb266d05(value_43, _roots.operands[-1])
                                value_45 = value_44 == 0
                                if value_45:
                                    with _roots.heap.statement_context:
                                        value_46 = _Cell(False)
                                        _roots.operands[-1].append(value_46)
                                        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_46)
                                        _roots.operands[-1].append(value_47)
                                        local_t2p_l14812_87bd25563a_12.value = _storage._store_37f69ecb266d05(local_t2p_l14812_87bd25563a_12.value, value_47)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_48 = local_t2p_l14813_6d3739107c_14.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                                value_50 = value_49 == 0
                                if value_50:
                                    with _roots.heap.statement_context:
                                        value_51 = _Cell(511.0)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_51)
                                        _roots.operands[-1].append(value_52)
                                        local_t2p_l14813_6d3739107c_14.value = _storage._store_37f69ecb266d05(local_t2p_l14813_6d3739107c_14.value, value_52)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_53 = local_t2p_l14809_83049c141b_1.get()
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = _Cell(0.0)
                                _roots.operands[-1].append(value_55)
                                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_54, value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_57)
                                local_t2p_l14814_24b282f214_58 = value_58
                            with _roots.heap.statement_context:
                                value_60 = local_t2p_l14812_87bd25563a_12.get()
                                _roots.operands[-1].append(value_60)
                                value_61 = _storage._read_tag_37f69ecb266d05(value_60, _roots.operands[-1])
                                value_62 = value_61 != 2
                                if value_62:
                                    with _roots.heap.statement_context:
                                        value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                        _roots.operands[-1].append(value_63)
                                        value_64 = _Cell(value_63)
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _Cell("ERR_INVALID_ARG_TYPE")
                                        _roots.operands[-1].append(value_65)
                                        value_66 = local_t2p_l14812_87bd25563a_12.get()
                                        _roots.operands[-1].append(value_66)
                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                        _roots.operands[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _roots.operands[-1].append(value_68)
                                        value_69 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_68)
                                        value_70 = "The \"options.recursive\" property must be of type boolean. Received " + value_69
                                        value_71 = value_70 + ""
                                        value_72 = _Cell(value_71)
                                        _roots.operands[-1].append(value_72)
                                        value_73 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_64, value_65, value_72)
                                        _roots.operands[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _roots.operands[-1].append(value_74)
                                        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_74)
                                        _roots.operands[-1].append(value_75)
                                    with _roots.heap.statement_context:
                                        value_76 = local_t2p_l14810_fd18388bde_3.get()
                                        _roots.operands[-1].append(value_76)
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        _roots.operands[-1].append(value_77)
                                        value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                        _roots.operands[-1].append(value_78)
                                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                        _roots.operands[-1].append(value_79)
                                        raise _Return(value_79)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_80 = local_t2p_l14813_6d3739107c_14.get()
                                _roots.operands[-1].append(value_80)
                                value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                _roots.operands[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _roots.operands[-1].append(value_82)
                                value_83 = _Cell(511.0)
                                _roots.operands[-1].append(value_83)
                                value_84 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358(state, value_82, value_83)
                                local_t2p_l14815_f8f1d84b82_84 = value_84
                            with _roots.heap.statement_context:
                                value_86 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3(state)
                            with _roots.heap.statement_context:
                                value_87 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                                _roots.operands[-1].append(value_87)
                                local_t2p_l14816_5eba1a1583_87 = _roots.bind(_Cell(value_87))
                            with _roots.heap.statement_context:
                                value_89 = local_t2p_l14816_5eba1a1583_87.get()
                                _roots.operands[-1].append(value_89)
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _roots.operands[-1].append(value_90)
                                value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                                _roots.operands[-1].append(value_91)
                                value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                                _roots.operands[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _roots.operands[-1].append(value_93)
                                value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _roots.operands[-1].append(value_95)
                                def value_96():
                                    def invoke(argument0):
                                        return fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae(state, _Cell(argument0))
                                    def clone():
                                        return value_96()
                                    return _Function(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae, invoke, clone, state._function_code(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae), (state, ))
                                value_97 = _roots.keep(value_96())
                                value_98 = _Cell(value_97)
                                _roots.operands[-1].append(value_98)
                                value_99 = fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281(state, value_98)
                                _roots.operands[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _roots.operands[-1].append(value_100)
                                value_101 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_93, value_95, value_100)
                                _roots.operands[-1].append(value_101)
                                local_t2p_l14817_5957511a07_101 = _roots.bind(_Cell(value_101))
                            with _roots.heap.statement_context:
                                value_103 = local_t2p_l14817_5957511a07_101.get()
                                _roots.operands[-1].append(value_103)
                                value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                _roots.operands[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _roots.operands[-1].append(value_105)
                                value_106 = local_t2p_l14810_fd18388bde_3.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _roots.operands[-1].append(value_107)
                                def value_108(capture0):
                                    def invoke(argument1):
                                        return fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa(state, capture0, _Cell(argument1))
                                    def clone():
                                        value_109 = capture0.get()
                                        value_110 = _Cell(value_109)
                                        return value_108(value_110)
                                    return _Function(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa, invoke, clone, state._function_code(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa), (state, capture0,))
                                value_111 = _roots.keep(value_108(value_107))
                                value_112 = _Cell(value_111)
                                _roots.operands[-1].append(value_112)
                                value_113 = fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281(state, value_112)
                                _roots.operands[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _roots.operands[-1].append(value_114)
                                value_115 = local_t2p_l14810_fd18388bde_3.get()
                                _roots.operands[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _roots.operands[-1].append(value_116)
                                def value_117(capture0):
                                    def invoke(argument1):
                                        return fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc(state, capture0, _Cell(argument1))
                                    def clone():
                                        value_118 = capture0.get()
                                        value_119 = _Cell(value_118)
                                        return value_117(value_119)
                                    return _Function(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc, invoke, clone, state._function_code(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc), (state, capture0,))
                                value_120 = _roots.keep(value_117(value_116))
                                value_121 = _Cell(value_120)
                                _roots.operands[-1].append(value_121)
                                value_122 = fn_t2p_rt_node_mkdir_ts_callback_1278____506e723281(state, value_121)
                                _roots.operands[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _roots.operands[-1].append(value_123)
                                value_124 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5(state, value_105, value_114, value_123)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_125():
                                            nonlocal local_t2p_l14814_24b282f214_58, local_t2p_l14815_f8f1d84b82_84
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_126 = local_t2p_l14814_24b282f214_58
                                                    value_127 = _Cell(value_126)
                                                    value_128 = _Vector([value_127], 1)
                                                    local_t2p_l14818_e61abeab15_128 = _roots.bind(_Cell(value_128))
                                                finally:
                                                    _roots.heap.poll()
                                                value_130 = _roots.keep(local_t2p_l14818_e61abeab15_128)
                                                value_131 = _roots.keep(value_130)
                                            return value_131
                                        value_132 = _roots.keep(value_125())
                                        value_133 = local_t2p_l14815_f8f1d84b82_84
                                        value_134 = local_t2p_l14812_87bd25563a_12.get()
                                        _roots.operands[-1].append(value_134)
                                        if value_134.tag != 2:
                                            raise PortableFault(1, None)
                                        value_135 = value_134._read(0)
                                        value_136 = local_t2p_l14816_5eba1a1583_87.get()
                                        _roots.operands[-1].append(value_136)
                                        value_137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_137)
                                        value_138 = _roots.keep(Type_t2p_rt_node_mkdir_ts_State_1143____76673eeb88(value_132, value_133, value_135, value_136, value_137))
                                        local_t2p_l14819_b3b52568a6_138 = _roots.bind(_Cell(value_138))
                                    value_140 = _roots.keep(local_t2p_l14819_b3b52568a6_138)
                                    value_141 = _roots.keep(value_140)
                                value_142 = _Cell(value_141)
                                _roots.operands[-1].append(value_142)
                                value_143 = fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164(state, value_142)
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14820_1148e2256b_143 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_145 = local_t2p_l14810_fd18388bde_3.get()
                                    _roots.operands[-1].append(value_145)
                                    if value_145 is None:
                                        raise PortableFault(1, None)
                                    value_146 = value_145.get()
                                    _roots.operands[-1].append(value_146)
                                    value_147 = (value_146._fields[2].get() if value_146._addressed & (1 << 2) else value_146._fields[2])
                                    _roots.operands[-1].append(value_147)
                                    value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                                    _roots.operands[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _roots.operands[-1].append(value_149)
                                    value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _roots.operands[-1].append(value_151)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_152 = local_t2p_l14820_1148e2256b_143.get()
                                            value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                            value_154 = _Cell(value_153)
                                            value_155 = _Vector([value_154], 1)
                                            local_t2p_l14821_42c433e787_155 = _roots.bind(_Cell(value_155))
                                        finally:
                                            _roots.heap.poll()
                                        value_157 = _roots.keep(local_t2p_l14821_42c433e787_155)
                                        value_158 = _roots.keep(value_157)
                                    value_159 = _Cell(value_158)
                                    _roots.operands[-1].append(value_159)
                                    value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_149, value_151, value_159)
                                    _roots.operands[-1].append(value_160)
                        else:
                            raise
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            pass
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            with _roots.heap.statement_context:
                value_161 = local_t2p_l14810_fd18388bde_3.get()
                _roots.operands[-1].append(value_161)
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161.get()
                _roots.operands[-1].append(value_162)
                value_163 = (value_162._fields[0].get() if value_162._addressed & (1 << 0) else value_162._fields[0])
                _roots.operands[-1].append(value_163)
                value_164 = _storage._copy_37f69ecb266d05(value_163, False)
                _roots.operands[-1].append(value_164)
                raise _Return(value_164)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_jsNodeMkdirBinding__c347122e90 = False
def fn_t2p_rt_node_mkdir_ts_jsNodeMkdirBinding__c347122e90(state):
    "Generated function: fn_t2p_rt_node_mkdir_ts_jsNodeMkdirBinding__c347122e90"
    global _linked_fn_t2p_rt_node_mkdir_ts_jsNodeMkdirBinding__c347122e90, unit_258601f4c19b, unit_4d89f1d7a209, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_mkdir_ts_jsNodeMkdirBinding__c347122e90:
        from pcc_node_runtime.runtime.units.runtime_source import node_mkdir_metadata_b6da5da600 as unit_258601f4c19b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_mkdir_ts_jsNodeMkdirBinding__c347122e90 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_mkdir_ts_mkdirValue_4708____80198adefd.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_4 = _Cell("mkdir")
                            _roots.operands[-1].append(value_4)
                            value_5 = _Cell(2.0)
                            _roots.operands[-1].append(value_5)
                            value_6 = state.global_t2p_rt_node_mkdir_metadata_ts_nodeMkdirT_117616f9b0.get()
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(False)
                            _roots.operands[-1].append(value_8)
                            value_9 = _Cell(True)
                            _roots.operands[-1].append(value_9)
                            def value_10():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4890__c5e0a48e73(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_10()
                                return _Function(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4890__c5e0a48e73, invoke, clone, state._function_code(fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4890__c5e0a48e73), (state, ))
                            value_11 = _roots.keep(value_10())
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_4, value_5, value_7, value_8, value_9, value_12)
                            _roots.operands[-1].append(value_13)
                            local_t2p_l14822_1cb51910b2_13 = _roots.bind(_Cell(value_13))
                        with _roots.heap.statement_context:
                            value_15 = _Cell("mkdir")
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(2.0)
                            _roots.operands[-1].append(value_16)
                            def value_17():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_17()
                                return _Function(fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5, invoke, clone, state._function_code(fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5), (state, ))
                            value_18 = _roots.keep(value_17())
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_15, value_16, value_19)
                            _roots.operands[-1].append(value_20)
                            local_t2p_l14823_f7dc034405_20 = _roots.bind(_Cell(value_20))
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l14822_1cb51910b2_13.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                            value_24 = value_23 == 6
                            value_25 = value_24
                            if value_24:
                                value_26 = local_t2p_l14823_f7dc034405_20.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                                value_28 = value_27 == 6
                                value_25 = value_28
                            if value_25:
                                with _roots.heap.statement_context:
                                    value_29 = _roots.keep(None)
                                    try:
                                        value_31 = local_t2p_l14822_1cb51910b2_13.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31.tag != 6:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        _roots.operands[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _roots.operands[-1].append(value_33)
                                        value_30 = value_33
                                    except PortableFault as value_34:
                                        value_29 = value_34
                                        value_30 = None
                                    value_35 = local_t2p_l14823_f7dc034405_20.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35.tag != 6:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(0)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_37)
                                    _roots.operands[-1].append(value_38)
                                    if value_29 is not None:
                                        raise value_29
                                    value_30._cell(0).value = _storage._store_37f69ecb266d05(value_30._cell(0).value, value_38)
                            else:
                                pass
                        try:
                            value_39 = local_t2p_l14822_1cb51910b2_13.get()
                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                            state.global_t2p_rt_node_mkdir_ts_mkdirValue_4708____80198adefd.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_mkdir_ts_mkdirValue_4708____80198adefd.value, value_40)
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            try:
                value_41 = state.global_t2p_rt_node_mkdir_ts_mkdirValue_4708____80198adefd.get()
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554 = False
def fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554(state, local_t2p_l14824_4954a3ffe4_0, local_t2p_l14825_8c7e718c03_1, local_t2p_l14826_4bbd8e008c_2):
    "Generated function: fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554"
    global _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_1359__4acd326554 = True
    with state._heap.frame(state, (local_t2p_l14824_4954a3ffe4_0, local_t2p_l14825_8c7e718c03_1, local_t2p_l14826_4bbd8e008c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14824_4954a3ffe4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14826_4bbd8e008c_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2083__f5985f37eb(state, local_t2p_l14827_3ee01ed4ee_0, local_t2p_l14828_8f7471eed4_1, local_t2p_l14829_8f329a4400_2, local_t2p_l14830_445dcd69a0_3) -> None:
    "Generated function: fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2083__f5985f37eb"
    with state._heap.frame(state, (local_t2p_l14827_3ee01ed4ee_0, local_t2p_l14828_8f7471eed4_1, local_t2p_l14829_8f329a4400_2, local_t2p_l14830_445dcd69a0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14829_8f329a4400_2.get()
                value_6 = value_5 == "EEXIST"
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l14827_3ee01ed4ee_0.get()
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _roots.keep(len(value_11.cells))
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    value_14 = float(value_13)
                    value_15 = value_14 != 0.0
                    value_7 = value_15
                if value_7:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l14830_445dcd69a0_3.get()
                        _roots.operands[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                        value_19 = value_18 == ""
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l14830_445dcd69a0_3.get()
                            _roots.operands[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                            value_24 = value_23 == 1.0
                            value_20 = value_24
                        if value_20:
                            with _roots.heap.statement_context:
                                value_25 = local_t2p_l14827_3ee01ed4ee_0.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164(state, value_26)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l14827_3ee01ed4ee_0.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell("ENOTDIR")
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l14828_8f7471eed4_1.get()
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e(state, value_29, value_30, value_32)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l14830_445dcd69a0_3.get()
                _roots.operands[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _roots.operands[-1].append(value_35)
                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                value_37 = value_36 != ""
                if value_37:
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l14827_3ee01ed4ee_0.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l14830_445dcd69a0_3.get()
                        _roots.operands[-1].append(value_40)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = local_t2p_l14828_8f7471eed4_1.get()
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e(state, value_39, value_43, value_45)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_47 = local_t2p_l14827_3ee01ed4ee_0.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l14830_445dcd69a0_3.get()
                _roots.operands[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _roots.operands[-1].append(value_50)
                value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                value_52 = value_51 == 1.0
                if value_52:
                    value_53 = ""
                else:
                    value_53 = "EEXIST"
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l14828_8f7471eed4_1.get()
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e(state, value_48, value_54, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1 = False
def fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1(state, local_t2p_l14831_fccf7977e8_0, local_t2p_l14832_0b0a1c491d_1, local_t2p_l14833_dcebfd6b98_2) -> None:
    "Generated function: fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1"
    global _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_2604__7f946f2ad1 = True
    with state._heap.frame(state, (local_t2p_l14831_fccf7977e8_0, local_t2p_l14832_0b0a1c491d_1, local_t2p_l14833_dcebfd6b98_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14831_fccf7977e8_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                value_7 = _roots.keep(not (value_6))
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l14831_fccf7977e8_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l14833_dcebfd6b98_2.get()
                        _roots.operands[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l14832_0b0a1c491d_1.get()
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e(state, value_9, value_13, value_15)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l14833_dcebfd6b98_2.get()
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = value_19 == ""
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l14831_fccf7977e8_0.get()
                        _roots.operands[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._read_tag_37f69ecb266d05(value_23, _roots.operands[-1])
                        value_25 = value_24 == 0
                        if value_25:
                            with _roots.heap.statement_context:
                                value_26 = _roots.keep(None)
                                try:
                                    value_28 = local_t2p_l14831_fccf7977e8_0.get()
                                    _roots.operands[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _roots.operands[-1].append(value_29)
                                    value_27 = value_29
                                except PortableFault as value_30:
                                    value_26 = value_30
                                    value_27 = None
                                value_31 = local_t2p_l14832_0b0a1c491d_1.get()
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_32)
                                _roots.operands[-1].append(value_33)
                                if value_26 is not None:
                                    raise value_26
                                value_27._cell(4).value = _storage._store_37f69ecb266d05(value_27._cell(4).value, value_33)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l14831_fccf7977e8_0.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164(state, value_35)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_37 = local_t2p_l14833_dcebfd6b98_2.get()
                _roots.operands[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _roots.operands[-1].append(value_38)
                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                value_40 = value_39 == "EACCES"
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l14833_dcebfd6b98_2.get()
                    _roots.operands[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _roots.operands[-1].append(value_43)
                    value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                    value_45 = value_44 == "ENOSPC"
                    value_41 = value_45
                value_46 = value_41
                if not value_41:
                    value_47 = local_t2p_l14833_dcebfd6b98_2.get()
                    _roots.operands[-1].append(value_47)
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _roots.operands[-1].append(value_48)
                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                    value_50 = value_49 == "ENOTDIR"
                    value_46 = value_50
                value_51 = value_46
                if not value_46:
                    value_52 = local_t2p_l14833_dcebfd6b98_2.get()
                    _roots.operands[-1].append(value_52)
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    _roots.operands[-1].append(value_53)
                    value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                    value_55 = value_54 == "EPERM"
                    value_51 = value_55
                if value_51:
                    with _roots.heap.statement_context:
                        value_56 = local_t2p_l14831_fccf7977e8_0.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = local_t2p_l14833_dcebfd6b98_2.get()
                        _roots.operands[-1].append(value_58)
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l14832_0b0a1c491d_1.get()
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = fn_t2p_rt_node_mkdir_ts_finish_1429____e5cdae808e(state, value_57, value_61, value_63)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_65 = local_t2p_l14833_dcebfd6b98_2.get()
                _roots.operands[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _roots.operands[-1].append(value_66)
                value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                value_68 = value_67 == "ENOENT"
                if value_68:
                    with _roots.heap.statement_context:
                        value_69 = local_t2p_l14832_0b0a1c491d_1.get()
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = fn_t2p_rt_node_mkdir_ts_nodeMkdirParent_178_1e6b63b914(state, value_70)
                        local_t2p_l14834_123e301eb2_71 = value_71
                    with _roots.heap.statement_context:
                        value_73 = local_t2p_l14834_123e301eb2_71
                        value_74 = local_t2p_l14832_0b0a1c491d_1.get()
                        value_75 = value_73 != value_74
                        if value_75:
                            with _roots.heap.statement_context:
                                value_76 = local_t2p_l14831_fccf7977e8_0.get()
                                _roots.operands[-1].append(value_76)
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76.get()
                                _roots.operands[-1].append(value_77)
                                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                _roots.operands[-1].append(value_78)
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                _roots.operands[-1].append(value_79)
                                value_80 = local_t2p_l14832_0b0a1c491d_1.get()
                                value_81 = _roots.keep(value_79.capacity)
                                try:
                                    value_79.cells.append(_Cell(value_80))
                                    value_82 = _roots.keep(len(value_79.cells))
                                    value_79.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                                    if value_79.capacity != value_81:
                                        value_79.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            with _roots.heap.statement_context:
                                value_83 = local_t2p_l14831_fccf7977e8_0.get()
                                _roots.operands[-1].append(value_83)
                                if value_83 is None:
                                    raise PortableFault(1, None)
                                value_84 = value_83.get()
                                _roots.operands[-1].append(value_84)
                                value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                                _roots.operands[-1].append(value_85)
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85.get()
                                _roots.operands[-1].append(value_86)
                                value_87 = local_t2p_l14834_123e301eb2_71
                                value_88 = _roots.keep(value_86.capacity)
                                try:
                                    value_86.cells.append(_Cell(value_87))
                                    value_89 = _roots.keep(len(value_86.cells))
                                    value_86.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                                    if value_86.capacity != value_88:
                                        value_86.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            with _roots.heap.statement_context:
                                value_90 = local_t2p_l14831_fccf7977e8_0.get()
                                _roots.operands[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _roots.operands[-1].append(value_91)
                                value_92 = fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164(state, value_91)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_93 = local_t2p_l14831_fccf7977e8_0.get()
                        _roots.operands[-1].append(value_93)
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _roots.operands[-1].append(value_94)
                        value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                        _roots.operands[-1].append(value_95)
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        _roots.operands[-1].append(value_96)
                        value_97 = _roots.keep(len(value_96.cells))
                        value_98 = int(value_97) & ((1 << 64) - 1)
                        value_99 = float(value_98)
                        value_100 = value_99 == 0.0
                        if value_100:
                            with _roots.heap.statement_context:
                                value_101 = local_t2p_l14831_fccf7977e8_0.get()
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _roots.operands[-1].append(value_102)
                                value_103 = local_t2p_l14832_0b0a1c491d_1.get()
                                value_104 = _Cell(value_103)
                                _roots.operands[-1].append(value_104)
                                value_105 = _Cell("EEXIST")
                                _roots.operands[-1].append(value_105)
                                value_106 = fn_t2p_rt_node_mkdir_ts_inspect_1974____bf86d598f0(state, value_102, value_104, value_105)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_107 = local_t2p_l14831_fccf7977e8_0.get()
                        _roots.operands[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _roots.operands[-1].append(value_108)
                        value_109 = fn_t2p_rt_node_mkdir_ts_next_2397____7b212e9164(state, value_108)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = local_t2p_l14831_fccf7977e8_0.get()
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = local_t2p_l14832_0b0a1c491d_1.get()
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = local_t2p_l14833_dcebfd6b98_2.get()
                _roots.operands[-1].append(value_114)
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114.get()
                _roots.operands[-1].append(value_115)
                value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = fn_t2p_rt_node_mkdir_ts_inspect_1974____bf86d598f0(state, value_111, value_113, value_117)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae = False
def fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae(state, local_t2p_l14835_be67775c20_0):
    "Generated function: fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae"
    global _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4281__3ea7c718ae = True
    with state._heap.frame(state, (local_t2p_l14835_be67775c20_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14835_be67775c20_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa = False
def fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa(state, local_t2p_l14836_dba946b1ce_0, local_t2p_l14837_13ec620b59_1):
    "Generated function: fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa"
    global _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4359__17e16050aa = True
    with state._heap.frame(state, (local_t2p_l14836_dba946b1ce_0, local_t2p_l14837_13ec620b59_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14836_dba946b1ce_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l14837_13ec620b59_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l14838_544640b820_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l14838_544640b820_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc = False
def fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc(state, local_t2p_l14839_6c848f289d_0, local_t2p_l14840_87e837952e_1):
    "Generated function: fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc"
    global _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4439__45563e04cc = True
    with state._heap.frame(state, (local_t2p_l14839_6c848f289d_0, local_t2p_l14840_87e837952e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14839_6c848f289d_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l14840_87e837952e_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l14841_fbb52b4563_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l14841_fbb52b4563_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4890__c5e0a48e73(state, local_t2p_l14842_0d795f2b6c_0, local_t2p_l14843_b220fd482c_1, local_t2p_l14844_1e1233658c_2, local_t2p_l14845_a6df2a6e66_3):
    "Generated function: fn_t2p_rt_node_mkdir_ts_t2p_static_fn_4890__c5e0a48e73"
    with state._heap.frame(state, (local_t2p_l14842_0d795f2b6c_0, local_t2p_l14843_b220fd482c_1, local_t2p_l14844_1e1233658c_2, local_t2p_l14845_a6df2a6e66_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14844_1e1233658c_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14845_a6df2a6e66_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_mkdir_ts_mkdirCall_3252____5343762ce5(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_mkdir_ts_mkdirValue_4708___i_f82c918cc6 = False
def fn_t2p_rt_node_mkdir_ts_mkdirValue_4708___i_f82c918cc6(state):
    "Generated function: fn_t2p_rt_node_mkdir_ts_mkdirValue_4708___i_f82c918cc6"
    global _linked_fn_t2p_rt_node_mkdir_ts_mkdirValue_4708___i_f82c918cc6, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_mkdir_ts_mkdirValue_4708___i_f82c918cc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_mkdir_ts_mkdirValue_4708___i_f82c918cc6 = True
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

def fn_t2p_rt_node_mkdir_ts_t2p_u7432705f72745f_a44c693020(state):
    "Generated function: fn_t2p_rt_node_mkdir_ts_t2p_u7432705f72745f_a44c693020"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_mkdir_ts_mkdirValue_4708___i_f82c918cc6(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
