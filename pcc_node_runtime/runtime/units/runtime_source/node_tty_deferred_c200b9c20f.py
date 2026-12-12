# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_tty_deferred_ts_JsNodeTtyDef_9799253c6f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663734373437393566363436353636363537323732363536343566373437335f7334613733346536663634363535343734373934343635363636353732373236353634353037323666366636363566333833393335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17, field18):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17, field18]
        self._addressed = 0

    @property
    def _slot_profile_1900eab6c0(self):
        return self._cell(0)

    @property
    def _slot_executableSha256_bd892a4b58(self):
        return self._cell(1)

    @property
    def _slot_ttySourceSha256_25ad68304b(self):
        return self._cell(2)

    @property
    def _slot_colorSourceSha256_88ee4048c9(self):
        return self._cell(3)

    @property
    def _slot_graphSha256_3590ef17b3(self):
        return self._cell(4)

    @property
    def _slot_identities_13c7351360(self):
        return self._cell(5)

    @property
    def _slot_namespace_9359f3bb2e(self):
        return self._cell(6)

    @property
    def _slot_commonjs_7595297f38(self):
        return self._cell(7)

    @property
    def _slot_writeStream_2ff9071795(self):
        return self._cell(8)

    @property
    def _slot_writeStreamPrototype_e1678fd88a(self):
        return self._cell(9)

    @property
    def _slot_hasColors_29e7167835(self):
        return self._cell(10)

    @property
    def _slot_getColorDepth_d7ef859d53(self):
        return self._cell(11)

    @property
    def _slot_hasColorsPrototype_628afe5ef5(self):
        return self._cell(12)

    @property
    def _slot_getColorDepthPrototype_29a6ae332d(self):
        return self._cell(13)

    @property
    def _slot_objectPrototype_2fd15ae1cd(self):
        return self._cell(14)

    @property
    def _slot_functionPrototype_594746bdb8(self):
        return self._cell(15)

    @property
    def _slot_objectConstructor_e9fcd5b3ee(self):
        return self._cell(16)

    @property
    def _slot_functionConstructor_bc6ea62a10(self):
        return self._cell(17)

    @property
    def _slot_objects_e4cd302972(self):
        return self._cell(18)

