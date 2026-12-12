# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9 = False
def fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, local_t2p_l8735_a060289ae4_0):
    "Generated function: fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9"
    global _linked_fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9, unit_0c013d66158f, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9 = True
    with state._heap.frame(state, (local_t2p_l8735_a060289ae4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_event_values_ts_symbolValues_2045_7111d644ce.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l8735_a060289ae4_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeSlot_8a742e7b3a(state, value_5)
                value_7 = _roots.keep(value_6)
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_3.cells):
                    raise PortableFault(1, None)
                value_9 = value_3.cells[value_8].get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc = False
def fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc(state, local_t2p_l8746_821b6fdf1d_0):
    "Generated function: fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc"
    global _linked_fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc, unit_096e290c9461, unit_232313f05355, unit_85937ab24578, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7, unit_f644a50f4ecd
    if not _linked_fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_6 as unit_096e290c9461
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_d as unit_f644a50f4ecd
        _linked_fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc = True
    with state._heap.frame(state, (local_t2p_l8746_821b6fdf1d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8746_821b6fdf1d_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, value_4, value_6)
                value_8 = _roots.keep(not (value_7))
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("ERR_INVALID_THIS")
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_10, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_14)
                        _roots.operands[-1].append(value_15)
                    with _roots.heap.statement_context:
                        value_16 = unit_096e290c9461.fn_t2p_rt_event_values_ts_noView_3496____03bf2d3d63(state)
                        _roots.operands[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l8746_821b6fdf1d_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("eventInit")
                _roots.operands[-1].append(value_20)
                value_21 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                local_t2p_l8747_1559ea37e8_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l8747_1559ea37e8_21.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                value_26 = value_25 != "MessageEvent"
                if value_26:
                    with _roots.heap.statement_context:
                        value_27 = _Cell("Cannot read private member #eventInit from an object whose class did not declare it")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_27)
                        _roots.operands[-1].append(value_28)
                else:
                    pass
            try:
                value_29 = local_t2p_l8747_1559ea37e8_21.get()
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_domString_9750____4c98a4989c = False
def fn_t2p_rt_event_values_ts_domString_9750____4c98a4989c(state, local_t2p_l8796_8f6fa4dd23_0, local_t2p_l8797_5fec94af68_1) -> str:
    "Generated function: fn_t2p_rt_event_values_ts_domString_9750____4c98a4989c"
    global _linked_fn_t2p_rt_event_values_ts_domString_9750____4c98a4989c, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_event_values_ts_domString_9750____4c98a4989c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_event_values_ts_domString_9750____4c98a4989c = True
    with state._heap.frame(state, (local_t2p_l8796_8f6fa4dd23_0, local_t2p_l8797_5fec94af68_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8796_8f6fa4dd23_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l8797_5fec94af68_1.get()
                        value_7 = "MessageEvent constructor: " + value_6
                        value_8 = value_7 + " is a symbol, which cannot be converted to a DOMString."
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_9)
                        _roots.operands[-1].append(value_10)
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8796_8f6fa4dd23_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_13)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83(state, local_t2p_l8881_1885c36386_0, local_t2p_l8882_14f9d17991_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83, unit_85937ab24578, unit_8fb664fd1361, unit_a98702188f29, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_b as unit_a98702188f29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_174_3cc478ca83 = True
    with state._heap.frame(state, (local_t2p_l8881_1885c36386_0, local_t2p_l8882_14f9d17991_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8881_1885c36386_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8881_1885c36386_0.get()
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
                value_15 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventDefault_5fb903ac2f(state, value_14)
                value_16 = _roots.keep(not (value_15))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_values_ts_symbolValues_2045_b348034dd3(state):
    "Generated function: fn_t2p_rt_event_values_ts_symbolValues_2045_b348034dd3"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45830_4433eae2b0_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45830_4433eae2b0_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value
