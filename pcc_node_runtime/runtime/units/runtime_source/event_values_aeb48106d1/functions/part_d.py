# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091 = False
def fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091(state, local_t2p_l8741_c682f6fd0a_0, local_t2p_l8742_12b33aade4_1):
    "Generated function: fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091"
    global _linked_fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091, unit_ac2a4879f67a, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091 = True
    with state._heap.frame(state, (local_t2p_l8741_c682f6fd0a_0, local_t2p_l8742_12b33aade4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8741_c682f6fd0a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                value_6 = value_5
                if value_5:
                    value_7 = state.global_t2p_rt_event_values_ts_views_1988____b23d2a1022.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = local_t2p_l8741_c682f6fd0a_0.get()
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
                        value_12 = local_t2p_l8741_c682f6fd0a_0.get()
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
                value_18 = local_t2p_l8742_12b33aade4_1.get()
                value_19 = "Cannot write private member #" + value_18
                value_20 = value_19 + " to an object whose class did not declare it"
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_21)
                _roots.operands[-1].append(value_22)
            try:
                value_23 = state.global_t2p_rt_event_values_ts_emptyView_3763____a84a109566.get()
                _roots.operands[0].append(value_23)
                return value_23
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_jsEventInitialize_853819965b = False
def fn_t2p_rt_event_values_ts_jsEventInitialize_853819965b(state, local_t2p_l8794_106ddfb033_0, local_t2p_l8795_39e161c750_1):
    "Generated function: fn_t2p_rt_event_values_ts_jsEventInitialize_853819965b"
    global _linked_fn_t2p_rt_event_values_ts_jsEventInitialize_853819965b, unit_6a3c49a34b26
    if not _linked_fn_t2p_rt_event_values_ts_jsEventInitialize_853819965b:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
        _linked_fn_t2p_rt_event_values_ts_jsEventInitialize_853819965b = True
    with state._heap.frame(state, (local_t2p_l8794_106ddfb033_0, local_t2p_l8795_39e161c750_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8794_106ddfb033_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8795_39e161c750_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7(state, value_5, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b = False
def fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b(state):
    "Generated function: fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b"
    global _linked_fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b, unit_3a9701d466b8, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_install_14615____044c96d7c4(state)
            try:
                value_2 = state.global_t2p_rt_event_values_ts_messageConstructo_f5be086b71.get()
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

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97(state, local_t2p_l8857_8b21c7fead_0, local_t2p_l8858_714f868961_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97, unit_6a3c49a34b26
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_149_847cc60e97 = True
    with state._heap.frame(state, (local_t2p_l8857_8b21c7fead_0, local_t2p_l8858_714f868961_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8857_8b21c7fead_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8858_714f868961_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7(state, value_5, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656(state, local_t2p_l8873_a7e19231b0_0, local_t2p_l8874_8db943d525_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656, unit_85937ab24578, unit_8fb664fd1361, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_165_6504faa656 = True
    with state._heap.frame(state, (local_t2p_l8873_a7e19231b0_0, local_t2p_l8874_8db943d525_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8873_a7e19231b0_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8873_a7e19231b0_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("composed")
                _roots.operands[-1].append(value_10)
                value_11 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[12].get() if value_14._addressed & (1 << 12) else value_14._fields[12])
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

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460(state, local_t2p_l8887_63fdb81bfa_0, local_t2p_l8888_f2d3748432_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460, unit_2f696e277df8, unit_8bbb157562b1, unit_8fb664fd1361, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_2 as unit_2f696e277df8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_179_06e522b460 = True
    with state._heap.frame(state, (local_t2p_l8887_63fdb81bfa_0, local_t2p_l8888_f2d3748432_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8887_63fdb81bfa_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8888_f2d3748432_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(0.0)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_11)
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l8887_63fdb81bfa_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("propagationStopped")
                        _roots.operands[-1].append(value_16)
                        value_17 = fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091(state, value_15, value_16)
                        _roots.operands[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_2f696e277df8.fn_t2p_rt_node_events_ts_jsNodeEventStop_73_5bb2fe2f50(state, value_20)
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72(state, local_t2p_l8907_143d3f5041_0, local_t2p_l8908_c8c0b35b0a_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72, unit_2850828febfe
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_201_cb565a5f72 = True
    with state._heap.frame(state, (local_t2p_l8907_143d3f5041_0, local_t2p_l8908_c8c0b35b0a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8907_143d3f5041_0.get()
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
                value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value
