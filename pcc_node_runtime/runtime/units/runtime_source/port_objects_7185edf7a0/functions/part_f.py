# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_field_2663____139b9c8164 = False
def fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, local_t2p_l9545_3683cfe09b_0, local_t2p_l9546_7c141ea3fd_1):
    "Generated function: fn_t2p_rt_port_objects_ts_field_2663____139b9c8164"
    global _linked_fn_t2p_rt_port_objects_ts_field_2663____139b9c8164, unit_a0fc78906119, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_port_objects_ts_field_2663____139b9c8164:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_c as unit_a0fc78906119
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_port_objects_ts_field_2663____139b9c8164 = True
    with state._heap.frame(state, (local_t2p_l9545_3683cfe09b_0, local_t2p_l9546_7c141ea3fd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9545_3683cfe09b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9546_7c141ea3fd_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_key_2594____c094259267(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_5, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe = False
def fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe(state, local_t2p_l9558_64a9309ce4_0, local_t2p_l9559_081e026a80_1, local_t2p_l9560_9cb96a6d6f_2, local_t2p_l9561_4fda1576ca_3):
    "Generated function: fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe"
    global _linked_fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe = True
    with state._heap.frame(state, (local_t2p_l9558_64a9309ce4_0, local_t2p_l9559_081e026a80_1, local_t2p_l9560_9cb96a6d6f_2, local_t2p_l9561_4fda1576ca_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9558_64a9309ce4_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_7)
                value_9 = _roots.keep(not (value_8))
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l9561_4fda1576ca_3.get()
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
                        _roots.operands[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9558_64a9309ce4_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l9559_081e026a80_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l9560_9cb96a6d6f_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_15, value_18, value_20)
                _roots.operands[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_originalCreateEve_1c5f5b8d1f = False
def fn_t2p_rt_port_objects_ts_originalCreateEve_1c5f5b8d1f(state):
    "Generated function: fn_t2p_rt_port_objects_ts_originalCreateEve_1c5f5b8d1f"
    global _linked_fn_t2p_rt_port_objects_ts_originalCreateEve_1c5f5b8d1f, unit_2850828febfe, unit_8bbb157562b1, unit_a298ed1acb5f, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_port_objects_ts_originalCreateEve_1c5f5b8d1f:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_port_objects_ts_originalCreateEve_1c5f5b8d1f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsEventTargetClas_686e83b25f(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("prototype")
                _roots.operands[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_2, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("target_create")
                _roots.operands[-1].append(value_6)
                value_7 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f9d00d4d2e = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f9d00d4d2e(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f9d00d4d2e"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f9d00d4d2e, unit_8927ce87390f
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f9d00d4d2e:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f9d00d4d2e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_channelPrototype__320ffafcdc(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_907550a9e4 = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_907550a9e4(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_907550a9e4"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_907550a9e4, unit_ecda88bc8b37
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_907550a9e4:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_7 as unit_ecda88bc8b37
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_907550a9e4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_channelConstructo_c6e3ba1bb9(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
