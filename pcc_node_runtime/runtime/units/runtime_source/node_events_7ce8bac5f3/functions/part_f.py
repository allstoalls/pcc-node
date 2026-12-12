# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeGetHandler_1_e541fa910e = False
def fn_t2p_rt_node_events_ts_jsNodeGetHandler_1_e541fa910e(state, local_t2p_l8382_859bb20f4e_0, local_t2p_l8383_b5767193aa_1):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeGetHandler_1_e541fa910e"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeGetHandler_1_e541fa910e, unit_51fda80c043a, unit_5b21311afb88, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeGetHandler_1_e541fa910e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_events_ts_jsNodeGetHandler_1_e541fa910e = True
    with state._heap.frame(state, (local_t2p_l8382_859bb20f4e_0, local_t2p_l8383_b5767193aa_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8382_859bb20f4e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l8383_b5767193aa_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_handlerIndex_13410_f3b2dc4746(state, value_4, value_6)
                local_t2p_l8384_cbbedd5755_7 = value_7
            with _roots.heap.statement_context:
                value_9 = local_t2p_l8384_cbbedd5755_7
                value_10 = value_9 < 0.0
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_11)
                        _roots.operands[0].append(value_11)
                        return value_11
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8382_859bb20f4e_0.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l8384_cbbedd5755_7
                value_17 = _roots.keep(value_16)
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_19 = value_15.cells[value_18].get()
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
                value_24 = _Cell("handler")
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l8385_97d4f7a1a0_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l8385_97d4f7a1a0_25.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 == 0
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l8385_97d4f7a1a0_25.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                    value_33 = value_32 == 1
                    value_30 = value_33
                if value_30:
                    value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_35)
                    value_34 = value_35
                else:
                    value_36 = local_t2p_l8385_97d4f7a1a0_25.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                    _roots.operands[-1].append(value_37)
                    value_34 = value_37
                _roots.operands[0].append(value_34)
                return value_34
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeAdjustHandle_4704b9f0e5 = False
def fn_t2p_rt_node_events_ts_jsNodeAdjustHandle_4704b9f0e5(state, local_t2p_l8394_0553b0854d_0, local_t2p_l8395_a499a1c8a5_1, local_t2p_l8396_70242267e0_2) -> float:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeAdjustHandle_4704b9f0e5"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeAdjustHandle_4704b9f0e5, unit_5b21311afb88, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeAdjustHandle_4704b9f0e5:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_node_events_ts_jsNodeAdjustHandle_4704b9f0e5 = True
    with state._heap.frame(state, (local_t2p_l8394_0553b0854d_0, local_t2p_l8395_a499a1c8a5_1, local_t2p_l8396_70242267e0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8394_0553b0854d_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8395_a499a1c8a5_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, value_5, value_7)
                local_t2p_l8397_c2db23f11c_8 = value_8
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8397_c2db23f11c_8
                value_11 = value_10 < 0.0
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("Cannot read properties of undefined (reading 'size')")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_12)
                        _roots.operands[-1].append(value_13)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_14 = local_t2p_l8394_0553b0854d_0.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = local_t2p_l8397_c2db23f11c_8
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20].get()
                local_t2p_l8398_92fe843805_21 = _roots.bind(_Cell(value_21))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_23 = _roots.keep(None)
                try:
                    value_25 = local_t2p_l8398_92fe843805_21.get()
                    _roots.operands[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _roots.operands[-1].append(value_26)
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = local_t2p_l8398_92fe843805_21.get()
                _roots.operands[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _roots.operands[-1].append(value_29)
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                value_31 = local_t2p_l8396_70242267e0_2.get()
                if value_31:
                    value_32 = 1.0
                else:
                    value_33 = _roots.keep(-(1.0))
                    value_32 = value_33
                value_34 = value_30 + value_32
                if value_23 is not None:
                    raise value_23
                value_24._cell(1).value = value_34
            try:
                value_35 = local_t2p_l8398_92fe843805_21.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                return value_37
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeHybridDispat_5ad85ac70d = False
def fn_t2p_rt_node_events_ts_jsNodeHybridDispat_5ad85ac70d(state, local_t2p_l8454_7d51282dda_0, local_t2p_l8455_a7990e5c36_1, local_t2p_l8456_901ff1dab0_2, local_t2p_l8457_e8473b9fd2_3, local_t2p_l8458_e2ea164a08_4) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeHybridDispat_5ad85ac70d"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeHybridDispat_5ad85ac70d, unit_62e7f3cd3e6b
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeHybridDispat_5ad85ac70d:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_3 as unit_62e7f3cd3e6b
        _linked_fn_t2p_rt_node_events_ts_jsNodeHybridDispat_5ad85ac70d = True
    with state._heap.frame(state, (local_t2p_l8454_7d51282dda_0, local_t2p_l8455_a7990e5c36_1, local_t2p_l8456_901ff1dab0_2, local_t2p_l8457_e8473b9fd2_3, local_t2p_l8458_e2ea164a08_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8454_7d51282dda_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l8455_a7990e5c36_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l8456_901ff1dab0_2.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l8457_e8473b9fd2_3.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l8458_e2ea164a08_4.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_62e7f3cd3e6b.fn_t2p_rt_node_events_ts_hybrid_18299____071947d89b(state, value_7, value_10, value_13, value_15, value_17)
                return value_18
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_t2p_u7432705f72745_819f4cd21f = False
def fn_t2p_rt_node_events_ts_t2p_u7432705f72745_819f4cd21f(state):
    "Generated function: fn_t2p_rt_node_events_ts_t2p_u7432705f72745_819f4cd21f"
    global _linked_fn_t2p_rt_node_events_ts_t2p_u7432705f72745_819f4cd21f, unit_a98702188f29
    if not _linked_fn_t2p_rt_node_events_ts_t2p_u7432705f72745_819f4cd21f:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_b as unit_a98702188f29
        _linked_fn_t2p_rt_node_events_ts_t2p_u7432705f72745_819f4cd21f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_a98702188f29.fn_t2p_rt_node_events_ts_events_2557___init_a98305bbb6(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
