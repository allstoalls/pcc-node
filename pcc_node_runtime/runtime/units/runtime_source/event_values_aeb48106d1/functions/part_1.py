# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_view_3793____20722783d2 = False
def fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, local_t2p_l8739_fe1b6ceafc_0, local_t2p_l8740_a9349cbb85_1):
    "Generated function: fn_t2p_rt_event_values_ts_view_3793____20722783d2"
    global _linked_fn_t2p_rt_event_values_ts_view_3793____20722783d2, unit_096e290c9461, unit_ac2a4879f67a, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_view_3793____20722783d2:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_6 as unit_096e290c9461
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_view_3793____20722783d2 = True
    with state._heap.frame(state, (local_t2p_l8739_fe1b6ceafc_0, local_t2p_l8740_a9349cbb85_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8739_fe1b6ceafc_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                value_6 = value_5
                if value_5:
                    value_7 = state.global_t2p_rt_event_values_ts_views_1988____b23d2a1022.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = local_t2p_l8739_fe1b6ceafc_0.get()
                    _roots.operands[-1].append(value_8)
                    if value_8.tag != 6:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _roots.operands[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_6 = value_10
                if value_6:
                    with _roots.heap.statement_context:
                        value_11 = state.global_t2p_rt_event_values_ts_views_1988____b23d2a1022.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l8739_fe1b6ceafc_0.get()
                        _roots.operands[-1].append(value_12)
                        if value_12.tag != 6:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        _roots.operands[-1].append(value_13)
                        value_14 = state.global_t2p_rt_event_values_ts_emptyView_3763____a84a109566.get()
                        _roots.operands[-1].append(value_14)
                        if not isinstance(value_11, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_11.check(state._heap, value_13, 1, "t2p: invalid weak-table handle")
                        value_15 = _roots.keep(value_11.entries.get(id(value_13)))
                        if value_15 is None:
                            value_16 = value_14
                        else:
                            value_16 = value_15[1]
                        value_17 = _roots.keep(value_16)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8740_a9349cbb85_1.get()
                value_19 = "Cannot read private member #" + value_18
                value_20 = value_19 + " from an object whose class did not declare it"
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_21)
                _roots.operands[-1].append(value_22)
            with _roots.heap.statement_context:
                value_23 = unit_096e290c9461.fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63(state)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491(state, local_t2p_l8875_dd158a3dc7_0, local_t2p_l8876_9726f81576_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491, unit_8fb664fd1361, unit_a98702188f29, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_b as unit_a98702188f29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_167_cc9c71f491 = True
    with state._heap.frame(state, (local_t2p_l8875_dd158a3dc7_0, local_t2p_l8876_9726f81576_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8875_dd158a3dc7_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8875_dd158a3dc7_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("cancelable")
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventDefault_5fb903ac2f(state, value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b(state, local_t2p_l8897_8c075ef31e_0, local_t2p_l8898_33f18257d8_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b, unit_2850828febfe, unit_8fb664fd1361, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_190_2aed64c65b = True
    with state._heap.frame(state, (local_t2p_l8897_8c075ef31e_0, local_t2p_l8898_33f18257d8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8897_8c075ef31e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8897_8c075ef31e_0.get()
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
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_17 = local_t2p_l8897_8c075ef31e_0.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell("target")
                            _roots.operands[-1].append(value_20)
                            value_21 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _roots.keep(_Vector([value_24], 1))
                            local_t2p_l8899_de41aaf2aa_25 = _roots.bind(_Cell(value_25))
                        value_27 = _roots.keep(local_t2p_l8899_de41aaf2aa_25)
                        value_28 = _roots.keep(value_27)
                    value_16 = value_28
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_29 = _Vector([], 0)
                            local_t2p_l8900_94be0b969d_29 = _roots.bind(_Cell(value_29))
                        finally:
                            _roots.heap.poll()
                        value_31 = _roots.keep(local_t2p_l8900_94be0b969d_29)
                        value_32 = _roots.keep(value_31)
                    value_16 = value_32
                value_33 = _Cell(value_16)
                _roots.operands[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_33)
                _roots.operands[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_symbolDescription_c78f764ec7 = False
def fn_t2p_rt_event_values_ts_symbolDescription_c78f764ec7(state):
    "Generated function: fn_t2p_rt_event_values_ts_symbolDescription_c78f764ec7"
    global _linked_fn_t2p_rt_event_values_ts_symbolDescription_c78f764ec7, unit_0c013d66158f
    if not _linked_fn_t2p_rt_event_values_ts_symbolDescription_c78f764ec7:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        _linked_fn_t2p_rt_event_values_ts_symbolDescription_c78f764ec7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeSymb_bfb2a22038(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_slots_2808___init_aafcc21c55 = False
def fn_t2p_rt_event_values_ts_slots_2808___init_aafcc21c55(state):
    "Generated function: fn_t2p_rt_event_values_ts_slots_2808___init_aafcc21c55"
    global _linked_fn_t2p_rt_event_values_ts_slots_2808___init_aafcc21c55, unit_2850828febfe, unit_49c1a88cceb2
    if not _linked_fn_t2p_rt_event_values_ts_slots_2808___init_aafcc21c55:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3 import types as unit_49c1a88cceb2
        _linked_fn_t2p_rt_event_values_ts_slots_2808___init_aafcc21c55 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("type")
                _roots.operands[-1].append(value_1)
                value_2 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_1)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("target")
                _roots.operands[-1].append(value_4)
                value_5 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("dispatching")
                _roots.operands[-1].append(value_7)
                value_8 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("passive")
                _roots.operands[-1].append(value_10)
                value_11 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("immediate")
                _roots.operands[-1].append(value_13)
                value_14 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_JsNodeEventSlots_6_1c13b583f4(1, [value_3, value_6, value_9, value_12, value_15])
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_eventPrototype_30_2b104fce07 = False
def fn_t2p_rt_event_values_ts_eventPrototype_30_2b104fce07(state):
    "Generated function: fn_t2p_rt_event_values_ts_eventPrototype_30_2b104fce07"
    global _linked_fn_t2p_rt_event_values_ts_eventPrototype_30_2b104fce07, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_values_ts_eventPrototype_30_2b104fce07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_values_ts_eventPrototype_30_2b104fce07 = True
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

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_6d886ba412 = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_6d886ba412(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_6d886ba412"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_6d886ba412, unit_49f9072a3d15
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_6d886ba412:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_3 as unit_49f9072a3d15
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_6d886ba412 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_views_1988___init_f00cd6457f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_dae92ed17f = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_dae92ed17f(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_dae92ed17f"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_dae92ed17f, unit_8fb664fd1361
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_dae92ed17f:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_dae92ed17f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_messageConstructo_33801cb29c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
