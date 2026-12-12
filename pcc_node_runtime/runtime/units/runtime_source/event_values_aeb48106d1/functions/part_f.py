# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_t2p_top_2122____8cebcb8c16 = False
def fn_t2p_rt_event_values_ts_t2p_top_2122____8cebcb8c16(state) -> None:
    "Generated function: fn_t2p_rt_event_values_ts_t2p_top_2122____8cebcb8c16"
    global _linked_fn_t2p_rt_event_values_ts_t2p_top_2122____8cebcb8c16, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_t2p_top_2122____8cebcb8c16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_t2p_top_2122____8cebcb8c16 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8729_755e1fabb9_0 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_2 = local_t2p_l8729_755e1fabb9_0
                            value_3 = state.global_t2p_rt_event_values_ts_symbolDescription_50a08b2517.get()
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
                                    value_10 = state.global_t2p_rt_event_values_ts_symbolDescription_50a08b2517.get()
                                    if value_10 is None:
                                        raise PortableFault(1, None)
                                    value_11 = value_10.get()
                                    value_12 = local_t2p_l8729_755e1fabb9_0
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
                                    local_t2p_l8730_33cd55f557_15 = _roots.bind(_Cell(value_15))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_17)
                                    local_t2p_l8731_10b6729d1d_17 = _roots.bind(_Cell(value_17))
                                with _roots.heap.statement_context:
                                    value_19 = local_t2p_l8730_33cd55f557_15.get()
                                    _roots.operands[-1].append(value_19)
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    _roots.operands[-1].append(value_20)
                                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                    value_22 = value_21 == "well-known"
                                    if value_22:
                                        def value_23():
                                            nonlocal local_t2p_l8729_755e1fabb9_0
                                            with _roots.heap.statement_context:
                                                value_24 = local_t2p_l8730_33cd55f557_15.get()
                                                _roots.operands[-1].append(value_24)
                                                if value_24 is None:
                                                    raise PortableFault(1, None)
                                                value_25 = value_24.get()
                                                _roots.operands[-1].append(value_25)
                                                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                                                value_27 = _Cell(value_26)
                                                _roots.operands[-1].append(value_27)
                                                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_27)
                                                _roots.operands[-1].append(value_28)
                                                local_t2p_l8731_10b6729d1d_17.value = _storage._store_37f69ecb266d05(local_t2p_l8731_10b6729d1d_17.value, value_28)
                                        value_23()
                                    else:
                                        def value_29():
                                            nonlocal local_t2p_l8729_755e1fabb9_0
                                            with _roots.heap.statement_context:
                                                value_30 = local_t2p_l8730_33cd55f557_15.get()
                                                _roots.operands[-1].append(value_30)
                                                if value_30 is None:
                                                    raise PortableFault(1, None)
                                                value_31 = value_30.get()
                                                _roots.operands[-1].append(value_31)
                                                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                                                value_33 = value_32 == "registry"
                                                if value_33:
                                                    with _roots.heap.statement_context:
                                                        value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f(state)
                                                        _roots.operands[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _roots.operands[-1].append(value_35)
                                                        value_36 = _Cell("for")
                                                        _roots.operands[-1].append(value_36)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_37 = local_t2p_l8730_33cd55f557_15.get()
                                                                _roots.operands[-1].append(value_37)
                                                                if value_37 is None:
                                                                    raise PortableFault(1, None)
                                                                value_38 = value_37.get()
                                                                _roots.operands[-1].append(value_38)
                                                                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                                                                value_40 = _Cell(value_39)
                                                                _roots.operands[-1].append(value_40)
                                                                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_40)
                                                                _roots.operands[-1].append(value_41)
                                                                value_42 = _Cell(value_41)
                                                                _roots.operands[-1].append(value_42)
                                                                value_43 = _roots.keep(_Vector([value_42], 1))
                                                                local_t2p_l8732_40301847bc_43 = _roots.bind(_Cell(value_43))
                                                            value_45 = _roots.keep(local_t2p_l8732_40301847bc_43)
                                                            value_46 = _roots.keep(value_45)
                                                        value_47 = _Cell(value_46)
                                                        _roots.operands[-1].append(value_47)
                                                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_35, value_36, value_47)
                                                        _roots.operands[-1].append(value_48)
                                                        local_t2p_l8731_10b6729d1d_17.value = _storage._store_37f69ecb266d05(local_t2p_l8731_10b6729d1d_17.value, value_48)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f(state)
                                                        _roots.operands[-1].append(value_49)
                                                        value_50 = _Cell(value_49)
                                                        _roots.operands[-1].append(value_50)
                                                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _roots.operands[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _roots.operands[-1].append(value_52)
                                                        value_53 = local_t2p_l8730_33cd55f557_15.get()
                                                        _roots.operands[-1].append(value_53)
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        _roots.operands[-1].append(value_54)
                                                        value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                                        if value_55:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_57 = local_t2p_l8730_33cd55f557_15.get()
                                                                    _roots.operands[-1].append(value_57)
                                                                    if value_57 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_58 = value_57.get()
                                                                    _roots.operands[-1].append(value_58)
                                                                    value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                                                                    value_60 = _Cell(value_59)
                                                                    _roots.operands[-1].append(value_60)
                                                                    value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_60)
                                                                    _roots.operands[-1].append(value_61)
                                                                    value_62 = _Cell(value_61)
                                                                    _roots.operands[-1].append(value_62)
                                                                    value_63 = _roots.keep(_Vector([value_62], 1))
                                                                    local_t2p_l8733_5cd5a7f06f_63 = _roots.bind(_Cell(value_63))
                                                                value_65 = _roots.keep(local_t2p_l8733_5cd5a7f06f_63)
                                                                value_66 = _roots.keep(value_65)
                                                            value_56 = value_66
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_67 = _Vector([], 0)
                                                                    local_t2p_l8734_e1801fa09b_67 = _roots.bind(_Cell(value_67))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                value_69 = _roots.keep(local_t2p_l8734_e1801fa09b_67)
                                                                value_70 = _roots.keep(value_69)
                                                            value_56 = value_70
                                                        value_71 = _Cell(value_56)
                                                        _roots.operands[-1].append(value_71)
                                                        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_50, value_52, value_71)
                                                        _roots.operands[-1].append(value_72)
                                                        local_t2p_l8731_10b6729d1d_17.value = _storage._store_37f69ecb266d05(local_t2p_l8731_10b6729d1d_17.value, value_72)
                                        value_29()
                                with _roots.heap.statement_context:
                                    value_73 = state.global_t2p_rt_event_values_ts_symbolValues_2045_7111d644ce.get()
                                    _roots.operands[-1].append(value_73)
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _roots.operands[-1].append(value_74)
                                    value_75 = local_t2p_l8731_10b6729d1d_17.get()
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _roots.keep(value_74.capacity)
                                    try:
                                        value_74.cells.append(_Cell(value_76))
                                        value_78 = _roots.keep(len(value_74.cells))
                                        value_74.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                        if value_74.capacity != value_77:
                                            value_74.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_79 = local_t2p_l8729_755e1fabb9_0
                                value_80 = value_79 + 1.0
                                local_t2p_l8729_755e1fabb9_0 = value_80
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace = False
def fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, local_t2p_l8765_2f689e6d97_0, local_t2p_l8766_ec5aa64155_1):
    "Generated function: fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace"
    global _linked_fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace, unit_49f9072a3d15
    if not _linked_fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_3 as unit_49f9072a3d15
        _linked_fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace = True
    with state._heap.frame(state, (local_t2p_l8765_2f689e6d97_0, local_t2p_l8766_ec5aa64155_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8765_2f689e6d97_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l8766_ec5aa64155_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94 = False
def fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94(state, local_t2p_l8774_e28e3d427b_0, local_t2p_l8775_66d7bb3d53_1, local_t2p_l8776_10bc432c85_2, local_t2p_l8777_6511fa25d9_3, local_t2p_l8778_0c50f752ff_4, local_t2p_l8779_32f4ffaaa0_5):
    "Generated function: fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94"
    global _linked_fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94, unit_07e12fdfb670, unit_096e290c9461, unit_27fb40dbd33b, unit_51fda80c043a, unit_62e7f3cd3e6b, unit_73e301235121, unit_7b56a4c5dd84, unit_8bbb157562b1, unit_a98702188f29, unit_c5b759cbee62, unit_c5fed1039dd5, unit_d0d8ed127708, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_0 as unit_07e12fdfb670
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_6 as unit_096e290c9461
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1 import types as unit_27fb40dbd33b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_3 as unit_62e7f3cd3e6b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_1 as unit_7b56a4c5dd84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_b as unit_a98702188f29
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_c as unit_d0d8ed127708
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94 = True
    with state._heap.frame(state, (local_t2p_l8774_e28e3d427b_0, local_t2p_l8775_66d7bb3d53_1, local_t2p_l8776_10bc432c85_2, local_t2p_l8777_6511fa25d9_3, local_t2p_l8778_0c50f752ff_4, local_t2p_l8779_32f4ffaaa0_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8774_e28e3d427b_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 6
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = _Cell("t2p: Event construction needs its allocated receiver")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
                        _roots.operands[-1].append(value_11)
                    with _roots.heap.statement_context:
                        value_12 = unit_096e290c9461.fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63(state)
                        _roots.operands[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l8774_e28e3d427b_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l8775_66d7bb3d53_1.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l8777_6511fa25d9_3.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49(state, value_15, value_17, value_19, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l8780_cd74f7e78a_22 = _roots.bind(_Cell(value_22))
            try:
                value_24 = None
                try:
                    value_26 = local_t2p_l8780_cd74f7e78a_22.get()
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    value_25 = value_27
                except PortableFault as value_28:
                    value_24 = value_28
                    value_25 = None
                value_29 = local_t2p_l8776_10bc432c85_2.get()
                if value_24 is not None:
                    raise value_24
                value_25._cell(11).value = value_29
            finally:
                _roots.heap.poll()
            try:
                value_30 = None
                try:
                    value_32 = local_t2p_l8780_cd74f7e78a_22.get()
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_31 = value_33
                except PortableFault as value_34:
                    value_30 = value_34
                    value_31 = None
                value_35 = local_t2p_l8778_0c50f752ff_4.get()
                if value_30 is not None:
                    raise value_30
                value_31._cell(12).value = value_35
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l8779_32f4ffaaa0_5.get()
                        value_37 = local_t2p_l8780_cd74f7e78a_22.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_39)
                        with _roots.heap.scope_context:
                            try:
                                value_40 = _Vector([], 0)
                                local_t2p_l8781_4763d9eb55_40 = _roots.bind(_Cell(value_40))
                            finally:
                                _roots.heap.poll()
                            value_42 = _roots.keep(local_t2p_l8781_4763d9eb55_40)
                            value_43 = _roots.keep(value_42)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _roots.keep(unit_27fb40dbd33b.Type_t2p_rt_event_values_ts_EventView_1443____937bed34fb(value_36, value_37, value_38, "", "", value_39, value_45, False))
                        local_t2p_l8782_4caa2b869c_46 = _roots.bind(_Cell(value_46))
                    value_48 = _roots.keep(local_t2p_l8782_4caa2b869c_46)
                    value_49 = _roots.keep(value_48)
                local_t2p_l8783_4d73cd5608_49 = _roots.bind(_Cell(value_49))
            with _roots.heap.statement_context:
                value_51 = state.global_t2p_rt_event_values_ts_views_1988____b23d2a1022.get()
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l8774_e28e3d427b_0.get()
                _roots.operands[-1].append(value_52)
                if value_52.tag != 6:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l8783_4d73cd5608_49.get()
                _roots.operands[-1].append(value_54)
                if not isinstance(value_51, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_51.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
                value_51.set_entry(value_53, value_54)
            with _roots.heap.statement_context:
                value_55 = local_t2p_l8780_cd74f7e78a_22.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = state.global_t2p_rt_event_values_ts_slots_2808____6ddfb193dd.get()
                _roots.operands[-1].append(value_57)
                value_58 = _storage._copy_a23f0f416c0c47(value_57, False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_d0d8ed127708.fn_t2p_rt_node_events_ts_jsNodeEventBind_37_ee016e5aca(state, value_56, value_59)
            with _roots.heap.statement_context:
                value_61 = local_t2p_l8780_cd74f7e78a_22.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l8775_66d7bb3d53_1.get()
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_7b56a4c5dd84.fn_t2p_rt_node_events_ts_jsNodeEventAssignT_dace901997(state, value_62, value_64)
            with _roots.heap.statement_context:
                value_66 = local_t2p_l8780_cd74f7e78a_22.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_62e7f3cd3e6b.fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d(state, value_67, value_69)
            with _roots.heap.statement_context:
                value_71 = local_t2p_l8780_cd74f7e78a_22.get()
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(False)
                _roots.operands[-1].append(value_73)
                value_74 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943(state, value_72, value_73)
            with _roots.heap.statement_context:
                value_75 = local_t2p_l8780_cd74f7e78a_22.get()
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(False)
                _roots.operands[-1].append(value_77)
                value_78 = unit_07e12fdfb670.fn_t2p_rt_node_events_ts_jsNodeEventSetPass_93fb50f1ad(state, value_76, value_77)
            try:
                value_79 = local_t2p_l8783_4d73cd5608_49.get()
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d(state, local_t2p_l8867_e594c8c68a_0, local_t2p_l8868_d5b9300f43_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d, unit_232313f05355, unit_2850828febfe, unit_8fb664fd1361, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_159_6ce2a39e1d = True
    with state._heap.frame(state, (local_t2p_l8867_e594c8c68a_0, local_t2p_l8868_d5b9300f43_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8867_e594c8c68a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8867_e594c8c68a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("dispatching")
                _roots.operands[-1].append(value_10)
                value_11 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_9, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_14)
                if value_15:
                    value_16 = 2.0
                else:
                    value_16 = 0.0
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b(state, local_t2p_l8905_5afab71789_0, local_t2p_l8906_7e79684c93_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b, unit_2850828febfe, unit_49f9072a3d15, unit_ea26b4595e7f, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_3 as unit_49f9072a3d15
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_4 as unit_ea26b4595e7f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_198_3925f1b29b = True
    with state._heap.frame(state, (local_t2p_l8905_5afab71789_0, local_t2p_l8906_7e79684c93_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8905_5afab71789_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_isEvent_4587____8094834632(state, value_5)
                value_7 = _roots.keep(not (value_6))
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l8905_5afab71789_0.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                    _roots.operands[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell("detail")
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_11, value_14)
                    _roots.operands[-1].append(value_15)
                    value_16 = value_15.tag
                    value_17 = value_16 == 0
                    value_8 = value_17
                if value_8:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("CustomEvent")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_invalidThis_4428__7710f9a617(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8905_5afab71789_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("detail")
                _roots.operands[-1].append(value_23)
                value_24 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                _roots.operands[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_customConstructor_8f59795ea0 = False
def fn_t2p_rt_event_values_ts_customConstructor_8f59795ea0(state):
    "Generated function: fn_t2p_rt_event_values_ts_customConstructor_8f59795ea0"
    global _linked_fn_t2p_rt_event_values_ts_customConstructor_8f59795ea0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_event_values_ts_customConstructor_8f59795ea0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_event_values_ts_customConstructor_8f59795ea0 = True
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

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_b01cc29376 = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_b01cc29376(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_b01cc29376"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_b01cc29376, unit_2850828febfe
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_b01cc29376:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_b01cc29376 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_2850828febfe.fn_t2p_rt_event_values_ts_symbolValues_2045_b348034dd3(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
