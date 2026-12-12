# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_filesystem_tasks_ts_Pending__b511f0349f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356636363639366336353733373937333734363536643566373436313733366237333566373437335f7335303635366536343639366536373566333433363339"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(0)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(1)

_linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_8ea1fd2fd3 = False
def fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_8ea1fd2fd3(state) -> None:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_8ea1fd2fd3"
    global _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_8ea1fd2fd3, unit_73e301235121, unit_767dd32693a4, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_8ea1fd2fd3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_8ea1fd2fd3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_filesystem_tasks_ts_retired__4c01753528.get()
                if value_1:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("t2p: filesystem session has retired")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                        _roots.operands[-1].append(value_3)
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_node_filesystem_tasks_ts_configur_7f8224bc30.get()
                if value_4:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = _Cell("UV_THREADPOOL_SIZE")
                _roots.operands[-1].append(value_5)
                value_6 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l9424_ccaced7025_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9424_ccaced7025_6.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l9424_ccaced7025_6.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    value_15 = value_14 != ""
                    value_11 = value_15
                value_16 = value_11
                if value_11:
                    value_17 = local_t2p_l9424_ccaced7025_6.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                    value_20 = value_19 != "4"
                    value_16 = value_20
                if value_16:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("t2p: nondefault Node worker-pool configuration requires its native profile")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                        _roots.operands[-1].append(value_22)
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = _Cell(4.0)
                _roots.operands[-1].append(value_23)
                value_24 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_068faa7999(state, value_23)
            try:
                state.global_t2p_rt_node_filesystem_tasks_ts_configur_7f8224bc30.value = True
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141 = False
def fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141(state, local_t2p_l9425_c9f090a6b3_0, local_t2p_l9426_309ce28906_1) -> None:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141"
    global _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141, unit_73e301235121, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141 = True
    with state._heap.frame(state, (local_t2p_l9425_c9f090a6b3_0, local_t2p_l9426_309ce28906_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = state.global_t2p_rt_node_filesystem_tasks_ts_retired__4c01753528.get()
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("t2p: filesystem session has retired")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_4)
                        _roots.operands[-1].append(value_5)
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCurrentExecutionScope_1_4478b9ad20(state)
                _roots.operands[-1].append(value_6)
                local_t2p_l9427_e95af8c87a_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l9425_c9f090a6b3_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l9426_309ce28906_1.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l9427_e95af8c87a_6.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke():
                                return fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_7a677d46f6(state, capture0, capture1)
                            def clone():
                                value_16 = capture0.get()
                                value_17 = value_16.clone() if value_16 is not None else None
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _Cell(value_19)
                                return value_15(value_18, value_20)
                            return _Function(fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_7a677d46f6, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_7a677d46f6), (state, capture0, capture1,))
                        value_21 = _roots.keep(value_15(value_12, value_14))
                        value_22 = _roots.keep(Type_t2p_rt_node_filesystem_tasks_ts_Pending__b511f0349f(value_10, value_21))
                        local_t2p_l9428_467a5685fd_22 = _roots.bind(_Cell(value_22))
                    value_24 = _roots.keep(local_t2p_l9428_467a5685fd_22)
                    value_25 = _roots.keep(value_24)
                value_26 = _roots.keep(value_9.capacity)
                try:
                    value_9.cells.append(_Cell(value_25))
                    value_27 = _roots.keep(len(value_9.cells))
                    value_9.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_9.capacity != value_26:
                        value_9.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, local_t2p_l9429_d3fe0a2a07_0, local_t2p_l9430_0c6f4c71c1_1) -> None:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a"
    with state._heap.frame(state, (local_t2p_l9429_d3fe0a2a07_0, local_t2p_l9430_0c6f4c71c1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9429_d3fe0a2a07_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l9429_d3fe0a2a07_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9430_0c6f4c71c1_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                def value_9(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917(state, capture0, capture1)
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        value_12 = capture1.get()
                        value_13 = value_12.clone() if value_12 is not None else None
                        value_14 = _Cell(value_13)
                        return value_9(value_11, value_14)
                    return _Function(fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917), (state, capture0, capture1,))
                value_15 = _roots.keep(value_9(value_6, value_8))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141(state, value_4, value_16)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6bd670c99a(state) -> bool:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6bd670c99a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
            if value_1 is None:
                raise PortableFault(1, None)
            value_2 = value_1.get()
            value_3 = len(value_2.cells)
            value_4 = int(value_3) & ((1 << 64) - 1)
            value_5 = float(value_4)
            value_6 = value_5 != 0.0
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_199e3f8193 = False
def fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_199e3f8193(state) -> bool:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_199e3f8193"
    global _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_199e3f8193, unit_73e301235121, unit_767dd32693a4, unit_e17f2f9c3af6
    if not _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_199e3f8193:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_199e3f8193 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = _roots.keep(len(value_2.cells))
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                value_6 = value_5 == 0.0
                if value_6:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l9431_8f6bd57582_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l9431_8f6bd57582_7)
                    value_10 = _roots.keep(value_9)
                local_t2p_l9432_7e84fb70c5_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9433_474d937c11_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l9433_474d937c11_11
                            value_14 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            _roots.heap.poll()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l9432_7e84fb70c5_10.get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                                _roots.operands[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _roots.operands[-1].append(value_24)
                                value_25 = local_t2p_l9433_474d937c11_11
                                value_26 = _roots.keep(value_25)
                                if math.isnan(value_26):
                                    value_26 = 0
                                elif math.isinf(value_26):
                                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                else:
                                    value_26 = int(value_26)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                if value_27 < 0 or value_27 >= len(value_24.cells):
                                    raise PortableFault(1, None)
                                value_28 = value_24.cells[value_27].get()
                                _roots.operands[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                _roots.operands[-1].append(value_30)
                                value_31 = _roots.keep(value_22.capacity)
                                try:
                                    value_22.cells.append(_Cell(value_30))
                                    value_32 = _roots.keep(len(value_22.cells))
                                    value_22.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                                    if value_22.capacity != value_31:
                                        value_22.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l9433_474d937c11_11
                                value_34 = value_33 + 1.0
                                local_t2p_l9433_474d937c11_11 = value_34
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_35 = local_t2p_l9432_7e84fb70c5_10.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_e5461d8a48(state, value_36)
                _roots.operands[-1].append(value_37)
                local_t2p_l9434_cf8294f16d_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                value_39 = local_t2p_l9434_cf8294f16d_37.get()
                _roots.operands[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _roots.operands[-1].append(value_40)
                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                value_42 = value_41 == 0.0
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l9434_cf8294f16d_37.get()
                    _roots.operands[-1].append(value_44)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _roots.operands[-1].append(value_45)
                    value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                    value_47 = value_46 == 0.0
                    value_43 = value_47
                if value_43:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_48 = _Vector([], 0)
                        local_t2p_l9435_c17af80c03_48 = _roots.bind(_Cell(value_48))
                    finally:
                        _roots.heap.poll()
                    value_50 = _roots.keep(local_t2p_l9435_c17af80c03_48)
                    value_51 = _roots.keep(value_50)
                local_t2p_l9436_2e4dac4afd_51 = _roots.bind(_Cell(value_51))
            try:
                value_53 = -(1.0)
                local_t2p_l9437_db25a523e2_53 = value_53
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9438_0d1c73cc0d_54 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_56 = local_t2p_l9438_0d1c73cc0d_54
                            value_57 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57.get()
                            value_59 = len(value_58.cells)
                            value_60 = int(value_59) & ((1 << 64) - 1)
                            value_61 = float(value_60)
                            value_62 = value_56 < value_61
                            value_63 = value_62
                        finally:
                            _roots.heap.poll()
                        if not value_63:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_64 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                                _roots.operands[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = local_t2p_l9438_0d1c73cc0d_54
                                value_67 = _roots.keep(value_66)
                                if math.isnan(value_67):
                                    value_67 = 0
                                elif math.isinf(value_67):
                                    value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                else:
                                    value_67 = int(value_67)
                                value_68 = int(value_67) & ((1 << 64) - 1)
                                if value_68 < 0 or value_68 >= len(value_65.cells):
                                    raise PortableFault(1, None)
                                value_69 = value_65.cells[value_68].get()
                                _roots.operands[-1].append(value_69)
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _roots.operands[-1].append(value_70)
                                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                _roots.operands[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _roots.operands[-1].append(value_72)
                                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                                value_74 = local_t2p_l9434_cf8294f16d_37.get()
                                _roots.operands[-1].append(value_74)
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                _roots.operands[-1].append(value_75)
                                value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                                value_77 = value_73 == value_76
                                value_78 = value_77
                                if value_77:
                                    value_79 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                                    _roots.operands[-1].append(value_79)
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _roots.operands[-1].append(value_80)
                                    value_81 = local_t2p_l9438_0d1c73cc0d_54
                                    value_82 = _roots.keep(value_81)
                                    if math.isnan(value_82):
                                        value_82 = 0
                                    elif math.isinf(value_82):
                                        value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                    else:
                                        value_82 = int(value_82)
                                    value_83 = int(value_82) & ((1 << 64) - 1)
                                    if value_83 < 0 or value_83 >= len(value_80.cells):
                                        raise PortableFault(1, None)
                                    value_84 = value_80.cells[value_83].get()
                                    _roots.operands[-1].append(value_84)
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                                    _roots.operands[-1].append(value_86)
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _roots.operands[-1].append(value_87)
                                    value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
                                    value_89 = local_t2p_l9434_cf8294f16d_37.get()
                                    _roots.operands[-1].append(value_89)
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    _roots.operands[-1].append(value_90)
                                    value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                                    value_92 = value_88 == value_91
                                    value_78 = value_92
                                if value_78:
                                    try:
                                        value_93 = local_t2p_l9438_0d1c73cc0d_54
                                        local_t2p_l9437_db25a523e2_53 = value_93
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    with _roots.heap.statement_context:
                                        value_94 = local_t2p_l9436_2e4dac4afd_51.get()
                                        _roots.operands[-1].append(value_94)
                                        if value_94 is None:
                                            raise PortableFault(1, None)
                                        value_95 = value_94.get()
                                        _roots.operands[-1].append(value_95)
                                        value_96 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                                        _roots.operands[-1].append(value_96)
                                        if value_96 is None:
                                            raise PortableFault(1, None)
                                        value_97 = value_96.get()
                                        _roots.operands[-1].append(value_97)
                                        value_98 = local_t2p_l9438_0d1c73cc0d_54
                                        value_99 = _roots.keep(value_98)
                                        if math.isnan(value_99):
                                            value_99 = 0
                                        elif math.isinf(value_99):
                                            value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                                        else:
                                            value_99 = int(value_99)
                                        value_100 = int(value_99) & ((1 << 64) - 1)
                                        if value_100 < 0 or value_100 >= len(value_97.cells):
                                            raise PortableFault(1, None)
                                        value_101 = value_97.cells[value_100].get()
                                        _roots.operands[-1].append(value_101)
                                        value_102 = _roots.keep(value_95.capacity)
                                        try:
                                            value_95.cells.append(_Cell(value_101))
                                            value_103 = _roots.keep(len(value_95.cells))
                                            value_95.capacity = value_102 if value_103 <= value_102 else max(value_103, max(1, value_102 * 2))
                                            if value_95.capacity != value_102:
                                                value_95.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_104 = local_t2p_l9438_0d1c73cc0d_54
                                value_105 = value_104 + 1.0
                                local_t2p_l9438_0d1c73cc0d_54 = value_105
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_106 = local_t2p_l9437_db25a523e2_53
                value_107 = value_106 < 0.0
                if value_107:
                    with _roots.heap.statement_context:
                        value_108 = _Cell("t2p: filesystem completion has no source owner")
                        _roots.operands[-1].append(value_108)
                        value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_108)
                        _roots.operands[-1].append(value_109)
                else:
                    pass
            try:
                value_110 = state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.get()
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110.get()
                value_112 = local_t2p_l9437_db25a523e2_53
                value_113 = value_112
                if math.isnan(value_113):
                    value_113 = 0
                elif math.isinf(value_113):
                    value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                else:
                    value_113 = int(value_113)
                value_114 = int(value_113) & ((1 << 64) - 1)
                if value_114 < 0 or value_114 >= len(value_111.cells):
                    raise PortableFault(1, None)
                value_115 = value_111.cells[value_114].get()
                local_t2p_l9439_b2fae1702a_115 = _roots.bind(_Cell(value_115))
            finally:
                _roots.heap.poll()
            try:
                value_117 = local_t2p_l9436_2e4dac4afd_51.get()
                state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.value = value_117
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_118 = local_t2p_l9439_b2fae1702a_115.get()
                _roots.operands[-1].append(value_118)
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118.get()
                _roots.operands[-1].append(value_119)
                value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                _roots.operands[-1].append(value_120)
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120.invoke()
            with _roots.heap.statement_context:
                value_122 = _Cell(False)
                _roots.operands[-1].append(value_122)
                value_123 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_122)
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_ab8dbfee4b = False
def fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_ab8dbfee4b(state) -> None:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_ab8dbfee4b"
    global _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_ab8dbfee4b, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_ab8dbfee4b:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_ab8dbfee4b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_filesystem_tasks_ts_retired__4c01753528.get()
                if value_1:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                state.global_t2p_rt_node_filesystem_tasks_ts_retired__4c01753528.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l9440_4761dadaaf_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l9440_4761dadaaf_2)
                    value_5 = _roots.keep(value_4)
                state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.value = value_5
            with _roots.heap.statement_context:
                value_6 = state.global_t2p_rt_node_filesystem_tasks_ts_configur_7f8224bc30.get()
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessFinish_25611a6807(state)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4 = False
def fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4(state, local_t2p_l9441_a66effaaac_0):
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4"
    global _linked_fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4 = True
    with state._heap.frame(state, (local_t2p_l9441_a66effaaac_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9441_a66effaaac_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
            with _roots.heap.statement_context:
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_7a677d46f6(state, local_t2p_l9442_72e1885945_0, local_t2p_l9443_25a4ad8534_1) -> None:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_7a677d46f6"
    with state._heap.frame(state, (local_t2p_l9442_72e1885945_0, local_t2p_l9443_25a4ad8534_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9443_25a4ad8534_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9442_72e1885945_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8(capture0):
                    def invoke():
                        return fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4(state, capture0)
                    def clone():
                        value_9 = capture0.get()
                        value_10 = value_9.clone() if value_9 is not None else None
                        value_11 = _Cell(value_10)
                        return value_8(value_11)
                    return _Function(fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_b044349cb4), (state, capture0,))
                value_12 = _roots.keep(value_8(value_7))
                if value_5 is None:
                    raise PortableFault(1, None)
                value_13 = value_5.invoke(value_12)
                _roots.operands[-1].append(value_13)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917 = False
def fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917(state, local_t2p_l9444_3b5be87fe1_0, local_t2p_l9445_82c035ebfe_1) -> None:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917"
    global _linked_fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917, unit_73e301235121, unit_767dd32693a4
    if not _linked_fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_node_filesystem_tasks_ts_t2p_stat_d78bd1e917 = True
    with state._heap.frame(state, (local_t2p_l9444_3b5be87fe1_0, local_t2p_l9445_82c035ebfe_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9444_3b5be87fe1_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_8960f54cd5(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l9446_5c58b6d864_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9446_5c58b6d864_5.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("t2p: selected filesystem completion is not ready")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                        _roots.operands[-1].append(value_12)
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9445_82c035ebfe_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l9446_5c58b6d864_5.get()
                _roots.operands[-1].append(value_14)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_15 = value_13.invoke(value_14)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_tasks_ts_pending__ac0aca7c41(state):
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_pending__ac0aca7c41"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45835_f2c177a5ab_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45835_f2c177a5ab_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_tasks_ts_configur_2672d6c14b(state) -> bool:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_configur_2672d6c14b"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_filesystem_tasks_ts_retired__8891c6d44f(state) -> bool:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_retired__8891c6d44f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_d68a725621(state):
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_d68a725621"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_tasks_ts_pending__ac0aca7c41(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_6e1f90661b(state) -> bool:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_6e1f90661b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_tasks_ts_configur_2672d6c14b(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_6fcc69db48(state) -> bool:
    "Generated function: fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_6fcc69db48"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_tasks_ts_retired__8891c6d44f(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
