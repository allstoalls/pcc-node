# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_bundler_esm_ts_BundlerImport_542__9e7adc13cf(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237353665363436633635373235663635373336643566373437335f7334323735366536343663363537323439366437303666373237343566333533343332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_module_120970d812(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

    @property
    def _slot_defaultValue_b5bd866e65(self):
        return self._cell(3)

    @property
    def _slot_entries_87d05cd088(self):
        return self._cell(4)

_linked_fn_t2p_rt_bundler_esm_ts_defaultFromCjs_708_a9f6946fbc = False
def fn_t2p_rt_bundler_esm_ts_defaultFromCjs_708_a9f6946fbc(state, local_t2p_l14118_443228c756_0, local_t2p_l14119_28adc94da3_1):
    "Generated function: fn_t2p_rt_bundler_esm_ts_defaultFromCjs_708_a9f6946fbc"
    global _linked_fn_t2p_rt_bundler_esm_ts_defaultFromCjs_708_a9f6946fbc, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_bundler_esm_ts_defaultFromCjs_708_a9f6946fbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_bundler_esm_ts_defaultFromCjs_708_a9f6946fbc = True
    with state._heap.frame(state, (local_t2p_l14118_443228c756_0, local_t2p_l14119_28adc94da3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14119_28adc94da3_1.get()
                value_4 = value_3 == "module"
                if value_4:
                    try:
                        value_5 = local_t2p_l14118_443228c756_0.get()
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[0].append(value_6)
                        return value_6
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l14119_28adc94da3_1.get()
                value_8 = value_7 == "property"
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l14118_443228c756_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("default")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14118_443228c756_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_16)
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l14118_443228c756_0.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell("__esModule")
                    _roots.operands[-1].append(value_22)
                    value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_21, value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_24)
                    value_18 = value_25
                value_26 = value_18
                if value_18:
                    value_27 = local_t2p_l14118_443228c756_0.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell("default")
                    _roots.operands[-1].append(value_30)
                    value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_29, value_30)
                    value_26 = value_31
                if value_26:
                    with _roots.heap.statement_context:
                        value_32 = local_t2p_l14118_443228c756_0.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell("default")
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_34, value_35)
                        _roots.operands[-1].append(value_36)
                        _roots.operands[0].append(value_36)
                        return value_36
                else:
                    pass
            try:
                value_37 = local_t2p_l14118_443228c756_0.get()
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_bundler_esm_ts_jsBundlerCommonJsE_27c818187c = False
def fn_t2p_rt_bundler_esm_ts_jsBundlerCommonJsE_27c818187c(state, local_t2p_l14120_843d8c9aac_0, local_t2p_l14121_1c8c7e76b2_1, local_t2p_l14122_1e29385200_2):
    "Generated function: fn_t2p_rt_bundler_esm_ts_jsBundlerCommonJsE_27c818187c"
    global _linked_fn_t2p_rt_bundler_esm_ts_jsBundlerCommonJsE_27c818187c, unit_5f1acd6a945c, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_rt_bundler_esm_ts_jsBundlerCommonJsE_27c818187c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_bundler_esm_ts_jsBundlerCommonJsE_27c818187c = True
    with state._heap.frame(state, (local_t2p_l14120_843d8c9aac_0, local_t2p_l14121_1c8c7e76b2_1, local_t2p_l14122_1e29385200_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14123_2a56ffe34d_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l14123_2a56ffe34d_3
                            value_6 = state.global_t2p_rt_bundler_esm_ts_proxies_671____e3b2de9e19.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_5 < value_10
                            value_12 = value_11
                        finally:
                            _roots.heap.poll()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_13 = state.global_t2p_rt_bundler_esm_ts_proxies_671____e3b2de9e19.get()
                                _roots.operands[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = local_t2p_l14123_2a56ffe34d_3
                                value_16 = _roots.keep(value_15)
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
                                _roots.operands[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l14120_843d8c9aac_0.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = _reference_identity(value_20) == _reference_identity(value_21)
                                if value_22:
                                    try:
                                        value_23 = state.global_t2p_rt_bundler_esm_ts_proxies_671____e3b2de9e19.get()
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        value_25 = local_t2p_l14123_2a56ffe34d_3
                                        value_26 = value_25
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
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                                        _roots.operands[0].append(value_30)
                                        return value_30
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
                                value_31 = local_t2p_l14123_2a56ffe34d_3
                                value_32 = value_31 + 1.0
                                local_t2p_l14123_2a56ffe34d_3 = value_32
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_33 = _Vector([], 0)
                        local_t2p_l14124_02486ce518_33 = _roots.bind(_Cell(value_33))
                    finally:
                        _roots.heap.poll()
                    value_35 = _roots.keep(local_t2p_l14124_02486ce518_33)
                    value_36 = _roots.keep(value_35)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l14125_16d28f214e_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l14120_843d8c9aac_0.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = local_t2p_l14125_16d28f214e_38.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_43)
                        with _roots.heap.scope_context:
                            try:
                                value_44 = _Vector([], 0)
                                local_t2p_l14126_2308036e45_44 = _roots.bind(_Cell(value_44))
                            finally:
                                _roots.heap.poll()
                            value_46 = _roots.keep(local_t2p_l14126_2308036e45_44)
                            value_47 = _roots.keep(value_46)
                        value_48 = _roots.keep(Type_t2p_rt_bundler_esm_ts_BundlerImport_542__9e7adc13cf(value_40, value_41, value_42, value_43, value_47))
                        local_t2p_l14127_ca18a8cc50_48 = _roots.bind(_Cell(value_48))
                    value_50 = _roots.keep(local_t2p_l14127_ca18a8cc50_48)
                    value_51 = _roots.keep(value_50)
                local_t2p_l14128_e57c2f3515_51 = _roots.bind(_Cell(value_51))
            with _roots.heap.statement_context:
                value_53 = state.global_t2p_rt_bundler_esm_ts_proxies_671____e3b2de9e19.get()
                _roots.operands[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_55)
                value_56 = _roots.keep(value_54.capacity)
                try:
                    value_54.cells.append(_Cell(value_55))
                    value_57 = _roots.keep(len(value_54.cells))
                    value_54.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                    if value_54.capacity != value_56:
                        value_54.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_58 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _roots.operands[-1].append(value_59)
                value_60 = (value_59._fields[4].get() if value_59._addressed & (1 << 4) else value_59._fields[4])
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell("default")
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l14125_16d28f214e_38.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell("default")
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                def value_68(capture0):
                    def invoke():
                        return fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1413_d64f521bc9(state, capture0)
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _Cell(value_69)
                        return value_68(value_70)
                    return _Function(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1413_d64f521bc9, invoke, clone, state._function_code(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1413_d64f521bc9), (state, capture0,))
                value_71 = _roots.keep(value_68(value_67))
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_62, value_64, value_65, value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _roots.keep(value_61.capacity)
                try:
                    value_61.cells.append(_Cell(value_73))
                    value_75 = _roots.keep(len(value_61.cells))
                    value_61.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                    if value_61.capacity != value_74:
                        value_61.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_76 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _roots.operands[-1].append(value_77)
                value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                _roots.operands[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell("__moduleExports")
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l14125_16d28f214e_38.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell("__moduleExports")
                _roots.operands[-1].append(value_83)
                value_84 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                def value_86(capture0):
                    def invoke():
                        return fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1529_1b7de425e6(state, capture0)
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        return value_86(value_88)
                    return _Function(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1529_1b7de425e6, invoke, clone, state._function_code(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1529_1b7de425e6), (state, capture0,))
                value_89 = _roots.keep(value_86(value_85))
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_80, value_82, value_83, value_90)
                _roots.operands[-1].append(value_91)
                value_92 = _roots.keep(value_79.capacity)
                try:
                    value_79.cells.append(_Cell(value_91))
                    value_93 = _roots.keep(len(value_79.cells))
                    value_79.capacity = value_92 if value_93 <= value_92 else max(value_93, max(1, value_92 * 2))
                    if value_79.capacity != value_92:
                        value_79.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_94 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_94)
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                _roots.operands[-1].append(value_95)
                value_96 = (value_95._fields[4].get() if value_95._addressed & (1 << 4) else value_95._fields[4])
                _roots.operands[-1].append(value_96)
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96.get()
                _roots.operands[-1].append(value_97)
                value_98 = local_t2p_l14125_16d28f214e_38.get()
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                def value_102(capture0):
                    def invoke():
                        return fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1606_ab05597c3a(state, capture0)
                    def clone():
                        value_103 = capture0.get()
                        value_104 = _Cell(value_103)
                        return value_102(value_104)
                    return _Function(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1606_ab05597c3a, invoke, clone, state._function_code(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1606_ab05597c3a), (state, capture0,))
                value_105 = _roots.keep(value_102(value_101))
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleSynthet_3d1406478b(state, value_99, value_106)
                _roots.operands[-1].append(value_107)
                value_108 = _roots.keep(value_97.capacity)
                try:
                    value_97.cells.append(_Cell(value_107))
                    value_109 = _roots.keep(len(value_97.cells))
                    value_97.capacity = value_108 if value_109 <= value_108 else max(value_109, max(1, value_108 * 2))
                    if value_97.capacity != value_108:
                        value_97.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_110 = local_t2p_l14125_16d28f214e_38.get()
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                def value_114(capture0):
                    def invoke():
                        return fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1665_de0a337920(state, capture0)
                    def clone():
                        value_115 = capture0.get()
                        value_116 = _Cell(value_115)
                        return value_114(value_116)
                    return _Function(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1665_de0a337920, invoke, clone, state._function_code(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1665_de0a337920), (state, capture0,))
                value_117 = _roots.keep(value_114(value_113))
                value_118 = _Cell(value_117)
                _roots.operands[-1].append(value_118)
                def value_119():
                    def invoke():
                        return fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1700_ac647d71d4(state)
                    def clone():
                        return value_119()
                    return _Function(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1700_ac647d71d4, invoke, clone, state._function_code(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1700_ac647d71d4), (state, ))
                value_120 = _roots.keep(value_119())
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_111, value_118, value_121)
            with _roots.heap.statement_context:
                value_123 = local_t2p_l14125_16d28f214e_38.get()
                _roots.operands[-1].append(value_123)
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                def value_125():
                    def invoke():
                        return fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1751_38ceabd9d6(state)
                    def clone():
                        return value_125()
                    return _Function(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1751_38ceabd9d6, invoke, clone, state._function_code(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1751_38ceabd9d6), (state, ))
                value_126 = _roots.keep(value_125())
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = local_t2p_l14120_843d8c9aac_0.get()
                _roots.operands[-1].append(value_128)
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
                value_130 = local_t2p_l14121_1c8c7e76b2_1.get()
                value_131 = _Cell(value_130)
                _roots.operands[-1].append(value_131)
                value_132 = local_t2p_l14122_1e29385200_2.get()
                value_133 = _Cell(value_132)
                _roots.operands[-1].append(value_133)
                value_134 = local_t2p_l14128_e57c2f3515_51.get()
                _roots.operands[-1].append(value_134)
                value_135 = _Cell(value_134)
                _roots.operands[-1].append(value_135)
                def value_136(capture0, capture1, capture2, capture3):
                    def invoke():
                        return fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329(state, capture0, capture1, capture2, capture3)
                    def clone():
                        value_137 = capture0.get()
                        value_138 = _Cell(value_137)
                        value_139 = capture1.get()
                        value_140 = _Cell(value_139)
                        value_141 = capture2.get()
                        value_142 = _Cell(value_141)
                        value_143 = capture3.get()
                        value_144 = _Cell(value_143)
                        return value_136(value_138, value_140, value_142, value_144)
                    return _Function(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329, invoke, clone, state._function_code(fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329), (state, capture0, capture1, capture2, capture3,))
                value_145 = _roots.keep(value_136(value_129, value_131, value_133, value_135))
                value_146 = _Cell(value_145)
                _roots.operands[-1].append(value_146)
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_124, value_127, value_146)
            try:
                value_148 = local_t2p_l14125_16d28f214e_38.get()
                _roots.operands[0].append(value_148)
                return value_148
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1413_d64f521bc9(state, local_t2p_l14129_37efdb80c7_0):
    "Generated function: fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1413_d64f521bc9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14129_37efdb80c7_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14129_37efdb80c7_0, _leaf_result))

def fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1529_1b7de425e6(state, local_t2p_l14130_a8c763b3c6_0):
    "Generated function: fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1529_1b7de425e6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14130_a8c763b3c6_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14130_a8c763b3c6_0, _leaf_result))

def fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1606_ab05597c3a(state, local_t2p_l14131_c061ff22f8_0):
    "Generated function: fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1606_ab05597c3a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14131_c061ff22f8_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14131_c061ff22f8_0, _leaf_result))

def fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1665_de0a337920(state, local_t2p_l14132_403fb07f7f_0):
    "Generated function: fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1665_de0a337920"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14132_403fb07f7f_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14132_403fb07f7f_0, _leaf_result))

def fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1700_ac647d71d4(state):
    "Generated function: fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1700_ac647d71d4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l14133_2280f59ad8_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l14133_2280f59ad8_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1751_38ceabd9d6(state):
    "Generated function: fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1751_38ceabd9d6"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l14134_c48181ca25_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l14134_c48181ca25_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329 = False
def fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329(state, local_t2p_l14135_33c643f548_0, local_t2p_l14136_09b09007aa_1, local_t2p_l14137_b49641e1ed_2, local_t2p_l14138_4678b12d4c_3) -> None:
    "Generated function: fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329"
    global _linked_fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329, unit_fd4c3d38e002
    if not _linked_fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329:
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn_t2p_rt_bundler_esm_ts_t2p_static_fn_1769_8023e6a329 = True
    with state._heap.frame(state, (local_t2p_l14135_33c643f548_0, local_t2p_l14136_09b09007aa_1, local_t2p_l14137_b49641e1ed_2, local_t2p_l14138_4678b12d4c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    value_7 = local_t2p_l14138_4678b12d4c_3.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l14135_33c643f548_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_11)
                _roots.operands[-1].append(value_12)
                if value_5 is not None:
                    raise value_5
                value_6._cell(2).value = _storage._store_37f69ecb266d05(value_6._cell(2).value, value_12)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l14137_b49641e1ed_2.get()
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = _roots.keep(None)
                        try:
                            value_16 = local_t2p_l14138_4678b12d4c_3.get()
                            _roots.operands[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _roots.operands[-1].append(value_17)
                            value_15 = value_17
                        except PortableFault as value_18:
                            value_14 = value_18
                            value_15 = None
                        value_19 = local_t2p_l14138_4678b12d4c_3.get()
                        _roots.operands[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l14136_09b09007aa_1.get()
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = fn_t2p_rt_bundler_esm_ts_defaultFromCjs_708_a9f6946fbc(state, value_23, value_25)
                        _roots.operands[-1].append(value_26)
                        if value_14 is not None:
                            raise value_14
                        value_15._cell(3).value = _storage._store_37f69ecb266d05(value_15._cell(3).value, value_26)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_bundler_esm_ts_proxies_671___init_9d477224d0(state):
    "Generated function: fn_t2p_rt_bundler_esm_ts_proxies_671___init_9d477224d0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45848_669ead8d8f_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45848_669ead8d8f_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_bundler_esm_ts_t2p_u7432705f72745_5b5e48e3bd(state):
    "Generated function: fn_t2p_rt_bundler_esm_ts_t2p_u7432705f72745_5b5e48e3bd"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_bundler_esm_ts_proxies_671___init_9d477224d0(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
