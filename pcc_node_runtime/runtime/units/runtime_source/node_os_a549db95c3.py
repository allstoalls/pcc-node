# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e = False
def fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e(state):
    "Generated function: fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e"
    global _linked_fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_afafec92a2a5, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_os_ts_jsNodeOs_632____1aaf08179e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_os_ts_moduleValue_570____a9b5445a1d.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_node_os_ts_moduleValue_570____a9b5445a1d.get()
                        value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                        _roots.operands[0].append(value_5)
                        return value_5
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostOperatingSyst_516a07393d(state)
                local_t2p_l15340_6bc7f3e0cf_6 = value_6
            with _roots.heap.statement_context:
                value_8 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_8)
                value_9 = value_8
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_9,))
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("Node os")
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = [_Cell(item) for item in ("release", "constructor", "toString", "valueOf", "hasOwnProperty", "propertyIsEnumerable", "isPrototypeOf", "__proto__",)]
                        value_14 = _Vector(value_13, 8)
                        local_t2p_l15341_1e47354f7d_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l15341_1e47354f7d_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(False)
                _roots.operands[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_11, value_12, value_18, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l15342_d49005e8cb_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l15342_d49005e8cb_20.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 != 6
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = _Cell("t2p: missing Node os object")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                        _roots.operands[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l15342_d49005e8cb_20.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_30 = _Cell("toPrimitive")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell("toStringTag")
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_32, value_35], 2))
                        local_t2p_l15343_d8a4c31f74_36 = _roots.bind(_Cell(value_36))
                    value_38 = _roots.keep(local_t2p_l15343_d8a4c31f74_36)
                    value_39 = _roots.keep(value_38)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_29, value_40)
                _roots.operands[-1].append(value_41)
            with _roots.heap.statement_context:
                value_42 = _Cell("getOSRelease")
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(0.0)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("() => release")
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(False)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(True)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l15340_6bc7f3e0cf_6
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        return value_49(value_51)
                    return _Function(fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613, invoke, clone, state._function_code(fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613), (state, capture0,))
                value_52 = _roots.keep(value_49(value_48))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_42, value_43, value_44, value_45, value_46, value_53)
                _roots.operands[-1].append(value_54)
                local_t2p_l15344_cc78192cc6_54 = _roots.bind(_Cell(value_54))
            with _roots.heap.statement_context:
                value_56 = _Cell("")
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(0.0)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell("() => getOSRelease()")
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(False)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(True)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l15340_6bc7f3e0cf_6
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                def value_63(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        return value_63(value_65)
                    return _Function(fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc, invoke, clone, state._function_code(fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc), (state, capture0,))
                value_66 = _roots.keep(value_63(value_62))
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_56, value_57, value_58, value_59, value_60, value_67)
                _roots.operands[-1].append(value_68)
                local_t2p_l15345_6504d0413e_68 = _roots.bind(_Cell(value_68))
            with _roots.heap.statement_context:
                value_70 = local_t2p_l15344_cc78192cc6_54.get()
                _roots.operands[-1].append(value_70)
                value_71 = _storage._read_tag_37f69ecb266d05(value_70, _roots.operands[-1])
                value_72 = value_71 != 6
                if value_72:
                    with _roots.heap.statement_context:
                        value_73 = _Cell("t2p: missing Node os release function")
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_73)
                        _roots.operands[-1].append(value_74)
                        _roots.operands[0].append(value_74)
                        return value_74
                else:
                    pass
            with _roots.heap.statement_context:
                value_75 = local_t2p_l15344_cc78192cc6_54.get()
                _roots.operands[-1].append(value_75)
                if value_75.tag != 6:
                    raise PortableFault(1, None)
                value_76 = value_75._read(0)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell("toPrimitive")
                _roots.operands[-1].append(value_78)
                value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l15345_6504d0413e_68.get()
                _roots.operands[-1].append(value_81)
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(True)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(True)
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(True)
                _roots.operands[-1].append(value_86)
                value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_77, value_80, value_83, value_84, value_85, value_86)
            with _roots.heap.statement_context:
                value_88 = local_t2p_l15342_d49005e8cb_20.get()
                _roots.operands[-1].append(value_88)
                if value_88.tag != 6:
                    raise PortableFault(1, None)
                value_89 = value_88._read(0)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell("release")
                _roots.operands[-1].append(value_91)
                value_92 = local_t2p_l15344_cc78192cc6_54.get()
                _roots.operands[-1].append(value_92)
                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell(True)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(True)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(True)
                _roots.operands[-1].append(value_97)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_90, value_91, value_94, value_95, value_96, value_97)
            try:
                value_99 = local_t2p_l15342_d49005e8cb_20.get()
                value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                state.global_t2p_rt_node_os_ts_moduleValue_570____a9b5445a1d.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_os_ts_moduleValue_570____a9b5445a1d.value, value_100)
            finally:
                _roots.heap.poll()
            try:
                value_101 = local_t2p_l15342_d49005e8cb_20.get()
                value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                _roots.operands[0].append(value_102)
                return value_102
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613 = False
def fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613(state, local_t2p_l15346_09107cd6a9_0, local_t2p_l15347_00732cae6f_1, local_t2p_l15348_b936a0f2c6_2, local_t2p_l15349_554558d6e7_3, local_t2p_l15350_a8e1269c84_4):
    "Generated function: fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613"
    global _linked_fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node_os_ts_t2p_static_fn_1391____f44faaf613 = True
    with state._heap.frame(state, (local_t2p_l15346_09107cd6a9_0, local_t2p_l15347_00732cae6f_1, local_t2p_l15348_b936a0f2c6_2, local_t2p_l15349_554558d6e7_3, local_t2p_l15350_a8e1269c84_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15346_09107cd6a9_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc = False
def fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc(state, local_t2p_l15351_0e030f6094_0, local_t2p_l15352_cea3ef5cf5_1, local_t2p_l15353_4394fe8f3f_2, local_t2p_l15354_5fe65461f4_3, local_t2p_l15355_33f8a3e056_4):
    "Generated function: fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc"
    global _linked_fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node_os_ts_t2p_static_fn_1577____758fc57ddc = True
    with state._heap.frame(state, (local_t2p_l15351_0e030f6094_0, local_t2p_l15352_cea3ef5cf5_1, local_t2p_l15353_4394fe8f3f_2, local_t2p_l15354_5fe65461f4_3, local_t2p_l15355_33f8a3e056_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l15351_0e030f6094_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_os_ts_moduleValue_570___init_3a5d61b906 = False
def fn_t2p_rt_node_os_ts_moduleValue_570___init_3a5d61b906(state):
    "Generated function: fn_t2p_rt_node_os_ts_moduleValue_570___init_3a5d61b906"
    global _linked_fn_t2p_rt_node_os_ts_moduleValue_570___init_3a5d61b906, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_os_ts_moduleValue_570___init_3a5d61b906:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_os_ts_moduleValue_570___init_3a5d61b906 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_os_ts_t2p_u7432705f72745f6e6_4019b6c3a4(state):
    "Generated function: fn_t2p_rt_node_os_ts_t2p_u7432705f72745f6e6_4019b6c3a4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_os_ts_moduleValue_570___init_3a5d61b906(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
