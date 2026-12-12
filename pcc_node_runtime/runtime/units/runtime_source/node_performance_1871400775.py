# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_performance_ts_t2p_top_1002__8a24f9d1c3 = False
def fn_t2p_rt_node_performance_ts_t2p_top_1002__8a24f9d1c3(state) -> None:
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_top_1002__8a24f9d1c3"
    global _linked_fn_t2p_rt_node_performance_ts_t2p_top_1002__8a24f9d1c3, unit_2850828febfe, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_performance_ts_t2p_top_1002__8a24f9d1c3:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_performance_ts_t2p_top_1002__8a24f9d1c3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9800_690ab61bbe_0 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_2 = local_t2p_l9800_690ab61bbe_0
                            value_3 = state.global_t2p_rt_node_performance_ts_definitions_9_dabc298c84.get()
                            if value_3 is None:
                                raise PortableFault(1, None)
                            value_4 = value_3.get()
                            value_5 = len(value_4.cells)
                            value_6 = int(value_5) & ((1 << 64) - 1)
                            value_7 = float(value_6)
                            value_8 = value_2 < value_7
                            value_9 = value_8
                        finally:
                            _roots.heap.poll()
                        if not value_9:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = state.global_t2p_rt_node_performance_ts_definitions_9_dabc298c84.get()
                                    if value_10 is None:
                                        raise PortableFault(1, None)
                                    value_11 = value_10.get()
                                    value_12 = local_t2p_l9800_690ab61bbe_0
                                    value_13 = value_12
                                    if math.isnan(value_13):
                                        value_13 = 0
                                    elif math.isinf(value_13):
                                        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                                    else:
                                        value_13 = int(value_13)
                                    value_14 = int(value_13) & ((1 << 64) - 1)
                                    if value_14 < 0 or value_14 >= len(value_11.cells):
                                        raise PortableFault(1, None)
                                    value_15 = value_11.cells[value_14].get()
                                    local_t2p_l9801_bab695cfe5_15 = _roots.bind(_Cell(value_15))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_17)
                                    local_t2p_l9802_68441c21cc_17 = _roots.bind(_Cell(value_17))
                                with _roots.heap.statement_context:
                                    value_19 = local_t2p_l9801_bab695cfe5_15.get()
                                    _roots.operands[-1].append(value_19)
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    _roots.operands[-1].append(value_20)
                                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                    value_22 = value_21 != ""
                                    if value_22:
                                        def value_23():
                                            nonlocal local_t2p_l9800_690ab61bbe_0
                                            with _roots.heap.statement_context:
                                                value_24 = local_t2p_l9801_bab695cfe5_15.get()
                                                _roots.operands[-1].append(value_24)
                                                if value_24 is None:
                                                    raise PortableFault(1, None)
                                                value_25 = value_24.get()
                                                _roots.operands[-1].append(value_25)
                                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                                value_27 = _Cell(value_26)
                                                _roots.operands[-1].append(value_27)
                                                value_28 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_27)
                                                _roots.operands[-1].append(value_28)
                                                local_t2p_l9802_68441c21cc_17.value = _storage._store_37f69ecb266d05(local_t2p_l9802_68441c21cc_17.value, value_28)
                                        value_23()
                                    else:
                                        def value_29():
                                            nonlocal local_t2p_l9800_690ab61bbe_0
                                            with _roots.heap.statement_context:
                                                value_30 = local_t2p_l9801_bab695cfe5_15.get()
                                                _roots.operands[-1].append(value_30)
                                                if value_30 is None:
                                                    raise PortableFault(1, None)
                                                value_31 = value_30.get()
                                                _roots.operands[-1].append(value_31)
                                                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                                value_33 = value_32 == "well-known"
                                                if value_33:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l9801_bab695cfe5_15.get()
                                                        _roots.operands[-1].append(value_34)
                                                        if value_34 is None:
                                                            raise PortableFault(1, None)
                                                        value_35 = value_34.get()
                                                        _roots.operands[-1].append(value_35)
                                                        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                                        value_37 = _Cell(value_36)
                                                        _roots.operands[-1].append(value_37)
                                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_37)
                                                        _roots.operands[-1].append(value_38)
                                                        local_t2p_l9802_68441c21cc_17.value = _storage._store_37f69ecb266d05(local_t2p_l9802_68441c21cc_17.value, value_38)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_39 = local_t2p_l9801_bab695cfe5_15.get()
                                                        _roots.operands[-1].append(value_39)
                                                        if value_39 is None:
                                                            raise PortableFault(1, None)
                                                        value_40 = value_39.get()
                                                        _roots.operands[-1].append(value_40)
                                                        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                                        value_42 = value_41 == "registry"
                                                        if value_42:
                                                            with _roots.heap.statement_context:
                                                                value_43 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f(state)
                                                                _roots.operands[-1].append(value_43)
                                                                value_44 = _Cell(value_43)
                                                                _roots.operands[-1].append(value_44)
                                                                value_45 = _Cell("for")
                                                                _roots.operands[-1].append(value_45)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_46 = local_t2p_l9801_bab695cfe5_15.get()
                                                                        _roots.operands[-1].append(value_46)
                                                                        if value_46 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_47 = value_46.get()
                                                                        _roots.operands[-1].append(value_47)
                                                                        value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                                                        value_49 = _Cell(value_48)
                                                                        _roots.operands[-1].append(value_49)
                                                                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_49)
                                                                        _roots.operands[-1].append(value_50)
                                                                        value_51 = _Cell(value_50)
                                                                        _roots.operands[-1].append(value_51)
                                                                        value_52 = _roots.keep(_Vector([value_51], 1))
                                                                        local_t2p_l9803_72afc0ed8f_52 = _roots.bind(_Cell(value_52))
                                                                    value_54 = _roots.keep(local_t2p_l9803_72afc0ed8f_52)
                                                                    value_55 = _roots.keep(value_54)
                                                                value_56 = _Cell(value_55)
                                                                _roots.operands[-1].append(value_56)
                                                                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_44, value_45, value_56)
                                                                _roots.operands[-1].append(value_57)
                                                                local_t2p_l9802_68441c21cc_17.value = _storage._store_37f69ecb266d05(local_t2p_l9802_68441c21cc_17.value, value_57)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_58 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f(state)
                                                                _roots.operands[-1].append(value_58)
                                                                value_59 = _Cell(value_58)
                                                                _roots.operands[-1].append(value_59)
                                                                value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                                _roots.operands[-1].append(value_60)
                                                                value_61 = _Cell(value_60)
                                                                _roots.operands[-1].append(value_61)
                                                                value_62 = local_t2p_l9801_bab695cfe5_15.get()
                                                                _roots.operands[-1].append(value_62)
                                                                if value_62 is None:
                                                                    raise PortableFault(1, None)
                                                                value_63 = value_62.get()
                                                                _roots.operands[-1].append(value_63)
                                                                value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                                                                if value_64:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_66 = local_t2p_l9801_bab695cfe5_15.get()
                                                                            _roots.operands[-1].append(value_66)
                                                                            if value_66 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_67 = value_66.get()
                                                                            _roots.operands[-1].append(value_67)
                                                                            value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                                                                            value_69 = _Cell(value_68)
                                                                            _roots.operands[-1].append(value_69)
                                                                            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_69)
                                                                            _roots.operands[-1].append(value_70)
                                                                            value_71 = _Cell(value_70)
                                                                            _roots.operands[-1].append(value_71)
                                                                            value_72 = _roots.keep(_Vector([value_71], 1))
                                                                            local_t2p_l9804_a3a4bb61be_72 = _roots.bind(_Cell(value_72))
                                                                        value_74 = _roots.keep(local_t2p_l9804_a3a4bb61be_72)
                                                                        value_75 = _roots.keep(value_74)
                                                                    value_65 = value_75
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_76 = _Vector([], 0)
                                                                            local_t2p_l9805_235935f642_76 = _roots.bind(_Cell(value_76))
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        value_78 = _roots.keep(local_t2p_l9805_235935f642_76)
                                                                        value_79 = _roots.keep(value_78)
                                                                    value_65 = value_79
                                                                value_80 = _Cell(value_65)
                                                                _roots.operands[-1].append(value_80)
                                                                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_59, value_61, value_80)
                                                                _roots.operands[-1].append(value_81)
                                                                local_t2p_l9802_68441c21cc_17.value = _storage._store_37f69ecb266d05(local_t2p_l9802_68441c21cc_17.value, value_81)
                                        value_29()
                                with _roots.heap.statement_context:
                                    value_82 = state.global_t2p_rt_node_performance_ts_symbols_936___217ded3aac.get()
                                    _roots.operands[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _roots.operands[-1].append(value_83)
                                    value_84 = local_t2p_l9802_68441c21cc_17.get()
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _roots.keep(value_83.capacity)
                                    try:
                                        value_83.cells.append(_Cell(value_85))
                                        value_87 = _roots.keep(len(value_83.cells))
                                        value_83.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                                        if value_83.capacity != value_86:
                                            value_83.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_88 = local_t2p_l9800_690ab61bbe_0
                                value_89 = value_88 + 1.0
                                local_t2p_l9800_690ab61bbe_0 = value_89
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_brand_1656____54b260628b = False
def fn_t2p_rt_node_performance_ts_brand_1656____54b260628b(state, local_t2p_l9806_2118e79ea7_0) -> None:
    "Generated function: fn_t2p_rt_node_performance_ts_brand_1656____54b260628b"
    global _linked_fn_t2p_rt_node_performance_ts_brand_1656____54b260628b, unit_8bbb157562b1, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_performance_ts_brand_1656____54b260628b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_performance_ts_brand_1656____54b260628b = True
    with state._heap.frame(state, (local_t2p_l9806_2118e79ea7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9806_2118e79ea7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_4)
                value_6 = value_5 != "object"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l9806_2118e79ea7_0.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                    value_10 = value_9 == 1
                    value_7 = value_10
                value_11 = value_7
                if not value_7:
                    value_12 = local_t2p_l9806_2118e79ea7_0.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = state.global_t2p_rt_node_performance_ts_brandKey_1426_649d0715a0.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c(state, value_14, value_17)
                    value_19 = _roots.keep(not (value_18))
                    value_11 = value_19
                if value_11:
                    with _roots.heap.statement_context:
                        value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell("ERR_INVALID_THIS")
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell("Value of \"this\" must be of type Performance")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_21, value_22, value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_25)
                        _roots.operands[-1].append(value_26)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_method_2048___79f8136578 = False
def fn_t2p_rt_node_performance_ts_method_2048___79f8136578(state, local_t2p_l9807_7b129187da_0, local_t2p_l9808_c8212d25d1_1):
    "Generated function: fn_t2p_rt_node_performance_ts_method_2048___79f8136578"
    global _linked_fn_t2p_rt_node_performance_ts_method_2048___79f8136578, unit_8bbb157562b1, unit_995d1c9f08be
    if not _linked_fn_t2p_rt_node_performance_ts_method_2048___79f8136578:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import performance_metadata_cc78531268 as unit_995d1c9f08be
        _linked_fn_t2p_rt_node_performance_ts_method_2048___79f8136578 = True
    with state._heap.frame(state, (local_t2p_l9807_7b129187da_0, local_t2p_l9808_c8212d25d1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9807_7b129187da_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_995d1c9f08be.fn_t2p_rt_performance_metadata_ts_performan_c7a4e4c81f(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l9809_e5ff7c2c6e_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9809_e5ff7c2c6e_5.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9809_e5ff7c2c6e_5.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l9809_e5ff7c2c6e_5.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l9809_e5ff7c2c6e_5.get()
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(True)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l9808_c8212d25d1_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_node_performance_ts_t2p_static_fn_2b80b95763(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = value_27.clone() if value_27 is not None else None
                        value_29 = _Cell(value_28)
                        return value_26(value_29)
                    return _Function(fn_t2p_rt_node_performance_ts_t2p_static_fn_2b80b95763, invoke, clone, state._function_code(fn_t2p_rt_node_performance_ts_t2p_static_fn_2b80b95763), (state, capture0,))
                value_30 = _roots.keep(value_26(value_25))
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_10, value_14, value_18, value_22, value_23, value_31)
                _roots.operands[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e = False
def fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e(state, local_t2p_l9810_a544ece10c_0, local_t2p_l9811_72303f29ef_1) -> None:
    "Generated function: fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e"
    global _linked_fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_995d1c9f08be, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import performance_metadata_cc78531268 as unit_995d1c9f08be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e = True
    with state._heap.frame(state, (local_t2p_l9810_a544ece10c_0, local_t2p_l9811_72303f29ef_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9811_72303f29ef_1.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_995d1c9f08be.fn_t2p_rt_performance_metadata_ts_performan_70ae1b5d5c(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l9812_3cb0d00195_5 = _roots.bind(_Cell(value_5))
            try:
                value_7 = local_t2p_l9810_a544ece10c_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                local_t2p_l9813_a543bc2a9c_9 = _roots.bind(_Cell(value_9))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l9814_b55307d0d5_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    value_13 = _roots.keep(local_t2p_l9814_b55307d0d5_11)
                    value_14 = _roots.keep(value_13)
                local_t2p_l9815_d0d9ffd0ac_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9816_a8b48cd50d_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l9816_a8b48cd50d_15
                            value_18 = local_t2p_l9812_3cb0d00195_5.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l9812_3cb0d00195_5.get()
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l9816_a8b48cd50d_15
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l9817_b0f1493fd9_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_32 = local_t2p_l9817_b0f1493fd9_30.get()
                                    _roots.operands[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _roots.operands[-1].append(value_33)
                                    value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                                    value_35 = value_34 < 0.0
                                    if value_35:
                                        value_37 = local_t2p_l9817_b0f1493fd9_30.get()
                                        _roots.operands[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _roots.operands[-1].append(value_38)
                                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                        value_40 = _Cell(value_39)
                                        _roots.operands[-1].append(value_40)
                                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_40)
                                        _roots.operands[-1].append(value_41)
                                        value_36 = value_41
                                    else:
                                        value_42 = state.global_t2p_rt_node_performance_ts_symbols_936___217ded3aac.get()
                                        _roots.operands[-1].append(value_42)
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _roots.operands[-1].append(value_43)
                                        value_44 = local_t2p_l9817_b0f1493fd9_30.get()
                                        _roots.operands[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        value_47 = _roots.keep(value_46)
                                        if math.isnan(value_47):
                                            value_47 = 0
                                        elif math.isinf(value_47):
                                            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                        else:
                                            value_47 = int(value_47)
                                        value_48 = int(value_47) & ((1 << 64) - 1)
                                        if value_48 < 0 or value_48 >= len(value_43.cells):
                                            raise PortableFault(1, None)
                                        value_49 = value_43.cells[value_48].get()
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                        _roots.operands[-1].append(value_50)
                                        value_36 = value_50
                                    local_t2p_l9818_6b23263a50_50 = _roots.bind(_Cell(value_36))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_52 = local_t2p_l9818_6b23263a50_50.get()
                                            _roots.operands[-1].append(value_52)
                                            value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                            _roots.operands[-1].append(value_53)
                                            value_54 = local_t2p_l9817_b0f1493fd9_30.get()
                                            _roots.operands[-1].append(value_54)
                                            if value_54 is None:
                                                raise PortableFault(1, None)
                                            value_55 = value_54.get()
                                            _roots.operands[-1].append(value_55)
                                            value_56 = (value_55._fields[7].get() if value_55._addressed & (1 << 7) else value_55._fields[7])
                                            _roots.operands[-1].append(value_56)
                                            value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                            _roots.operands[-1].append(value_57)
                                            value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_58)
                                            value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_59)
                                            value_60 = local_t2p_l9817_b0f1493fd9_30.get()
                                            _roots.operands[-1].append(value_60)
                                            if value_60 is None:
                                                raise PortableFault(1, None)
                                            value_61 = value_60.get()
                                            _roots.operands[-1].append(value_61)
                                            value_62 = (value_61._fields[5].get() if value_61._addressed & (1 << 5) else value_61._fields[5])
                                            value_63 = local_t2p_l9817_b0f1493fd9_30.get()
                                            _roots.operands[-1].append(value_63)
                                            if value_63 is None:
                                                raise PortableFault(1, None)
                                            value_64 = value_63.get()
                                            _roots.operands[-1].append(value_64)
                                            value_65 = (value_64._fields[4].get() if value_64._addressed & (1 << 4) else value_64._fields[4])
                                            value_66 = local_t2p_l9817_b0f1493fd9_30.get()
                                            _roots.operands[-1].append(value_66)
                                            if value_66 is None:
                                                raise PortableFault(1, None)
                                            value_67 = value_66.get()
                                            _roots.operands[-1].append(value_67)
                                            value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                                            value_69 = local_t2p_l9817_b0f1493fd9_30.get()
                                            _roots.operands[-1].append(value_69)
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            _roots.operands[-1].append(value_70)
                                            value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                                            value_72 = local_t2p_l9817_b0f1493fd9_30.get()
                                            _roots.operands[-1].append(value_72)
                                            if value_72 is None:
                                                raise PortableFault(1, None)
                                            value_73 = value_72.get()
                                            _roots.operands[-1].append(value_73)
                                            value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
                                            if value_74:
                                                value_75 = ""
                                            else:
                                                value_76 = local_t2p_l9811_72303f29ef_1.get()
                                                value_77 = value_76 + "."
                                                value_78 = local_t2p_l9817_b0f1493fd9_30.get()
                                                _roots.operands[-1].append(value_78)
                                                if value_78 is None:
                                                    raise PortableFault(1, None)
                                                value_79 = value_78.get()
                                                _roots.operands[-1].append(value_79)
                                                value_80 = (value_79._fields[1].get() if value_79._addressed & (1 << 1) else value_79._fields[1])
                                                value_81 = value_80 < 0.0
                                                if value_81:
                                                    value_83 = local_t2p_l9817_b0f1493fd9_30.get()
                                                    _roots.operands[-1].append(value_83)
                                                    if value_83 is None:
                                                        raise PortableFault(1, None)
                                                    value_84 = value_83.get()
                                                    _roots.operands[-1].append(value_84)
                                                    value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                                                    value_82 = value_85
                                                else:
                                                    value_86 = state.global_t2p_rt_node_performance_ts_definitions_9_dabc298c84.get()
                                                    _roots.operands[-1].append(value_86)
                                                    if value_86 is None:
                                                        raise PortableFault(1, None)
                                                    value_87 = value_86.get()
                                                    _roots.operands[-1].append(value_87)
                                                    value_88 = local_t2p_l9817_b0f1493fd9_30.get()
                                                    _roots.operands[-1].append(value_88)
                                                    if value_88 is None:
                                                        raise PortableFault(1, None)
                                                    value_89 = value_88.get()
                                                    _roots.operands[-1].append(value_89)
                                                    value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
                                                    value_91 = _roots.keep(value_90)
                                                    if math.isnan(value_91):
                                                        value_91 = 0
                                                    elif math.isinf(value_91):
                                                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                                    else:
                                                        value_91 = int(value_91)
                                                    value_92 = int(value_91) & ((1 << 64) - 1)
                                                    if value_92 < 0 or value_92 >= len(value_87.cells):
                                                        raise PortableFault(1, None)
                                                    value_93 = value_87.cells[value_92].get()
                                                    _roots.operands[-1].append(value_93)
                                                    if value_93 is None:
                                                        raise PortableFault(1, None)
                                                    value_94 = value_93.get()
                                                    _roots.operands[-1].append(value_94)
                                                    value_95 = (value_94._fields[2].get() if value_94._addressed & (1 << 2) else value_94._fields[2])
                                                    value_96 = "[" + value_95
                                                    value_97 = value_96 + "]"
                                                    value_82 = value_97
                                                value_98 = value_77 + value_82
                                                value_75 = value_98
                                            value_99 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_53, value_57, value_58, value_59, value_62, value_68, value_65, value_71, value_75))
                                            local_t2p_l9819_ee619ff95e_99 = _roots.bind(_Cell(value_99))
                                        value_101 = _roots.keep(local_t2p_l9819_ee619ff95e_99)
                                        value_102 = _roots.keep(value_101)
                                    local_t2p_l9820_0b1b4f9b31_102 = _roots.bind(_Cell(value_102))
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l9821_38939b8f45_103 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_105 = local_t2p_l9821_38939b8f45_103
                                                value_106 = local_t2p_l9813_a543bc2a9c_9.get()
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                value_108 = len(value_107.cells)
                                                value_109 = int(value_108) & ((1 << 64) - 1)
                                                value_110 = float(value_109)
                                                value_111 = value_105 < value_110
                                                value_112 = value_111
                                            finally:
                                                _roots.heap.poll()
                                            if not value_112:
                                                break
                                            try:
                                                def value_113():
                                                    nonlocal local_t2p_l9816_a8b48cd50d_15, local_t2p_l9821_38939b8f45_103
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l9813_a543bc2a9c_9.get()
                                                        _roots.operands[-1].append(value_114)
                                                        if value_114 is None:
                                                            raise PortableFault(1, None)
                                                        value_115 = value_114.get()
                                                        _roots.operands[-1].append(value_115)
                                                        value_116 = local_t2p_l9821_38939b8f45_103
                                                        value_117 = _roots.keep(value_116)
                                                        if math.isnan(value_117):
                                                            value_117 = 0
                                                        elif math.isinf(value_117):
                                                            value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                                                        else:
                                                            value_117 = int(value_117)
                                                        value_118 = int(value_117) & ((1 << 64) - 1)
                                                        if value_118 < 0 or value_118 >= len(value_115.cells):
                                                            raise PortableFault(1, None)
                                                        value_119 = value_115.cells[value_118].get()
                                                        _roots.operands[-1].append(value_119)
                                                        if value_119 is None:
                                                            raise PortableFault(1, None)
                                                        value_120 = value_119.get()
                                                        _roots.operands[-1].append(value_120)
                                                        value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                                                        _roots.operands[-1].append(value_121)
                                                        value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                                        _roots.operands[-1].append(value_122)
                                                        value_123 = _Cell(value_122)
                                                        _roots.operands[-1].append(value_123)
                                                        value_124 = local_t2p_l9818_6b23263a50_50.get()
                                                        _roots.operands[-1].append(value_124)
                                                        value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                                        _roots.operands[-1].append(value_125)
                                                        value_126 = _Cell(value_125)
                                                        _roots.operands[-1].append(value_126)
                                                        value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_123, value_126)
                                                        if value_127:
                                                            try:
                                                                value_128 = local_t2p_l9813_a543bc2a9c_9.get()
                                                                if value_128 is None:
                                                                    raise PortableFault(1, None)
                                                                value_129 = value_128.get()
                                                                value_130 = local_t2p_l9821_38939b8f45_103
                                                                value_131 = value_130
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
                                                                local_t2p_l9820_0b1b4f9b31_102.value = value_133
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.statement_context:
                                                                value_134 = local_t2p_l9820_0b1b4f9b31_102.get()
                                                                _roots.operands[-1].append(value_134)
                                                                if value_134 is None:
                                                                    raise PortableFault(1, None)
                                                                value_135 = value_134.get()
                                                                _roots.operands[-1].append(value_135)
                                                                value_136 = (value_135._fields[4].get() if value_135._addressed & (1 << 4) else value_135._fields[4])
                                                                value_137 = local_t2p_l9817_b0f1493fd9_30.get()
                                                                _roots.operands[-1].append(value_137)
                                                                if value_137 is None:
                                                                    raise PortableFault(1, None)
                                                                value_138 = value_137.get()
                                                                _roots.operands[-1].append(value_138)
                                                                value_139 = (value_138._fields[5].get() if value_138._addressed & (1 << 5) else value_138._fields[5])
                                                                value_140 = value_136 != value_139
                                                                if value_140:
                                                                    with _roots.heap.statement_context:
                                                                        value_141 = _Cell("t2p: Performance native descriptor kind changed")
                                                                        _roots.operands[-1].append(value_141)
                                                                        value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_141)
                                                                        _roots.operands[-1].append(value_142)
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(None)
                                                                else:
                                                                    pass
                                                            try:
                                                                value_143 = None
                                                                try:
                                                                    value_145 = local_t2p_l9820_0b1b4f9b31_102.get()
                                                                    if value_145 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_146 = value_145.get()
                                                                    value_144 = value_146
                                                                except PortableFault as value_147:
                                                                    value_143 = value_147
                                                                    value_144 = None
                                                                value_148 = local_t2p_l9817_b0f1493fd9_30.get()
                                                                if value_148 is None:
                                                                    raise PortableFault(1, None)
                                                                value_149 = value_148.get()
                                                                value_150 = (value_149._fields[4].get() if value_149._addressed & (1 << 4) else value_149._fields[4])
                                                                if value_143 is not None:
                                                                    raise value_143
                                                                value_144._cell(6).value = value_150
                                                            finally:
                                                                _roots.heap.poll()
                                                            try:
                                                                value_151 = None
                                                                try:
                                                                    value_153 = local_t2p_l9820_0b1b4f9b31_102.get()
                                                                    if value_153 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_154 = value_153.get()
                                                                    value_152 = value_154
                                                                except PortableFault as value_155:
                                                                    value_151 = value_155
                                                                    value_152 = None
                                                                value_156 = local_t2p_l9817_b0f1493fd9_30.get()
                                                                if value_156 is None:
                                                                    raise PortableFault(1, None)
                                                                value_157 = value_156.get()
                                                                value_158 = (value_157._fields[2].get() if value_157._addressed & (1 << 2) else value_157._fields[2])
                                                                if value_151 is not None:
                                                                    raise value_151
                                                                value_152._cell(5).value = value_158
                                                            finally:
                                                                _roots.heap.poll()
                                                            try:
                                                                value_159 = None
                                                                try:
                                                                    value_161 = local_t2p_l9820_0b1b4f9b31_102.get()
                                                                    if value_161 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_162 = value_161.get()
                                                                    value_160 = value_162
                                                                except PortableFault as value_163:
                                                                    value_159 = value_163
                                                                    value_160 = None
                                                                value_164 = local_t2p_l9817_b0f1493fd9_30.get()
                                                                if value_164 is None:
                                                                    raise PortableFault(1, None)
                                                                value_165 = value_164.get()
                                                                value_166 = (value_165._fields[3].get() if value_165._addressed & (1 << 3) else value_165._fields[3])
                                                                if value_159 is not None:
                                                                    raise value_159
                                                                value_160._cell(7).value = value_166
                                                            finally:
                                                                _roots.heap.poll()
                                                        else:
                                                            pass
                                                value_113()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_167():
                                                    nonlocal local_t2p_l9816_a8b48cd50d_15, local_t2p_l9821_38939b8f45_103
                                                    try:
                                                        value_168 = local_t2p_l9821_38939b8f45_103
                                                        value_169 = value_168 + 1.0
                                                        local_t2p_l9821_38939b8f45_103 = value_169
                                                    finally:
                                                        _roots.heap.poll()
                                                value_167()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_170 = local_t2p_l9815_d0d9ffd0ac_14.get()
                                    _roots.operands[-1].append(value_170)
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170.get()
                                    _roots.operands[-1].append(value_171)
                                    value_172 = local_t2p_l9820_0b1b4f9b31_102.get()
                                    _roots.operands[-1].append(value_172)
                                    value_173 = _roots.keep(value_171.capacity)
                                    try:
                                        value_171.cells.append(_Cell(value_172))
                                        value_174 = _roots.keep(len(value_171.cells))
                                        value_171.capacity = value_173 if value_174 <= value_173 else max(value_174, max(1, value_173 * 2))
                                        if value_171.capacity != value_173:
                                            value_171.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_175 = local_t2p_l9816_a8b48cd50d_15
                                value_176 = value_175 + 1.0
                                local_t2p_l9816_a8b48cd50d_15 = value_176
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_177 = local_t2p_l9810_a544ece10c_0.get()
                _roots.operands[-1].append(value_177)
                value_178 = _Cell(value_177)
                _roots.operands[-1].append(value_178)
                value_179 = local_t2p_l9815_d0d9ffd0ac_14.get()
                _roots.operands[-1].append(value_179)
                value_180 = _Cell(value_179)
                _roots.operands[-1].append(value_180)
                value_181 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_178, value_180)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_install_3263__4740e668b2 = False
def fn_t2p_rt_node_performance_ts_install_3263__4740e668b2(state) -> None:
    "Generated function: fn_t2p_rt_node_performance_ts_install_3263__4740e668b2"
    global _linked_fn_t2p_rt_node_performance_ts_install_3263__4740e668b2, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_995d1c9f08be, unit_a298ed1acb5f, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_performance_ts_install_3263__4740e668b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import performance_metadata_cc78531268 as unit_995d1c9f08be
        from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_performance_ts_install_3263__4740e668b2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_performance_ts_installed_163_dce61ab361.get()
                if value_1:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                state.global_t2p_rt_node_performance_ts_installed_163_dce61ab361.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_2 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsEventTargetClas_686e83b25f(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l9822_0a37367580_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = _roots.keep(None)
                try:
                    value_6 = state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe.get()
                    _roots.operands[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _roots.operands[-1].append(value_7)
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                value_9 = local_t2p_l9822_0a37367580_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("prototype")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                if value_4 is not None:
                    raise value_4
                value_5._cell(0).value = _storage._store_37f69ecb266d05(value_5._cell(0).value, value_13)
            with _roots.heap.statement_context:
                value_14 = _Cell("Performance")
                _roots.operands[-1].append(value_14)
                value_15 = unit_995d1c9f08be.fn_t2p_rt_performance_metadata_ts_performan_c7a4e4c81f(state, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l9823_ee7e238a2b_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9823_ee7e238a2b_15.get()
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l9823_ee7e238a2b_15.get()
                _roots.operands[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _roots.operands[-1].append(value_22)
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                def value_25():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_25()
                    return _Function(fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249, invoke, clone, state._function_code(fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249), (state, ))
                value_26 = _roots.keep(value_25())
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                def value_28():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_28()
                    return _Function(fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff, invoke, clone, state._function_code(fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff), (state, ))
                value_29 = _roots.keep(value_28())
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l9823_ee7e238a2b_15.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_20, value_24, value_27, value_30, value_34)
                _roots.operands[-1].append(value_35)
                state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.value, value_35)
            with _roots.heap.statement_context:
                value_36 = state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.get()
                _roots.operands[-1].append(value_36)
                value_37 = _storage._read_tag_37f69ecb266d05(value_36, _roots.operands[-1])
                value_38 = value_37 != 6
                if value_38:
                    with _roots.heap.statement_context:
                        value_39 = _Cell("t2p: Performance constructor needs its source callable")
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_39)
                        _roots.operands[-1].append(value_40)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_41 = None
                try:
                    value_43 = state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.get()
                    if value_43.tag != 6:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(0)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_42 = value_45
                except PortableFault as value_46:
                    value_41 = value_46
                    value_42 = None
                value_47 = local_t2p_l9822_0a37367580_2.get()
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                if value_41 is not None:
                    raise value_41
                value_42._cell(0).value = _storage._store_37f69ecb266d05(value_42._cell(0).value, value_48)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_49 = state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.get()
                _roots.operands[-1].append(value_49)
                if value_49.tag != 6:
                    raise PortableFault(1, None)
                value_50 = value_49._read(0)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell("prototype")
                _roots.operands[-1].append(value_52)
                value_53 = state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_54)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(False)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(False)
                _roots.operands[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_51, value_52, value_56, value_57, value_58, value_59)
            with _roots.heap.statement_context:
                value_61 = state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell("constructor")
                _roots.operands[-1].append(value_63)
                value_64 = state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.get()
                _roots.operands[-1].append(value_64)
                value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(False)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(True)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(True)
                _roots.operands[-1].append(value_69)
                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_62, value_63, value_66, value_67, value_68, value_69)
            with _roots.heap.statement_context:
                value_71 = state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe.get()
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell("now")
                _roots.operands[-1].append(value_73)
                value_74 = _Cell("Performance.prototype.now")
                _roots.operands[-1].append(value_74)
                def value_75():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_75()
                    return _Function(fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f, invoke, clone, state._function_code(fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f), (state, ))
                value_76 = _roots.keep(value_75())
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = fn_t2p_rt_node_performance_ts_method_2048___79f8136578(state, value_74, value_77)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(True)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(True)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(True)
                _roots.operands[-1].append(value_82)
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_72, value_73, value_79, value_80, value_81, value_82)
            with _roots.heap.statement_context:
                value_84 = state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe.get()
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = _Cell("timeOrigin")
                _roots.operands[-1].append(value_86)
                value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_86)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = _Cell("Performance.prototype.timeOrigin:get")
                _roots.operands[-1].append(value_89)
                def value_90():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_90()
                    return _Function(fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a, invoke, clone, state._function_code(fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a), (state, ))
                value_91 = _roots.keep(value_90())
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = fn_t2p_rt_node_performance_ts_method_2048___79f8136578(state, value_89, value_92)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(True)
                _roots.operands[-1].append(value_97)
                value_98 = unit_73e301235121.fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058(state, value_85, value_88, value_94, value_96, value_97)
            with _roots.heap.statement_context:
                value_99 = state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.get()
                _roots.operands[-1].append(value_99)
                if value_99.tag != 6:
                    raise PortableFault(1, None)
                value_100 = value_99._read(0)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell("Performance")
                _roots.operands[-1].append(value_102)
                value_103 = fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e(state, value_101, value_102)
            with _roots.heap.statement_context:
                value_104 = state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe.get()
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell("Performance.prototype")
                _roots.operands[-1].append(value_106)
                value_107 = fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e(state, value_105, value_106)
            with _roots.heap.statement_context:
                value_108 = state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe.get()
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(value_108)
                _roots.operands[-1].append(value_109)
                value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_109)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_111, value_113)
                _roots.operands[-1].append(value_114)
                local_t2p_l9824_dd6e7045ee_114 = _roots.bind(_Cell(value_114))
            with _roots.heap.statement_context:
                value_116 = local_t2p_l9824_dd6e7045ee_114.get()
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_117)
                _roots.operands[-1].append(value_118)
                state.global_t2p_rt_node_performance_ts_performanceVa_81c193ab81.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_performance_ts_performanceVa_81c193ab81.value, value_118)
            with _roots.heap.statement_context:
                value_119 = state.global_t2p_rt_node_performance_ts_performanceVa_81c193ab81.get()
                _roots.operands[-1].append(value_119)
                value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsEventTargetInit_1fe0670abc(state, value_121)
                _roots.operands[-1].append(value_122)
            with _roots.heap.statement_context:
                value_123 = local_t2p_l9824_dd6e7045ee_114.get()
                _roots.operands[-1].append(value_123)
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                value_125 = state.global_t2p_rt_node_performance_ts_brandKey_1426_649d0715a0.get()
                _roots.operands[-1].append(value_125)
                value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = _Cell(True)
                _roots.operands[-1].append(value_128)
                value_129 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_128)
                _roots.operands[-1].append(value_129)
                value_130 = _Cell(value_129)
                _roots.operands[-1].append(value_130)
                value_131 = _Cell(True)
                _roots.operands[-1].append(value_131)
                value_132 = _Cell(True)
                _roots.operands[-1].append(value_132)
                value_133 = _Cell(True)
                _roots.operands[-1].append(value_133)
                value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_124, value_127, value_130, value_131, value_132, value_133)
            with _roots.heap.statement_context:
                value_135 = local_t2p_l9824_dd6e7045ee_114.get()
                _roots.operands[-1].append(value_135)
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                value_137 = _Cell("Performance.instance")
                _roots.operands[-1].append(value_137)
                value_138 = fn_t2p_rt_node_performance_ts_inventory_230_be98bff24e(state, value_136, value_137)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_jsNodePerform_23d4c69986(state):
    "Generated function: fn_t2p_rt_node_performance_ts_jsNodePerform_23d4c69986"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_install_3263__4740e668b2(state)
            try:
                value_2 = state.global_t2p_rt_node_performance_ts_performanceVa_81c193ab81.get()
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_jsNodePerform_5df2982271(state):
    "Generated function: fn_t2p_rt_node_performance_ts_jsNodePerform_5df2982271"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_install_3263__4740e668b2(state)
            try:
                value_2 = state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.get()
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_static_fn_2b80b95763(state, local_t2p_l9825_c5e510cf1b_0, local_t2p_l9826_488f00e1a3_1, local_t2p_l9827_2e413aeb3d_2, local_t2p_l9828_42b72d4aff_3, local_t2p_l9829_bdd69b4d3d_4):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_static_fn_2b80b95763"
    with state._heap.frame(state, (local_t2p_l9825_c5e510cf1b_0, local_t2p_l9826_488f00e1a3_1, local_t2p_l9827_2e413aeb3d_2, local_t2p_l9828_42b72d4aff_3, local_t2p_l9829_bdd69b4d3d_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9825_c5e510cf1b_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9828_42b72d4aff_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9829_bdd69b4d3d_4.get()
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

_linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249 = False
def fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249(state, local_t2p_l9830_2e01977217_0, local_t2p_l9831_3f59564b2c_1):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249"
    global _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_670eca8249 = True
    with state._heap.frame(state, (local_t2p_l9830_2e01977217_0, local_t2p_l9831_3f59564b2c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Class constructor Performance cannot be invoked without 'new'")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff = False
def fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff(state, local_t2p_l9832_cc9003eb95_0, local_t2p_l9833_dd3cb19ec4_1):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff"
    global _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_b145b366ff = True
    with state._heap.frame(state, (local_t2p_l9832_cc9003eb95_0, local_t2p_l9833_dd3cb19ec4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("ERR_ILLEGAL_CONSTRUCTOR")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("Illegal constructor")
                _roots.operands[-1].append(value_6)
                value_7 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_4, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f = False
def fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f(state, local_t2p_l9834_db2195470b_0, local_t2p_l9835_ba3e21ac3a_1):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f"
    global _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f, unit_232313f05355, unit_302496467c1c
    if not _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_fe3c57124f = True
    with state._heap.frame(state, (local_t2p_l9834_db2195470b_0, local_t2p_l9835_ba3e21ac3a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9834_db2195470b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_node_performance_ts_brand_1656____54b260628b(state, value_5)
            with _roots.heap.statement_context:
                value_7 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a = False
def fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a(state, local_t2p_l9836_efc7701d6c_0, local_t2p_l9837_fbdfccd634_1):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a"
    global _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a, unit_232313f05355, unit_302496467c1c
    if not _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        _linked_fn_t2p_rt_node_performance_ts_t2p_static_fn_c0c1ee129a = True
    with state._heap.frame(state, (local_t2p_l9836_efc7701d6c_0, local_t2p_l9837_fbdfccd634_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9836_efc7701d6c_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_node_performance_ts_brand_1656____54b260628b(state, value_5)
            with _roots.heap.statement_context:
                value_7 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b(state)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_symbols_936___507d56391c(state):
    "Generated function: fn_t2p_rt_node_performance_ts_symbols_936___507d56391c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45839_2fcd45adf3_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45839_2fcd45adf3_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_definitions_9_fd760e41f3 = False
def fn_t2p_rt_node_performance_ts_definitions_9_fd760e41f3(state):
    "Generated function: fn_t2p_rt_node_performance_ts_definitions_9_fd760e41f3"
    global _linked_fn_t2p_rt_node_performance_ts_definitions_9_fd760e41f3, unit_995d1c9f08be
    if not _linked_fn_t2p_rt_node_performance_ts_definitions_9_fd760e41f3:
        from pcc_node_runtime.runtime.units.runtime_source import performance_metadata_cc78531268 as unit_995d1c9f08be
        _linked_fn_t2p_rt_node_performance_ts_definitions_9_fd760e41f3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_995d1c9f08be.fn_t2p_rt_performance_metadata_ts_performan_af43493c71(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_top_1002__183eafe754(state) -> None:
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_top_1002__183eafe754"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_t2p_top_1002__8a24f9d1c3(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_brandKey_1426_00d67eced1 = False
def fn_t2p_rt_node_performance_ts_brandKey_1426_00d67eced1(state):
    "Generated function: fn_t2p_rt_node_performance_ts_brandKey_1426_00d67eced1"
    global _linked_fn_t2p_rt_node_performance_ts_brandKey_1426_00d67eced1, unit_995d1c9f08be
    if not _linked_fn_t2p_rt_node_performance_ts_brandKey_1426_00d67eced1:
        from pcc_node_runtime.runtime.units.runtime_source import performance_metadata_cc78531268 as unit_995d1c9f08be
        _linked_fn_t2p_rt_node_performance_ts_brandKey_1426_00d67eced1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_performance_ts_symbols_936___217ded3aac.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = unit_995d1c9f08be.fn_t2p_rt_performance_metadata_ts_performan_f18201e613(state)
                value_4 = _roots.keep(value_3)
                if math.isnan(value_4):
                    value_4 = 0
                elif math.isinf(value_4):
                    value_4 = ((1 << 64) - 1) if value_4 > 0 else 0
                else:
                    value_4 = int(value_4)
                value_5 = int(value_4) & ((1 << 64) - 1)
                if value_5 < 0 or value_5 >= len(value_2.cells):
                    raise PortableFault(1, None)
                value_6 = value_2.cells[value_5].get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_prototype_147_0631335f23 = False
def fn_t2p_rt_node_performance_ts_prototype_147_0631335f23(state):
    "Generated function: fn_t2p_rt_node_performance_ts_prototype_147_0631335f23"
    global _linked_fn_t2p_rt_node_performance_ts_prototype_147_0631335f23, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_performance_ts_prototype_147_0631335f23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_performance_ts_prototype_147_0631335f23 = True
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
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_performance_ts_constructor_1_610a2c96de = False
def fn_t2p_rt_node_performance_ts_constructor_1_610a2c96de(state):
    "Generated function: fn_t2p_rt_node_performance_ts_constructor_1_610a2c96de"
    global _linked_fn_t2p_rt_node_performance_ts_constructor_1_610a2c96de, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_performance_ts_constructor_1_610a2c96de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_performance_ts_constructor_1_610a2c96de = True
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

_linked_fn_t2p_rt_node_performance_ts_performanceVa_7f9d051b94 = False
def fn_t2p_rt_node_performance_ts_performanceVa_7f9d051b94(state):
    "Generated function: fn_t2p_rt_node_performance_ts_performanceVa_7f9d051b94"
    global _linked_fn_t2p_rt_node_performance_ts_performanceVa_7f9d051b94, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_performance_ts_performanceVa_7f9d051b94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_performance_ts_performanceVa_7f9d051b94 = True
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

def fn_t2p_rt_node_performance_ts_installed_163_a47600df78(state) -> bool:
    "Generated function: fn_t2p_rt_node_performance_ts_installed_163_a47600df78"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_performance_ts_t2p_u7432705f_5b450a8b0c(state):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_u7432705f_5b450a8b0c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_symbols_936___507d56391c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_u7432705f_5a0d507b20(state):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_u7432705f_5a0d507b20"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_definitions_9_fd760e41f3(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_u7432705f_9da1496fef(state) -> None:
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_u7432705f_9da1496fef"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_t2p_top_1002__183eafe754(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_u7432705f_a12817711d(state):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_u7432705f_a12817711d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_brandKey_1426_00d67eced1(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_u7432705f_0b1c6fe107(state):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_u7432705f_0b1c6fe107"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_prototype_147_0631335f23(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_u7432705f_a6ad5b714f(state):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_u7432705f_a6ad5b714f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_constructor_1_610a2c96de(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_u7432705f_646a5c323d(state):
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_u7432705f_646a5c323d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_performanceVa_7f9d051b94(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_performance_ts_t2p_u7432705f_c113770704(state) -> bool:
    "Generated function: fn_t2p_rt_node_performance_ts_t2p_u7432705f_c113770704"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_performance_ts_installed_163_a47600df78(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
