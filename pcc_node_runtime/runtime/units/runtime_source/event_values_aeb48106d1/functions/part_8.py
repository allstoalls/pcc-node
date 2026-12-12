# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612 = False
def fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, local_t2p_l8767_38fd11a020_0, local_t2p_l8768_4805cb197e_1):
    "Generated function: fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612"
    global _linked_fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612, unit_0c013d66158f, unit_8bbb157562b1, unit_e755a5ba5b90
    if not _linked_fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_7 as unit_e755a5ba5b90
        _linked_fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612 = True
    with state._heap.frame(state, (local_t2p_l8767_38fd11a020_0, local_t2p_l8768_4805cb197e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8767_38fd11a020_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_1faf5d81a2(state, value_4)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8767_38fd11a020_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_bb6bf533cf(state, value_8)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l8767_38fd11a020_0.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_c351b4b6ee(state, value_12)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l8767_38fd11a020_0.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_9412479164(state, value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l8768_4805cb197e_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                def value_22(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_743_afc7c91a97(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = value_23.clone() if value_23 is not None else None
                        value_25 = _Cell(value_24)
                        return value_22(value_25)
                    return _Function(unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_743_afc7c91a97, invoke, clone, state._function_code(unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_743_afc7c91a97), (state, capture0,))
                value_26 = _roots.keep(value_22(value_21))
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_10, value_14, value_18, value_19, value_27)
                _roots.operands[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106(state, local_t2p_l8889_8d813e7197_0, local_t2p_l8890_6319db8229_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106, unit_85937ab24578, unit_8bbb157562b1, unit_8fb664fd1361, unit_9f1977b686e8
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_8 as unit_9f1977b686e8
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_182_b8662b0106 = True
    with state._heap.frame(state, (local_t2p_l8889_8d813e7197_0, local_t2p_l8890_6319db8229_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8889_8d813e7197_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8889_8d813e7197_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("cancelable")
                _roots.operands[-1].append(value_10)
                value_11 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_9f1977b686e8.fn_t2p_rt_node_events_ts_jsNodeEventPrevent_9e81df53d8(state, value_14)
            with _roots.heap.statement_context:
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb(state, local_t2p_l8909_ec032a2af1_0, local_t2p_l8910_176c488e7c_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb, unit_2850828febfe, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_203_d4022a95cb = True
    with state._heap.frame(state, (local_t2p_l8909_ec032a2af1_0, local_t2p_l8910_176c488e7c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8909_ec032a2af1_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_2850828febfe.fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac(state, local_t2p_l8911_9c675bc20a_0, local_t2p_l8912_2a58d3321d_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac, unit_2850828febfe, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_204_9514fc11ac = True
    with state._heap.frame(state, (local_t2p_l8911_9c675bc20a_0, local_t2p_l8912_2a58d3321d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8911_9c675bc20a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_2850828febfe.fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af(state, local_t2p_l8918_dd96bd43fa_0, local_t2p_l8919_3f4ba38eb8_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f16e77630568, unit_f27a6b9cd6f7, unit_f644a50f4ecd
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_d as unit_f644a50f4ecd
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_209_dc299c09af = True
    with state._heap.frame(state, (local_t2p_l8918_dd96bd43fa_0, local_t2p_l8919_3f4ba38eb8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8918_dd96bd43fa_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b(state)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, value_5, value_7)
                value_9 = _roots.keep(not (value_8))
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("ERR_INVALID_THIS")
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_11, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_15)
                        _roots.operands[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l8919_3f4ba38eb8_1.get()
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(len(value_18.cells))
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_21 == 0.0
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("MessageEvent.initMessageEvent: 1 argument required, but 0 found.")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_28, value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_32)
                _roots.operands[-1].append(value_33)
                local_t2p_l8920_3bfe4c911d_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_35 = [_Cell(item) for item in ("bubbles", "cancelable", "data", "origin", "lastEventId", "source", "ports",)]
                        value_36 = _Vector(value_35, 7)
                        local_t2p_l8921_9780b84d28_36 = _roots.bind(_Cell(value_36))
                    finally:
                        _roots.heap.poll()
                    value_38 = _roots.keep(local_t2p_l8921_9780b84d28_36)
                    value_39 = _roots.keep(value_38)
                local_t2p_l8922_7eba133253_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8923_0df9e52ff4_40 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_42 = local_t2p_l8923_0df9e52ff4_40
                            value_43 = local_t2p_l8922_7eba133253_39.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = len(value_44.cells)
                            value_46 = int(value_45) & ((1 << 64) - 1)
                            value_47 = float(value_46)
                            value_48 = value_42 < value_47
                            value_49 = value_48
                        finally:
                            _roots.heap.poll()
                        if not value_49:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_50 = local_t2p_l8920_3bfe4c911d_33.get()
                                _roots.operands[-1].append(value_50)
                                value_51 = _storage._read_tag_37f69ecb266d05(value_50, _roots.operands[-1])
                                value_52 = value_51 == 6
                                if value_52:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l8920_3bfe4c911d_33.get()
                                        _roots.operands[-1].append(value_53)
                                        if value_53.tag != 6:
                                            raise PortableFault(1, None)
                                        value_54 = value_53._read(0)
                                        _roots.operands[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _roots.operands[-1].append(value_55)
                                        value_56 = local_t2p_l8922_7eba133253_39.get()
                                        _roots.operands[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _roots.operands[-1].append(value_57)
                                        value_58 = local_t2p_l8923_0df9e52ff4_40
                                        value_59 = _roots.keep(value_58)
                                        if math.isnan(value_59):
                                            value_59 = 0
                                        elif math.isinf(value_59):
                                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                        else:
                                            value_59 = int(value_59)
                                        value_60 = int(value_59) & ((1 << 64) - 1)
                                        if value_60 < 0 or value_60 >= len(value_57.cells):
                                            raise PortableFault(1, None)
                                        value_61 = value_57.cells[value_60].get()
                                        value_62 = _Cell(value_61)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = local_t2p_l8919_3f4ba38eb8_1.get()
                                        _roots.operands[-1].append(value_63)
                                        value_64 = _Cell(value_63)
                                        _roots.operands[-1].append(value_64)
                                        value_65 = local_t2p_l8923_0df9e52ff4_40
                                        value_66 = value_65 + 1.0
                                        value_67 = _Cell(value_66)
                                        _roots.operands[-1].append(value_67)
                                        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_64, value_67)
                                        _roots.operands[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _roots.operands[-1].append(value_69)
                                        value_70 = _Cell(True)
                                        _roots.operands[-1].append(value_70)
                                        value_71 = _Cell(True)
                                        _roots.operands[-1].append(value_71)
                                        value_72 = _Cell(True)
                                        _roots.operands[-1].append(value_72)
                                        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_55, value_62, value_69, value_70, value_71, value_72)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_74 = local_t2p_l8923_0df9e52ff4_40
                                value_75 = value_74 + 1.0
                                local_t2p_l8923_0df9e52ff4_40 = value_75
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_76 = state.global_t2p_rt_event_values_ts_messageConstructo_f5be086b71.get()
                _roots.operands[-1].append(value_76)
                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_79 = local_t2p_l8919_3f4ba38eb8_1.get()
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(0.0)
                        _roots.operands[-1].append(value_81)
                        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_80, value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = local_t2p_l8920_3bfe4c911d_33.get()
                        _roots.operands[-1].append(value_84)
                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = _roots.keep(_Vector([value_83, value_86], 2))
                        local_t2p_l8924_92e45c30b9_87 = _roots.bind(_Cell(value_87))
                    value_89 = _roots.keep(local_t2p_l8924_92e45c30b9_87)
                    value_90 = _roots.keep(value_89)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_78, value_91)
                _roots.operands[-1].append(value_92)
                _roots.operands[0].append(value_92)
                return value_92
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
