# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_session_ts_run_913____f9c8641c29 = False
def fn_t2p_rt_node_session_ts_run_913____f9c8641c29(state, local_t2p_l9540_9a97621355_0) -> bool:
    "Generated function: fn_t2p_rt_node_session_ts_run_913____f9c8641c29"
    global _linked_fn_t2p_rt_node_session_ts_run_913____f9c8641c29, unit_3003be1928d5, unit_40e26e1aaafd, unit_6b7758a62fb4, unit_73e301235121, unit_8e554d95005e, unit_a3368f93cc37, unit_e17f2f9c3af6, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_session_ts_run_913____f9c8641c29:
        from pcc_node_runtime.runtime.units.runtime_source import node_child_tasks_575ab070fe as unit_3003be1928d5
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_node_runtime.runtime.units.runtime_source import node_timers_1c3a539749 as unit_a3368f93cc37
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_session_ts_run_913____f9c8641c29 = True
    with state._heap.frame(state, (local_t2p_l9540_9a97621355_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_node_session_ts_running_867____27d83f4870.get()
                value_3 = value_2
                if not value_2:
                    value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021(state)
                    value_3 = value_4
                if value_3:
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = state.global_t2p_rt_node_session_ts_retired_887____af19988d7c.get()
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: the Node source session has already retired")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            try:
                state.global_t2p_rt_node_session_ts_running_867____27d83f4870.value = True
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l9541_243313d2cc_7 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_9 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l9540_9a97621355_0.get()
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_12)
                        with _roots.heap.statement_context:
                            value_14 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a(state)
                        with _roots.heap.statement_context:
                            value_15 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimersRun_43_9dfc5d00d6(state)
                            if value_15:
                                try:
                                    local_t2p_l9541_243313d2cc_7 = True
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_16 = _Cell(False)
                                    _roots.operands[-1].append(value_16)
                                    value_17 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_16)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_18 = True
                                    finally:
                                        _roots.heap.poll()
                                    if not value_18:
                                        break
                                    try:
                                        def value_19():
                                            nonlocal local_t2p_l9541_243313d2cc_7
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_20 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeEpoch_603____cb5d4be60f(state)
                                                    _roots.operands[-1].append(value_20)
                                                    local_t2p_l9542_08d6d37aa3_20 = _roots.bind(_Cell(value_20))
                                                with _roots.heap.statement_context:
                                                    value_22 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTasksReferenc_d30fc16c3f(state)
                                                    value_23 = _roots.keep(not (value_22))
                                                    value_24 = value_23
                                                    if value_23:
                                                        value_25 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6bd670c99a(state)
                                                        value_26 = _roots.keep(not (value_25))
                                                        value_24 = value_26
                                                    value_27 = value_24
                                                    if value_24:
                                                        value_28 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimersRefere_d6d9c32ed5(state)
                                                        value_29 = _roots.keep(not (value_28))
                                                        value_27 = value_29
                                                    if value_27:
                                                        with _roots.heap.statement_context:
                                                            value_30 = local_t2p_l9541_243313d2cc_7
                                                            raise _Return(value_30)
                                                    else:
                                                        pass
                                                try:
                                                    local_t2p_l9541_243313d2cc_7 = True
                                                finally:
                                                    _roots.heap.poll()
                                                try:
                                                    local_t2p_l9543_3417cb676a_30 = False
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_32 = unit_3003be1928d5.fn_t2p_rt_node_child_tasks_ts_jsNodeChildre_ed9c39f213(state)
                                                with _roots.heap.statement_context:
                                                    value_33 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTasksPending__f5ad4f9e46(state)
                                                    if value_33:
                                                        with _roots.heap.statement_context:
                                                            value_34 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskTurn_7052_34a78d239e(state)
                                                        try:
                                                            local_t2p_l9543_3417cb676a_30 = True
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_35 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_199e3f8193(state)
                                                    if value_35:
                                                        try:
                                                            local_t2p_l9543_3417cb676a_30 = True
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_36 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a(state)
                                                with _roots.heap.statement_context:
                                                    value_37 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimersRun_43_9dfc5d00d6(state)
                                                    if value_37:
                                                        with _roots.heap.statement_context:
                                                            value_38 = _Cell(False)
                                                            _roots.operands[-1].append(value_38)
                                                            value_39 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_38)
                                                        try:
                                                            local_t2p_l9543_3417cb676a_30 = True
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_40 = local_t2p_l9543_3417cb676a_30
                                                    value_41 = _roots.keep(not (value_40))
                                                    if value_41:
                                                        with _roots.heap.statement_context:
                                                            value_42 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimersPendin_b9e0a8b6b9(state)
                                                            if value_42:
                                                                with _roots.heap.statement_context:
                                                                    value_43 = local_t2p_l9542_08d6d37aa3_20.get()
                                                                    _roots.operands[-1].append(value_43)
                                                                    value_44 = _Cell(value_43)
                                                                    _roots.operands[-1].append(value_44)
                                                                    value_45 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimersDeadli_8263645e57(state)
                                                                    _roots.operands[-1].append(value_45)
                                                                    value_46 = _Cell(value_45)
                                                                    _roots.operands[-1].append(value_46)
                                                                    value_47 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeWaitUntil_10_1dd7b52f1c(state, value_44, value_46)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_48 = local_t2p_l9542_08d6d37aa3_20.get()
                                                                    _roots.operands[-1].append(value_48)
                                                                    value_49 = _Cell(value_48)
                                                                    _roots.operands[-1].append(value_49)
                                                                    value_50 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeWait_753____46d40cafd2(state, value_49)
                                                    else:
                                                        pass
                                        value_19()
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
                    except _Thrown as value_10:
                        raise
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            try:
                                state.global_t2p_rt_node_session_ts_running_867____27d83f4870.value = False
                            finally:
                                _roots.heap.poll()
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_session_ts_release_2323____38097f6378 = False
def fn_t2p_rt_node_session_ts_release_2323____38097f6378(state) -> None:
    "Generated function: fn_t2p_rt_node_session_ts_release_2323____38097f6378"
    global _linked_fn_t2p_rt_node_session_ts_release_2323____38097f6378, unit_40e26e1aaafd, unit_6b7758a62fb4, unit_a3368f93cc37, unit_e17f2f9c3af6
    if not _linked_fn_t2p_rt_node_session_ts_release_2323____38097f6378:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_node_runtime.runtime.units.runtime_source import node_timers_1c3a539749 as unit_a3368f93cc37
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        _linked_fn_t2p_rt_node_session_ts_release_2323____38097f6378 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_session_ts_retired_887____af19988d7c.get()
                if value_1:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                state.global_t2p_rt_node_session_ts_retired_887____af19988d7c.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_2 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_ab8dbfee4b(state)
            with _roots.heap.statement_context:
                value_3 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimersRetire_2243ed7e08(state)
            with _roots.heap.statement_context:
                value_4 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTasksRetire_4_c52072332a(state)
            with _roots.heap.statement_context:
                value_5 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeTicksRetire_5_16ad2cddfc(state)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_session_ts_jsNodeSessionOwns_431837b369(state) -> bool:
    "Generated function: fn_t2p_rt_node_session_ts_jsNodeSessionOwns_431837b369"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_node_session_ts_installed_845____9265bd119b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4 = False
def fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4(state) -> None:
    "Generated function: fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4"
    global _linked_fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4, unit_73e301235121, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_session_ts_retired_887____af19988d7c.get()
                if value_1:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("t2p: the Node source session has already retired")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                        _roots.operands[-1].append(value_3)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_node_session_ts_installed_845____9265bd119b.get()
                if value_4:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                state.global_t2p_rt_node_session_ts_installed_845____9265bd119b.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                def value_5():
                    def invoke(argument0):
                        return fn_t2p_rt_node_session_ts_run_913____f9c8641c29(state, _Cell(argument0))
                    def clone():
                        return value_5()
                    return _Function(fn_t2p_rt_node_session_ts_run_913____f9c8641c29, invoke, clone, state._function_code(fn_t2p_rt_node_session_ts_run_913____f9c8641c29), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke():
                        return fn_t2p_rt_node_session_ts_release_2323____38097f6378(state)
                    def clone():
                        return value_8()
                    return _Function(fn_t2p_rt_node_session_ts_release_2323____38097f6378, invoke, clone, state._function_code(fn_t2p_rt_node_session_ts_release_2323____38097f6378), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsInstallHostSession_2902_0acd7a38b6(state, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_session_ts_installed_845___i_d08c1526ac(state) -> bool:
    "Generated function: fn_t2p_rt_node_session_ts_installed_845___i_d08c1526ac"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_session_ts_running_867___ini_4dddedd424(state) -> bool:
    "Generated function: fn_t2p_rt_node_session_ts_running_867___ini_4dddedd424"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_session_ts_retired_887___ini_16b19c065d(state) -> bool:
    "Generated function: fn_t2p_rt_node_session_ts_retired_887___ini_16b19c065d"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_session_ts_t2p_u7432705f7274_f33a809af7(state) -> bool:
    "Generated function: fn_t2p_rt_node_session_ts_t2p_u7432705f7274_f33a809af7"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_session_ts_installed_845___i_d08c1526ac(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_session_ts_t2p_u7432705f7274_c0c21ad7f1(state) -> bool:
    "Generated function: fn_t2p_rt_node_session_ts_t2p_u7432705f7274_c0c21ad7f1"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_session_ts_running_867___ini_4dddedd424(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_session_ts_t2p_u7432705f7274_536e29298e(state) -> bool:
    "Generated function: fn_t2p_rt_node_session_ts_t2p_u7432705f7274_536e29298e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_session_ts_retired_887___ini_16b19c065d(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
