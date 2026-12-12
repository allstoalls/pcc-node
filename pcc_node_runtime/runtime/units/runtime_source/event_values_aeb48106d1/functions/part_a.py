# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7 = False
def fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7(state, local_t2p_l8828_4748688e46_0, local_t2p_l8829_5b4c00d21c_1, local_t2p_l8830_85adc675e0_2, local_t2p_l8831_6fa6073f22_3):
    "Generated function: fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7"
    global _linked_fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7, unit_97bdf51e12f3
    if not _linked_fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_e as unit_97bdf51e12f3
        _linked_fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7 = True
    with state._heap.frame(state, (local_t2p_l8828_4748688e46_0, local_t2p_l8829_5b4c00d21c_1, local_t2p_l8830_85adc675e0_2, local_t2p_l8831_6fa6073f22_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8828_4748688e46_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8829_5b4c00d21c_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l8830_85adc675e0_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l8831_6fa6073f22_3.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_97bdf51e12f3.fn_t2p_rt_event_values_ts_constructor_13310_027b82122b(state, value_6, value_8, value_11, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_jsCustomEventClas_49fae9fdb8 = False
def fn_t2p_rt_event_values_ts_jsCustomEventClas_49fae9fdb8(state):
    "Generated function: fn_t2p_rt_event_values_ts_jsCustomEventClas_49fae9fdb8"
    global _linked_fn_t2p_rt_event_values_ts_jsCustomEventClas_49fae9fdb8, unit_3a9701d466b8, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_jsCustomEventClas_49fae9fdb8:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_jsCustomEventClas_49fae9fdb8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_install_14615____044c96d7c4(state)
            try:
                value_2 = state.global_t2p_rt_event_values_ts_customConstructor_979d825701.get()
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

_linked_fn_t2p_rt_event_values_ts_jsPortMessageEven_1c02692e7c = False
def fn_t2p_rt_event_values_ts_jsPortMessageEven_1c02692e7c(state, local_t2p_l8835_9a805c0415_0, local_t2p_l8836_6ceb0b16cc_1):
    "Generated function: fn_t2p_rt_event_values_ts_jsPortMessageEven_1c02692e7c"
    global _linked_fn_t2p_rt_event_values_ts_jsPortMessageEven_1c02692e7c, unit_5beee6dedeb2, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_event_values_ts_jsPortMessageEven_1c02692e7c:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_9 as unit_5beee6dedeb2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_event_values_ts_jsPortMessageEven_1c02692e7c = True
    with state._heap.frame(state, (local_t2p_l8835_9a805c0415_0, local_t2p_l8836_6ceb0b16cc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8835_9a805c0415_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8836_6ceb0b16cc_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_5beee6dedeb2.fn_t2p_rt_event_values_ts_jsPortMessageEven_430074456a(state, value_5, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e(state, local_t2p_l8893_68314537d8_0, local_t2p_l8894_25190d01f6_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e, unit_2850828febfe, unit_8bbb157562b1, unit_8fb664fd1361, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5b759cbee62, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_187_2ad18d6a1e = True
    with state._heap.frame(state, (local_t2p_l8893_68314537d8_0, local_t2p_l8894_25190d01f6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8893_68314537d8_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8893_68314537d8_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("stopPropagation")
                _roots.operands[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l8895_e4c728bab7_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l8895_e4c728bab7_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_15)
                value_17 = _roots.keep(not (value_16))
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("this.stopPropagation is not a function")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8895_e4c728bab7_11.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l8893_68314537d8_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = _Vector([], 0)
                        local_t2p_l8896_aa2cf224a9_26 = _roots.bind(_Cell(value_26))
                    finally:
                        _roots.heap.poll()
                    value_28 = _roots.keep(local_t2p_l8896_aa2cf224a9_26)
                    value_29 = _roots.keep(value_28)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_22, value_25, value_30)
                _roots.operands[-1].append(value_31)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8893_68314537d8_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell("immediate")
                _roots.operands[-1].append(value_35)
                value_36 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(True)
                _roots.operands[-1].append(value_38)
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_34, value_37, value_40)
            with _roots.heap.statement_context:
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
