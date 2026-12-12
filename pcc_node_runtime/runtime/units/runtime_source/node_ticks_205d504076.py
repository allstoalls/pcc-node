# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_ticks_ts_emptyTick_336____d8ee5ae549(state) -> None:
    "Generated function: fn_t2p_rt_node_ticks_ts_emptyTick_336____d8ee5ae549"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_ticks_ts_jsNodeNextTick_374__1ec5ad7294(state, local_t2p_l8234_df655cf503_0) -> None:
    "Generated function: fn_t2p_rt_node_ticks_ts_jsNodeNextTick_374__1ec5ad7294"
    with state._heap.frame(state, (local_t2p_l8234_df655cf503_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l8234_df655cf503_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _roots.keep(value_3.capacity)
                try:
                    value_3.cells.append(_Cell(value_4))
                    value_6 = _roots.keep(len(value_3.cells))
                    value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
                    if value_3.capacity != value_5:
                        value_3.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_ticks_ts_jsNodeTicksPending__10d6d9acdd(state) -> bool:
    "Generated function: fn_t2p_rt_node_ticks_ts_jsNodeTicksPending__10d6d9acdd"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.get()
            value_2 = state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = len(value_3.cells)
            value_5 = int(value_4) & ((1 << 64) - 1)
            value_6 = float(value_5)
            value_7 = value_1 < value_6
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_ticks_ts_jsNodeTicksRetire_5_16ad2cddfc(state) -> None:
    "Generated function: fn_t2p_rt_node_ticks_ts_jsNodeTicksRetire_5_16ad2cddfc"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l8235_d5ba41557c_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l8235_d5ba41557c_1)
                    value_4 = _roots.keep(value_3)
                state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.value = value_4
            try:
                state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.value = 0.0
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a = False
def fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, local_t2p_l8236_c875fe204b_0) -> None:
    "Generated function: fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a"
    global _linked_fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a = True
    with state._heap.frame(state, (local_t2p_l8236_c875fe204b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_node_ticks_ts_running_311____aff500215d.get()
                value_3 = value_2
                if not value_2:
                    value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021(state)
                    value_3 = value_4
                if value_3:
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            try:
                state.global_t2p_rt_node_ticks_ts_running_311____aff500215d.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l8236_c875fe204b_0.get()
                            if value_7:
                                with _roots.heap.statement_context:
                                    value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_9 = True
                                    finally:
                                        _roots.heap.poll()
                                    if not value_9:
                                        break
                                    try:
                                        def value_10():
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_11 = state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.get()
                                                        value_12 = state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.get()
                                                        if value_12 is None:
                                                            raise PortableFault(1, None)
                                                        value_13 = value_12.get()
                                                        value_14 = len(value_13.cells)
                                                        value_15 = int(value_14) & ((1 << 64) - 1)
                                                        value_16 = float(value_15)
                                                        value_17 = value_11 < value_16
                                                        value_18 = value_17
                                                    finally:
                                                        _roots.heap.poll()
                                                    if not value_18:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_19 = state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.get()
                                                                if value_19 is None:
                                                                    raise PortableFault(1, None)
                                                                value_20 = value_19.get()
                                                                value_21 = state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.get()
                                                                value_22 = value_21
                                                                if math.isnan(value_22):
                                                                    value_22 = 0
                                                                elif math.isinf(value_22):
                                                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                                                else:
                                                                    value_22 = int(value_22)
                                                                value_23 = int(value_22) & ((1 << 64) - 1)
                                                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                                                    raise PortableFault(1, None)
                                                                value_24 = value_20.cells[value_23].get()
                                                                local_t2p_l8237_f5933bda89_24 = _roots.bind(_Cell(value_24))
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.statement_context:
                                                                value_26 = _roots.keep(None)
                                                                try:
                                                                    value_28 = state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.get()
                                                                    _roots.operands[-1].append(value_28)
                                                                    if value_28 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_29 = value_28.get()
                                                                    _roots.operands[-1].append(value_29)
                                                                    value_27 = value_29
                                                                except PortableFault as value_30:
                                                                    value_26 = value_30
                                                                    value_27 = None
                                                                value_31 = state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.get()
                                                                value_32 = _roots.keep(value_31)
                                                                if math.isnan(value_32):
                                                                    value_32 = 0
                                                                elif math.isinf(value_32):
                                                                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                                                else:
                                                                    value_32 = int(value_32)
                                                                value_33 = int(value_32) & ((1 << 64) - 1)
                                                                def value_34():
                                                                    def invoke():
                                                                        return fn_t2p_rt_node_ticks_ts_emptyTick_336____d8ee5ae549(state)
                                                                    def clone():
                                                                        return value_34()
                                                                    return _Function(fn_t2p_rt_node_ticks_ts_emptyTick_336____d8ee5ae549, invoke, clone, state._function_code(fn_t2p_rt_node_ticks_ts_emptyTick_336____d8ee5ae549), (state, ))
                                                                value_35 = _roots.keep(value_34())
                                                                if value_26 is not None:
                                                                    raise value_26
                                                                if value_33 < 0 or value_33 >= len(value_27.cells):
                                                                    raise PortableFault(1, None)
                                                                value_27.cells[value_33].value = value_35
                                                            try:
                                                                value_36 = state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.get()
                                                                value_37 = value_36 + 1.0
                                                                state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.value = value_37
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.statement_context:
                                                                value_38 = local_t2p_l8237_f5933bda89_24.get()
                                                                _roots.operands[-1].append(value_38)
                                                                if value_38 is None:
                                                                    raise PortableFault(1, None)
                                                                value_39 = value_38.invoke()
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
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_40 = _Vector([], 0)
                                                        local_t2p_l8238_39977167b5_40 = _roots.bind(_Cell(value_40))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_42 = _roots.keep(local_t2p_l8238_39977167b5_40)
                                                    value_43 = _roots.keep(value_42)
                                                state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.value = value_43
                                            try:
                                                state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.value = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
                                            with _roots.heap.statement_context:
                                                value_45 = state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.get()
                                                value_46 = state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.get()
                                                _roots.operands[-1].append(value_46)
                                                if value_46 is None:
                                                    raise PortableFault(1, None)
                                                value_47 = value_46.get()
                                                _roots.operands[-1].append(value_47)
                                                value_48 = _roots.keep(len(value_47.cells))
                                                value_49 = int(value_48) & ((1 << 64) - 1)
                                                value_50 = float(value_49)
                                                value_51 = value_45 < value_50
                                                if value_51:
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009(state)
                                            with _roots.heap.statement_context:
                                                value_53 = state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.get()
                                                value_54 = state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.get()
                                                _roots.operands[-1].append(value_54)
                                                if value_54 is None:
                                                    raise PortableFault(1, None)
                                                value_55 = value_54.get()
                                                _roots.operands[-1].append(value_55)
                                                value_56 = _roots.keep(len(value_55.cells))
                                                value_57 = int(value_56) & ((1 << 64) - 1)
                                                value_58 = float(value_57)
                                                value_59 = value_53 == value_58
                                                value_60 = value_59
                                                if value_59:
                                                    value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsJobsPending_289503____435b8def4e(state)
                                                    value_62 = _roots.keep(not (value_61))
                                                    value_60 = value_62
                                                if value_60:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                        value_10()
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
                    except _Thrown as value_6:
                        raise
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            with _roots.heap.statement_context:
                                value_63 = state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.get()
                                value_64 = state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.get()
                                _roots.operands[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = _roots.keep(len(value_65.cells))
                                value_67 = int(value_66) & ((1 << 64) - 1)
                                value_68 = float(value_67)
                                value_69 = value_63 == value_68
                                if value_69:
                                    with _roots.heap.statement_context:
                                        def value_70():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_71 = _Vector([], 0)
                                                    local_t2p_l8239_f1d10d13de_71 = _roots.bind(_Cell(value_71))
                                                finally:
                                                    _roots.heap.poll()
                                                value_73 = _roots.keep(local_t2p_l8239_f1d10d13de_71)
                                                value_74 = _roots.keep(value_73)
                                            return value_74
                                        value_75 = _roots.keep(value_70())
                                        state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.value = value_75
                                    try:
                                        state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.value = 0.0
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            try:
                                state.global_t2p_rt_node_ticks_ts_running_311____aff500215d.value = False
                            finally:
                                _roots.heap.poll()
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_ticks_ts_ticks_272___initial_421f2c7054(state):
    "Generated function: fn_t2p_rt_node_ticks_ts_ticks_272___initial_421f2c7054"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45829_1427191a85_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45829_1427191a85_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_ticks_ts_cursor_296___initia_446ee4af67(state) -> float:
    "Generated function: fn_t2p_rt_node_ticks_ts_cursor_296___initia_446ee4af67"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_ticks_ts_running_311___initi_f96184bb7f(state) -> bool:
    "Generated function: fn_t2p_rt_node_ticks_ts_running_311___initi_f96184bb7f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_73e85b966d(state):
    "Generated function: fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_73e85b966d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_ticks_ts_ticks_272___initial_421f2c7054(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_ab132a327d(state) -> float:
    "Generated function: fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_ab132a327d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_ticks_ts_cursor_296___initia_446ee4af67(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_26a3b5be46(state) -> bool:
    "Generated function: fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_26a3b5be46"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_ticks_ts_running_311___initi_f96184bb7f(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
