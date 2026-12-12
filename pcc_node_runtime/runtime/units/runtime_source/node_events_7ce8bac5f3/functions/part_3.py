# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventType_46_c687a2bda0 = False
def fn_t2p_rt_node_events_ts_jsNodeEventType_46_c687a2bda0(state, local_t2p_l8259_4ae1ce8a02_0):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventType_46_c687a2bda0"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventType_46_c687a2bda0, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventType_46_c687a2bda0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventType_46_c687a2bda0 = True
    with state._heap.frame(state, (local_t2p_l8259_4ae1ce8a02_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l8259_4ae1ce8a02_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _storage._copy_a23f0f416c0c47(value_4, False)
                local_t2p_l8260_3546d7764b_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8260_3546d7764b_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_a23f0f416c0c47(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 1
                if value_10:
                    value_12 = local_t2p_l8259_4ae1ce8a02_0.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = local_t2p_l8260_3546d7764b_5.get()
                    _roots.operands[-1].append(value_17)
                    if value_17.tag != 1:
                        raise PortableFault(1, None)
                    value_18 = value_17.cells[0].get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_16, value_20)
                    _roots.operands[-1].append(value_21)
                    value_11 = value_21
                else:
                    value_22 = local_t2p_l8259_4ae1ce8a02_0.get()
                    _roots.operands[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_25)
                    _roots.operands[-1].append(value_26)
                    value_11 = value_26
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d = False
def fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d(state, local_t2p_l8266_5d4c442cca_0, local_t2p_l8267_d9af2c76d2_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d, unit_c5b759cbee62
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d = True
    with state._heap.frame(state, (local_t2p_l8266_5d4c442cca_0, local_t2p_l8267_d9af2c76d2_1,)) as _roots:
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l8266_5d4c442cca_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l8267_d9af2c76d2_1.get()
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                if value_3 is not None:
                    raise value_3
                value_4._cell(4).value = _storage._store_37f69ecb266d05(value_4._cell(4).value, value_9)
            finally:
                _roots.heap.poll()
            try:
                value_10 = local_t2p_l8266_5d4c442cca_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_a23f0f416c0c47(value_12, False)
                local_t2p_l8268_0d1281f83c_13 = _roots.bind(_Cell(value_13))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_15 = local_t2p_l8268_0d1281f83c_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_a23f0f416c0c47(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = value_16.tag
                value_18 = value_17 == 1
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l8266_5d4c442cca_0.get()
                        _roots.operands[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l8268_0d1281f83c_13.get()
                        _roots.operands[-1].append(value_24)
                        if value_24.tag != 1:
                            raise PortableFault(1, None)
                        value_25 = value_24.cells[1].get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l8267_d9af2c76d2_1.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_23, value_27, value_30)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_listenerNode_9877__18bfbc95b0 = False
def fn_t2p_rt_node_events_ts_listenerNode_9877__18bfbc95b0(state, local_t2p_l8326_1529c95046_0, local_t2p_l8327_84fa82a2d8_1, local_t2p_l8328_0b72a07637_2, local_t2p_l8329_6a42d18859_3, local_t2p_l8330_5ce7d66966_4, local_t2p_l8331_145f498106_5):
    "Generated function: fn_t2p_rt_node_events_ts_listenerNode_9877__18bfbc95b0"
    global _linked_fn_t2p_rt_node_events_ts_listenerNode_9877__18bfbc95b0, unit_49c1a88cceb2
    if not _linked_fn_t2p_rt_node_events_ts_listenerNode_9877__18bfbc95b0:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3 import types as unit_49c1a88cceb2
        _linked_fn_t2p_rt_node_events_ts_listenerNode_9877__18bfbc95b0 = True
    with state._heap.frame(state, (local_t2p_l8326_1529c95046_0, local_t2p_l8327_84fa82a2d8_1, local_t2p_l8328_0b72a07637_2, local_t2p_l8329_6a42d18859_3, local_t2p_l8330_5ce7d66966_4, local_t2p_l8331_145f498106_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_7 = unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_Link_1247____af1c3d8b34._empty_0
                        value_8 = unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_Link_1247____af1c3d8b34._empty_0
                        value_9 = local_t2p_l8326_1529c95046_0.get()
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        value_11 = local_t2p_l8327_84fa82a2d8_1.get()
                        value_12 = local_t2p_l8328_0b72a07637_2.get()
                        value_13 = local_t2p_l8329_6a42d18859_3.get()
                        value_14 = local_t2p_l8330_5ce7d66966_4.get()
                        value_15 = local_t2p_l8331_145f498106_5.get()
                        value_16 = unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_Listener_1343____07f6311641(value_7, value_8, value_10, False, value_11, value_12, value_13, value_14, value_15)
                        local_t2p_l8332_f69c03bba3_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    value_18 = _roots.keep(local_t2p_l8332_f69c03bba3_16)
                    value_19 = _roots.keep(value_18)
                _roots.operands[0].append(value_19)
                return value_19
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_callObject_16595___b62874705a = False
def fn_t2p_rt_node_events_ts_callObject_16595___b62874705a(state, local_t2p_l8418_c355d4cf17_0, local_t2p_l8419_68a7510da0_1):
    "Generated function: fn_t2p_rt_node_events_ts_callObject_16595___b62874705a"
    global _linked_fn_t2p_rt_node_events_ts_callObject_16595___b62874705a, unit_14232b3dff1b, unit_73e301235121, unit_7b56a4c5dd84, unit_8bbb157562b1, unit_978244ecfe9e, unit_d0d8ed127708, unit_d6b98c02d7a7, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_events_ts_callObject_16595___b62874705a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_1 as unit_7b56a4c5dd84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_c as unit_d0d8ed127708
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_events_ts_callObject_16595___b62874705a = True
    with state._heap.frame(state, (local_t2p_l8418_c355d4cf17_0, local_t2p_l8419_68a7510da0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l8420_955f82c6d2_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l8418_c355d4cf17_0.get()
                            _roots.operands[-1].append(value_7)
                            value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                            _roots.operands[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _roots.operands[-1].append(value_9)
                            value_10 = _Cell("handleEvent")
                            _roots.operands[-1].append(value_10)
                            value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_12)
                            if value_13:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_14 = local_t2p_l8418_c355d4cf17_0.get()
                                        _roots.operands[-1].append(value_14)
                                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                        _roots.operands[-1].append(value_15)
                                        value_16 = _Cell(value_15)
                                        _roots.operands[-1].append(value_16)
                                        value_17 = _Cell("handleEvent")
                                        _roots.operands[-1].append(value_17)
                                        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                                        _roots.operands[-1].append(value_18)
                                        local_t2p_l8421_353c0e47df_18 = _roots.bind(_Cell(value_18))
                                    with _roots.heap.statement_context:
                                        value_20 = local_t2p_l8421_353c0e47df_18.get()
                                        _roots.operands[-1].append(value_20)
                                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                        _roots.operands[-1].append(value_21)
                                        value_22 = _Cell(value_21)
                                        _roots.operands[-1].append(value_22)
                                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_22)
                                        value_24 = _roots.keep(not (value_23))
                                        if value_24:
                                            def value_25():
                                                with _roots.heap.statement_context:
                                                    value_26 = _Cell("t2p: object event listeners need the original ReflectApply diagnostic")
                                                    _roots.operands[-1].append(value_26)
                                                    value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_26)
                                                    _roots.operands[-1].append(value_27)
                                                    raise _Return(value_27)
                                            value_25()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_28 = local_t2p_l8421_353c0e47df_18.get()
                                        _roots.operands[-1].append(value_28)
                                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = local_t2p_l8418_c355d4cf17_0.get()
                                        _roots.operands[-1].append(value_31)
                                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                        _roots.operands[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _roots.operands[-1].append(value_33)
                                        def value_34():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_35 = local_t2p_l8419_68a7510da0_1.get()
                                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                                    value_37 = _Cell(value_36)
                                                    value_38 = _Vector([value_37], 1)
                                                    local_t2p_l8422_0a09041123_38 = _roots.bind(_Cell(value_38))
                                                finally:
                                                    _roots.heap.poll()
                                                value_40 = _roots.keep(local_t2p_l8422_0a09041123_38)
                                                value_41 = _roots.keep(value_40)
                                            return value_41
                                        value_42 = _roots.keep(value_34())
                                        value_43 = _Cell(value_42)
                                        _roots.operands[-1].append(value_43)
                                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_30, value_33, value_43)
                                        _roots.operands[-1].append(value_44)
                                        local_t2p_l8423_258c425b0c_44 = _roots.bind(_Cell(value_44))
                                    with _roots.heap.statement_context:
                                        value_46 = _Cell("")
                                        _roots.operands[-1].append(value_46)
                                        value_47 = _Cell(1.0)
                                        _roots.operands[-1].append(value_47)
                                        value_48 = local_t2p_l8420_955f82c6d2_3.get()
                                        _roots.operands[-1].append(value_48)
                                        value_49 = _Cell(value_48)
                                        _roots.operands[-1].append(value_49)
                                        def value_50(capture0):
                                            def invoke(argument1, argument2):
                                                return unit_d0d8ed127708.fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b(state, capture0, _Cell(argument1), _Cell(argument2))
                                            def clone():
                                                value_51 = capture0.get()
                                                value_52 = _Cell(value_51)
                                                return value_50(value_52)
                                            return _Function(unit_d0d8ed127708.fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b, invoke, clone, state._function_code(unit_d0d8ed127708.fn_t2p_rt_node_events_ts_t2p_static_fn_1711_a3e2ef6b9b), (state, capture0,))
                                        value_53 = _roots.keep(value_50(value_49))
                                        value_54 = _Cell(value_53)
                                        _roots.operands[-1].append(value_54)
                                        value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_46, value_47, value_54)
                                        _roots.operands[-1].append(value_55)
                                        local_t2p_l8424_b862cc8b52_55 = _roots.bind(_Cell(value_55))
                                    with _roots.heap.statement_context:
                                        value_57 = _Cell("")
                                        _roots.operands[-1].append(value_57)
                                        value_58 = _Cell(1.0)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = local_t2p_l8420_955f82c6d2_3.get()
                                        _roots.operands[-1].append(value_59)
                                        value_60 = _Cell(value_59)
                                        _roots.operands[-1].append(value_60)
                                        def value_61(capture0):
                                            def invoke(argument1, argument2):
                                                return unit_7b56a4c5dd84.fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3(state, capture0, _Cell(argument1), _Cell(argument2))
                                            def clone():
                                                value_62 = capture0.get()
                                                value_63 = _Cell(value_62)
                                                return value_61(value_63)
                                            return _Function(unit_7b56a4c5dd84.fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3, invoke, clone, state._function_code(unit_7b56a4c5dd84.fn_t2p_rt_node_events_ts_t2p_static_fn_1727_2e7dc76ea3), (state, capture0,))
                                        value_64 = _roots.keep(value_61(value_60))
                                        value_65 = _Cell(value_64)
                                        _roots.operands[-1].append(value_65)
                                        value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_57, value_58, value_65)
                                        _roots.operands[-1].append(value_66)
                                        local_t2p_l8425_f87ba29855_66 = _roots.bind(_Cell(value_66))
                                    with _roots.heap.statement_context:
                                        value_68 = local_t2p_l8423_258c425b0c_44.get()
                                        _roots.operands[-1].append(value_68)
                                        value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                        _roots.operands[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _roots.operands[-1].append(value_70)
                                        value_71 = local_t2p_l8424_b862cc8b52_55.get()
                                        _roots.operands[-1].append(value_71)
                                        value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                        _roots.operands[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _roots.operands[-1].append(value_73)
                                        value_74 = local_t2p_l8425_f87ba29855_66.get()
                                        _roots.operands[-1].append(value_74)
                                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                        _roots.operands[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _roots.operands[-1].append(value_76)
                                        value_77 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5(state, value_70, value_73, value_76)
                            else:
                                with _roots.heap.statement_context:
                                    value_78 = local_t2p_l8420_955f82c6d2_3.get()
                                    _roots.operands[-1].append(value_78)
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    _roots.operands[-1].append(value_79)
                                    value_80 = (value_79._fields[1].get() if value_79._addressed & (1 << 1) else value_79._fields[1])
                                    _roots.operands[-1].append(value_80)
                                    value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _roots.operands[-1].append(value_84)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _roots.operands[-1].append(value_86)
                                            value_87 = _roots.keep(_Vector([value_86], 1))
                                            local_t2p_l8426_c828370043_87 = _roots.bind(_Cell(value_87))
                                        value_89 = _roots.keep(local_t2p_l8426_c828370043_87)
                                        value_90 = _roots.keep(value_89)
                                    value_91 = _Cell(value_90)
                                    _roots.operands[-1].append(value_91)
                                    value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_82, value_84, value_91)
                                    _roots.operands[-1].append(value_92)
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l8427_f4168eb73a_92 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_94 = local_t2p_l8420_955f82c6d2_3.get()
                                    _roots.operands[-1].append(value_94)
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    _roots.operands[-1].append(value_95)
                                    value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _roots.operands[-1].append(value_100)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_101 = local_t2p_l8427_f4168eb73a_92.get()
                                            value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                            value_103 = _Cell(value_102)
                                            value_104 = _Vector([value_103], 1)
                                            local_t2p_l8428_363705b4bf_104 = _roots.bind(_Cell(value_104))
                                        finally:
                                            _roots.heap.poll()
                                        value_106 = _roots.keep(local_t2p_l8428_363705b4bf_104)
                                        value_107 = _roots.keep(value_106)
                                    value_108 = _Cell(value_107)
                                    _roots.operands[-1].append(value_108)
                                    value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_98, value_100, value_108)
                                    _roots.operands[-1].append(value_109)
                        else:
                            raise
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            pass
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            with _roots.heap.statement_context:
                value_110 = local_t2p_l8420_955f82c6d2_3.get()
                _roots.operands[-1].append(value_110)
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110.get()
                _roots.operands[-1].append(value_111)
                value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
                _roots.operands[-1].append(value_112)
                value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                _roots.operands[-1].append(value_113)
                raise _Return(value_113)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b = False
def fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b(state, local_t2p_l8431_c29a3cc311_0, local_t2p_l8432_2a7128b046_1, local_t2p_l8433_7e49fb8a10_2, local_t2p_l8434_2e0eea8013_3, local_t2p_l8435_73a02c961d_4) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b"
    global _linked_fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b, unit_07e12fdfb670, unit_459d2806f07a, unit_5b21311afb88, unit_8bbb157562b1, unit_978244ecfe9e, unit_a98702188f29, unit_c5b759cbee62, unit_d0d8ed127708, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_0 as unit_07e12fdfb670
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_e as unit_459d2806f07a
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_b as unit_a98702188f29
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_c as unit_d0d8ed127708
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b = True
    with state._heap.frame(state, (local_t2p_l8431_c29a3cc311_0, local_t2p_l8432_2a7128b046_1, local_t2p_l8433_7e49fb8a10_2, local_t2p_l8434_2e0eea8013_3, local_t2p_l8435_73a02c961d_4,)) as _roots:
        try:
            try:
                value_6 = local_t2p_l8434_2e0eea8013_3.get()
                local_t2p_l8436_57865eb168_6 = _roots.bind(_Cell(value_6))
            finally:
                _roots.heap.poll()
            try:
                value_8 = local_t2p_l8435_73a02c961d_4.get()
                local_t2p_l8437_9ef7b2d0f5_8 = value_8
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8437_9ef7b2d0f5_8
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l8436_57865eb168_6.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l8431_c29a3cc311_0.get()
                        _roots.operands[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d(state, value_12, value_17)
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l8436_57865eb168_6.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(True)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943(state, value_20, value_21)
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l8432_2a7128b046_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._read_tag_37f69ecb266d05(value_23, _roots.operands[-1])
                value_25 = value_24 == 4
                if value_25:
                    value_27 = local_t2p_l8431_c29a3cc311_0.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l8432_2a7128b046_1.get()
                    _roots.operands[-1].append(value_29)
                    if value_29.tag != 4:
                        raise PortableFault(1, None)
                    value_30 = value_29._read(0)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, value_28, value_31)
                    value_26 = value_32
                else:
                    value_33 = _roots.keep(-(1.0))
                    value_26 = value_33
                local_t2p_l8438_9824c26e2f_33 = value_26
            with _roots.heap.statement_context:
                value_35 = local_t2p_l8438_9824c26e2f_33
                value_36 = value_35 < 0.0
                if value_36:
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l8437_9ef7b2d0f5_8
                        if value_37:
                            with _roots.heap.statement_context:
                                value_38 = local_t2p_l8436_57865eb168_6.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(False)
                                _roots.operands[-1].append(value_40)
                                value_41 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943(state, value_39, value_40)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        raise _Return(True)
                else:
                    pass
            try:
                value_42 = local_t2p_l8431_c29a3cc311_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = local_t2p_l8438_9824c26e2f_33
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                if value_48 < 0 or value_48 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_49 = value_45.cells[value_48].get()
                local_t2p_l8439_4a1ede5e49_49 = _roots.bind(_Cell(value_49))
            finally:
                _roots.heap.poll()
            try:
                value_51 = local_t2p_l8439_4a1ede5e49_49.get()
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                value_56 = _storage._copy_9539da2b88e4f3(value_55, False)
                local_t2p_l8440_867298c0d8_56 = _roots.bind(_Cell(value_56))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_58 = local_t2p_l8440_867298c0d8_56.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._read_tag_9539da2b88e4f3(value_58, _roots.operands[-1])
                value_60 = value_59 == 0
                if value_60:
                    with _roots.heap.statement_context:
                        value_61 = local_t2p_l8437_9ef7b2d0f5_8
                        if value_61:
                            with _roots.heap.statement_context:
                                value_62 = local_t2p_l8436_57865eb168_6.get()
                                _roots.operands[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(False)
                                _roots.operands[-1].append(value_64)
                                value_65 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943(state, value_63, value_64)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        raise _Return(True)
                else:
                    pass
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_66 = local_t2p_l8440_867298c0d8_56.get()
                        value_67 = _storage._read_tag_9539da2b88e4f3(value_66, None)
                        value_68 = value_67 == 1
                        value_69 = value_68
                    finally:
                        _roots.heap.poll()
                    if not value_69:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_70 = local_t2p_l8440_867298c0d8_56.get()
                                if value_70.tag != 1:
                                    raise PortableFault(1, None)
                                value_71 = value_70._read(0)
                                local_t2p_l8441_e7b9b3b697_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_73 = local_t2p_l8439_4a1ede5e49_49.get()
                                _roots.operands[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _roots.operands[-1].append(value_74)
                                value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                                value_76 = _roots.keep(not (value_75))
                                value_77 = value_76
                                if value_76:
                                    value_78 = local_t2p_l8441_e7b9b3b697_71.get()
                                    _roots.operands[-1].append(value_78)
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    _roots.operands[-1].append(value_79)
                                    value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
                                    value_81 = _roots.keep(not (value_80))
                                    value_77 = value_81
                                value_82 = value_77
                                if value_77:
                                    value_83 = local_t2p_l8437_9ef7b2d0f5_8
                                    value_82 = value_83
                                value_84 = value_82
                                if value_82:
                                    value_85 = local_t2p_l8436_57865eb168_6.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = unit_459d2806f07a.fn_t2p_rt_node_events_ts_immediate_6415____dd9b8d9b3a(state, value_86)
                                    value_84 = value_87
                                if value_84:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
                            try:
                                value_88 = local_t2p_l8441_e7b9b3b697_71.get()
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.get()
                                value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
                                value_91 = _storage._copy_9539da2b88e4f3(value_90, False)
                                local_t2p_l8442_20d3087ff6_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_93 = local_t2p_l8441_e7b9b3b697_71.get()
                                _roots.operands[-1].append(value_93)
                                if value_93 is None:
                                    raise PortableFault(1, None)
                                value_94 = value_93.get()
                                _roots.operands[-1].append(value_94)
                                value_95 = (value_94._fields[3].get() if value_94._addressed & (1 << 3) else value_94._fields[3])
                                value_96 = value_95
                                if not value_95:
                                    value_97 = local_t2p_l8437_9ef7b2d0f5_8
                                    value_98 = value_97
                                    if value_97:
                                        value_99 = local_t2p_l8436_57865eb168_6.get()
                                        _roots.operands[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _roots.operands[-1].append(value_100)
                                        value_101 = unit_459d2806f07a.fn_t2p_rt_node_events_ts_immediate_6415____dd9b8d9b3a(state, value_100)
                                        value_98 = value_101
                                    value_102 = value_98
                                    if value_98:
                                        value_103 = local_t2p_l8441_e7b9b3b697_71.get()
                                        _roots.operands[-1].append(value_103)
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _roots.operands[-1].append(value_104)
                                        value_105 = (value_104._fields[8].get() if value_104._addressed & (1 << 8) else value_104._fields[8])
                                        value_106 = _roots.keep(not (value_105))
                                        value_102 = value_106
                                    value_96 = value_102
                                if value_96:
                                    try:
                                        value_107 = local_t2p_l8442_20d3087ff6_91.get()
                                        value_108 = _storage._copy_9539da2b88e4f3(value_107, False)
                                        local_t2p_l8440_867298c0d8_56.value = _storage._store_9539da2b88e4f3(local_t2p_l8440_867298c0d8_56.value, value_108)
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_109 = local_t2p_l8441_e7b9b3b697_71.get()
                                _roots.operands[-1].append(value_109)
                                if value_109 is None:
                                    raise PortableFault(1, None)
                                value_110 = value_109.get()
                                _roots.operands[-1].append(value_110)
                                value_111 = (value_110._fields[4].get() if value_110._addressed & (1 << 4) else value_110._fields[4])
                                if value_111:
                                    with _roots.heap.statement_context:
                                        value_112 = local_t2p_l8441_e7b9b3b697_71.get()
                                        _roots.operands[-1].append(value_112)
                                        value_113 = _Cell(value_112)
                                        _roots.operands[-1].append(value_113)
                                        value_114 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_unlink_12004____f4828478e9(state, value_113)
                                    try:
                                        value_115 = None
                                        try:
                                            value_117 = local_t2p_l8439_4a1ede5e49_49.get()
                                            if value_117 is None:
                                                raise PortableFault(1, None)
                                            value_118 = value_117.get()
                                            value_116 = value_118
                                        except PortableFault as value_119:
                                            value_115 = value_119
                                            value_116 = None
                                        value_120 = local_t2p_l8439_4a1ede5e49_49.get()
                                        if value_120 is None:
                                            raise PortableFault(1, None)
                                        value_121 = value_120.get()
                                        value_122 = (value_121._fields[1].get() if value_121._addressed & (1 << 1) else value_121._fields[1])
                                        value_123 = value_122 - 1.0
                                        if value_115 is not None:
                                            raise value_115
                                        value_116._cell(1).value = value_123
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_124 = local_t2p_l8431_c29a3cc311_0.get()
                                        _roots.operands[-1].append(value_124)
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        _roots.operands[-1].append(value_125)
                                        value_126 = (value_125._fields[7].get() if value_125._addressed & (1 << 7) else value_125._fields[7])
                                        _roots.operands[-1].append(value_126)
                                        value_127 = local_t2p_l8439_4a1ede5e49_49.get()
                                        _roots.operands[-1].append(value_127)
                                        if value_127 is None:
                                            raise PortableFault(1, None)
                                        value_128 = value_127.get()
                                        _roots.operands[-1].append(value_128)
                                        value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                                        value_130 = local_t2p_l8439_4a1ede5e49_49.get()
                                        _roots.operands[-1].append(value_130)
                                        if value_130 is None:
                                            raise PortableFault(1, None)
                                        value_131 = value_130.get()
                                        _roots.operands[-1].append(value_131)
                                        value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
                                        value_133 = local_t2p_l8441_e7b9b3b697_71.get()
                                        _roots.operands[-1].append(value_133)
                                        if value_133 is None:
                                            raise PortableFault(1, None)
                                        value_134 = value_133.get()
                                        _roots.operands[-1].append(value_134)
                                        value_135 = (value_134._fields[2].get() if value_134._addressed & (1 << 2) else value_134._fields[2])
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                        _roots.operands[-1].append(value_136)
                                        value_137 = local_t2p_l8441_e7b9b3b697_71.get()
                                        _roots.operands[-1].append(value_137)
                                        if value_137 is None:
                                            raise PortableFault(1, None)
                                        value_138 = value_137.get()
                                        _roots.operands[-1].append(value_138)
                                        value_139 = (value_138._fields[5].get() if value_138._addressed & (1 << 5) else value_138._fields[5])
                                        if value_126 is None:
                                            raise PortableFault(1, None)
                                        value_140 = value_126.invoke(value_129, value_132, value_136, value_139)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_141 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_141)
                                local_t2p_l8443_f76a35223f_141 = _roots.bind(_Cell(value_141))
                            with _roots.heap.statement_context:
                                value_143 = _roots.keep(None)
                                try:
                                    try:
                                        def value_145():
                                            nonlocal local_t2p_l8437_9ef7b2d0f5_8, local_t2p_l8438_9824c26e2f_33
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_146 = local_t2p_l8441_e7b9b3b697_71.get()
                                                    _roots.operands[-1].append(value_146)
                                                    if value_146 is None:
                                                        raise PortableFault(1, None)
                                                    value_147 = value_146.get()
                                                    _roots.operands[-1].append(value_147)
                                                    value_148 = (value_147._fields[7].get() if value_147._addressed & (1 << 7) else value_147._fields[7])
                                                    value_149 = _roots.keep(not (value_148))
                                                    if value_149:
                                                        with _roots.heap.statement_context:
                                                            value_150 = local_t2p_l8437_9ef7b2d0f5_8
                                                            value_151 = _roots.keep(not (value_150))
                                                            if value_151:
                                                                with _roots.heap.statement_context:
                                                                    value_152 = local_t2p_l8431_c29a3cc311_0.get()
                                                                    _roots.operands[-1].append(value_152)
                                                                    if value_152 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_153 = value_152.get()
                                                                    _roots.operands[-1].append(value_153)
                                                                    value_154 = (value_153._fields[5].get() if value_153._addressed & (1 << 5) else value_153._fields[5])
                                                                    _roots.operands[-1].append(value_154)
                                                                    value_155 = local_t2p_l8433_7e49fb8a10_2.get()
                                                                    _roots.operands[-1].append(value_155)
                                                                    value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                                                                    _roots.operands[-1].append(value_156)
                                                                    value_157 = local_t2p_l8432_2a7128b046_1.get()
                                                                    _roots.operands[-1].append(value_157)
                                                                    value_158 = _storage._read_tag_37f69ecb266d05(value_157, _roots.operands[-1])
                                                                    value_159 = value_158 == 4
                                                                    if value_159:
                                                                        value_161 = local_t2p_l8432_2a7128b046_1.get()
                                                                        _roots.operands[-1].append(value_161)
                                                                        if value_161.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_162 = value_161._read(0)
                                                                        value_160 = value_162
                                                                    else:
                                                                        value_160 = ""
                                                                    if value_154 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_163 = value_154.invoke(value_156, value_160)
                                                                    _roots.operands[-1].append(value_163)
                                                                    local_t2p_l8436_57865eb168_6.value = value_163
                                                                with _roots.heap.statement_context:
                                                                    value_164 = local_t2p_l8436_57865eb168_6.get()
                                                                    _roots.operands[-1].append(value_164)
                                                                    value_165 = _Cell(value_164)
                                                                    _roots.operands[-1].append(value_165)
                                                                    value_166 = local_t2p_l8431_c29a3cc311_0.get()
                                                                    _roots.operands[-1].append(value_166)
                                                                    if value_166 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_167 = value_166.get()
                                                                    _roots.operands[-1].append(value_167)
                                                                    value_168 = (value_167._fields[0].get() if value_167._addressed & (1 << 0) else value_167._fields[0])
                                                                    _roots.operands[-1].append(value_168)
                                                                    value_169 = _storage._copy_37f69ecb266d05(value_168, False)
                                                                    _roots.operands[-1].append(value_169)
                                                                    value_170 = _Cell(value_169)
                                                                    _roots.operands[-1].append(value_170)
                                                                    value_171 = fn_t2p_rt_node_events_ts_jsNodeEventSetTarg_0ff593d11d(state, value_165, value_170)
                                                                with _roots.heap.statement_context:
                                                                    value_172 = local_t2p_l8436_57865eb168_6.get()
                                                                    _roots.operands[-1].append(value_172)
                                                                    value_173 = _Cell(value_172)
                                                                    _roots.operands[-1].append(value_173)
                                                                    value_174 = _Cell(True)
                                                                    _roots.operands[-1].append(value_174)
                                                                    value_175 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943(state, value_173, value_174)
                                                                try:
                                                                    local_t2p_l8437_9ef7b2d0f5_8 = True
                                                                finally:
                                                                    _roots.heap.poll()
                                                            else:
                                                                pass
                                                        try:
                                                            value_176 = local_t2p_l8436_57865eb168_6.get()
                                                            if value_176 is None:
                                                                raise PortableFault(1, None)
                                                            value_177 = value_176.get()
                                                            value_178 = (value_177._fields[1].get() if value_177._addressed & (1 << 1) else value_177._fields[1])
                                                            value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                                                            local_t2p_l8443_f76a35223f_141.value = _storage._store_37f69ecb266d05(local_t2p_l8443_f76a35223f_141.value, value_179)
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            value_180 = local_t2p_l8441_e7b9b3b697_71.get()
                                                            _roots.operands[-1].append(value_180)
                                                            if value_180 is None:
                                                                raise PortableFault(1, None)
                                                            value_181 = value_180.get()
                                                            _roots.operands[-1].append(value_181)
                                                            value_182 = (value_181._fields[6].get() if value_181._addressed & (1 << 6) else value_181._fields[6])
                                                            if value_182:
                                                                with _roots.heap.statement_context:
                                                                    value_183 = local_t2p_l8436_57865eb168_6.get()
                                                                    _roots.operands[-1].append(value_183)
                                                                    value_184 = _Cell(value_183)
                                                                    _roots.operands[-1].append(value_184)
                                                                    value_185 = _Cell(True)
                                                                    _roots.operands[-1].append(value_185)
                                                                    value_186 = unit_07e12fdfb670.fn_t2p_rt_node_events_ts_jsNodeEventSetPass_93fb50f1ad(state, value_184, value_185)
                                                            else:
                                                                pass
                                                    else:
                                                        try:
                                                            value_187 = local_t2p_l8433_7e49fb8a10_2.get()
                                                            value_188 = _storage._copy_37f69ecb266d05(value_187, False)
                                                            local_t2p_l8443_f76a35223f_141.value = _storage._store_37f69ecb266d05(local_t2p_l8443_f76a35223f_141.value, value_188)
                                                        finally:
                                                            _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_189 = local_t2p_l8441_e7b9b3b697_71.get()
                                                    _roots.operands[-1].append(value_189)
                                                    if value_189 is None:
                                                        raise PortableFault(1, None)
                                                    value_190 = value_189.get()
                                                    _roots.operands[-1].append(value_190)
                                                    value_191 = (value_190._fields[2].get() if value_190._addressed & (1 << 2) else value_190._fields[2])
                                                    _roots.operands[-1].append(value_191)
                                                    value_192 = _storage._copy_37f69ecb266d05(value_191, False)
                                                    _roots.operands[-1].append(value_192)
                                                    value_193 = _Cell(value_192)
                                                    _roots.operands[-1].append(value_193)
                                                    value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_193)
                                                    if value_194:
                                                        value_196 = local_t2p_l8441_e7b9b3b697_71.get()
                                                        _roots.operands[-1].append(value_196)
                                                        if value_196 is None:
                                                            raise PortableFault(1, None)
                                                        value_197 = value_196.get()
                                                        _roots.operands[-1].append(value_197)
                                                        value_198 = (value_197._fields[2].get() if value_197._addressed & (1 << 2) else value_197._fields[2])
                                                        _roots.operands[-1].append(value_198)
                                                        value_199 = _storage._copy_37f69ecb266d05(value_198, False)
                                                        _roots.operands[-1].append(value_199)
                                                        value_200 = _Cell(value_199)
                                                        _roots.operands[-1].append(value_200)
                                                        value_201 = local_t2p_l8431_c29a3cc311_0.get()
                                                        _roots.operands[-1].append(value_201)
                                                        if value_201 is None:
                                                            raise PortableFault(1, None)
                                                        value_202 = value_201.get()
                                                        _roots.operands[-1].append(value_202)
                                                        value_203 = (value_202._fields[0].get() if value_202._addressed & (1 << 0) else value_202._fields[0])
                                                        _roots.operands[-1].append(value_203)
                                                        value_204 = _storage._copy_37f69ecb266d05(value_203, False)
                                                        _roots.operands[-1].append(value_204)
                                                        value_205 = _Cell(value_204)
                                                        _roots.operands[-1].append(value_205)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_206 = local_t2p_l8443_f76a35223f_141.get()
                                                                value_207 = _storage._copy_37f69ecb266d05(value_206, False)
                                                                value_208 = _Cell(value_207)
                                                                value_209 = _Vector([value_208], 1)
                                                                local_t2p_l8444_19e0d379b9_209 = _roots.bind(_Cell(value_209))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_211 = _roots.keep(local_t2p_l8444_19e0d379b9_209)
                                                            value_212 = _roots.keep(value_211)
                                                        value_213 = _Cell(value_212)
                                                        _roots.operands[-1].append(value_213)
                                                        value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_200, value_205, value_213)
                                                        _roots.operands[-1].append(value_214)
                                                        value_195 = value_214
                                                    else:
                                                        value_215 = local_t2p_l8441_e7b9b3b697_71.get()
                                                        _roots.operands[-1].append(value_215)
                                                        if value_215 is None:
                                                            raise PortableFault(1, None)
                                                        value_216 = value_215.get()
                                                        _roots.operands[-1].append(value_216)
                                                        value_217 = (value_216._fields[2].get() if value_216._addressed & (1 << 2) else value_216._fields[2])
                                                        _roots.operands[-1].append(value_217)
                                                        value_218 = _storage._copy_37f69ecb266d05(value_217, False)
                                                        _roots.operands[-1].append(value_218)
                                                        value_219 = _Cell(value_218)
                                                        _roots.operands[-1].append(value_219)
                                                        value_220 = local_t2p_l8443_f76a35223f_141.get()
                                                        _roots.operands[-1].append(value_220)
                                                        value_221 = _storage._copy_37f69ecb266d05(value_220, False)
                                                        _roots.operands[-1].append(value_221)
                                                        value_222 = _Cell(value_221)
                                                        _roots.operands[-1].append(value_222)
                                                        value_223 = fn_t2p_rt_node_events_ts_callObject_16595___b62874705a(state, value_219, value_222)
                                                        _roots.operands[-1].append(value_223)
                                                        value_195 = value_223
                                                    local_t2p_l8445_2022f20e2d_223 = _roots.bind(_Cell(value_195))
                                                with _roots.heap.statement_context:
                                                    value_225 = local_t2p_l8441_e7b9b3b697_71.get()
                                                    _roots.operands[-1].append(value_225)
                                                    if value_225 is None:
                                                        raise PortableFault(1, None)
                                                    value_226 = value_225.get()
                                                    _roots.operands[-1].append(value_226)
                                                    value_227 = (value_226._fields[7].get() if value_226._addressed & (1 << 7) else value_226._fields[7])
                                                    value_228 = _roots.keep(not (value_227))
                                                    if value_228:
                                                        with _roots.heap.statement_context:
                                                            value_229 = local_t2p_l8436_57865eb168_6.get()
                                                            _roots.operands[-1].append(value_229)
                                                            value_230 = _Cell(value_229)
                                                            _roots.operands[-1].append(value_230)
                                                            value_231 = _Cell(False)
                                                            _roots.operands[-1].append(value_231)
                                                            value_232 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943(state, value_230, value_231)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_233 = local_t2p_l8431_c29a3cc311_0.get()
                                                    _roots.operands[-1].append(value_233)
                                                    value_234 = _Cell(value_233)
                                                    _roots.operands[-1].append(value_234)
                                                    value_235 = local_t2p_l8445_2022f20e2d_223.get()
                                                    _roots.operands[-1].append(value_235)
                                                    value_236 = _storage._copy_37f69ecb266d05(value_235, False)
                                                    _roots.operands[-1].append(value_236)
                                                    value_237 = _Cell(value_236)
                                                    _roots.operands[-1].append(value_237)
                                                    value_238 = unit_d0d8ed127708.fn_t2p_rt_node_events_ts_observe_16196____5205860dd7(state, value_234, value_237)
                                        value_145()
                                    except _Thrown as value_144:
                                        if value_144.type_key == "_exception_37f69ecb266d05":
                                            with _roots.heap.scope_context:
                                                local_t2p_l8446_c23637be92_238 = _roots.bind(_Cell(value_144.value))
                                                with _roots.heap.statement_context:
                                                    value_240 = local_t2p_l8431_c29a3cc311_0.get()
                                                    _roots.operands[-1].append(value_240)
                                                    value_241 = _Cell(value_240)
                                                    _roots.operands[-1].append(value_241)
                                                    value_242 = local_t2p_l8446_c23637be92_238.get()
                                                    _roots.operands[-1].append(value_242)
                                                    value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                                                    _roots.operands[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _roots.operands[-1].append(value_244)
                                                    value_245 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_report_16080____d7bcab9242(state, value_241, value_244)
                                        else:
                                            raise
                                except BaseException as value_144:
                                    value_143 = value_144
                                if not isinstance(value_143, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_143):
                                            def value_246():
                                                nonlocal local_t2p_l8437_9ef7b2d0f5_8, local_t2p_l8438_9824c26e2f_33
                                                with _roots.heap.statement_context:
                                                    value_247 = local_t2p_l8443_f76a35223f_141.get()
                                                    _roots.operands[-1].append(value_247)
                                                    value_248 = _storage._copy_37f69ecb266d05(value_247, False)
                                                    _roots.operands[-1].append(value_248)
                                                    value_249 = _Cell(value_248)
                                                    _roots.operands[-1].append(value_249)
                                                    value_250 = unit_a98702188f29.fn_t2p_rt_node_events_ts_clearPassive_17620_2c14cb5123(state, value_249)
                                            value_246()
                                    except BaseException as value_144:
                                        value_143 = value_144
                                if value_143 is not None:
                                    raise value_143
                            try:
                                value_251 = local_t2p_l8442_20d3087ff6_91.get()
                                value_252 = _storage._copy_9539da2b88e4f3(value_251, False)
                                local_t2p_l8440_867298c0d8_56.value = _storage._store_9539da2b88e4f3(local_t2p_l8440_867298c0d8_56.value, value_252)
                            finally:
                                _roots.heap.poll()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            with _roots.heap.statement_context:
                value_253 = local_t2p_l8437_9ef7b2d0f5_8
                if value_253:
                    with _roots.heap.statement_context:
                        value_254 = local_t2p_l8436_57865eb168_6.get()
                        _roots.operands[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _roots.operands[-1].append(value_255)
                        value_256 = _Cell(False)
                        _roots.operands[-1].append(value_256)
                        value_257 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943(state, value_255, value_256)
                else:
                    pass
            with _roots.heap.statement_context:
                raise _Return(False)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