_linked_fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc = False
def fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc(state, local_t2p_l15437_1560136512_0, local_t2p_l15438_adb8d1b078_1):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc, unit_494b68d4bf7e, unit_73e301235121, unit_f7c86c823907
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc:
        from pcc_js.runtime.units.runtime_source import native_identity_ffdbff824d as unit_494b68d4bf7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import native_deferred_41dfcb44df as unit_f7c86c823907
        _linked_fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc = True
    with state._heap.frame(state, (local_t2p_l15437_1560136512_0, local_t2p_l15438_adb8d1b078_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15439_80d6b3cb2c_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l15439_80d6b3cb2c_2
                            value_5 = local_t2p_l15437_1560136512_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[18].get() if value_6._addressed & (1 << 18) else value_6._fields[18])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l15437_1560136512_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[18].get() if value_15._addressed & (1 << 18) else value_15._fields[18])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l15439_80d6b3cb2c_2
                                value_19 = _roots.keep(value_18)
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l15438_adb8d1b078_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l15437_1560136512_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[18].get() if value_27._addressed & (1 << 18) else value_27._fields[18])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l15439_80d6b3cb2c_2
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
                                        _roots.operands[0].append(value_33)
                                        return value_33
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
                                value_34 = local_t2p_l15439_80d6b3cb2c_2
                                value_35 = value_34 + 1.0
                                local_t2p_l15439_80d6b3cb2c_2 = value_35
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_36 = _Cell("t2p: selected tty identity has no complete descriptor observation")
                _roots.operands[-1].append(value_36)
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                _roots.operands[-1].append(value_37)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l15438_adb8d1b078_1.get()
                        value_39 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33._empty_0
                        _roots.operands[-1].append(value_39)
                        with _roots.heap.scope_context:
                            try:
                                value_40 = _Vector([], 0)
                                local_t2p_l15440_b79a41257d_40 = _roots.bind(_Cell(value_40))
                            finally:
                                _roots.heap.poll()
                            value_42 = _roots.keep(local_t2p_l15440_b79a41257d_40)
                            value_43 = _roots.keep(value_42)
                        value_44 = _roots.keep(unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_a961a874ee(value_38, value_39, False, value_43, ""))
                        local_t2p_l15441_3036040a10_44 = _roots.bind(_Cell(value_44))
                    value_46 = _roots.keep(local_t2p_l15441_3036040a10_44)
                    value_47 = _roots.keep(value_46)
                _roots.operands[0].append(value_47)
                return value_47
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_deferred_ts_sameFunction_ba9b244b9b = False
def fn_t2p_rt_node_tty_deferred_ts_sameFunction_ba9b244b9b(state, local_t2p_l15442_4c79909a7a_0, local_t2p_l15443_787e05cac5_1) -> None:
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_sameFunction_ba9b244b9b"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_sameFunction_ba9b244b9b, unit_73e301235121
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_sameFunction_ba9b244b9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_tty_deferred_ts_sameFunction_ba9b244b9b = True
    with state._heap.frame(state, (local_t2p_l15442_4c79909a7a_0, local_t2p_l15443_787e05cac5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15442_4c79909a7a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l15442_4c79909a7a_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_798546d244897c(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 10
                    value_6 = value_13
                value_14 = value_6
                if not value_6:
                    value_15 = local_t2p_l15443_787e05cac5_1.get()
                    value_16 = value_15 == ""
                    value_14 = value_16
                value_17 = value_14
                if not value_14:
                    value_18 = local_t2p_l15442_4c79909a7a_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18.tag != 6:
                        raise PortableFault(1, None)
                    value_19 = value_18._read(0)
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                    _roots.operands[-1].append(value_21)
                    if value_21.tag != 10:
                        raise PortableFault(1, None)
                    value_22 = value_21.cells[3].get()
                    value_23 = local_t2p_l15443_787e05cac5_1.get()
                    value_24 = value_22 != value_23
                    value_17 = value_24
                if value_17:
                    with _roots.heap.statement_context:
                        value_25 = _Cell("t2p: tty color body differs from its original source implementation binding")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                        _roots.operands[-1].append(value_26)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d = False
def fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d(state, local_t2p_l15444_0996e9ba8a_0, local_t2p_l15445_f51607da44_1):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d, unit_73e301235121
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d = True
    with state._heap.frame(state, (local_t2p_l15444_0996e9ba8a_0, local_t2p_l15445_f51607da44_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: Node tty WriteStream body is unimplemented")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_deferred_ts_namespaceBin_1f9ae9abfa = False
def fn_t2p_rt_node_tty_deferred_ts_namespaceBin_1f9ae9abfa(state, local_t2p_l15446_7c92fc6c70_0, local_t2p_l15447_e732d911fd_1, local_t2p_l15448_9b83cc97a2_2):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_namespaceBin_1f9ae9abfa"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_namespaceBin_1f9ae9abfa, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_namespaceBin_1f9ae9abfa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_tty_deferred_ts_namespaceBin_1f9ae9abfa = True
    with state._heap.frame(state, (local_t2p_l15446_7c92fc6c70_0, local_t2p_l15447_e732d911fd_1, local_t2p_l15448_9b83cc97a2_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l15447_e732d911fd_1.get()
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_651e5a06b7(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_651e5a06b7, invoke, clone, state._function_code(fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_651e5a06b7), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = local_t2p_l15446_7c92fc6c70_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l15448_9b83cc97a2_2.get()
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        def value_11(capture0, capture1):
                            def invoke():
                                return fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3(state, capture0, capture1)
                            def clone():
                                value_12 = capture0.get()
                                value_13 = _Cell(value_12)
                                value_14 = capture1.get()
                                value_15 = _Cell(value_14)
                                return value_11(value_13, value_15)
                            return _Function(fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3, invoke, clone, state._function_code(fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3), (state, capture0, capture1,))
                        value_16 = _roots.keep(value_11(value_8, value_10))
                        value_17 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(value_4, value_16, value_6))
                        local_t2p_l15449_437a912956_17 = _roots.bind(_Cell(value_17))
                    value_19 = _roots.keep(local_t2p_l15449_437a912956_17)
                    value_20 = _roots.keep(value_19)
                _roots.operands[0].append(value_20)
                return value_20
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyReg_a98ad58b18 = False
def fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyReg_a98ad58b18(state, local_t2p_l15450_dd52608116_0):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyReg_a98ad58b18"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyReg_a98ad58b18, unit_232313f05355, unit_3d0c4d3b503e, unit_494b68d4bf7e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_b5f6d84dcf7e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_f7c86c823907
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyReg_a98ad58b18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import native_identity_ffdbff824d as unit_494b68d4bf7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import node_tty_4b99e9589b as unit_b5f6d84dcf7e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source import native_deferred_41dfcb44df as unit_f7c86c823907
        _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyReg_a98ad58b18 = True
    with state._heap.frame(state, (local_t2p_l15450_dd52608116_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = value_4 != "node22-tty-deferred-v1"
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l15450_dd52608116_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                    value_10 = value_9 != "e6ec2c188d83d813f81f2de8aea084d74dce603ac1abedd0a30ad941b10087b2"
                    value_6 = value_10
                value_11 = value_6
                if not value_6:
                    value_12 = local_t2p_l15450_dd52608116_0.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                    value_15 = value_14 != "9d05c1f3cbacb47623d49eeb09dd185cca4d80bcdfb4ed769fde90e0535ffe7b"
                    value_11 = value_15
                value_16 = value_11
                if not value_11:
                    value_17 = local_t2p_l15450_dd52608116_0.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                    value_20 = value_19 != "7fd56dd588215eb1e70a29f66101aab58c979fc2f4e86a27ead83c93c142049a"
                    value_16 = value_20
                value_21 = value_16
                if not value_16:
                    value_22 = local_t2p_l15450_dd52608116_0.get()
                    _roots.operands[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
                    value_25 = _roots.keep(len(value_24.encode('utf-16-le')) // 2)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    value_27 = float(value_26)
                    value_28 = value_27 != 64.0
                    value_21 = value_28
                value_29 = value_21
                if not value_21:
                    value_30 = local_t2p_l15450_dd52608116_0.get()
                    _roots.operands[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = (value_31._fields[18].get() if value_31._addressed & (1 << 18) else value_31._fields[18])
                    _roots.operands[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _roots.keep(len(value_33.cells))
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_37 = value_36 != 8.0
                    value_29 = value_37
                if value_29:
                    with _roots.heap.statement_context:
                        value_38 = _Cell("t2p: tty deferred profile lacks its pinned native source proof")
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                        _roots.operands[-1].append(value_39)
                        _roots.operands[0].append(value_39)
                        return value_39
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                value_42 = value_41 != 0
                if value_42:
                    with _roots.heap.statement_context:
                        value_43 = state.global_t2p_rt_node_tty_deferred_ts_registeredGr_e7773a0aca.get()
                        value_44 = local_t2p_l15450_dd52608116_0.get()
                        _roots.operands[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                        value_47 = value_43 != value_46
                        value_48 = value_47
                        if not value_47:
                            value_49 = state.global_t2p_rt_node_tty_deferred_ts_registeredPr_b992a25dfb.get()
                            _roots.operands[-1].append(value_49)
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            _roots.operands[-1].append(value_50)
                            value_51 = _roots.keep(0.0)
                            if math.isnan(value_51):
                                value_51 = 0
                            elif math.isinf(value_51):
                                value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                            else:
                                value_51 = int(value_51)
                            value_52 = int(value_51) & ((1 << 64) - 1)
                            if value_52 < 0 or value_52 >= len(value_50.cells):
                                raise PortableFault(1, None)
                            value_53 = value_50.cells[value_52].get()
                            _roots.operands[-1].append(value_53)
                            value_54 = local_t2p_l15450_dd52608116_0.get()
                            _roots.operands[-1].append(value_54)
                            value_55 = _reference_identity(value_53) != _reference_identity(value_54)
                            value_48 = value_55
                        if value_48:
                            with _roots.heap.statement_context:
                                value_56 = _Cell("t2p: tty module already belongs to a different native observation")
                                _roots.operands[-1].append(value_56)
                                value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_56)
                                _roots.operands[-1].append(value_57)
                                _roots.operands[0].append(value_57)
                                return value_57
                        else:
                            pass
                    try:
                        value_58 = state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409.get()
                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                        _roots.operands[0].append(value_59)
                        return value_59
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_60 = local_t2p_l15450_dd52608116_0.get()
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        value_62 = (value_61._fields[6].get() if value_61._addressed & (1 << 6) else value_61._fields[6])
                        value_63 = _Cell(value_62)
                        value_64 = local_t2p_l15450_dd52608116_0.get()
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        value_66 = (value_65._fields[7].get() if value_65._addressed & (1 << 7) else value_65._fields[7])
                        value_67 = _Cell(value_66)
                        value_68 = local_t2p_l15450_dd52608116_0.get()
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68.get()
                        value_70 = (value_69._fields[8].get() if value_69._addressed & (1 << 8) else value_69._fields[8])
                        value_71 = _Cell(value_70)
                        value_72 = local_t2p_l15450_dd52608116_0.get()
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        value_74 = (value_73._fields[9].get() if value_73._addressed & (1 << 9) else value_73._fields[9])
                        value_75 = _Cell(value_74)
                        value_76 = local_t2p_l15450_dd52608116_0.get()
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76.get()
                        value_78 = (value_77._fields[10].get() if value_77._addressed & (1 << 10) else value_77._fields[10])
                        value_79 = _Cell(value_78)
                        value_80 = local_t2p_l15450_dd52608116_0.get()
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        value_82 = (value_81._fields[11].get() if value_81._addressed & (1 << 11) else value_81._fields[11])
                        value_83 = _Cell(value_82)
                        value_84 = local_t2p_l15450_dd52608116_0.get()
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        value_86 = (value_85._fields[12].get() if value_85._addressed & (1 << 12) else value_85._fields[12])
                        value_87 = _Cell(value_86)
                        value_88 = local_t2p_l15450_dd52608116_0.get()
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        value_90 = (value_89._fields[13].get() if value_89._addressed & (1 << 13) else value_89._fields[13])
                        value_91 = _Cell(value_90)
                        value_92 = local_t2p_l15450_dd52608116_0.get()
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92.get()
                        value_94 = (value_93._fields[14].get() if value_93._addressed & (1 << 14) else value_93._fields[14])
                        value_95 = _Cell(value_94)
                        value_96 = local_t2p_l15450_dd52608116_0.get()
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        value_98 = (value_97._fields[15].get() if value_97._addressed & (1 << 15) else value_97._fields[15])
                        value_99 = _Cell(value_98)
                        value_100 = local_t2p_l15450_dd52608116_0.get()
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        value_102 = (value_101._fields[16].get() if value_101._addressed & (1 << 16) else value_101._fields[16])
                        value_103 = _Cell(value_102)
                        value_104 = local_t2p_l15450_dd52608116_0.get()
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_105 = value_104.get()
                        value_106 = (value_105._fields[17].get() if value_105._addressed & (1 << 17) else value_105._fields[17])
                        value_107 = _Cell(value_106)
                        value_108 = _Vector([value_63, value_67, value_71, value_75, value_79, value_83, value_87, value_91, value_95, value_99, value_103, value_107], 12)
                        local_t2p_l15451_66adced046_108 = _roots.bind(_Cell(value_108))
                    finally:
                        _roots.heap.poll()
                    value_110 = _roots.keep(local_t2p_l15451_66adced046_108)
                    value_111 = _roots.keep(value_110)
                local_t2p_l15452_7b9806dc6b_111 = _roots.bind(_Cell(value_111))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15453_67ad6bc909_112 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_114 = local_t2p_l15453_67ad6bc909_112
                            value_115 = local_t2p_l15452_7b9806dc6b_111.get()
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_117 = len(value_116.cells)
                            value_118 = int(value_117) & ((1 << 64) - 1)
                            value_119 = float(value_118)
                            value_120 = value_114 < value_119
                            value_121 = value_120
                        finally:
                            _roots.heap.poll()
                        if not value_121:
                            break
                        try:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l15454_e1cd5b6bb6_121 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_123 = local_t2p_l15454_e1cd5b6bb6_121
                                            value_124 = local_t2p_l15453_67ad6bc909_112
                                            value_125 = value_123 < value_124
                                            value_126 = value_125
                                        finally:
                                            _roots.heap.poll()
                                        if not value_126:
                                            break
                                        try:
                                            def value_127():
                                                nonlocal local_t2p_l15453_67ad6bc909_112, local_t2p_l15454_e1cd5b6bb6_121
                                                with _roots.heap.statement_context:
                                                    value_128 = local_t2p_l15452_7b9806dc6b_111.get()
                                                    _roots.operands[-1].append(value_128)
                                                    if value_128 is None:
                                                        raise PortableFault(1, None)
                                                    value_129 = value_128.get()
                                                    _roots.operands[-1].append(value_129)
                                                    value_130 = local_t2p_l15453_67ad6bc909_112
                                                    value_131 = _roots.keep(value_130)
                                                    if math.isnan(value_131):
                                                        value_131 = 0
                                                    elif math.isinf(value_131):
                                                        value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                                                    else:
                                                        value_131 = int(value_131)
                                                    value_132 = int(value_131) & ((1 << 64) - 1)
                                                    if value_132 < 0 or value_132 >= len(value_129.cells):
                                                        raise PortableFault(1, None)
                                                    value_133 = value_129.cells[value_132].get()
                                                    value_134 = local_t2p_l15452_7b9806dc6b_111.get()
                                                    _roots.operands[-1].append(value_134)
                                                    if value_134 is None:
                                                        raise PortableFault(1, None)
                                                    value_135 = value_134.get()
                                                    _roots.operands[-1].append(value_135)
                                                    value_136 = local_t2p_l15454_e1cd5b6bb6_121
                                                    value_137 = _roots.keep(value_136)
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
                                                    value_140 = value_133 == value_139
                                                    if value_140:
                                                        with _roots.heap.statement_context:
                                                            value_141 = _Cell("t2p: tty selected roles collapse distinct native identities")
                                                            _roots.operands[-1].append(value_141)
                                                            value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_141)
                                                            _roots.operands[-1].append(value_142)
                                                            raise _Return(value_142)
                                                    else:
                                                        pass
                                            value_127()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_143():
                                                nonlocal local_t2p_l15453_67ad6bc909_112, local_t2p_l15454_e1cd5b6bb6_121
                                                try:
                                                    value_144 = local_t2p_l15454_e1cd5b6bb6_121
                                                    value_145 = value_144 + 1.0
                                                    local_t2p_l15454_e1cd5b6bb6_121 = value_145
                                                finally:
                                                    _roots.heap.poll()
                                            value_143()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_146 = local_t2p_l15453_67ad6bc909_112
                                value_147 = value_146 + 1.0
                                local_t2p_l15453_67ad6bc909_112 = value_147
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15455_4ce4df107c_147 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_149 = local_t2p_l15455_4ce4df107c_147
                            value_150 = local_t2p_l15450_dd52608116_0.get()
                            if value_150 is None:
                                raise PortableFault(1, None)
                            value_151 = value_150.get()
                            value_152 = (value_151._fields[18].get() if value_151._addressed & (1 << 18) else value_151._fields[18])
                            if value_152 is None:
                                raise PortableFault(1, None)
                            value_153 = value_152.get()
                            value_154 = len(value_153.cells)
                            value_155 = int(value_154) & ((1 << 64) - 1)
                            value_156 = float(value_155)
                            value_157 = value_149 < value_156
                            value_158 = value_157
                        finally:
                            _roots.heap.poll()
                        if not value_158:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_159 = local_t2p_l15450_dd52608116_0.get()
                                _roots.operands[-1].append(value_159)
                                if value_159 is None:
                                    raise PortableFault(1, None)
                                value_160 = value_159.get()
                                _roots.operands[-1].append(value_160)
                                value_161 = (value_160._fields[18].get() if value_160._addressed & (1 << 18) else value_160._fields[18])
                                _roots.operands[-1].append(value_161)
                                if value_161 is None:
                                    raise PortableFault(1, None)
                                value_162 = value_161.get()
                                _roots.operands[-1].append(value_162)
                                value_163 = local_t2p_l15455_4ce4df107c_147
                                value_164 = _roots.keep(value_163)
                                if math.isnan(value_164):
                                    value_164 = 0
                                elif math.isinf(value_164):
                                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                else:
                                    value_164 = int(value_164)
                                value_165 = int(value_164) & ((1 << 64) - 1)
                                if value_165 < 0 or value_165 >= len(value_162.cells):
                                    raise PortableFault(1, None)
                                value_166 = value_162.cells[value_165].get()
                                _roots.operands[-1].append(value_166)
                                if value_166 is None:
                                    raise PortableFault(1, None)
                                value_167 = value_166.get()
                                _roots.operands[-1].append(value_167)
                                value_168 = (value_167._fields[0].get() if value_167._addressed & (1 << 0) else value_167._fields[0])
                                value_169 = local_t2p_l15452_7b9806dc6b_111.get()
                                _roots.operands[-1].append(value_169)
                                if value_169 is None:
                                    raise PortableFault(1, None)
                                value_170 = value_169.get()
                                _roots.operands[-1].append(value_170)
                                value_171 = local_t2p_l15455_4ce4df107c_147
                                value_172 = _roots.keep(value_171)
                                if math.isnan(value_172):
                                    value_172 = 0
                                elif math.isinf(value_172):
                                    value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                                else:
                                    value_172 = int(value_172)
                                value_173 = int(value_172) & ((1 << 64) - 1)
                                if value_173 < 0 or value_173 >= len(value_170.cells):
                                    raise PortableFault(1, None)
                                value_174 = value_170.cells[value_173].get()
                                value_175 = value_168 != value_174
                                if value_175:
                                    with _roots.heap.statement_context:
                                        value_176 = _Cell("t2p: tty selected observation role differs")
                                        _roots.operands[-1].append(value_176)
                                        value_177 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_176)
                                        _roots.operands[-1].append(value_177)
                                        _roots.operands[0].append(value_177)
                                        return value_177
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_178 = local_t2p_l15450_dd52608116_0.get()
                                _roots.operands[-1].append(value_178)
                                if value_178 is None:
                                    raise PortableFault(1, None)
                                value_179 = value_178.get()
                                _roots.operands[-1].append(value_179)
                                value_180 = (value_179._fields[18].get() if value_179._addressed & (1 << 18) else value_179._fields[18])
                                _roots.operands[-1].append(value_180)
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                _roots.operands[-1].append(value_181)
                                value_182 = local_t2p_l15455_4ce4df107c_147
                                value_183 = _roots.keep(value_182)
                                if math.isnan(value_183):
                                    value_183 = 0
                                elif math.isinf(value_183):
                                    value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                else:
                                    value_183 = int(value_183)
                                value_184 = int(value_183) & ((1 << 64) - 1)
                                if value_184 < 0 or value_184 >= len(value_181.cells):
                                    raise PortableFault(1, None)
                                value_185 = value_181.cells[value_184].get()
                                _roots.operands[-1].append(value_185)
                                if value_185 is None:
                                    raise PortableFault(1, None)
                                value_186 = value_185.get()
                                _roots.operands[-1].append(value_186)
                                value_187 = (value_186._fields[1].get() if value_186._addressed & (1 << 1) else value_186._fields[1])
                                _roots.operands[-1].append(value_187)
                                value_188 = _storage._read_tag_a618905ecbd1f0(value_187, _roots.operands[-1])
                                value_189 = value_188 == 0
                                if value_189:
                                    with _roots.heap.statement_context:
                                        value_190 = _Cell("t2p: tty selected prototype lacks observation")
                                        _roots.operands[-1].append(value_190)
                                        value_191 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_190)
                                        _roots.operands[-1].append(value_191)
                                        _roots.operands[0].append(value_191)
                                        return value_191
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_192 = local_t2p_l15455_4ce4df107c_147
                                value_193 = value_192 + 1.0
                                local_t2p_l15455_4ce4df107c_147 = value_193
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_194 = unit_b5f6d84dcf7e.fn_t2p_rt_node_tty_ts_jsNodeTtyDefaultColor_990ad83c78(state)
                _roots.operands[-1].append(value_194)
                local_t2p_l15456_1f5a424e99_194 = _roots.bind(_Cell(value_194))
            with _roots.heap.statement_context:
                value_196 = local_t2p_l15456_1f5a424e99_194.get()
                _roots.operands[-1].append(value_196)
                value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                _roots.operands[-1].append(value_197)
                value_198 = _Cell(value_197)
                _roots.operands[-1].append(value_198)
                value_199 = _Cell("hasColors")
                _roots.operands[-1].append(value_199)
                value_200 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_198, value_199)
                _roots.operands[-1].append(value_200)
                local_t2p_l15457_4dacde3af6_200 = _roots.bind(_Cell(value_200))
            with _roots.heap.statement_context:
                value_202 = local_t2p_l15456_1f5a424e99_194.get()
                _roots.operands[-1].append(value_202)
                value_203 = _storage._copy_37f69ecb266d05(value_202, False)
                _roots.operands[-1].append(value_203)
                value_204 = _Cell(value_203)
                _roots.operands[-1].append(value_204)
                value_205 = _Cell("getColorDepth")
                _roots.operands[-1].append(value_205)
                value_206 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_204, value_205)
                _roots.operands[-1].append(value_206)
                local_t2p_l15458_0f353dff3f_206 = _roots.bind(_Cell(value_206))
            with _roots.heap.statement_context:
                value_208 = local_t2p_l15457_4dacde3af6_200.get()
                _roots.operands[-1].append(value_208)
                value_209 = _storage._copy_37f69ecb266d05(value_208, False)
                _roots.operands[-1].append(value_209)
                value_210 = _Cell(value_209)
                _roots.operands[-1].append(value_210)
                value_211 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_211)
                value_212 = _Cell(value_211)
                _roots.operands[-1].append(value_212)
                value_213 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_213)
                if value_213 is None:
                    raise PortableFault(1, None)
                value_214 = value_213.get()
                _roots.operands[-1].append(value_214)
                value_215 = (value_214._fields[10].get() if value_214._addressed & (1 << 10) else value_214._fields[10])
                value_216 = _Cell(value_215)
                _roots.operands[-1].append(value_216)
                value_217 = fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc(state, value_212, value_216)
                _roots.operands[-1].append(value_217)
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217.get()
                _roots.operands[-1].append(value_218)
                value_219 = (value_218._fields[4].get() if value_218._addressed & (1 << 4) else value_218._fields[4])
                value_220 = _Cell(value_219)
                _roots.operands[-1].append(value_220)
                value_221 = fn_t2p_rt_node_tty_deferred_ts_sameFunction_ba9b244b9b(state, value_210, value_220)
            with _roots.heap.statement_context:
                value_222 = local_t2p_l15458_0f353dff3f_206.get()
                _roots.operands[-1].append(value_222)
                value_223 = _storage._copy_37f69ecb266d05(value_222, False)
                _roots.operands[-1].append(value_223)
                value_224 = _Cell(value_223)
                _roots.operands[-1].append(value_224)
                value_225 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_225)
                value_226 = _Cell(value_225)
                _roots.operands[-1].append(value_226)
                value_227 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_227)
                if value_227 is None:
                    raise PortableFault(1, None)
                value_228 = value_227.get()
                _roots.operands[-1].append(value_228)
                value_229 = (value_228._fields[11].get() if value_228._addressed & (1 << 11) else value_228._fields[11])
                value_230 = _Cell(value_229)
                _roots.operands[-1].append(value_230)
                value_231 = fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc(state, value_226, value_230)
                _roots.operands[-1].append(value_231)
                if value_231 is None:
                    raise PortableFault(1, None)
                value_232 = value_231.get()
                _roots.operands[-1].append(value_232)
                value_233 = (value_232._fields[4].get() if value_232._addressed & (1 << 4) else value_232._fields[4])
                value_234 = _Cell(value_233)
                _roots.operands[-1].append(value_234)
                value_235 = fn_t2p_rt_node_tty_deferred_ts_sameFunction_ba9b244b9b(state, value_224, value_234)
            with _roots.heap.statement_context:
                value_236 = local_t2p_l15457_4dacde3af6_200.get()
                _roots.operands[-1].append(value_236)
                value_237 = _storage._copy_37f69ecb266d05(value_236, False)
                _roots.operands[-1].append(value_237)
                value_238 = _Cell(value_237)
                _roots.operands[-1].append(value_238)
                value_239 = _Cell("prototype")
                _roots.operands[-1].append(value_239)
                value_240 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_238, value_239)
                _roots.operands[-1].append(value_240)
                local_t2p_l15459_239a44eb4c_240 = _roots.bind(_Cell(value_240))
            with _roots.heap.statement_context:
                value_242 = local_t2p_l15458_0f353dff3f_206.get()
                _roots.operands[-1].append(value_242)
                value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                _roots.operands[-1].append(value_243)
                value_244 = _Cell(value_243)
                _roots.operands[-1].append(value_244)
                value_245 = _Cell("prototype")
                _roots.operands[-1].append(value_245)
                value_246 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_244, value_245)
                _roots.operands[-1].append(value_246)
                local_t2p_l15460_0258e5cb5c_246 = _roots.bind(_Cell(value_246))
            with _roots.heap.statement_context:
                value_248 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_248)
                local_t2p_l15461_a8e22beb7a_248 = _roots.bind(_Cell(value_248))
            with _roots.heap.statement_context:
                value_250 = _Cell("WriteStream")
                _roots.operands[-1].append(value_250)
                value_251 = _Cell(1.0)
                _roots.operands[-1].append(value_251)
                def value_252():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_252()
                    return _Function(fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d, invoke, clone, state._function_code(fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d), (state, ))
                value_253 = _roots.keep(value_252())
                value_254 = _Cell(value_253)
                _roots.operands[-1].append(value_254)
                def value_255():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_255()
                    return _Function(fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d, invoke, clone, state._function_code(fn_t2p_rt_node_tty_deferred_ts_streamBody_2_526471f31d), (state, ))
                value_256 = _roots.keep(value_255())
                value_257 = _Cell(value_256)
                _roots.operands[-1].append(value_257)
                value_258 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_258)
                value_259 = _Cell(value_258)
                _roots.operands[-1].append(value_259)
                value_260 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_260)
                if value_260 is None:
                    raise PortableFault(1, None)
                value_261 = value_260.get()
                _roots.operands[-1].append(value_261)
                value_262 = (value_261._fields[8].get() if value_261._addressed & (1 << 8) else value_261._fields[8])
                value_263 = _Cell(value_262)
                _roots.operands[-1].append(value_263)
                value_264 = fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc(state, value_259, value_263)
                _roots.operands[-1].append(value_264)
                if value_264 is None:
                    raise PortableFault(1, None)
                value_265 = value_264.get()
                _roots.operands[-1].append(value_265)
                value_266 = (value_265._fields[4].get() if value_265._addressed & (1 << 4) else value_265._fields[4])
                value_267 = _Cell(value_266)
                _roots.operands[-1].append(value_267)
                value_268 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_250, value_251, value_254, value_257, value_267)
                _roots.operands[-1].append(value_268)
                local_t2p_l15462_ee62e2ef29_268 = _roots.bind(_Cell(value_268))
            with _roots.heap.statement_context:
                value_270 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_270)
                local_t2p_l15463_0a83aa70b2_270 = _roots.bind(_Cell(value_270))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_272 = local_t2p_l15450_dd52608116_0.get()
                                if value_272 is None:
                                    raise PortableFault(1, None)
                                value_273 = value_272.get()
                                value_274 = (value_273._fields[7].get() if value_273._addressed & (1 << 7) else value_273._fields[7])
                                value_275 = local_t2p_l15461_a8e22beb7a_248.get()
                                value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                                value_277 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_274, value_276)
                                local_t2p_l15464_73e690161e_277 = _roots.bind(_Cell(value_277))
                            finally:
                                _roots.heap.poll()
                            value_279 = _roots.keep(local_t2p_l15464_73e690161e_277)
                            value_280 = _roots.keep(value_279)
                        value_281 = _Cell(value_280)
                        _roots.operands[-1].append(value_281)
                        with _roots.heap.scope_context:
                            try:
                                value_282 = local_t2p_l15450_dd52608116_0.get()
                                if value_282 is None:
                                    raise PortableFault(1, None)
                                value_283 = value_282.get()
                                value_284 = (value_283._fields[8].get() if value_283._addressed & (1 << 8) else value_283._fields[8])
                                value_285 = local_t2p_l15462_ee62e2ef29_268.get()
                                value_286 = _storage._copy_37f69ecb266d05(value_285, False)
                                value_287 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_284, value_286)
                                local_t2p_l15465_5558035914_287 = _roots.bind(_Cell(value_287))
                            finally:
                                _roots.heap.poll()
                            value_289 = _roots.keep(local_t2p_l15465_5558035914_287)
                            value_290 = _roots.keep(value_289)
                        value_291 = _Cell(value_290)
                        _roots.operands[-1].append(value_291)
                        with _roots.heap.scope_context:
                            try:
                                value_292 = local_t2p_l15450_dd52608116_0.get()
                                if value_292 is None:
                                    raise PortableFault(1, None)
                                value_293 = value_292.get()
                                value_294 = (value_293._fields[9].get() if value_293._addressed & (1 << 9) else value_293._fields[9])
                                value_295 = local_t2p_l15463_0a83aa70b2_270.get()
                                value_296 = _storage._copy_37f69ecb266d05(value_295, False)
                                value_297 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_294, value_296)
                                local_t2p_l15466_c031e99498_297 = _roots.bind(_Cell(value_297))
                            finally:
                                _roots.heap.poll()
                            value_299 = _roots.keep(local_t2p_l15466_c031e99498_297)
                            value_300 = _roots.keep(value_299)
                        value_301 = _Cell(value_300)
                        _roots.operands[-1].append(value_301)
                        with _roots.heap.scope_context:
                            try:
                                value_302 = local_t2p_l15450_dd52608116_0.get()
                                if value_302 is None:
                                    raise PortableFault(1, None)
                                value_303 = value_302.get()
                                value_304 = (value_303._fields[10].get() if value_303._addressed & (1 << 10) else value_303._fields[10])
                                value_305 = local_t2p_l15457_4dacde3af6_200.get()
                                value_306 = _storage._copy_37f69ecb266d05(value_305, False)
                                value_307 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_304, value_306)
                                local_t2p_l15467_dc8fc09ab4_307 = _roots.bind(_Cell(value_307))
                            finally:
                                _roots.heap.poll()
                            value_309 = _roots.keep(local_t2p_l15467_dc8fc09ab4_307)
                            value_310 = _roots.keep(value_309)
                        value_311 = _Cell(value_310)
                        _roots.operands[-1].append(value_311)
                        with _roots.heap.scope_context:
                            try:
                                value_312 = local_t2p_l15450_dd52608116_0.get()
                                if value_312 is None:
                                    raise PortableFault(1, None)
                                value_313 = value_312.get()
                                value_314 = (value_313._fields[11].get() if value_313._addressed & (1 << 11) else value_313._fields[11])
                                value_315 = local_t2p_l15458_0f353dff3f_206.get()
                                value_316 = _storage._copy_37f69ecb266d05(value_315, False)
                                value_317 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_314, value_316)
                                local_t2p_l15468_49195f48a7_317 = _roots.bind(_Cell(value_317))
                            finally:
                                _roots.heap.poll()
                            value_319 = _roots.keep(local_t2p_l15468_49195f48a7_317)
                            value_320 = _roots.keep(value_319)
                        value_321 = _Cell(value_320)
                        _roots.operands[-1].append(value_321)
                        with _roots.heap.scope_context:
                            try:
                                value_322 = local_t2p_l15450_dd52608116_0.get()
                                if value_322 is None:
                                    raise PortableFault(1, None)
                                value_323 = value_322.get()
                                value_324 = (value_323._fields[12].get() if value_323._addressed & (1 << 12) else value_323._fields[12])
                                value_325 = local_t2p_l15459_239a44eb4c_240.get()
                                value_326 = _storage._copy_37f69ecb266d05(value_325, False)
                                value_327 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_324, value_326)
                                local_t2p_l15469_a8a93103c6_327 = _roots.bind(_Cell(value_327))
                            finally:
                                _roots.heap.poll()
                            value_329 = _roots.keep(local_t2p_l15469_a8a93103c6_327)
                            value_330 = _roots.keep(value_329)
                        value_331 = _Cell(value_330)
                        _roots.operands[-1].append(value_331)
                        with _roots.heap.scope_context:
                            try:
                                value_332 = local_t2p_l15450_dd52608116_0.get()
                                if value_332 is None:
                                    raise PortableFault(1, None)
                                value_333 = value_332.get()
                                value_334 = (value_333._fields[13].get() if value_333._addressed & (1 << 13) else value_333._fields[13])
                                value_335 = local_t2p_l15460_0258e5cb5c_246.get()
                                value_336 = _storage._copy_37f69ecb266d05(value_335, False)
                                value_337 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_334, value_336)
                                local_t2p_l15470_9d5d1c4fdd_337 = _roots.bind(_Cell(value_337))
                            finally:
                                _roots.heap.poll()
                            value_339 = _roots.keep(local_t2p_l15470_9d5d1c4fdd_337)
                            value_340 = _roots.keep(value_339)
                        value_341 = _Cell(value_340)
                        _roots.operands[-1].append(value_341)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_342 = local_t2p_l15450_dd52608116_0.get()
                                _roots.operands[-1].append(value_342)
                                if value_342 is None:
                                    raise PortableFault(1, None)
                                value_343 = value_342.get()
                                _roots.operands[-1].append(value_343)
                                value_344 = (value_343._fields[14].get() if value_343._addressed & (1 << 14) else value_343._fields[14])
                                value_345 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                                _roots.operands[-1].append(value_345)
                                value_346 = _Cell(value_345)
                                _roots.operands[-1].append(value_346)
                                value_347 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_346)
                                _roots.operands[-1].append(value_347)
                                value_348 = _roots.keep(unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_344, value_347))
                                local_t2p_l15471_812dea7659_348 = _roots.bind(_Cell(value_348))
                            value_350 = _roots.keep(local_t2p_l15471_812dea7659_348)
                            value_351 = _roots.keep(value_350)
                        value_352 = _Cell(value_351)
                        _roots.operands[-1].append(value_352)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_353 = local_t2p_l15450_dd52608116_0.get()
                                _roots.operands[-1].append(value_353)
                                if value_353 is None:
                                    raise PortableFault(1, None)
                                value_354 = value_353.get()
                                _roots.operands[-1].append(value_354)
                                value_355 = (value_354._fields[15].get() if value_354._addressed & (1 << 15) else value_354._fields[15])
                                value_356 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                                _roots.operands[-1].append(value_356)
                                value_357 = _Cell(value_356)
                                _roots.operands[-1].append(value_357)
                                value_358 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_357)
                                _roots.operands[-1].append(value_358)
                                value_359 = _roots.keep(unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_355, value_358))
                                local_t2p_l15472_da70046c16_359 = _roots.bind(_Cell(value_359))
                            value_361 = _roots.keep(local_t2p_l15472_da70046c16_359)
                            value_362 = _roots.keep(value_361)
                        value_363 = _Cell(value_362)
                        _roots.operands[-1].append(value_363)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_364 = local_t2p_l15450_dd52608116_0.get()
                                _roots.operands[-1].append(value_364)
                                if value_364 is None:
                                    raise PortableFault(1, None)
                                value_365 = value_364.get()
                                _roots.operands[-1].append(value_365)
                                value_366 = (value_365._fields[16].get() if value_365._addressed & (1 << 16) else value_365._fields[16])
                                value_367 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                                _roots.operands[-1].append(value_367)
                                value_368 = _roots.keep(unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_366, value_367))
                                local_t2p_l15473_459eec99db_368 = _roots.bind(_Cell(value_368))
                            value_370 = _roots.keep(local_t2p_l15473_459eec99db_368)
                            value_371 = _roots.keep(value_370)
                        value_372 = _Cell(value_371)
                        _roots.operands[-1].append(value_372)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_373 = local_t2p_l15450_dd52608116_0.get()
                                _roots.operands[-1].append(value_373)
                                if value_373 is None:
                                    raise PortableFault(1, None)
                                value_374 = value_373.get()
                                _roots.operands[-1].append(value_374)
                                value_375 = (value_374._fields[17].get() if value_374._addressed & (1 << 17) else value_374._fields[17])
                                value_376 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f(state)
                                _roots.operands[-1].append(value_376)
                                value_377 = _roots.keep(unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_375, value_376))
                                local_t2p_l15474_bd4a9d3a23_377 = _roots.bind(_Cell(value_377))
                            value_379 = _roots.keep(local_t2p_l15474_bd4a9d3a23_377)
                            value_380 = _roots.keep(value_379)
                        value_381 = _Cell(value_380)
                        _roots.operands[-1].append(value_381)
                        value_382 = _roots.keep(_Vector([value_281, value_291, value_301, value_311, value_321, value_331, value_341, value_352, value_363, value_372, value_381], 11))
                        local_t2p_l15475_a73084c00e_382 = _roots.bind(_Cell(value_382))
                    value_384 = _roots.keep(local_t2p_l15475_a73084c00e_382)
                    value_385 = _roots.keep(value_384)
                local_t2p_l15476_52d31dc292_385 = _roots.bind(_Cell(value_385))
            with _roots.heap.statement_context:
                value_387 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_387)
                if value_387 is None:
                    raise PortableFault(1, None)
                value_388 = value_387.get()
                _roots.operands[-1].append(value_388)
                value_389 = (value_388._fields[5].get() if value_388._addressed & (1 << 5) else value_388._fields[5])
                _roots.operands[-1].append(value_389)
                value_390 = _Cell(value_389)
                _roots.operands[-1].append(value_390)
                value_391 = local_t2p_l15476_52d31dc292_385.get()
                _roots.operands[-1].append(value_391)
                value_392 = _Cell(value_391)
                _roots.operands[-1].append(value_392)
                value_393 = unit_f7c86c823907.fn_t2p_rt_native_deferred_ts_jsDeferredNati_99d7260570(state, value_390, value_392)
                _roots.operands[-1].append(value_393)
                local_t2p_l15477_996e8f935e_393 = _roots.bind(_Cell(value_393))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_395 = _Vector([], 0)
                        local_t2p_l15478_23c3e90be4_395 = _roots.bind(_Cell(value_395))
                    finally:
                        _roots.heap.poll()
                    value_397 = _roots.keep(local_t2p_l15478_23c3e90be4_395)
                    value_398 = _roots.keep(value_397)
                local_t2p_l15479_d30335e455_398 = _roots.bind(_Cell(value_398))
            with _roots.heap.statement_context:
                value_400 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_400)
                value_401 = _Cell(value_400)
                _roots.operands[-1].append(value_401)
                value_402 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_402)
                if value_402 is None:
                    raise PortableFault(1, None)
                value_403 = value_402.get()
                _roots.operands[-1].append(value_403)
                value_404 = (value_403._fields[6].get() if value_403._addressed & (1 << 6) else value_403._fields[6])
                value_405 = _Cell(value_404)
                _roots.operands[-1].append(value_405)
                value_406 = fn_t2p_rt_node_tty_deferred_ts_observation__b7e2f6fbdc(state, value_401, value_405)
                _roots.operands[-1].append(value_406)
                local_t2p_l15480_7bfffb6c74_406 = _roots.bind(_Cell(value_406))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15481_c7be0e6315_407 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_409 = local_t2p_l15481_c7be0e6315_407
                            value_410 = local_t2p_l15480_7bfffb6c74_406.get()
                            if value_410 is None:
                                raise PortableFault(1, None)
                            value_411 = value_410.get()
                            value_412 = (value_411._fields[3].get() if value_411._addressed & (1 << 3) else value_411._fields[3])
                            if value_412 is None:
                                raise PortableFault(1, None)
                            value_413 = value_412.get()
                            value_414 = len(value_413.cells)
                            value_415 = int(value_414) & ((1 << 64) - 1)
                            value_416 = float(value_415)
                            value_417 = value_409 < value_416
                            value_418 = value_417
                        finally:
                            _roots.heap.poll()
                        if not value_418:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_419 = local_t2p_l15480_7bfffb6c74_406.get()
                                    if value_419 is None:
                                        raise PortableFault(1, None)
                                    value_420 = value_419.get()
                                    value_421 = (value_420._fields[3].get() if value_420._addressed & (1 << 3) else value_420._fields[3])
                                    if value_421 is None:
                                        raise PortableFault(1, None)
                                    value_422 = value_421.get()
                                    value_423 = local_t2p_l15481_c7be0e6315_407
                                    value_424 = value_423
                                    if math.isnan(value_424):
                                        value_424 = 0
                                    elif math.isinf(value_424):
                                        value_424 = ((1 << 64) - 1) if value_424 > 0 else 0
                                    else:
                                        value_424 = int(value_424)
                                    value_425 = int(value_424) & ((1 << 64) - 1)
                                    if value_425 < 0 or value_425 >= len(value_422.cells):
                                        raise PortableFault(1, None)
                                    value_426 = value_422.cells[value_425].get()
                                    local_t2p_l15482_c670227da7_426 = _roots.bind(_Cell(value_426))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_428 = local_t2p_l15482_c670227da7_426.get()
                                    _roots.operands[-1].append(value_428)
                                    if value_428 is None:
                                        raise PortableFault(1, None)
                                    value_429 = value_428.get()
                                    _roots.operands[-1].append(value_429)
                                    value_430 = (value_429._fields[0].get() if value_429._addressed & (1 << 0) else value_429._fields[0])
                                    _roots.operands[-1].append(value_430)
                                    value_431 = _storage._read_tag_48dfed9e430384(value_430, _roots.operands[-1])
                                    value_432 = value_431 == 0
                                    if value_432:
                                        def value_433():
                                            nonlocal local_t2p_l15481_c7be0e6315_407
                                            with _roots.heap.statement_context:
                                                value_434 = local_t2p_l15482_c670227da7_426.get()
                                                _roots.operands[-1].append(value_434)
                                                if value_434 is None:
                                                    raise PortableFault(1, None)
                                                value_435 = value_434.get()
                                                _roots.operands[-1].append(value_435)
                                                value_436 = (value_435._fields[1].get() if value_435._addressed & (1 << 1) else value_435._fields[1])
                                                value_437 = value_436
                                                if not value_436:
                                                    value_438 = local_t2p_l15482_c670227da7_426.get()
                                                    _roots.operands[-1].append(value_438)
                                                    if value_438 is None:
                                                        raise PortableFault(1, None)
                                                    value_439 = value_438.get()
                                                    _roots.operands[-1].append(value_439)
                                                    value_440 = (value_439._fields[2].get() if value_439._addressed & (1 << 2) else value_439._fields[2])
                                                    _roots.operands[-1].append(value_440)
                                                    value_441 = _storage._read_tag_ad6faea3527c49(value_440, _roots.operands[-1])
                                                    value_442 = value_441 != 9
                                                    value_437 = value_442
                                                if value_437:
                                                    with _roots.heap.statement_context:
                                                        value_443 = _Cell("t2p: tty namespace export requires a direct identity")
                                                        _roots.operands[-1].append(value_443)
                                                        value_444 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_443)
                                                        _roots.operands[-1].append(value_444)
                                                        raise _Return(value_444)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_445 = local_t2p_l15479_d30335e455_398.get()
                                                _roots.operands[-1].append(value_445)
                                                if value_445 is None:
                                                    raise PortableFault(1, None)
                                                value_446 = value_445.get()
                                                _roots.operands[-1].append(value_446)
                                                value_447 = local_t2p_l15477_996e8f935e_393.get()
                                                _roots.operands[-1].append(value_447)
                                                value_448 = _Cell(value_447)
                                                _roots.operands[-1].append(value_448)
                                                value_449 = local_t2p_l15482_c670227da7_426.get()
                                                _roots.operands[-1].append(value_449)
                                                if value_449 is None:
                                                    raise PortableFault(1, None)
                                                value_450 = value_449.get()
                                                _roots.operands[-1].append(value_450)
                                                value_451 = (value_450._fields[0].get() if value_450._addressed & (1 << 0) else value_450._fields[0])
                                                _roots.operands[-1].append(value_451)
                                                if value_451.tag != 0:
                                                    raise PortableFault(1, None)
                                                value_452 = value_451._read(0)
                                                value_453 = _Cell(value_452)
                                                _roots.operands[-1].append(value_453)
                                                value_454 = local_t2p_l15482_c670227da7_426.get()
                                                _roots.operands[-1].append(value_454)
                                                if value_454 is None:
                                                    raise PortableFault(1, None)
                                                value_455 = value_454.get()
                                                _roots.operands[-1].append(value_455)
                                                value_456 = (value_455._fields[2].get() if value_455._addressed & (1 << 2) else value_455._fields[2])
                                                _roots.operands[-1].append(value_456)
                                                if value_456.tag != 9:
                                                    raise PortableFault(1, None)
                                                value_457 = value_456._read(0)
                                                value_458 = _Cell(value_457)
                                                _roots.operands[-1].append(value_458)
                                                value_459 = fn_t2p_rt_node_tty_deferred_ts_namespaceBin_1f9ae9abfa(state, value_448, value_453, value_458)
                                                _roots.operands[-1].append(value_459)
                                                value_460 = _roots.keep(value_446.capacity)
                                                try:
                                                    value_446.cells.append(_Cell(value_459))
                                                    value_461 = _roots.keep(len(value_446.cells))
                                                    value_446.capacity = value_460 if value_461 <= value_460 else max(value_461, max(1, value_460 * 2))
                                                    if value_446.capacity != value_460:
                                                        value_446.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_433()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_462 = local_t2p_l15481_c7be0e6315_407
                                value_463 = value_462 + 1.0
                                local_t2p_l15481_c7be0e6315_407 = value_463
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_464 = local_t2p_l15479_d30335e455_398.get()
                _roots.operands[-1].append(value_464)
                value_465 = _Cell(value_464)
                _roots.operands[-1].append(value_465)
                value_466 = unit_73e301235121.fn_t2p_rt_core_ts_jsNamespaceNew_15684____318fd76a8d(state, value_465)
                _roots.operands[-1].append(value_466)
                local_t2p_l15483_190c717e1f_466 = _roots.bind(_Cell(value_466))
            with _roots.heap.statement_context:
                value_468 = local_t2p_l15477_996e8f935e_393.get()
                _roots.operands[-1].append(value_468)
                if value_468 is None:
                    raise PortableFault(1, None)
                value_469 = value_468.get()
                _roots.operands[-1].append(value_469)
                value_470 = (value_469._fields[1].get() if value_469._addressed & (1 << 1) else value_469._fields[1])
                _roots.operands[-1].append(value_470)
                if value_470 is None:
                    raise PortableFault(1, None)
                value_471 = value_470.get()
                _roots.operands[-1].append(value_471)
                with _roots.heap.scope_context:
                    try:
                        value_472 = local_t2p_l15450_dd52608116_0.get()
                        if value_472 is None:
                            raise PortableFault(1, None)
                        value_473 = value_472.get()
                        value_474 = (value_473._fields[6].get() if value_473._addressed & (1 << 6) else value_473._fields[6])
                        value_475 = local_t2p_l15483_190c717e1f_466.get()
                        value_476 = _storage._copy_37f69ecb266d05(value_475, False)
                        value_477 = unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_474, value_476)
                        local_t2p_l15484_814b885c6d_477 = _roots.bind(_Cell(value_477))
                    finally:
                        _roots.heap.poll()
                    value_479 = _roots.keep(local_t2p_l15484_814b885c6d_477)
                    value_480 = _roots.keep(value_479)
                value_481 = _roots.keep(value_471.capacity)
                try:
                    value_471.cells.append(_Cell(value_480))
                    value_482 = _roots.keep(len(value_471.cells))
                    value_471.capacity = value_481 if value_482 <= value_481 else max(value_482, max(1, value_481 * 2))
                    if value_471.capacity != value_481:
                        value_471.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_483 = _Vector([], 0)
                        local_t2p_l15485_123b3cff63_483 = _roots.bind(_Cell(value_483))
                    finally:
                        _roots.heap.poll()
                    value_485 = _roots.keep(local_t2p_l15485_123b3cff63_483)
                    value_486 = _roots.keep(value_485)
                local_t2p_l15486_66769fb03a_486 = _roots.bind(_Cell(value_486))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15487_5dc7da77b2_487 = 1.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_489 = local_t2p_l15487_5dc7da77b2_487
                            value_490 = local_t2p_l15450_dd52608116_0.get()
                            if value_490 is None:
                                raise PortableFault(1, None)
                            value_491 = value_490.get()
                            value_492 = (value_491._fields[18].get() if value_491._addressed & (1 << 18) else value_491._fields[18])
                            if value_492 is None:
                                raise PortableFault(1, None)
                            value_493 = value_492.get()
                            value_494 = len(value_493.cells)
                            value_495 = int(value_494) & ((1 << 64) - 1)
                            value_496 = float(value_495)
                            value_497 = value_489 < value_496
                            value_498 = value_497
                        finally:
                            _roots.heap.poll()
                        if not value_498:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_499 = local_t2p_l15486_66769fb03a_486.get()
                                _roots.operands[-1].append(value_499)
                                if value_499 is None:
                                    raise PortableFault(1, None)
                                value_500 = value_499.get()
                                _roots.operands[-1].append(value_500)
                                value_501 = local_t2p_l15450_dd52608116_0.get()
                                _roots.operands[-1].append(value_501)
                                if value_501 is None:
                                    raise PortableFault(1, None)
                                value_502 = value_501.get()
                                _roots.operands[-1].append(value_502)
                                value_503 = (value_502._fields[18].get() if value_502._addressed & (1 << 18) else value_502._fields[18])
                                _roots.operands[-1].append(value_503)
                                if value_503 is None:
                                    raise PortableFault(1, None)
                                value_504 = value_503.get()
                                _roots.operands[-1].append(value_504)
                                value_505 = local_t2p_l15487_5dc7da77b2_487
                                value_506 = _roots.keep(value_505)
                                if math.isnan(value_506):
                                    value_506 = 0
                                elif math.isinf(value_506):
                                    value_506 = ((1 << 64) - 1) if value_506 > 0 else 0
                                else:
                                    value_506 = int(value_506)
                                value_507 = int(value_506) & ((1 << 64) - 1)
                                if value_507 < 0 or value_507 >= len(value_504.cells):
                                    raise PortableFault(1, None)
                                value_508 = value_504.cells[value_507].get()
                                _roots.operands[-1].append(value_508)
                                value_509 = _roots.keep(value_500.capacity)
                                try:
                                    value_500.cells.append(_Cell(value_508))
                                    value_510 = _roots.keep(len(value_500.cells))
                                    value_500.capacity = value_509 if value_510 <= value_509 else max(value_510, max(1, value_509 * 2))
                                    if value_500.capacity != value_509:
                                        value_500.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_511 = local_t2p_l15487_5dc7da77b2_487
                                value_512 = value_511 + 1.0
                                local_t2p_l15487_5dc7da77b2_487 = value_512
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_513 = local_t2p_l15477_996e8f935e_393.get()
                _roots.operands[-1].append(value_513)
                value_514 = _Cell(value_513)
                _roots.operands[-1].append(value_514)
                value_515 = local_t2p_l15486_66769fb03a_486.get()
                _roots.operands[-1].append(value_515)
                value_516 = _Cell(value_515)
                _roots.operands[-1].append(value_516)
                value_517 = unit_f7c86c823907.fn_t2p_rt_native_deferred_ts_jsPrepareNativ_187e4674dc(state, value_514, value_516)
                _roots.operands[-1].append(value_517)
                local_t2p_l15488_4878bb792c_517 = _roots.bind(_Cell(value_517))
            with _roots.heap.statement_context:
                value_519 = local_t2p_l15488_4878bb792c_517.get()
                _roots.operands[-1].append(value_519)
                value_520 = _Cell(value_519)
                _roots.operands[-1].append(value_520)
                value_521 = unit_f7c86c823907.fn_t2p_rt_native_deferred_ts_jsApplyNativeO_61bd7f8125(state, value_520)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15489_cb29ea7d49_521 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_523 = local_t2p_l15489_cb29ea7d49_521
                            value_524 = local_t2p_l15476_52d31dc292_385.get()
                            if value_524 is None:
                                raise PortableFault(1, None)
                            value_525 = value_524.get()
                            value_526 = len(value_525.cells)
                            value_527 = int(value_526) & ((1 << 64) - 1)
                            value_528 = float(value_527)
                            value_529 = value_523 < value_528
                            value_530 = value_529
                        finally:
                            _roots.heap.poll()
                        if not value_530:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_531 = local_t2p_l15476_52d31dc292_385.get()
                                    if value_531 is None:
                                        raise PortableFault(1, None)
                                    value_532 = value_531.get()
                                    value_533 = local_t2p_l15489_cb29ea7d49_521
                                    value_534 = value_533
                                    if math.isnan(value_534):
                                        value_534 = 0
                                    elif math.isinf(value_534):
                                        value_534 = ((1 << 64) - 1) if value_534 > 0 else 0
                                    else:
                                        value_534 = int(value_534)
                                    value_535 = int(value_534) & ((1 << 64) - 1)
                                    if value_535 < 0 or value_535 >= len(value_532.cells):
                                        raise PortableFault(1, None)
                                    value_536 = value_532.cells[value_535].get()
                                    local_t2p_l15490_cec1831623_536 = _roots.bind(_Cell(value_536))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_538 = local_t2p_l15490_cec1831623_536.get()
                                    _roots.operands[-1].append(value_538)
                                    if value_538 is None:
                                        raise PortableFault(1, None)
                                    value_539 = value_538.get()
                                    _roots.operands[-1].append(value_539)
                                    value_540 = (value_539._fields[0].get() if value_539._addressed & (1 << 0) else value_539._fields[0])
                                    value_541 = local_t2p_l15450_dd52608116_0.get()
                                    _roots.operands[-1].append(value_541)
                                    if value_541 is None:
                                        raise PortableFault(1, None)
                                    value_542 = value_541.get()
                                    _roots.operands[-1].append(value_542)
                                    value_543 = (value_542._fields[8].get() if value_542._addressed & (1 << 8) else value_542._fields[8])
                                    value_544 = value_540 == value_543
                                    value_545 = value_544
                                    if not value_544:
                                        value_546 = local_t2p_l15490_cec1831623_536.get()
                                        _roots.operands[-1].append(value_546)
                                        if value_546 is None:
                                            raise PortableFault(1, None)
                                        value_547 = value_546.get()
                                        _roots.operands[-1].append(value_547)
                                        value_548 = (value_547._fields[0].get() if value_547._addressed & (1 << 0) else value_547._fields[0])
                                        value_549 = local_t2p_l15450_dd52608116_0.get()
                                        _roots.operands[-1].append(value_549)
                                        if value_549 is None:
                                            raise PortableFault(1, None)
                                        value_550 = value_549.get()
                                        _roots.operands[-1].append(value_550)
                                        value_551 = (value_550._fields[10].get() if value_550._addressed & (1 << 10) else value_550._fields[10])
                                        value_552 = value_548 == value_551
                                        value_545 = value_552
                                    value_553 = value_545
                                    if not value_545:
                                        value_554 = local_t2p_l15490_cec1831623_536.get()
                                        _roots.operands[-1].append(value_554)
                                        if value_554 is None:
                                            raise PortableFault(1, None)
                                        value_555 = value_554.get()
                                        _roots.operands[-1].append(value_555)
                                        value_556 = (value_555._fields[0].get() if value_555._addressed & (1 << 0) else value_555._fields[0])
                                        value_557 = local_t2p_l15450_dd52608116_0.get()
                                        _roots.operands[-1].append(value_557)
                                        if value_557 is None:
                                            raise PortableFault(1, None)
                                        value_558 = value_557.get()
                                        _roots.operands[-1].append(value_558)
                                        value_559 = (value_558._fields[11].get() if value_558._addressed & (1 << 11) else value_558._fields[11])
                                        value_560 = value_556 == value_559
                                        value_553 = value_560
                                    if value_553:
                                        def value_561():
                                            nonlocal local_t2p_l15489_cb29ea7d49_521
                                            with _roots.heap.statement_context:
                                                value_562 = local_t2p_l15490_cec1831623_536.get()
                                                _roots.operands[-1].append(value_562)
                                                if value_562 is None:
                                                    raise PortableFault(1, None)
                                                value_563 = value_562.get()
                                                _roots.operands[-1].append(value_563)
                                                value_564 = (value_563._fields[1].get() if value_563._addressed & (1 << 1) else value_563._fields[1])
                                                _roots.operands[-1].append(value_564)
                                                value_565 = _storage._read_tag_37f69ecb266d05(value_564, _roots.operands[-1])
                                                value_566 = value_565 == 6
                                                if value_566:
                                                    with _roots.heap.statement_context:
                                                        value_567 = _roots.keep(None)
                                                        try:
                                                            value_569 = local_t2p_l15490_cec1831623_536.get()
                                                            _roots.operands[-1].append(value_569)
                                                            if value_569 is None:
                                                                raise PortableFault(1, None)
                                                            value_570 = value_569.get()
                                                            _roots.operands[-1].append(value_570)
                                                            value_571 = (value_570._fields[1].get() if value_570._addressed & (1 << 1) else value_570._fields[1])
                                                            _roots.operands[-1].append(value_571)
                                                            if value_571.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_572 = value_571._read(0)
                                                            _roots.operands[-1].append(value_572)
                                                            if value_572 is None:
                                                                raise PortableFault(1, None)
                                                            value_573 = value_572.get()
                                                            _roots.operands[-1].append(value_573)
                                                            value_568 = value_573
                                                        except PortableFault as value_574:
                                                            value_567 = value_574
                                                            value_568 = None
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_575 = local_t2p_l15490_cec1831623_536.get()
                                                                if value_575 is None:
                                                                    raise PortableFault(1, None)
                                                                value_576 = value_575.get()
                                                                value_577 = (value_576._fields[0].get() if value_576._addressed & (1 << 0) else value_576._fields[0])
                                                                local_t2p_l15491_cc7e5b44f5_577 = value_577
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_579 = local_t2p_l15491_cc7e5b44f5_577
                                                            value_580 = value_579 == 0.0
                                                            if value_580:
                                                                value_581 = "0"
                                                            else:
                                                                value_582 = local_t2p_l15491_cc7e5b44f5_577
                                                                value_583 = _roots.keep(_t2p_float_text(value_582, 64, "Decimal"))
                                                                value_581 = value_583
                                                            value_584 = _roots.keep(value_581)
                                                        value_585 = "Node tty native identity " + value_584
                                                        value_586 = value_585 + ""
                                                        if value_567 is not None:
                                                            raise value_567
                                                        value_568._cell(2).value = value_586
                                                else:
                                                    pass
                                        value_561()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_587 = local_t2p_l15489_cb29ea7d49_521
                                value_588 = value_587 + 1.0
                                local_t2p_l15489_cb29ea7d49_521 = value_588
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_589 = state.global_t2p_rt_node_tty_deferred_ts_registeredPr_b992a25dfb.get()
                _roots.operands[-1].append(value_589)
                if value_589 is None:
                    raise PortableFault(1, None)
                value_590 = value_589.get()
                _roots.operands[-1].append(value_590)
                value_591 = local_t2p_l15450_dd52608116_0.get()
                _roots.operands[-1].append(value_591)
                value_592 = _roots.keep(value_590.capacity)
                try:
                    value_590.cells.append(_Cell(value_591))
                    value_593 = _roots.keep(len(value_590.cells))
                    value_590.capacity = value_592 if value_593 <= value_592 else max(value_593, max(1, value_592 * 2))
                    if value_590.capacity != value_592:
                        value_590.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_594 = local_t2p_l15450_dd52608116_0.get()
                if value_594 is None:
                    raise PortableFault(1, None)
                value_595 = value_594.get()
                value_596 = (value_595._fields[4].get() if value_595._addressed & (1 << 4) else value_595._fields[4])
                state.global_t2p_rt_node_tty_deferred_ts_registeredGr_e7773a0aca.value = value_596
            finally:
                _roots.heap.poll()
            try:
                value_597 = local_t2p_l15483_190c717e1f_466.get()
                value_598 = _storage._copy_37f69ecb266d05(value_597, False)
                state.global_t2p_rt_node_tty_deferred_ts_namespaceVal_aea7c10522.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_tty_deferred_ts_namespaceVal_aea7c10522.value, value_598)
            finally:
                _roots.heap.poll()
            try:
                value_599 = local_t2p_l15461_a8e22beb7a_248.get()
                value_600 = _storage._copy_37f69ecb266d05(value_599, False)
                state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409.value, value_600)
            finally:
                _roots.heap.poll()
            try:
                value_601 = state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409.get()
                value_602 = _storage._copy_37f69ecb266d05(value_601, False)
                _roots.operands[0].append(value_602)
                return value_602
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_4c929c7500 = False
def fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_4c929c7500(state):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_4c929c7500"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_4c929c7500, unit_73e301235121
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_4c929c7500:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_4c929c7500 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("t2p: Node tty deferred source profile is not registered")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_4)
                        _roots.operands[-1].append(value_5)
                        _roots.operands[0].append(value_5)
                        return value_5
                else:
                    pass
            try:
                value_6 = state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409.get()
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_759c717ab9 = False
def fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_759c717ab9(state):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_759c717ab9"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_759c717ab9, unit_73e301235121
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_759c717ab9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_tty_deferred_ts_jsNodeTtyDef_759c717ab9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_tty_deferred_ts_namespaceVal_aea7c10522.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("t2p: Node tty deferred source profile is not registered")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_4)
                        _roots.operands[-1].append(value_5)
                        _roots.operands[0].append(value_5)
                        return value_5
                else:
                    pass
            try:
                value_6 = state.global_t2p_rt_node_tty_deferred_ts_namespaceVal_aea7c10522.get()
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_651e5a06b7(state) -> bool:
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_651e5a06b7"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = True
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3 = False
def fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3(state, local_t2p_l15492_c276ab5879_0, local_t2p_l15493_1bd8cf2fcc_1):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3, unit_f7c86c823907
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3:
        from pcc_js.runtime.units.runtime_source import native_deferred_41dfcb44df as unit_f7c86c823907
        _linked_fn_t2p_rt_node_tty_deferred_ts_t2p_static_f_5be6a9afd3 = True
    with state._heap.frame(state, (local_t2p_l15492_c276ab5879_0, local_t2p_l15493_1bd8cf2fcc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15492_c276ab5879_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l15493_1bd8cf2fcc_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_f7c86c823907.fn_t2p_rt_native_deferred_ts_jsDeferredNati_c7e98bbf82(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_deferred_ts_moduleValue__d29b31eb1f = False
def fn_t2p_rt_node_tty_deferred_ts_moduleValue__d29b31eb1f(state):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_moduleValue__d29b31eb1f"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_moduleValue__d29b31eb1f, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_moduleValue__d29b31eb1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_tty_deferred_ts_moduleValue__d29b31eb1f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_node_tty_deferred_ts_namespaceVal_41f4a9919d = False
def fn_t2p_rt_node_tty_deferred_ts_namespaceVal_41f4a9919d(state):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_namespaceVal_41f4a9919d"
    global _linked_fn_t2p_rt_node_tty_deferred_ts_namespaceVal_41f4a9919d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_tty_deferred_ts_namespaceVal_41f4a9919d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_tty_deferred_ts_namespaceVal_41f4a9919d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tty_deferred_ts_registeredGr_c91d77d36c(state) -> str:
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_registeredGr_c91d77d36c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = ""
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tty_deferred_ts_registeredPr_a6a284ee0f(state):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_registeredPr_a6a284ee0f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46296_d2359165ed_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46296_d2359165ed_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_50670cade9(state):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_50670cade9"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tty_deferred_ts_moduleValue__d29b31eb1f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_a2d94fe367(state):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_a2d94fe367"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tty_deferred_ts_namespaceVal_41f4a9919d(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_9aae1e9e3a(state) -> str:
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_9aae1e9e3a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tty_deferred_ts_registeredGr_c91d77d36c(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_c84a1785b2(state):
    "Generated function: fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_c84a1785b2"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tty_deferred_ts_registeredPr_a6a284ee0f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
