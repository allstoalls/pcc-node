# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779 = False
def fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, local_t2p_l8761_f1b130727e_0, local_t2p_l8762_9d3a826c04_1) -> None:
    "Generated function: fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779"
    global _linked_fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779, unit_8fb664fd1361
    if not _linked_fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        _linked_fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779 = True
    with state._heap.frame(state, (local_t2p_l8761_f1b130727e_0, local_t2p_l8762_9d3a826c04_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8761_f1b130727e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l8762_9d3a826c04_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_installInventory__6165930c3d(state, value_4, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7 = False
def fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7(state, local_t2p_l8784_e5b7e1e596_0, local_t2p_l8785_e4879eff0b_1, local_t2p_l8786_54ad702342_2):
    "Generated function: fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7"
    global _linked_fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7, unit_2850828febfe, unit_51fda80c043a, unit_6cb9d543971e, unit_8bbb157562b1, unit_8fb664fd1361, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_c5b759cbee62, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7 = True
    with state._heap.frame(state, (local_t2p_l8784_e5b7e1e596_0, local_t2p_l8785_e4879eff0b_1, local_t2p_l8786_54ad702342_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8785_e4879eff0b_1.get()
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
                        value_10 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_missingType_5272__e5ec32a924(state)
                        _roots.operands[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8785_e4879eff0b_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(1.0)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l8787_04eb108d42_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8787_04eb108d42_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 != 0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l8787_04eb108d42_14.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                    value_22 = value_21 != 1
                    value_19 = value_22
                value_23 = value_19
                if value_19:
                    value_24 = local_t2p_l8787_04eb108d42_14.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                    value_26 = value_25 != 6
                    value_27 = value_26
                    if not value_26:
                        value_28 = local_t2p_l8787_04eb108d42_14.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_30)
                        value_27 = value_31
                    value_32 = value_27
                    if not value_27:
                        value_33 = local_t2p_l8787_04eb108d42_14.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_35)
                        value_32 = value_36
                    value_23 = value_32
                if value_23:
                    with _roots.heap.statement_context:
                        value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l8787_04eb108d42_14.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_42)
                        value_44 = "The \"options\" argument must be of type object. Received " + value_43
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_38, value_39, value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_47)
                        _roots.operands[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
                else:
                    pass
            try:
                value_49 = local_t2p_l8787_04eb108d42_14.get()
                value_50 = _storage._read_tag_37f69ecb266d05(value_49, None)
                value_51 = value_50 != 0
                value_52 = value_51
                if value_51:
                    value_53 = local_t2p_l8787_04eb108d42_14.get()
                    value_54 = _storage._read_tag_37f69ecb266d05(value_53, None)
                    value_55 = value_54 != 1
                    value_52 = value_55
                local_t2p_l8788_c13d5ce03a_55 = value_52
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_57 = local_t2p_l8788_c13d5ce03a_55
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l8787_04eb108d42_14.get()
                    _roots.operands[-1].append(value_59)
                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                    _roots.operands[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _roots.operands[-1].append(value_61)
                    value_62 = _Cell("bubbles")
                    _roots.operands[-1].append(value_62)
                    value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                    _roots.operands[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_64)
                    value_58 = value_65
                local_t2p_l8789_9eb0dda057_65 = value_58
            with _roots.heap.statement_context:
                value_67 = local_t2p_l8788_c13d5ce03a_55
                value_68 = value_67
                if value_67:
                    value_69 = local_t2p_l8787_04eb108d42_14.get()
                    _roots.operands[-1].append(value_69)
                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                    _roots.operands[-1].append(value_70)
                    value_71 = _Cell(value_70)
                    _roots.operands[-1].append(value_71)
                    value_72 = _Cell("cancelable")
                    _roots.operands[-1].append(value_72)
                    value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_71, value_72)
                    _roots.operands[-1].append(value_73)
                    value_74 = _Cell(value_73)
                    _roots.operands[-1].append(value_74)
                    value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_74)
                    value_68 = value_75
                local_t2p_l8790_8ef772d8cb_75 = value_68
            with _roots.heap.statement_context:
                value_77 = local_t2p_l8788_c13d5ce03a_55
                value_78 = value_77
                if value_77:
                    value_79 = local_t2p_l8787_04eb108d42_14.get()
                    _roots.operands[-1].append(value_79)
                    value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                    _roots.operands[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _roots.operands[-1].append(value_81)
                    value_82 = _Cell("composed")
                    _roots.operands[-1].append(value_82)
                    value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_81, value_82)
                    _roots.operands[-1].append(value_83)
                    value_84 = _Cell(value_83)
                    _roots.operands[-1].append(value_84)
                    value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_84)
                    value_78 = value_85
                local_t2p_l8791_2196f49703_85 = value_78
            with _roots.heap.statement_context:
                value_87 = local_t2p_l8785_e4879eff0b_1.get()
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(0.0)
                _roots.operands[-1].append(value_89)
                value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_88, value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_91)
                local_t2p_l8792_48eb5777bc_92 = value_92
            with _roots.heap.statement_context:
                value_94 = local_t2p_l8784_e5b7e1e596_0.get()
                _roots.operands[-1].append(value_94)
                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = local_t2p_l8792_48eb5777bc_92
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = local_t2p_l8789_9eb0dda057_65
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = local_t2p_l8790_8ef772d8cb_75
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = local_t2p_l8791_2196f49703_85
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = local_t2p_l8786_54ad702342_2.get()
                if value_105:
                    value_106 = "CustomEvent"
                else:
                    value_106 = "Event"
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94(state, value_96, value_98, value_100, value_102, value_104, value_107)
                _roots.operands[-1].append(value_108)
            with _roots.heap.statement_context:
                value_109 = local_t2p_l8786_54ad702342_2.get()
                if value_109:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_110 = local_t2p_l8788_c13d5ce03a_55
                            if value_110:
                                value_112 = local_t2p_l8787_04eb108d42_14.get()
                                _roots.operands[-1].append(value_112)
                                value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                                _roots.operands[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _roots.operands[-1].append(value_114)
                                value_115 = _Cell("detail")
                                _roots.operands[-1].append(value_115)
                                value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_114, value_115)
                                _roots.operands[-1].append(value_116)
                                value_111 = value_116
                            else:
                                value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_117)
                                value_111 = value_117
                            local_t2p_l8793_13330f59bd_117 = _roots.bind(_Cell(value_111))
                        with _roots.heap.statement_context:
                            value_119 = local_t2p_l8793_13330f59bd_117.get()
                            _roots.operands[-1].append(value_119)
                            value_120 = _storage._read_tag_37f69ecb266d05(value_119, _roots.operands[-1])
                            value_121 = value_120 == 0
                            value_122 = value_121
                            if not value_121:
                                value_123 = local_t2p_l8793_13330f59bd_117.get()
                                _roots.operands[-1].append(value_123)
                                value_124 = _storage._read_tag_37f69ecb266d05(value_123, _roots.operands[-1])
                                value_125 = value_124 == 1
                                value_122 = value_125
                            if value_122:
                                with _roots.heap.statement_context:
                                    value_126 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                    _roots.operands[-1].append(value_126)
                                    local_t2p_l8793_13330f59bd_117.value = _storage._store_37f69ecb266d05(local_t2p_l8793_13330f59bd_117.value, value_126)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_127 = local_t2p_l8784_e5b7e1e596_0.get()
                            _roots.operands[-1].append(value_127)
                            value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                            _roots.operands[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _roots.operands[-1].append(value_129)
                            value_130 = _Cell("detail")
                            _roots.operands[-1].append(value_130)
                            value_131 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_130)
                            _roots.operands[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _roots.operands[-1].append(value_132)
                            value_133 = local_t2p_l8793_13330f59bd_117.get()
                            _roots.operands[-1].append(value_133)
                            value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                            _roots.operands[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _roots.operands[-1].append(value_135)
                            value_136 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_129, value_132, value_135)
                else:
                    pass
            try:
                value_137 = local_t2p_l8784_e5b7e1e596_0.get()
                value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                _roots.operands[0].append(value_138)
                return value_138
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884(state, local_t2p_l8861_a8c67baa1f_0, local_t2p_l8862_b13428b4bd_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884, unit_2850828febfe, unit_8fb664fd1361, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_153_a83422a884 = True
    with state._heap.frame(state, (local_t2p_l8861_a8c67baa1f_0, local_t2p_l8862_b13428b4bd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8861_a8c67baa1f_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8861_a8c67baa1f_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("target")
                _roots.operands[-1].append(value_10)
                value_11 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_values_ts_installed_3468____b71558631d(state) -> bool:
    "Generated function: fn_t2p_rt_event_values_ts_installed_3468____b71558631d"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_0d35358028 = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_0d35358028(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_0d35358028"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_0d35358028, unit_ea26b4595e7f
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_0d35358028:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_4 as unit_ea26b4595e7f
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_0d35358028 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_eventConstructor__15eb80c711(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
