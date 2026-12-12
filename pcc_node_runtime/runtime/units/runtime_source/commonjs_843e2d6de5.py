# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_commonjs_ts_JsCommonJsFrame_825___36648fe477(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363336663664366436663665366137333566373437335f733461373334333666366436643666366534613733343637323631366436353566333833323335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_object_2958d416d0(self):
        return self._cell(0)

    @property
    def _slot_exportsBinding_13deba3373(self):
        return self._cell(1)

    @property
    def _slot_moduleBinding_fe9b190c59(self):
        return self._cell(2)

    @property
    def _slot_requireBinding_519c155f20(self):
        return self._cell(3)

    @property
    def _slot_thisValue_bc191716bc(self):
        return self._cell(4)

    @property
    def _slot_loadSnapshot_75059611a7(self):
        return self._cell(5)

class Type_t2p_rt_commonjs_ts_JsCommonJsModule_1151_c5ebd96a25(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363336663664366436663665366137333566373437335f73346137333433366636643664366636653461373334643666363437353663363535663331333133353331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_body_230d8358dc(self):
        return self._cell(0)

    @property
    def _slot_makeRequire_d54415da6a(self):
        return self._cell(1)

    @property
    def _slot_cached_3673014e72(self):
        return self._cell(2)

    @property
    def _slot_bundled_4c4164b503(self):
        return self._cell(3)

    @property
    def _slot_initialUndefined_0b77b75add(self):
        return self._cell(4)

_linked_fn_t2p_rt_commonjs_ts_t2p_top_1488____feaac4757a = False
def fn_t2p_rt_commonjs_ts_t2p_top_1488____feaac4757a(state) -> None:
    "Generated function: fn_t2p_rt_commonjs_ts_t2p_top_1488____feaac4757a"
    global _linked_fn_t2p_rt_commonjs_ts_t2p_top_1488____feaac4757a, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_commonjs_ts_t2p_top_1488____feaac4757a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_commonjs_ts_t2p_top_1488____feaac4757a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_commonjs_ts_modulePrototype_1317__452a3b3fe1.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._copy_37f69ecb266d05(value_1, False)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("toPrimitive")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell("toStringTag")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_6, value_9], 2))
                        local_t2p_l14058_cf7fe3e09c_10 = _roots.bind(_Cell(value_10))
                    value_12 = _roots.keep(local_t2p_l14058_cf7fe3e09c_10)
                    value_13 = _roots.keep(value_12)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_3, value_14)
                _roots.operands[-1].append(value_15)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_ts_jsCommonJsModule_1610_50c11f7e45(state, local_t2p_l14059_25788c53af_0, local_t2p_l14060_e497799b7b_1):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsModule_1610_50c11f7e45"
    with state._heap.frame(state, (local_t2p_l14059_25788c53af_0, local_t2p_l14060_e497799b7b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l14059_25788c53af_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = local_t2p_l14060_e497799b7b_1.get()
                        _roots.operands[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l14061_d5ad49b317_5 = _roots.bind(_Cell(value_5))
                            finally:
                                _roots.heap.poll()
                            value_7 = _roots.keep(local_t2p_l14061_d5ad49b317_5)
                            value_8 = _roots.keep(value_7)
                        value_9 = _roots.keep(Type_t2p_rt_commonjs_ts_JsCommonJsModule_1151_c5ebd96a25(value_3, value_4, value_8, False, False))
                        local_t2p_l14062_1fda9a0d13_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l14062_1fda9a0d13_9)
                    value_12 = _roots.keep(value_11)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_ts_jsBundlerCommonJsModu_9152d64088(state, local_t2p_l14063_1bae62774d_0, local_t2p_l14064_12bdf43598_1, local_t2p_l14065_9f3c431469_2):
    "Generated function: fn_t2p_rt_commonjs_ts_jsBundlerCommonJsModu_9152d64088"
    with state._heap.frame(state, (local_t2p_l14063_1bae62774d_0, local_t2p_l14064_12bdf43598_1, local_t2p_l14065_9f3c431469_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l14063_1bae62774d_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = local_t2p_l14064_12bdf43598_1.get()
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = _Vector([], 0)
                                local_t2p_l14066_da996e31aa_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l14066_da996e31aa_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = local_t2p_l14065_9f3c431469_2.get()
                        value_11 = _roots.keep(Type_t2p_rt_commonjs_ts_JsCommonJsModule_1151_c5ebd96a25(value_4, value_5, value_9, True, value_10))
                        local_t2p_l14067_3c3e8eada3_11 = _roots.bind(_Cell(value_11))
                    value_13 = _roots.keep(local_t2p_l14067_3c3e8eada3_11)
                    value_14 = _roots.keep(value_13)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_initialized_2179____eb8f8f72f1 = False
def fn_t2p_rt_commonjs_ts_initialized_2179____eb8f8f72f1(state, local_t2p_l14068_dddc2a6cbf_0, local_t2p_l14069_ed98ea406d_1):
    "Generated function: fn_t2p_rt_commonjs_ts_initialized_2179____eb8f8f72f1"
    global _linked_fn_t2p_rt_commonjs_ts_initialized_2179____eb8f8f72f1, unit_a28d0c353178
    if not _linked_fn_t2p_rt_commonjs_ts_initialized_2179____eb8f8f72f1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_commonjs_ts_initialized_2179____eb8f8f72f1 = True
    with state._heap.frame(state, (local_t2p_l14068_dddc2a6cbf_0, local_t2p_l14069_ed98ea406d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14068_dddc2a6cbf_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l14070_2d8ec63b3f_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14070_2d8ec63b3f_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l14069_ed98ea406d_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90(state, value_9, value_12)
            try:
                value_14 = local_t2p_l14070_2d8ec63b3f_6.get()
                _roots.operands[0].append(value_14)
                return value_14
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_freshFrame_2341____ea5036060f = False
def fn_t2p_rt_commonjs_ts_freshFrame_2341____ea5036060f(state, local_t2p_l14071_ce71b7f8c1_0, local_t2p_l14072_271744af41_1):
    "Generated function: fn_t2p_rt_commonjs_ts_freshFrame_2341____ea5036060f"
    global _linked_fn_t2p_rt_commonjs_ts_freshFrame_2341____ea5036060f, unit_51fda80c043a, unit_a28d0c353178, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_commonjs_ts_freshFrame_2341____ea5036060f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_commonjs_ts_freshFrame_2341____ea5036060f = True
    with state._heap.frame(state, (local_t2p_l14071_ce71b7f8c1_0, local_t2p_l14072_271744af41_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14072_271744af41_1.get()
                if value_3:
                    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_5)
                    value_4 = value_5
                else:
                    value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                    _roots.operands[-1].append(value_6)
                    value_4 = value_6
                local_t2p_l14073_c266697456_6 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14071_ce71b7f8c1_0.get()
                if value_8:
                    value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                    _roots.operands[-1].append(value_10)
                    value_9 = value_10
                else:
                    value_11 = state.global_t2p_rt_commonjs_ts_modulePrototype_1317__452a3b3fe1.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell("Node Module")
                    _roots.operands[-1].append(value_14)
                    with _roots.heap.scope_context:
                        try:
                            value_15 = [_Cell(item) for item in ("id", "path", "filename", "parent", "children", "paths", "isPreloading", "require",)]
                            value_16 = _Vector(value_15, 8)
                            local_t2p_l14074_1c454c851a_16 = _roots.bind(_Cell(value_16))
                        finally:
                            _roots.heap.poll()
                        value_18 = _roots.keep(local_t2p_l14074_1c454c851a_16)
                        value_19 = _roots.keep(value_18)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af(state, value_13, value_14, value_20)
                    _roots.operands[-1].append(value_21)
                    value_9 = value_21
                local_t2p_l14075_f9d6fd9455_21 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_24 = _roots.keep(not (value_23))
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l14075_f9d6fd9455_21.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_28 = _Cell("toPrimitive")
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell("toStringTag")
                                _roots.operands[-1].append(value_31)
                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = _roots.keep(_Vector([value_30, value_33], 2))
                                local_t2p_l14076_503f463864_34 = _roots.bind(_Cell(value_34))
                            value_36 = _roots.keep(local_t2p_l14076_503f463864_34)
                            value_37 = _roots.keep(value_36)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_27, value_38)
                        _roots.operands[-1].append(value_39)
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l14075_f9d6fd9455_21.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("exports")
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l14073_c266697456_6.get()
                _roots.operands[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_42, value_43, value_46)
            with _roots.heap.statement_context:
                value_48 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_49 = _roots.keep(not (value_48))
                if value_49:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l14075_f9d6fd9455_21.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell("loaded")
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(False)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_52, value_53, value_56)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_58 = local_t2p_l14075_f9d6fd9455_21.get()
                        _roots.operands[-1].append(value_58)
                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                        _roots.operands[-1].append(value_59)
                        value_60 = local_t2p_l14073_c266697456_6.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell("exports")
                        _roots.operands[-1].append(value_63)
                        value_64 = local_t2p_l14073_c266697456_6.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = fn_t2p_rt_commonjs_ts_initialized_2179____eb8f8f72f1(state, value_63, value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell("module")
                        _roots.operands[-1].append(value_68)
                        value_69 = local_t2p_l14075_f9d6fd9455_21.get()
                        _roots.operands[-1].append(value_69)
                        value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = fn_t2p_rt_commonjs_ts_initialized_2179____eb8f8f72f1(state, value_68, value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell("require")
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(True)
                        _roots.operands[-1].append(value_74)
                        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600(state, value_73, value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _roots.keep(Type_t2p_rt_commonjs_ts_JsCommonJsFrame_825___36648fe477(value_59, value_67, value_72, value_75, value_61, value_62))
                        local_t2p_l14077_4511ae2237_76 = _roots.bind(_Cell(value_76))
                    value_78 = _roots.keep(local_t2p_l14077_4511ae2237_76)
                    value_79 = _roots.keep(value_78)
                _roots.operands[0].append(value_79)
                return value_79
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a = False
def fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, local_t2p_l14078_474f14cb9f_0):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a = True
    with state._heap.frame(state, (local_t2p_l14078_474f14cb9f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14078_474f14cb9f_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                if value_4:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_5 = local_t2p_l14078_474f14cb9f_0.get()
                            _roots.operands[-1].append(value_5)
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            _roots.operands[-1].append(value_6)
                            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                            _roots.operands[-1].append(value_7)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            _roots.operands[-1].append(value_8)
                            value_9 = _roots.keep(len(value_8.cells))
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_11 != 0.0
                            if value_12:
                                with _roots.heap.statement_context:
                                    value_13 = local_t2p_l14078_474f14cb9f_0.get()
                                    _roots.operands[-1].append(value_13)
                                    if value_13 is None:
                                        raise PortableFault(1, None)
                                    value_14 = value_13.get()
                                    _roots.operands[-1].append(value_14)
                                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                                    _roots.operands[-1].append(value_15)
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    _roots.operands[-1].append(value_16)
                                    value_17 = _roots.keep(0.0)
                                    if math.isnan(value_17):
                                        value_17 = 0
                                    elif math.isinf(value_17):
                                        value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                    else:
                                        value_17 = int(value_17)
                                    value_18 = int(value_17) & ((1 << 64) - 1)
                                    if value_18 < 0 or value_18 >= len(value_16.cells):
                                        raise PortableFault(1, None)
                                    value_19 = value_16.cells[value_18].get()
                                    _roots.operands[-1].append(value_19)
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    _roots.operands[-1].append(value_20)
                                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                    _roots.operands[-1].append(value_21)
                                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                    _roots.operands[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _roots.operands[-1].append(value_23)
                                    value_24 = _Cell("exports")
                                    _roots.operands[-1].append(value_24)
                                    value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_24)
                                    _roots.operands[-1].append(value_25)
                                    raise _Return(value_25)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_26 = _Cell(True)
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l14078_474f14cb9f_0.get()
                            _roots.operands[-1].append(value_27)
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = fn_t2p_rt_commonjs_ts_freshFrame_2341____ea5036060f(state, value_26, value_30)
                            _roots.operands[-1].append(value_31)
                            local_t2p_l14079_5883932959_31 = _roots.bind(_Cell(value_31))
                        with _roots.heap.statement_context:
                            value_33 = local_t2p_l14078_474f14cb9f_0.get()
                            _roots.operands[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                            _roots.operands[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = local_t2p_l14079_5883932959_31.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _roots.keep(value_36.capacity)
                            try:
                                value_36.cells.append(_Cell(value_37))
                                value_39 = _roots.keep(len(value_36.cells))
                                value_36.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                                if value_36.capacity != value_38:
                                    value_36.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        with _roots.heap.statement_context:
                            value_40 = local_t2p_l14078_474f14cb9f_0.get()
                            _roots.operands[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                            _roots.operands[-1].append(value_42)
                            value_43 = local_t2p_l14079_5883932959_31.get()
                            _roots.operands[-1].append(value_43)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_44 = value_42.invoke(value_43)
                            _roots.operands[-1].append(value_44)
                            local_t2p_l14080_ed8c21d643_44 = _roots.bind(_Cell(value_44))
                        with _roots.heap.statement_context:
                            value_46 = local_t2p_l14080_ed8c21d643_44.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_48)
                            value_50 = _roots.keep(not (value_49))
                            if value_50:
                                with _roots.heap.statement_context:
                                    value_51 = _Cell("t2p: bundled require factory did not provide a callable")
                                    _roots.operands[-1].append(value_51)
                                    value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_51)
                                    _roots.operands[-1].append(value_52)
                                    raise _Return(value_52)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_53 = local_t2p_l14079_5883932959_31.get()
                            _roots.operands[-1].append(value_53)
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            _roots.operands[-1].append(value_54)
                            value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = local_t2p_l14080_ed8c21d643_44.get()
                            _roots.operands[-1].append(value_57)
                            value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90(state, value_56, value_59)
                        with _roots.heap.statement_context:
                            value_61 = local_t2p_l14078_474f14cb9f_0.get()
                            _roots.operands[-1].append(value_61)
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            _roots.operands[-1].append(value_62)
                            value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                            _roots.operands[-1].append(value_63)
                            value_64 = local_t2p_l14079_5883932959_31.get()
                            _roots.operands[-1].append(value_64)
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_65 = value_63.invoke(value_64)
                        with _roots.heap.statement_context:
                            value_66 = local_t2p_l14079_5883932959_31.get()
                            _roots.operands[-1].append(value_66)
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            _roots.operands[-1].append(value_67)
                            value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                            _roots.operands[-1].append(value_68)
                            value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                            _roots.operands[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell("exports")
                            _roots.operands[-1].append(value_71)
                            value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_70, value_71)
                            _roots.operands[-1].append(value_72)
                            raise _Return(value_72)
                else:
                    pass
            with _roots.heap.statement_context:
                value_73 = local_t2p_l14078_474f14cb9f_0.get()
                _roots.operands[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _roots.operands[-1].append(value_74)
                value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _roots.operands[-1].append(value_76)
                value_77 = _roots.keep(len(value_76.cells))
                value_78 = int(value_77) & ((1 << 64) - 1)
                value_79 = float(value_78)
                value_80 = value_79 != 0.0
                if value_80:
                    with _roots.heap.scope_context:
                        try:
                            value_81 = local_t2p_l14078_474f14cb9f_0.get()
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81.get()
                            value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            value_85 = 0.0
                            if math.isnan(value_85):
                                value_85 = 0
                            elif math.isinf(value_85):
                                value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                            else:
                                value_85 = int(value_85)
                            value_86 = int(value_85) & ((1 << 64) - 1)
                            if value_86 < 0 or value_86 >= len(value_84.cells):
                                raise PortableFault(1, None)
                            value_87 = value_84.cells[value_86].get()
                            local_t2p_l14081_7d139ef077_87 = _roots.bind(_Cell(value_87))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_89 = local_t2p_l14081_7d139ef077_87.get()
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
                            value_94 = _Cell("loaded")
                            _roots.operands[-1].append(value_94)
                            value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_93, value_94)
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_96)
                            value_98 = _roots.keep(not (value_97))
                            if value_98:
                                with _roots.heap.statement_context:
                                    value_99 = _Cell("t2p: CommonJS circular exports and warning/prototype behavior are not admitted")
                                    _roots.operands[-1].append(value_99)
                                    value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_99)
                                    _roots.operands[-1].append(value_100)
                                    raise _Return(value_100)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_101 = local_t2p_l14081_7d139ef077_87.get()
                            _roots.operands[-1].append(value_101)
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            _roots.operands[-1].append(value_102)
                            value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                            _roots.operands[-1].append(value_103)
                            value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                            _roots.operands[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _roots.operands[-1].append(value_105)
                            value_106 = _Cell("exports")
                            _roots.operands[-1].append(value_106)
                            value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_105, value_106)
                            _roots.operands[-1].append(value_107)
                            raise _Return(value_107)
                else:
                    pass
            with _roots.heap.statement_context:
                value_108 = _Cell(False)
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(False)
                _roots.operands[-1].append(value_109)
                value_110 = fn_t2p_rt_commonjs_ts_freshFrame_2341____ea5036060f(state, value_108, value_109)
                _roots.operands[-1].append(value_110)
                local_t2p_l14082_2afeacd6de_110 = _roots.bind(_Cell(value_110))
            with _roots.heap.statement_context:
                value_112 = local_t2p_l14078_474f14cb9f_0.get()
                _roots.operands[-1].append(value_112)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _roots.operands[-1].append(value_113)
                value_114 = (value_113._fields[2].get() if value_113._addressed & (1 << 2) else value_113._fields[2])
                _roots.operands[-1].append(value_114)
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114.get()
                _roots.operands[-1].append(value_115)
                value_116 = local_t2p_l14082_2afeacd6de_110.get()
                _roots.operands[-1].append(value_116)
                value_117 = _roots.keep(value_115.capacity)
                try:
                    value_115.cells.append(_Cell(value_116))
                    value_118 = _roots.keep(len(value_115.cells))
                    value_115.capacity = value_117 if value_118 <= value_117 else max(value_118, max(1, value_117 * 2))
                    if value_115.capacity != value_117:
                        value_115.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_119 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_121 = local_t2p_l14078_474f14cb9f_0.get()
                                _roots.operands[-1].append(value_121)
                                if value_121 is None:
                                    raise PortableFault(1, None)
                                value_122 = value_121.get()
                                _roots.operands[-1].append(value_122)
                                value_123 = (value_122._fields[1].get() if value_122._addressed & (1 << 1) else value_122._fields[1])
                                _roots.operands[-1].append(value_123)
                                value_124 = local_t2p_l14082_2afeacd6de_110.get()
                                _roots.operands[-1].append(value_124)
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_123.invoke(value_124)
                                _roots.operands[-1].append(value_125)
                                local_t2p_l14083_830b669902_125 = _roots.bind(_Cell(value_125))
                            with _roots.heap.statement_context:
                                value_127 = local_t2p_l14083_830b669902_125.get()
                                _roots.operands[-1].append(value_127)
                                value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                _roots.operands[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _roots.operands[-1].append(value_129)
                                value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_129)
                                value_131 = _roots.keep(not (value_130))
                                if value_131:
                                    with _roots.heap.statement_context:
                                        value_132 = _Cell("t2p: CommonJS require factory did not provide a callable")
                                        _roots.operands[-1].append(value_132)
                                        value_133 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_132)
                                        _roots.operands[-1].append(value_133)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_134 = local_t2p_l14082_2afeacd6de_110.get()
                                _roots.operands[-1].append(value_134)
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134.get()
                                _roots.operands[-1].append(value_135)
                                value_136 = (value_135._fields[3].get() if value_135._addressed & (1 << 3) else value_135._fields[3])
                                _roots.operands[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _roots.operands[-1].append(value_137)
                                value_138 = local_t2p_l14083_830b669902_125.get()
                                _roots.operands[-1].append(value_138)
                                value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                                _roots.operands[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _roots.operands[-1].append(value_140)
                                value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90(state, value_137, value_140)
                            with _roots.heap.statement_context:
                                value_142 = local_t2p_l14078_474f14cb9f_0.get()
                                _roots.operands[-1].append(value_142)
                                if value_142 is None:
                                    raise PortableFault(1, None)
                                value_143 = value_142.get()
                                _roots.operands[-1].append(value_143)
                                value_144 = (value_143._fields[0].get() if value_143._addressed & (1 << 0) else value_143._fields[0])
                                _roots.operands[-1].append(value_144)
                                value_145 = local_t2p_l14082_2afeacd6de_110.get()
                                _roots.operands[-1].append(value_145)
                                if value_144 is None:
                                    raise PortableFault(1, None)
                                value_146 = value_144.invoke(value_145)
                            with _roots.heap.statement_context:
                                value_147 = local_t2p_l14082_2afeacd6de_110.get()
                                _roots.operands[-1].append(value_147)
                                if value_147 is None:
                                    raise PortableFault(1, None)
                                value_148 = value_147.get()
                                _roots.operands[-1].append(value_148)
                                value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                                _roots.operands[-1].append(value_149)
                                value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                                _roots.operands[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
                                value_152 = _Cell("loaded")
                                _roots.operands[-1].append(value_152)
                                value_153 = _Cell(True)
                                _roots.operands[-1].append(value_153)
                                value_154 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_153)
                                _roots.operands[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _roots.operands[-1].append(value_155)
                                value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_151, value_152, value_155)
                            with _roots.heap.statement_context:
                                value_157 = _roots.keep(None)
                                try:
                                    value_159 = local_t2p_l14082_2afeacd6de_110.get()
                                    _roots.operands[-1].append(value_159)
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    _roots.operands[-1].append(value_160)
                                    value_158 = value_160
                                except PortableFault as value_161:
                                    value_157 = value_161
                                    value_158 = None
                                value_162 = local_t2p_l14082_2afeacd6de_110.get()
                                _roots.operands[-1].append(value_162)
                                if value_162 is None:
                                    raise PortableFault(1, None)
                                value_163 = value_162.get()
                                _roots.operands[-1].append(value_163)
                                value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
                                _roots.operands[-1].append(value_164)
                                value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                                _roots.operands[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _roots.operands[-1].append(value_166)
                                value_167 = _Cell("exports")
                                _roots.operands[-1].append(value_167)
                                value_168 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_166, value_167)
                                _roots.operands[-1].append(value_168)
                                if value_157 is not None:
                                    raise value_157
                                value_158._cell(5).value = _storage._store_37f69ecb266d05(value_158._cell(5).value, value_168)
                    except _Thrown as value_120:
                        if value_120.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14084_991bb2a4a9_168 = _roots.bind(_Cell(value_120.value))
                                with _roots.heap.statement_context:
                                    value_170 = _roots.keep(None)
                                    try:
                                        value_172 = local_t2p_l14078_474f14cb9f_0.get()
                                        _roots.operands[-1].append(value_172)
                                        if value_172 is None:
                                            raise PortableFault(1, None)
                                        value_173 = value_172.get()
                                        _roots.operands[-1].append(value_173)
                                        value_171 = value_173
                                    except PortableFault as value_174:
                                        value_170 = value_174
                                        value_171 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_175 = _Vector([], 0)
                                            local_t2p_l14085_72be774dee_175 = _roots.bind(_Cell(value_175))
                                        finally:
                                            _roots.heap.poll()
                                        value_177 = _roots.keep(local_t2p_l14085_72be774dee_175)
                                        value_178 = _roots.keep(value_177)
                                    if value_170 is not None:
                                        raise value_170
                                    value_171._cell(2).value = value_178
                                with _roots.heap.statement_context:
                                    value_179 = local_t2p_l14084_991bb2a4a9_168.get()
                                    _roots.operands[-1].append(value_179)
                                    value_180 = _storage._copy_37f69ecb266d05(value_179, False)
                                    _roots.operands[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _roots.operands[-1].append(value_181)
                                    value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_181)
                                    _roots.operands[-1].append(value_182)
                        else:
                            raise
                except BaseException as value_120:
                    value_119 = value_120
                if not isinstance(value_119, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_119):
                            pass
                    except BaseException as value_120:
                        value_119 = value_120
                if value_119 is not None:
                    raise value_119
            with _roots.heap.statement_context:
                value_183 = local_t2p_l14082_2afeacd6de_110.get()
                _roots.operands[-1].append(value_183)
                if value_183 is None:
                    raise PortableFault(1, None)
                value_184 = value_183.get()
                _roots.operands[-1].append(value_184)
                value_185 = (value_184._fields[0].get() if value_184._addressed & (1 << 0) else value_184._fields[0])
                _roots.operands[-1].append(value_185)
                value_186 = _storage._copy_37f69ecb266d05(value_185, False)
                _roots.operands[-1].append(value_186)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = _Cell("exports")
                _roots.operands[-1].append(value_188)
                value_189 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_187, value_188)
                _roots.operands[-1].append(value_189)
                local_t2p_l14086_2b282e64a1_189 = _roots.bind(_Cell(value_189))
            with _roots.heap.statement_context:
                value_191 = local_t2p_l14086_2b282e64a1_189.get()
                _roots.operands[-1].append(value_191)
                value_192 = _storage._copy_37f69ecb266d05(value_191, False)
                _roots.operands[-1].append(value_192)
                value_193 = _Cell(value_192)
                _roots.operands[-1].append(value_193)
                value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_193)
                if value_194:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_195 = local_t2p_l14082_2afeacd6de_110.get()
                            _roots.operands[-1].append(value_195)
                            if value_195 is None:
                                raise PortableFault(1, None)
                            value_196 = value_195.get()
                            _roots.operands[-1].append(value_196)
                            value_197 = (value_196._fields[0].get() if value_196._addressed & (1 << 0) else value_196._fields[0])
                            _roots.operands[-1].append(value_197)
                            value_198 = _storage._copy_37f69ecb266d05(value_197, False)
                            _roots.operands[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _roots.operands[-1].append(value_199)
                            value_200 = _Cell("exports")
                            _roots.operands[-1].append(value_200)
                            value_201 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_199, value_200)
                            _roots.operands[-1].append(value_201)
                        with _roots.heap.statement_context:
                            value_202 = local_t2p_l14082_2afeacd6de_110.get()
                            _roots.operands[-1].append(value_202)
                            if value_202 is None:
                                raise PortableFault(1, None)
                            value_203 = value_202.get()
                            _roots.operands[-1].append(value_203)
                            value_204 = (value_203._fields[0].get() if value_203._addressed & (1 << 0) else value_203._fields[0])
                            _roots.operands[-1].append(value_204)
                            value_205 = _storage._copy_37f69ecb266d05(value_204, False)
                            _roots.operands[-1].append(value_205)
                            value_206 = _Cell(value_205)
                            _roots.operands[-1].append(value_206)
                            value_207 = _Cell("exports")
                            _roots.operands[-1].append(value_207)
                            value_208 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_206, value_207)
                            _roots.operands[-1].append(value_208)
                            local_t2p_l14087_b581492baa_208 = _roots.bind(_Cell(value_208))
                        with _roots.heap.statement_context:
                            value_210 = local_t2p_l14087_b581492baa_208.get()
                            _roots.operands[-1].append(value_210)
                            value_211 = _storage._read_tag_37f69ecb266d05(value_210, _roots.operands[-1])
                            value_212 = value_211 == 0
                            value_213 = value_212
                            if not value_212:
                                value_214 = local_t2p_l14087_b581492baa_208.get()
                                _roots.operands[-1].append(value_214)
                                value_215 = _storage._read_tag_37f69ecb266d05(value_214, _roots.operands[-1])
                                value_216 = value_215 == 1
                                value_213 = value_216
                            if value_213:
                                with _roots.heap.statement_context:
                                    value_217 = _Cell("Cannot convert undefined or null to object")
                                    _roots.operands[-1].append(value_217)
                                    value_218 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_217)
                                    _roots.operands[-1].append(value_218)
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_219 = local_t2p_l14082_2afeacd6de_110.get()
                _roots.operands[-1].append(value_219)
                if value_219 is None:
                    raise PortableFault(1, None)
                value_220 = value_219.get()
                _roots.operands[-1].append(value_220)
                value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
                _roots.operands[-1].append(value_221)
                value_222 = _storage._copy_37f69ecb266d05(value_221, False)
                _roots.operands[-1].append(value_222)
                value_223 = _Cell(value_222)
                _roots.operands[-1].append(value_223)
                value_224 = _Cell("exports")
                _roots.operands[-1].append(value_224)
                value_225 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_223, value_224)
                _roots.operands[-1].append(value_225)
                raise _Return(value_225)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsLoadForImpo_a0316bae5d = False
def fn_t2p_rt_commonjs_ts_jsCommonJsLoadForImpo_a0316bae5d(state, local_t2p_l14088_b9d9d1c5ca_0):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsLoadForImpo_a0316bae5d"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsLoadForImpo_a0316bae5d, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsLoadForImpo_a0316bae5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsLoadForImpo_a0316bae5d = True
    with state._heap.frame(state, (local_t2p_l14088_b9d9d1c5ca_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14088_b9d9d1c5ca_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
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
                        value_10 = local_t2p_l14088_b9d9d1c5ca_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_11)
                        _roots.operands[-1].append(value_12)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l14088_b9d9d1c5ca_0.get()
                        _roots.operands[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                        _roots.operands[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _roots.keep(0.0)
                        if math.isnan(value_17):
                            value_17 = 0
                        elif math.isinf(value_17):
                            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                        else:
                            value_17 = int(value_17)
                        value_18 = int(value_17) & ((1 << 64) - 1)
                        if value_18 < 0 or value_18 >= len(value_16.cells):
                            raise PortableFault(1, None)
                        value_19 = value_16.cells[value_18].get()
                        _roots.operands[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("loaded")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_26)
                        value_28 = _roots.keep(not (value_27))
                        if value_28:
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l14088_b9d9d1c5ca_0.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_30)
                                _roots.operands[-1].append(value_31)
                        else:
                            pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l14088_b9d9d1c5ca_0.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                _roots.operands[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _roots.operands[-1].append(value_35)
                value_36 = _roots.keep(len(value_35.cells))
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = value_38 == 0.0
                if value_39:
                    with _roots.heap.statement_context:
                        value_40 = _Cell("t2p: imported CommonJS load lost its frame")
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_40)
                        _roots.operands[-1].append(value_41)
                        _roots.operands[0].append(value_41)
                        return value_41
                else:
                    pass
            try:
                value_42 = local_t2p_l14088_b9d9d1c5ca_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_48 = value_45.cells[value_47].get()
                local_t2p_l14089_35c44008c8_48 = _roots.bind(_Cell(value_48))
            finally:
                _roots.heap.poll()
            try:
                value_50 = local_t2p_l14089_35c44008c8_48.get()
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                value_52 = (value_51._fields[5].get() if value_51._addressed & (1 << 5) else value_51._fields[5])
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                local_t2p_l14090_a19b6c7465_53 = _roots.bind(_Cell(value_53))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_55 = local_t2p_l14090_a19b6c7465_53.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                value_57 = value_56 != 0
                if value_57:
                    try:
                        value_58 = None
                        try:
                            value_60 = local_t2p_l14089_35c44008c8_48.get()
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            value_59 = value_61
                        except PortableFault as value_62:
                            value_58 = value_62
                            value_59 = None
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        if value_58 is not None:
                            raise value_58
                        value_59._cell(5).value = _storage._store_37f69ecb266d05(value_59._cell(5).value, value_63)
                    finally:
                        _roots.heap.poll()
                    try:
                        value_64 = local_t2p_l14090_a19b6c7465_53.get()
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[0].append(value_65)
                        return value_65
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l14089_35c44008c8_48.get()
                _roots.operands[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _roots.operands[-1].append(value_67)
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                _roots.operands[-1].append(value_68)
                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell("exports")
                _roots.operands[-1].append(value_71)
                value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_70, value_71)
                _roots.operands[-1].append(value_72)
                _roots.operands[0].append(value_72)
                return value_72
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperExpo_6a83982bf9 = False
def fn_t2p_rt_commonjs_ts_jsCommonJsWrapperExpo_6a83982bf9(state, local_t2p_l14091_fe2cf5e10f_0):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsWrapperExpo_6a83982bf9"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperExpo_6a83982bf9, unit_a28d0c353178
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperExpo_6a83982bf9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperExpo_6a83982bf9 = True
    with state._heap.frame(state, (local_t2p_l14091_fe2cf5e10f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14091_fe2cf5e10f_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperModu_7d84a9be36 = False
def fn_t2p_rt_commonjs_ts_jsCommonJsWrapperModu_7d84a9be36(state, local_t2p_l14092_db9035a6fe_0):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsWrapperModu_7d84a9be36"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperModu_7d84a9be36, unit_a28d0c353178
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperModu_7d84a9be36:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperModu_7d84a9be36 = True
    with state._heap.frame(state, (local_t2p_l14092_db9035a6fe_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14092_db9035a6fe_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperRequ_38cc974d21 = False
def fn_t2p_rt_commonjs_ts_jsCommonJsWrapperRequ_38cc974d21(state, local_t2p_l14093_5e6ee9bda3_0):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsWrapperRequ_38cc974d21"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperRequ_38cc974d21, unit_a28d0c353178
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperRequ_38cc974d21:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsWrapperRequ_38cc974d21 = True
    with state._heap.frame(state, (local_t2p_l14093_5e6ee9bda3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14093_5e6ee9bda3_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperE_89c8839189 = False
def fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperE_89c8839189(state, local_t2p_l14094_883cee7e48_0, local_t2p_l14095_0df57f7e09_1) -> None:
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperE_89c8839189"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperE_89c8839189, unit_a28d0c353178
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperE_89c8839189:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperE_89c8839189 = True
    with state._heap.frame(state, (local_t2p_l14094_883cee7e48_0, local_t2p_l14095_0df57f7e09_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14094_883cee7e48_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14095_0df57f7e09_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_6, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperM_e3ef2fb0fb = False
def fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperM_e3ef2fb0fb(state, local_t2p_l14096_b93a534fd3_0, local_t2p_l14097_682c9a782d_1) -> None:
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperM_e3ef2fb0fb"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperM_e3ef2fb0fb, unit_a28d0c353178
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperM_e3ef2fb0fb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperM_e3ef2fb0fb = True
    with state._heap.frame(state, (local_t2p_l14096_b93a534fd3_0, local_t2p_l14097_682c9a782d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14096_b93a534fd3_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14097_682c9a782d_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_6, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperR_6aa9d398b1 = False
def fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperR_6aa9d398b1(state, local_t2p_l14098_b3538de3e4_0, local_t2p_l14099_6c3158e4b5_1) -> None:
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperR_6aa9d398b1"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperR_6aa9d398b1, unit_a28d0c353178
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperR_6aa9d398b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsSetWrapperR_6aa9d398b1 = True
    with state._heap.frame(state, (local_t2p_l14098_b3538de3e4_0, local_t2p_l14099_6c3158e4b5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14098_b3538de3e4_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14099_6c3158e4b5_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_6, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d = False
def fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d(state, local_t2p_l14100_0e704a95d7_0, local_t2p_l14101_e4461406a7_1):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d, unit_73e301235121
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsParameter_7_15cad8d38d = True
    with state._heap.frame(state, (local_t2p_l14100_0e704a95d7_0, local_t2p_l14101_e4461406a7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14101_e4461406a7_1.get()
                value_4 = value_3 == "exports"
                if value_4:
                    try:
                        value_5 = local_t2p_l14100_0e704a95d7_0.get()
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                        _roots.operands[0].append(value_7)
                        return value_7
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14101_e4461406a7_1.get()
                value_9 = value_8 == "module"
                if value_9:
                    try:
                        value_10 = local_t2p_l14100_0e704a95d7_0.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                        _roots.operands[0].append(value_12)
                        return value_12
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l14101_e4461406a7_1.get()
                value_14 = value_13 == "require"
                if value_14:
                    try:
                        value_15 = local_t2p_l14100_0e704a95d7_0.get()
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                        _roots.operands[0].append(value_17)
                        return value_17
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = _Cell("t2p: CommonJS source path parameters are not admitted")
                _roots.operands[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
                _roots.operands[-1].append(value_19)
            try:
                value_20 = local_t2p_l14100_0e704a95d7_0.get()
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_79_d124dd2e9b(state, local_t2p_l14102_8aef47703d_0):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_79_d124dd2e9b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14102_8aef47703d_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14102_8aef47703d_0, _leaf_result))

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsUnlinkedReq_74954b07c1 = False
def fn_t2p_rt_commonjs_ts_jsCommonJsUnlinkedReq_74954b07c1(state, local_t2p_l14103_7e5e9b42ab_0):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsUnlinkedReq_74954b07c1"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsUnlinkedReq_74954b07c1, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsUnlinkedReq_74954b07c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsUnlinkedReq_74954b07c1 = True
    with state._heap.frame(state, (local_t2p_l14103_7e5e9b42ab_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("require")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b, invoke, clone, state._function_code(fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_2, value_3, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_eadb9a8e77 = False
def fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_eadb9a8e77(state, local_t2p_l14104_af280ef82c_0, local_t2p_l14105_2566f8a7fd_1):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_eadb9a8e77"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_eadb9a8e77, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_eadb9a8e77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_eadb9a8e77 = True
    with state._heap.frame(state, (local_t2p_l14104_af280ef82c_0, local_t2p_l14105_2566f8a7fd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("require")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(1.0)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14104_af280ef82c_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = value_8.clone() if value_8 is not None else None
                        value_10 = _Cell(value_9)
                        return value_7(value_10)
                    return _Function(fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed, invoke, clone, state._function_code(fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed), (state, capture0,))
                value_11 = _roots.keep(value_7(value_6))
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_13()
                    return _Function(fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2, invoke, clone, state._function_code(fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l14105_2566f8a7fd_1.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_3, value_4, value_12, value_15, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l14106_83d1227d85_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l14106_83d1227d85_18.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("Node require")
                _roots.operands[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = [_Cell(item) for item in ("resolve", "main", "extensions", "cache", "prototype", "caller", "arguments",)]
                        value_25 = _Vector(value_24, 7)
                        local_t2p_l14107_e9dedb1f3d_25 = _roots.bind(_Cell(value_25))
                    finally:
                        _roots.heap.poll()
                    value_27 = _roots.keep(local_t2p_l14107_e9dedb1f3d_25)
                    value_28 = _roots.keep(value_27)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_26dc58ae82(state, value_22, value_23, value_29)
                _roots.operands[-1].append(value_30)
            with _roots.heap.statement_context:
                value_31 = local_t2p_l14106_83d1227d85_18.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_34 = _Cell("toPrimitive")
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell("toStringTag")
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell("hasInstance")
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _roots.keep(_Vector([value_36, value_39, value_42], 3))
                        local_t2p_l14108_6d510dd045_43 = _roots.bind(_Cell(value_43))
                    value_45 = _roots.keep(local_t2p_l14108_6d510dd045_43)
                    value_46 = _roots.keep(value_45)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_33, value_47)
                _roots.operands[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63 = False
def fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63(state, local_t2p_l14109_1a45bcfbde_0):
    "Generated function: fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63"
    global _linked_fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63, unit_73e301235121
    if not _linked_fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__bedd821b63 = True
    with state._heap.frame(state, (local_t2p_l14109_1a45bcfbde_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14109_1a45bcfbde_0.get()
                value_3 = "t2p: CommonJS require target is outside the captured request graph: " + value_2
                value_4 = value_3 + ""
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b = False
def fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b(state, local_t2p_l14110_39ce4cd519_0, local_t2p_l14111_95518515dd_1):
    "Generated function: fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b"
    global _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b, unit_73e301235121
    if not _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_8280____f46ccb2a1b = True
    with state._heap.frame(state, (local_t2p_l14110_39ce4cd519_0, local_t2p_l14111_95518515dd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: CommonJS source require is not linked")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed = False
def fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed(state, local_t2p_l14112_149dbc130e_0, local_t2p_l14113_75444fb3bc_1, local_t2p_l14114_f8c7449cb6_2):
    "Generated function: fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed"
    global _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_8805____c80c5bdaed = True
    with state._heap.frame(state, (local_t2p_l14112_149dbc130e_0, local_t2p_l14113_75444fb3bc_1, local_t2p_l14114_f8c7449cb6_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14114_f8c7449cb6_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l14115_cd61d9af48_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l14115_cd61d9af48_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 4
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l14115_cd61d9af48_7.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_17)
                        value_19 = "The \"id\" argument must be of type string. Received " + value_18
                        value_20 = value_19 + ""
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_13, value_14, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l14115_cd61d9af48_7.get()
                _roots.operands[-1].append(value_25)
                if value_25.tag != 4:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                value_27 = value_26 == ""
                if value_27:
                    with _roots.heap.statement_context:
                        value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell("ERR_INVALID_ARG_VALUE")
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("The argument 'id' must be a non-empty string. Received ''")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_29, value_30, value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_33)
                        _roots.operands[-1].append(value_34)
                        _roots.operands[0].append(value_34)
                        return value_34
                else:
                    pass
            with _roots.heap.statement_context:
                value_35 = local_t2p_l14112_149dbc130e_0.get()
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l14115_cd61d9af48_7.get()
                _roots.operands[-1].append(value_36)
                if value_36.tag != 4:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_38 = value_35.invoke(value_37)
                _roots.operands[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2 = False
def fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2(state, local_t2p_l14116_6bdd59dbc6_0, local_t2p_l14117_f77d29fe28_1):
    "Generated function: fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2"
    global _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2, unit_73e301235121
    if not _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_commonjs_ts_t2p_static_fn_9265____8031f0f9b2 = True
    with state._heap.frame(state, (local_t2p_l14116_6bdd59dbc6_0, local_t2p_l14117_f77d29fe28_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: constructing CommonJS require is not admitted")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_ts_modulePrototype_1317__e247779259 = False
def fn_t2p_rt_commonjs_ts_modulePrototype_1317__e247779259(state):
    "Generated function: fn_t2p_rt_commonjs_ts_modulePrototype_1317__e247779259"
    global _linked_fn_t2p_rt_commonjs_ts_modulePrototype_1317__e247779259, unit_232313f05355, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_commonjs_ts_modulePrototype_1317__e247779259:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_commonjs_ts_modulePrototype_1317__e247779259 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("Node Module.prototype")
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = [_Cell(item) for item in ("constructor", "isPreloading", "parent", "load", "require", "_compile",)]
                        value_7 = _Vector(value_6, 6)
                        local_t2p_l45847_eaa4f01ba6_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l45847_eaa4f01ba6_7)
                    value_10 = _roots.keep(value_9)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af(state, value_4, value_5, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_ts_t2p_top_1488_done___i_e341cb4c30(state) -> None:
    "Generated function: fn_t2p_rt_commonjs_ts_t2p_top_1488_done___i_e341cb4c30"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_commonjs_ts_t2p_top_1488____feaac4757a(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_ts_t2p_u7432705f72745f63_9a7b9bd448(state):
    "Generated function: fn_t2p_rt_commonjs_ts_t2p_u7432705f72745f63_9a7b9bd448"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_commonjs_ts_modulePrototype_1317__e247779259(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_ts_t2p_u7432705f72745f63_817368ea22(state) -> None:
    "Generated function: fn_t2p_rt_commonjs_ts_t2p_u7432705f72745f63_817368ea22"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_commonjs_ts_t2p_top_1488_done___i_e341cb4c30(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
