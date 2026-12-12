# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_event_values_ts_t2p_static_fn_698_ec429aafb3(state, local_t2p_l8842_53b060dcd6_0, local_t2p_l8843_7d8bd9af51_1, local_t2p_l8844_82d88812f5_2, local_t2p_l8845_56adaeb0af_3, local_t2p_l8846_8a3573c1ea_4):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_698_ec429aafb3"
    with state._heap.frame(state, (local_t2p_l8842_53b060dcd6_0, local_t2p_l8843_7d8bd9af51_1, local_t2p_l8844_82d88812f5_2, local_t2p_l8845_56adaeb0af_3, local_t2p_l8846_8a3573c1ea_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8842_53b060dcd6_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8845_56adaeb0af_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l8846_8a3573c1ea_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_values_ts_t2p_static_fn_743_afc7c91a97(state, local_t2p_l8847_579a1412e9_0, local_t2p_l8848_944070670e_1, local_t2p_l8849_bcb9e690c1_2, local_t2p_l8850_915130b124_3, local_t2p_l8851_d0ed73ee43_4):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_743_afc7c91a97"
    with state._heap.frame(state, (local_t2p_l8847_579a1412e9_0, local_t2p_l8848_944070670e_1, local_t2p_l8849_bcb9e690c1_2, local_t2p_l8850_915130b124_3, local_t2p_l8851_d0ed73ee43_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8847_579a1412e9_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8850_915130b124_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l8851_d0ed73ee43_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac(state, local_t2p_l8852_76050e32d5_0, local_t2p_l8853_3cfe891136_1, local_t2p_l8854_6f762ec920_2):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac = True
    with state._heap.frame(state, (local_t2p_l8852_76050e32d5_0, local_t2p_l8853_3cfe891136_1, local_t2p_l8854_6f762ec920_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8852_76050e32d5_0.get()
                value_5 = "Class constructor " + value_4
                value_6 = value_5 + " cannot be invoked without 'new'"
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb(state, local_t2p_l8901_0fb8254ee9_0, local_t2p_l8902_9b0ea80b4d_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb, unit_2850828febfe, unit_8bbb157562b1, unit_8fb664fd1361, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5b759cbee62, unit_de618a50001c, unit_eb829ee37b31, unit_f644a50f4ecd
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_d as unit_f644a50f4ecd
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_193_666cbb96bb = True
    with state._heap.frame(state, (local_t2p_l8901_0fb8254ee9_0, local_t2p_l8902_9b0ea80b4d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8902_9b0ea80b4d_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = _roots.keep(len(value_4.cells))
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 == 0.0
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_missingType_5272__e5ec32a924(state)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8901_0fb8254ee9_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("dispatching")
                _roots.operands[-1].append(value_13)
                value_14 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_12, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_17)
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8902_9b0ea80b4d_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(0.0)
                _roots.operands[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_21, value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_24)
                local_t2p_l8903_06f12fe5ba_25 = value_25
            with _roots.heap.statement_context:
                value_27 = local_t2p_l8901_0fb8254ee9_0.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("type")
                _roots.operands[-1].append(value_30)
                value_31 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l8903_06f12fe5ba_25
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_29, value_32, value_36)
            with _roots.heap.statement_context:
                value_38 = local_t2p_l8901_0fb8254ee9_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("bubbles")
                _roots.operands[-1].append(value_41)
                value_42 = unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091(state, value_40, value_41)
                _roots.operands[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _roots.operands[-1].append(value_43)
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                _roots.operands[-1].append(value_44)
                local_t2p_l8904_04a5055f09_44 = _roots.bind(_Cell(value_44))
            try:
                value_46 = None
                try:
                    value_48 = local_t2p_l8904_04a5055f09_44.get()
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    value_47 = value_49
                except PortableFault as value_50:
                    value_46 = value_50
                    value_47 = None
                value_51 = local_t2p_l8903_06f12fe5ba_25
                if value_46 is not None:
                    raise value_46
                value_47._cell(2).value = value_51
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_52 = _roots.keep(None)
                try:
                    value_54 = local_t2p_l8904_04a5055f09_44.get()
                    _roots.operands[-1].append(value_54)
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    _roots.operands[-1].append(value_55)
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                value_57 = local_t2p_l8902_9b0ea80b4d_1.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(1.0)
                _roots.operands[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_58, value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_61)
                if value_52 is not None:
                    raise value_52
                value_53._cell(11).value = value_62
            with _roots.heap.statement_context:
                value_63 = _roots.keep(None)
                try:
                    value_65 = local_t2p_l8904_04a5055f09_44.get()
                    _roots.operands[-1].append(value_65)
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    _roots.operands[-1].append(value_66)
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                value_68 = local_t2p_l8902_9b0ea80b4d_1.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(2.0)
                _roots.operands[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_69, value_70)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_72)
                if value_63 is not None:
                    raise value_63
                value_64._cell(9).value = value_73
            with _roots.heap.statement_context:
                value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_74)
                _roots.operands[0].append(value_74)
                return value_74
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_top_2122_done_84aed5f12c = False
def fn_t2p_rt_event_values_ts_t2p_top_2122_done_84aed5f12c(state) -> None:
    "Generated function: fn_t2p_rt_event_values_ts_t2p_top_2122_done_84aed5f12c"
    global _linked_fn_t2p_rt_event_values_ts_t2p_top_2122_done_84aed5f12c, unit_6cb9d543971e
    if not _linked_fn_t2p_rt_event_values_ts_t2p_top_2122_done_84aed5f12c:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        _linked_fn_t2p_rt_event_values_ts_t2p_top_2122_done_84aed5f12c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_t2p_top_2122____8cebcb8c16(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
