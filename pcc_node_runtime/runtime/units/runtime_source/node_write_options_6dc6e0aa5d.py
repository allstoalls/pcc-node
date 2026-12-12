# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68 = False
def fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68(state, local_t2p_l14643_0c66360517_0) -> None:
    "Generated function: fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68"
    global _linked_fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68, unit_73e301235121
    if not _linked_fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68 = True
    with state._heap.frame(state, (local_t2p_l14643_0c66360517_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14643_0c66360517_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 0
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("t2p: writeFile AbortSignal values require the original Node signal protocol")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                        _roots.operands[-1].append(value_6)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_write_options_ts_defaults_66_334638adaa = False
def fn_t2p_rt_node_write_options_ts_defaults_66_334638adaa(state, local_t2p_l14644_fb977c90e2_0):
    "Generated function: fn_t2p_rt_node_write_options_ts_defaults_66_334638adaa"
    global _linked_fn_t2p_rt_node_write_options_ts_defaults_66_334638adaa, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_write_options_ts_defaults_66_334638adaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_write_options_ts_defaults_66_334638adaa = True
    with state._heap.frame(state, (local_t2p_l14644_fb977c90e2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l14645_ccdfbd5a17_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14645_ccdfbd5a17_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: writeFile options storage unavailable")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                        _roots.operands[0].append(value_8)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l14645_ccdfbd5a17_2.get()
                _roots.operands[-1].append(value_9)
                if value_9.tag != 6:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("encoding")
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l14644_fb977c90e2_0.get()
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
                value_20 = local_t2p_l14645_ccdfbd5a17_2.get()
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
                value_31 = local_t2p_l14645_ccdfbd5a17_2.get()
                _roots.operands[-1].append(value_31)
                if value_31.tag != 6:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("flag")
                _roots.operands[-1].append(value_34)
                value_35 = _Cell("w")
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
            with _roots.heap.statement_context:
                value_42 = local_t2p_l14645_ccdfbd5a17_2.get()
                _roots.operands[-1].append(value_42)
                if value_42.tag != 6:
                    raise PortableFault(1, None)
                value_43 = value_42._read(0)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("flush")
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(False)
                _roots.operands[-1].append(value_46)
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(True)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(True)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(True)
                _roots.operands[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_44, value_45, value_48, value_49, value_50, value_51)
            try:
                value_53 = local_t2p_l14645_ccdfbd5a17_2.get()
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00 = False
def fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00(state, local_t2p_l14646_512e94308d_0, local_t2p_l14647_5427331897_1, local_t2p_l14648_2c18fa4b0a_2):
    "Generated function: fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00"
    global _linked_fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00, unit_232313f05355, unit_73e301235121, unit_74a4c8d757c9, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00 = True
    with state._heap.frame(state, (local_t2p_l14646_512e94308d_0, local_t2p_l14647_5427331897_1, local_t2p_l14648_2c18fa4b0a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14646_512e94308d_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l14646_512e94308d_0.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                    value_10 = value_9 == 1
                    value_7 = value_10
                value_11 = value_7
                if not value_7:
                    value_12 = local_t2p_l14646_512e94308d_0.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_14)
                    value_11 = value_15
                if value_11:
                    try:
                        value_16 = local_t2p_l14647_5427331897_1.get()
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[0].append(value_17)
                        return value_17
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_18 = local_t2p_l14646_512e94308d_0.get()
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                local_t2p_l14649_53f97fa712_19 = _roots.bind(_Cell(value_19))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_21 = local_t2p_l14646_512e94308d_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 == 4
                if value_23:
                    with _roots.heap.statement_context:
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l14649_53f97fa712_19.value = _storage._store_37f69ecb266d05(local_t2p_l14649_53f97fa712_19.value, value_24)
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l14649_53f97fa712_19.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l14647_5427331897_1.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_27, value_30)
                    with _roots.heap.statement_context:
                        value_32 = local_t2p_l14649_53f97fa712_19.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _storage._read_tag_37f69ecb266d05(value_32, _roots.operands[-1])
                        value_34 = value_33 != 6
                        if value_34:
                            with _roots.heap.statement_context:
                                value_35 = _Cell("t2p: filesystem options storage unavailable")
                                _roots.operands[-1].append(value_35)
                                value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_35)
                                _roots.operands[-1].append(value_36)
                                _roots.operands[0].append(value_36)
                                return value_36
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l14649_53f97fa712_19.get()
                        _roots.operands[-1].append(value_37)
                        if value_37.tag != 6:
                            raise PortableFault(1, None)
                        value_38 = value_37._read(0)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell("encoding")
                        _roots.operands[-1].append(value_40)
                        value_41 = local_t2p_l14646_512e94308d_0.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(True)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(True)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(True)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_39, value_40, value_43, value_44, value_45, value_46)
                else:
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l14646_512e94308d_0.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                        value_50 = value_49 != 6
                        if value_50:
                            with _roots.heap.statement_context:
                                value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                _roots.operands[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell("ERR_INVALID_ARG_TYPE")
                                _roots.operands[-1].append(value_53)
                                value_54 = local_t2p_l14646_512e94308d_0.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_56)
                                value_58 = "The \"options\" argument must be one of type string or object. Received " + value_57
                                value_59 = value_58 + ""
                                value_60 = _Cell(value_59)
                                _roots.operands[-1].append(value_60)
                                value_61 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_52, value_53, value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _roots.operands[-1].append(value_62)
                                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_62)
                                _roots.operands[-1].append(value_63)
                                _roots.operands[0].append(value_63)
                                return value_63
                        else:
                            pass
            with _roots.heap.statement_context:
                value_64 = local_t2p_l14649_53f97fa712_19.get()
                _roots.operands[-1].append(value_64)
                value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell("encoding")
                _roots.operands[-1].append(value_67)
                value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_66, value_67)
                _roots.operands[-1].append(value_68)
                local_t2p_l14650_f6393a6f05_68 = _roots.bind(_Cell(value_68))
            with _roots.heap.statement_context:
                value_70 = local_t2p_l14650_f6393a6f05_68.get()
                _roots.operands[-1].append(value_70)
                value_71 = _storage._read_tag_37f69ecb266d05(value_70, _roots.operands[-1])
                value_72 = value_71 == 4
                value_73 = value_72
                if value_72:
                    value_74 = local_t2p_l14650_f6393a6f05_68.get()
                    _roots.operands[-1].append(value_74)
                    if value_74.tag != 4:
                        raise PortableFault(1, None)
                    value_75 = value_74._read(0)
                    value_76 = value_75 == "buffer"
                    value_73 = value_76
                value_77 = _roots.keep(not (value_73))
                if value_77:
                    with _roots.heap.statement_context:
                        value_78 = local_t2p_l14649_53f97fa712_19.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell("encoding")
                        _roots.operands[-1].append(value_81)
                        value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_80, value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_validEncoding__c59df79a2e(state, value_83)
                else:
                    pass
            with _roots.heap.statement_context:
                value_85 = local_t2p_l14649_53f97fa712_19.get()
                _roots.operands[-1].append(value_85)
                value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell("signal")
                _roots.operands[-1].append(value_88)
                value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_87, value_88)
                _roots.operands[-1].append(value_89)
                value_90 = value_89.tag
                value_91 = value_90 != 0
                if value_91:
                    with _roots.heap.statement_context:
                        value_92 = local_t2p_l14649_53f97fa712_19.get()
                        _roots.operands[-1].append(value_92)
                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell("signal")
                        _roots.operands[-1].append(value_95)
                        value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_94, value_95)
                        _roots.operands[-1].append(value_96)
                        value_97 = value_96.tag
                        value_98 = value_97 != 0
                        if value_98:
                            with _roots.heap.statement_context:
                                value_99 = local_t2p_l14648_2c18fa4b0a_2.get()
                                value_100 = "t2p: " + value_99
                                value_101 = value_100 + " AbortSignal values require their original Node signal protocol"
                                value_102 = _Cell(value_101)
                                _roots.operands[-1].append(value_102)
                                value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_102)
                                _roots.operands[-1].append(value_103)
                                _roots.operands[0].append(value_103)
                                return value_103
                        else:
                            pass
                else:
                    pass
            try:
                value_104 = local_t2p_l14649_53f97fa712_19.get()
                value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                _roots.operands[0].append(value_105)
                return value_105
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_write_options_ts_nodeWriteOp_cdaaa1642f = False
def fn_t2p_rt_node_write_options_ts_nodeWriteOp_cdaaa1642f(state, local_t2p_l14651_2bd258a2d3_0):
    "Generated function: fn_t2p_rt_node_write_options_ts_nodeWriteOp_cdaaa1642f"
    global _linked_fn_t2p_rt_node_write_options_ts_nodeWriteOp_cdaaa1642f, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node_write_options_ts_nodeWriteOp_cdaaa1642f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node_write_options_ts_nodeWriteOp_cdaaa1642f = True
    with state._heap.frame(state, (local_t2p_l14651_2bd258a2d3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14651_2bd258a2d3_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("utf8")
                _roots.operands[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_write_options_ts_defaults_66_334638adaa(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("writeFile")
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_node_write_options_ts_nodeFileOpt_bdf4501f00(state, value_4, value_9, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_write_options_ts_nodeWriteFl_8f749105ca = False
def fn_t2p_rt_node_write_options_ts_nodeWriteFl_8f749105ca(state, local_t2p_l14652_634de988e1_0) -> None:
    "Generated function: fn_t2p_rt_node_write_options_ts_nodeWriteFl_8f749105ca"
    global _linked_fn_t2p_rt_node_write_options_ts_nodeWriteFl_8f749105ca, unit_73e301235121, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_write_options_ts_nodeWriteFl_8f749105ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_write_options_ts_nodeWriteFl_8f749105ca = True
    with state._heap.frame(state, (local_t2p_l14652_634de988e1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14652_634de988e1_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l14652_634de988e1_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l14652_634de988e1_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 2
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l14652_634de988e1_0.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_17)
                        value_19 = "The \"options.flush\" property must be of type boolean. Received " + value_18
                        value_20 = value_19 + ""
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_13, value_14, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_23)
                        _roots.operands[-1].append(value_24)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l14652_634de988e1_0.get()
                _roots.operands[-1].append(value_25)
                if value_25.tag != 2:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                if value_26:
                    with _roots.heap.statement_context:
                        value_27 = _Cell("t2p: writeFile flush requires the original async FileHandle sync protocol")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_27)
                        _roots.operands[-1].append(value_28)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_write_options_ts_nodeWriteEn_3b08667979 = False
def fn_t2p_rt_node_write_options_ts_nodeWriteEn_3b08667979(state, local_t2p_l14653_66220449dd_0) -> None:
    "Generated function: fn_t2p_rt_node_write_options_ts_nodeWriteEn_3b08667979"
    global _linked_fn_t2p_rt_node_write_options_ts_nodeWriteEn_3b08667979, unit_73e301235121, unit_74a4c8d757c9, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_write_options_ts_nodeWriteEn_3b08667979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_write_options_ts_nodeWriteEn_3b08667979 = True
    with state._heap.frame(state, (local_t2p_l14653_66220449dd_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14653_66220449dd_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 4
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l14653_66220449dd_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6.tag != 4:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    value_8 = value_7 == ""
                    value_5 = value_8
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l14653_66220449dd_0.get()
                _roots.operands[-1].append(value_9)
                if value_9.tag != 4:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, value_11)
                local_t2p_l14654_c24074a73f_12 = value_12
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14654_c24074a73f_12
                value_15 = value_14 == "utf8"
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l14654_c24074a73f_12
                    value_18 = value_17 == "utf-8"
                    value_16 = value_18
                if value_16:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l14654_c24074a73f_12
                value_20 = value_19 == "buffer"
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell("ERR_UNKNOWN_ENCODING")
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("Unknown encoding: buffer")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_22, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_26)
                        _roots.operands[-1].append(value_27)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = _Cell("t2p: writeFile text encoding requires its original codec")
                _roots.operands[-1].append(value_28)
                value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_28)
                _roots.operands[-1].append(value_29)
            return None
        except _Return as returned:
            return returned.value
