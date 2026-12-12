# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventBind_37_ee016e5aca = False
def fn_t2p_rt_node_events_ts_jsNodeEventBind_37_ee016e5aca(state, local_t2p_l8251_fb3e2222eb_0, local_t2p_l8252_209457fb13_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventBind_37_ee016e5aca"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventBind_37_ee016e5aca, unit_d6ad5c721262
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventBind_37_ee016e5aca:
        from pcc_node_runtime.runtime.units.runtime_source import node_events_7ce8bac5f3 as unit_d6ad5c721262
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventBind_37_ee016e5aca = True
    with state._heap.frame(state, (local_t2p_l8251_fb3e2222eb_0, local_t2p_l8252_209457fb13_1,)) as _roots:
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l8251_fb3e2222eb_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l8252_209457fb13_1.get()
                value_9 = _storage._copy_a23f0f416c0c47(value_8, False)
                if value_3 is not None:
                    raise value_3
                value_4._cell(0).value = _storage._store_a23f0f416c0c47(value_4._cell(0).value, value_9)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8252_209457fb13_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_a23f0f416c0c47(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 1
                if value_13:
                    try:
                        value_14 = local_t2p_l8252_209457fb13_1.get()
                        if value_14.tag != 1:
                            raise PortableFault(1, None)
                        value_15 = value_14.cells[3].get()
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        state.global_t2p_rt_node_events_ts_nativePassiveKey_9_d1a60dd720.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_events_ts_nativePassiveKey_9_d1a60dd720.value, value_16)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_observe_16196____5205860dd7 = False
def fn_t2p_rt_node_events_ts_observe_16196____5205860dd7(state, local_t2p_l8413_eeb4051d53_0, local_t2p_l8414_ff7da76ed6_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_observe_16196____5205860dd7"
    global _linked_fn_t2p_rt_node_events_ts_observe_16196____5205860dd7, unit_54533631612d, unit_8bbb157562b1, unit_978244ecfe9e, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_events_ts_observe_16196____5205860dd7:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_events_ts_observe_16196____5205860dd7 = True
    with state._heap.frame(state, (local_t2p_l8413_eeb4051d53_0, local_t2p_l8414_ff7da76ed6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8414_ff7da76ed6_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l8414_ff7da76ed6_1.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8414_ff7da76ed6_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("then")
                _roots.operands[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l8415_599d698bf6_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8415_599d698bf6_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_18)
                value_20 = _roots.keep(not (value_19))
                if value_20:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = _Cell("")
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(1.0)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l8413_eeb4051d53_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                def value_25(capture0):
                    def invoke(argument1, argument2):
                        return unit_54533631612d.fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        return value_25(value_27)
                    return _Function(unit_54533631612d.fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2, invoke, clone, state._function_code(unit_54533631612d.fn_t2p_rt_node_events_ts_t2p_static_fn_1643_ab3aea59d2), (state, capture0,))
                value_28 = _roots.keep(value_25(value_24))
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_21, value_22, value_29)
                _roots.operands[-1].append(value_30)
                local_t2p_l8416_28d7dee055_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8415_599d698bf6_14.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l8414_ff7da76ed6_1.get()
                _roots.operands[-1].append(value_35)
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l8416_28d7dee055_30.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _roots.keep(_Vector([value_39, value_42], 2))
                        local_t2p_l8417_9c81fbfc3e_43 = _roots.bind(_Cell(value_43))
                    value_45 = _roots.keep(local_t2p_l8417_9c81fbfc3e_43)
                    value_46 = _roots.keep(value_45)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_34, value_37, value_47)
                _roots.operands[-1].append(value_48)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6 = False
def fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6(state, local_t2p_l8462_3905701545_0, local_t2p_l8463_f0ba8cf4a7_1, local_t2p_l8464_9a1400bfe6_2, local_t2p_l8465_9d304a61db_3, local_t2p_l8466_29581f528f_4, local_t2p_l8467_49f9b9d822_5, local_t2p_l8468_efab922d5f_6, local_t2p_l8469_91dca0e2dd_7) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6"
    global _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6, unit_a98702188f29, unit_e17f2f9c3af6
    if not _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_b as unit_a98702188f29
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_9016_010ed812c6 = True
    with state._heap.frame(state, (local_t2p_l8462_3905701545_0, local_t2p_l8463_f0ba8cf4a7_1, local_t2p_l8464_9a1400bfe6_2, local_t2p_l8465_9d304a61db_3, local_t2p_l8466_29581f528f_4, local_t2p_l8467_49f9b9d822_5, local_t2p_l8468_efab922d5f_6, local_t2p_l8469_91dca0e2dd_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l8462_3905701545_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                value_12 = value_11 > 0.0
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l8463_f0ba8cf4a7_1.get()
                    value_15 = local_t2p_l8462_3905701545_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                    value_18 = value_14 > value_17
                    value_13 = value_18
                value_19 = value_13
                if value_13:
                    value_20 = local_t2p_l8462_3905701545_0.get()
                    _roots.operands[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = (value_21._fields[4].get() if value_21._addressed & (1 << 4) else value_21._fields[4])
                    value_23 = _roots.keep(not (value_22))
                    value_19 = value_23
                if value_19:
                    try:
                        value_24 = None
                        try:
                            value_26 = local_t2p_l8462_3905701545_0.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_25 = value_27
                        except PortableFault as value_28:
                            value_24 = value_28
                            value_25 = None
                        if value_24 is not None:
                            raise value_24
                        value_25._cell(4).value = True
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l8462_3905701545_0.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l8463_f0ba8cf4a7_1.get()
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l8464_9a1400bfe6_2.get()
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        def value_35(capture0, capture1, capture2):
                            def invoke():
                                return unit_a98702188f29.fn_t2p_rt_node_events_ts_t2p_static_fn_9272_e31f50ac60(state, capture0, capture1, capture2)
                            def clone():
                                value_36 = capture0.get()
                                value_37 = _Cell(value_36)
                                value_38 = capture1.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture2.get()
                                value_41 = _Cell(value_40)
                                return value_35(value_37, value_39, value_41)
                            return _Function(unit_a98702188f29.fn_t2p_rt_node_events_ts_t2p_static_fn_9272_e31f50ac60, invoke, clone, state._function_code(unit_a98702188f29.fn_t2p_rt_node_events_ts_t2p_static_fn_9272_e31f50ac60), (state, capture0, capture1, capture2,))
                        value_42 = _roots.keep(value_35(value_30, value_32, value_34))
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeNextTick_374__1ec5ad7294(state, value_43)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b = False
def fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b(state, local_t2p_l8479_6e6445ce55_0, local_t2p_l8480_233b54863c_1, local_t2p_l8481_887e8b869a_2):
    "Generated function: fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b"
    global _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b = True
    with state._heap.frame(state, (local_t2p_l8479_6e6445ce55_0, local_t2p_l8480_233b54863c_1, local_t2p_l8481_887e8b869a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8479_6e6445ce55_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _roots.keep(_Vector([value_12], 1))
                        local_t2p_l8482_11a6c53a9d_13 = _roots.bind(_Cell(value_13))
                    value_15 = _roots.keep(local_t2p_l8482_11a6c53a9d_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_8, value_10, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value
