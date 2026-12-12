# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_child_tasks_ts_JsOwnedChild__ea5d241eba(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566363336383639366336343566373436313733366237333566373437335f733461373334663737366536353634343336383639366336343566333533313335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(1)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(2)

    @property
    def _slot_deliver_fa2dcc2381(self):
        return self._cell(3)

    @property
    def _slot_closed_c3eefb58d7(self):
        return self._cell(4)

def fn_t2p_rt_node_child_tasks_ts_untrack_677___9984ff6b4d(state, local_t2p_l9503_057f2f98cb_0) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_untrack_677___9984ff6b4d"
    with state._heap.frame(state, (local_t2p_l9503_057f2f98cb_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l9504_6c085b3fbf_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l9504_6c085b3fbf_2)
                    value_5 = _roots.keep(value_4)
                local_t2p_l9505_c0b136df02_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9506_e119c943aa_6 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l9506_e119c943aa_6
                            value_9 = state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            _roots.heap.poll()
                        if not value_15:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_16 = state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504.get()
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l9506_e119c943aa_6
                                value_19 = _roots.keep(value_18)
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
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l9503_057f2f98cb_0.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _reference_identity(value_21) != _reference_identity(value_22)
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = local_t2p_l9505_c0b136df02_5.get()
                                        _roots.operands[-1].append(value_24)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        _roots.operands[-1].append(value_25)
                                        value_26 = state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504.get()
                                        _roots.operands[-1].append(value_26)
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        _roots.operands[-1].append(value_27)
                                        value_28 = local_t2p_l9506_e119c943aa_6
                                        value_29 = _roots.keep(value_28)
                                        if math.isnan(value_29):
                                            value_29 = 0
                                        elif math.isinf(value_29):
                                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                        else:
                                            value_29 = int(value_29)
                                        value_30 = int(value_29) & ((1 << 64) - 1)
                                        if value_30 < 0 or value_30 >= len(value_27.cells):
                                            raise PortableFault(1, None)
                                        value_31 = value_27.cells[value_30].get()
                                        _roots.operands[-1].append(value_31)
                                        value_32 = _roots.keep(value_25.capacity)
                                        try:
                                            value_25.cells.append(_Cell(value_31))
                                            value_33 = _roots.keep(len(value_25.cells))
                                            value_25.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                            if value_25.capacity != value_32:
                                                value_25.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l9506_e119c943aa_6
                                value_35 = value_34 + 1.0
                                local_t2p_l9506_e119c943aa_6 = value_35
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_36 = local_t2p_l9505_c0b136df02_5.get()
                state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504.value = value_36
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_jsNodeChildre_ed9c39f213 = False
def fn_t2p_rt_node_child_tasks_ts_jsNodeChildre_ed9c39f213(state) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_jsNodeChildre_ed9c39f213"
    global _linked_fn_t2p_rt_node_child_tasks_ts_jsNodeChildre_ed9c39f213, unit_3059049e9250, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_node_child_tasks_ts_jsNodeChildre_ed9c39f213:
        from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_node_child_tasks_ts_jsNodeChildre_ed9c39f213 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9507_5df003c22c_0 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_2 = local_t2p_l9507_5df003c22c_0
                            value_3 = state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504.get()
                            if value_3 is None:
                                raise PortableFault(1, None)
                            value_4 = value_3.get()
                            value_5 = len(value_4.cells)
                            value_6 = int(value_5) & ((1 << 64) - 1)
                            value_7 = float(value_6)
                            value_8 = value_2 < value_7
                            value_9 = value_8
                        finally:
                            _roots.heap.poll()
                        if not value_9:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504.get()
                                    if value_10 is None:
                                        raise PortableFault(1, None)
                                    value_11 = value_10.get()
                                    value_12 = local_t2p_l9507_5df003c22c_0
                                    value_13 = value_12
                                    if math.isnan(value_13):
                                        value_13 = 0
                                    elif math.isinf(value_13):
                                        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                                    else:
                                        value_13 = int(value_13)
                                    value_14 = int(value_13) & ((1 << 64) - 1)
                                    if value_14 < 0 or value_14 >= len(value_11.cells):
                                        raise PortableFault(1, None)
                                    value_15 = value_11.cells[value_14].get()
                                    local_t2p_l9508_3b708f8514_15 = _roots.bind(_Cell(value_15))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_17 = local_t2p_l9508_3b708f8514_15.get()
                                    _roots.operands[-1].append(value_17)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    _roots.operands[-1].append(value_18)
                                    value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                    value_20 = value_19 != 0.0
                                    value_21 = value_20
                                    if value_20:
                                        value_22 = local_t2p_l9508_3b708f8514_15.get()
                                        _roots.operands[-1].append(value_22)
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        _roots.operands[-1].append(value_23)
                                        value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                                        _roots.operands[-1].append(value_24)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        _roots.operands[-1].append(value_25)
                                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                        value_27 = value_26 == 0.0
                                        value_21 = value_27
                                    if value_21:
                                        def value_28():
                                            nonlocal local_t2p_l9507_5df003c22c_0
                                            with _roots.heap.statement_context:
                                                value_29 = _roots.keep(None)
                                                try:
                                                    value_31 = local_t2p_l9508_3b708f8514_15.get()
                                                    _roots.operands[-1].append(value_31)
                                                    if value_31 is None:
                                                        raise PortableFault(1, None)
                                                    value_32 = value_31.get()
                                                    _roots.operands[-1].append(value_32)
                                                    value_30 = value_32
                                                except PortableFault as value_33:
                                                    value_29 = value_33
                                                    value_30 = None
                                                value_34 = local_t2p_l9508_3b708f8514_15.get()
                                                _roots.operands[-1].append(value_34)
                                                if value_34 is None:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34.get()
                                                _roots.operands[-1].append(value_35)
                                                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                                value_37 = _Cell(value_36)
                                                _roots.operands[-1].append(value_37)
                                                value_38 = unit_3059049e9250.fn_t2p_rt_host_child_ts_hostChildPoll_888___2b28d9efa1(state, value_37)
                                                _roots.operands[-1].append(value_38)
                                                if value_29 is not None:
                                                    raise value_29
                                                value_30._cell(2).value = value_38
                                        value_28()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_39 = local_t2p_l9508_3b708f8514_15.get()
                                    _roots.operands[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _roots.operands[-1].append(value_40)
                                    value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                    _roots.operands[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _roots.operands[-1].append(value_42)
                                    value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                                    value_44 = value_43 != 0.0
                                    if value_44:
                                        def value_45():
                                            nonlocal local_t2p_l9507_5df003c22c_0
                                            with _roots.heap.statement_context:
                                                value_46 = local_t2p_l9508_3b708f8514_15.get()
                                                _roots.operands[-1].append(value_46)
                                                if value_46 is None:
                                                    raise PortableFault(1, None)
                                                value_47 = value_46.get()
                                                _roots.operands[-1].append(value_47)
                                                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                                _roots.operands[-1].append(value_48)
                                                value_49 = _Cell(value_48)
                                                _roots.operands[-1].append(value_49)
                                                value_50 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskSignal_20_34e3c5f709(state, value_49)
                                        value_45()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_51 = local_t2p_l9507_5df003c22c_0
                                value_52 = value_51 + 1.0
                                local_t2p_l9507_5df003c22c_0 = value_52
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a = False
def fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a(state):
    "Generated function: fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a"
    global _linked_fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a, unit_3059049e9250
    if not _linked_fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a:
        from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
        _linked_fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = _Vector([], 0)
                                local_t2p_l9509_0de0e29da7_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l9509_0de0e29da7_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _roots.keep(unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(0.0, value_4, 0.0, 0.0))
                        local_t2p_l9510_24237ae127_5 = _roots.bind(_Cell(value_5))
                    value_7 = _roots.keep(local_t2p_l9510_24237ae127_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_child_tasks_ts_discard_1163__6304849980(state, local_t2p_l9511_5b7bc94e02_0) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_discard_1163__6304849980"
    with state._heap.frame(state, (local_t2p_l9511_5b7bc94e02_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_retire_1210___e5354d8b34 = False
def fn_t2p_rt_node_child_tasks_ts_retire_1210___e5354d8b34(state, local_t2p_l9512_695ec753ad_0) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_retire_1210___e5354d8b34"
    global _linked_fn_t2p_rt_node_child_tasks_ts_retire_1210___e5354d8b34, unit_3059049e9250
    if not _linked_fn_t2p_rt_node_child_tasks_ts_retire_1210___e5354d8b34:
        from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
        _linked_fn_t2p_rt_node_child_tasks_ts_retire_1210___e5354d8b34 = True
    with state._heap.frame(state, (local_t2p_l9512_695ec753ad_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l9512_695ec753ad_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                local_t2p_l9513_7617645372_4 = value_4
            finally:
                _roots.heap.poll()
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l9512_695ec753ad_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(0).value = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l9512_695ec753ad_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                if value_11 is not None:
                    raise value_11
                value_12._cell(4).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    value_18 = local_t2p_l9512_695ec753ad_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a(state)
                _roots.operands[-1].append(value_21)
                if value_16 is not None:
                    raise value_16
                value_17._cell(2).value = value_21
            with _roots.heap.statement_context:
                value_22 = _roots.keep(None)
                try:
                    value_24 = local_t2p_l9512_695ec753ad_0.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                def value_27():
                    def invoke(argument0):
                        return fn_t2p_rt_node_child_tasks_ts_discard_1163__6304849980(state, _Cell(argument0))
                    def clone():
                        return value_27()
                    return _Function(fn_t2p_rt_node_child_tasks_ts_discard_1163__6304849980, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_discard_1163__6304849980), (state, ))
                value_28 = _roots.keep(value_27())
                if value_22 is not None:
                    raise value_22
                value_23._cell(3).value = value_28
            with _roots.heap.statement_context:
                value_29 = local_t2p_l9512_695ec753ad_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = fn_t2p_rt_node_child_tasks_ts_untrack_677___9984ff6b4d(state, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l9513_7617645372_4
                value_33 = value_32 != 0.0
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l9513_7617645372_4
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_3059049e9250.fn_t2p_rt_host_child_ts_hostChildRelease_11_c4198f82aa(state, value_35)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_jsOwnNativeCh_f2268cc05c = False
def fn_t2p_rt_node_child_tasks_ts_jsOwnNativeCh_f2268cc05c(state, local_t2p_l9514_1476cc652c_0, local_t2p_l9515_fdc9adbb9a_1, local_t2p_l9516_0e72132e82_2):
    "Generated function: fn_t2p_rt_node_child_tasks_ts_jsOwnNativeCh_f2268cc05c"
    global _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnNativeCh_f2268cc05c, unit_40e26e1aaafd, unit_6f99ff2b8ed8, unit_73e301235121, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnNativeCh_f2268cc05c:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        from pcc_node_runtime.runtime.units.runtime_source import node_session_f4c2cc06d6 as unit_6f99ff2b8ed8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnNativeCh_f2268cc05c = True
    with state._heap.frame(state, (local_t2p_l9514_1476cc652c_0, local_t2p_l9515_fdc9adbb9a_1, local_t2p_l9516_0e72132e82_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9514_1476cc652c_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = value_6 != ""
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l9514_1476cc652c_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
                    value_12 = value_11 == 0.0
                    value_8 = value_12
                if value_8:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: child task requires a successfully owned process")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                    with _roots.heap.statement_context:
                        raise _Thrown("_exception_c4c6dfa582008f", "", False)
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4(state)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l9517_63e59f8910_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    value_18 = _roots.keep(local_t2p_l9517_63e59f8910_16)
                    value_19 = _roots.keep(value_18)
                local_t2p_l9518_ae6dcf63da_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l9518_ae6dcf63da_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0):
                    def invoke():
                        return fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4(state, capture0)
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        return value_23(value_25)
                    return _Function(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4), (state, capture0,))
                value_26 = _roots.keep(value_23(value_22))
                local_t2p_l9519_419d5f513f_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                value_28 = local_t2p_l9519_419d5f513f_26.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l9519_419d5f513f_26.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l9518_ae6dcf63da_19.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                def value_34(capture0):
                    def invoke():
                        return fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf(state, capture0)
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskInbox_186_d1b9b04e05(state, value_29, value_31, value_38)
                _roots.operands[-1].append(value_39)
                local_t2p_l9520_f3418bde9d_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCurrentExecutionScope_1_4478b9ad20(state)
                _roots.operands[-1].append(value_41)
                local_t2p_l9521_b39e5eb52e_41 = _roots.bind(_Cell(value_41))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_43 = local_t2p_l9514_1476cc652c_0.get()
                        _roots.operands[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                        value_46 = local_t2p_l9520_f3418bde9d_39.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a(state)
                        _roots.operands[-1].append(value_47)
                        value_48 = local_t2p_l9516_0e72132e82_2.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = local_t2p_l9521_b39e5eb52e_41.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        def value_52(capture0, capture1):
                            def invoke(argument2):
                                return fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_c3c42dbdea(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_53 = capture0.get()
                                value_54 = value_53.clone() if value_53 is not None else None
                                value_55 = _Cell(value_54)
                                value_56 = capture1.get()
                                value_57 = _Cell(value_56)
                                return value_52(value_55, value_57)
                            return _Function(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_c3c42dbdea, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_c3c42dbdea), (state, capture0, capture1,))
                        value_58 = _roots.keep(value_52(value_49, value_51))
                        value_59 = _roots.keep(Type_t2p_rt_node_child_tasks_ts_JsOwnedChild__ea5d241eba(value_45, value_46, value_47, value_58, False))
                        local_t2p_l9522_8dec0ef0b2_59 = _roots.bind(_Cell(value_59))
                    value_61 = _roots.keep(local_t2p_l9522_8dec0ef0b2_59)
                    value_62 = _roots.keep(value_61)
                local_t2p_l9523_a6556bbe1a_62 = _roots.bind(_Cell(value_62))
            with _roots.heap.statement_context:
                value_64 = local_t2p_l9518_ae6dcf63da_19.get()
                _roots.operands[-1].append(value_64)
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l9523_a6556bbe1a_62.get()
                _roots.operands[-1].append(value_66)
                value_67 = _roots.keep(value_65.capacity)
                try:
                    value_65.cells.append(_Cell(value_66))
                    value_68 = _roots.keep(len(value_65.cells))
                    value_65.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                    if value_65.capacity != value_67:
                        value_65.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_69 = state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504.get()
                _roots.operands[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _roots.operands[-1].append(value_70)
                value_71 = local_t2p_l9523_a6556bbe1a_62.get()
                _roots.operands[-1].append(value_71)
                value_72 = _roots.keep(value_70.capacity)
                try:
                    value_70.cells.append(_Cell(value_71))
                    value_73 = _roots.keep(len(value_70.cells))
                    value_70.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                    if value_70.capacity != value_72:
                        value_70.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_74 = None
                try:
                    value_76 = local_t2p_l9520_f3418bde9d_39.get()
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76.get()
                    value_75 = value_77
                except PortableFault as value_78:
                    value_74 = value_78
                    value_75 = None
                value_79 = local_t2p_l9515_fdc9adbb9a_1.get()
                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                if value_74 is not None:
                    raise value_74
                value_75._cell(6).value = _storage._store_37f69ecb266d05(value_75._cell(6).value, value_80)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_81 = _roots.keep(None)
                try:
                    value_83 = local_t2p_l9520_f3418bde9d_39.get()
                    _roots.operands[-1].append(value_83)
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83.get()
                    _roots.operands[-1].append(value_84)
                    value_82 = value_84
                except PortableFault as value_85:
                    value_81 = value_85
                    value_82 = None
                value_86 = local_t2p_l9523_a6556bbe1a_62.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                def value_88(capture0):
                    def invoke():
                        return fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_9410313ab7(state, capture0)
                    def clone():
                        value_89 = capture0.get()
                        value_90 = _Cell(value_89)
                        return value_88(value_90)
                    return _Function(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_9410313ab7, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_9410313ab7), (state, capture0,))
                value_91 = _roots.keep(value_88(value_87))
                if value_81 is not None:
                    raise value_81
                value_82._cell(7).value = value_91
            with _roots.heap.statement_context:
                value_92 = local_t2p_l9520_f3418bde9d_39.get()
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(True)
                _roots.operands[-1].append(value_94)
                value_95 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskRef_2672__12d31cb3e5(state, value_93, value_94)
            with _roots.heap.statement_context:
                value_96 = local_t2p_l9520_f3418bde9d_39.get()
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskStart_240_b580f8fb4e(state, value_97)
            with _roots.heap.statement_context:
                value_99 = local_t2p_l9523_a6556bbe1a_62.get()
                _roots.operands[-1].append(value_99)
                raise _Return(value_99)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_jsOwnedChildS_cc4e84f47b = False
def fn_t2p_rt_node_child_tasks_ts_jsOwnedChildS_cc4e84f47b(state, local_t2p_l9524_4d70b2983f_0, local_t2p_l9525_5b3cada924_1) -> bool:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_jsOwnedChildS_cc4e84f47b"
    global _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnedChildS_cc4e84f47b, unit_3059049e9250
    if not _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnedChildS_cc4e84f47b:
        from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
        _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnedChildS_cc4e84f47b = True
    with state._heap.frame(state, (local_t2p_l9524_4d70b2983f_0, local_t2p_l9525_5b3cada924_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9524_4d70b2983f_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = value_5 == 0.0
                if value_6:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9524_4d70b2983f_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9525_5b3cada924_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_3059049e9250.fn_t2p_rt_host_child_ts_hostChildSignal_986_7ad6bf2d5e(state, value_10, value_12)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_jsOwnedChildC_4296a71bb8 = False
def fn_t2p_rt_node_child_tasks_ts_jsOwnedChildC_4296a71bb8(state, local_t2p_l9526_a2c53f4709_0) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_jsOwnedChildC_4296a71bb8"
    global _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnedChildC_4296a71bb8, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnedChildC_4296a71bb8:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_node_child_tasks_ts_jsOwnedChildC_4296a71bb8 = True
    with state._heap.frame(state, (local_t2p_l9526_a2c53f4709_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9526_a2c53f4709_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                if value_4:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9526_a2c53f4709_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_node_child_tasks_ts_retire_1210___e5354d8b34(state, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9526_a2c53f4709_0.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_d152da58e5(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_d152da58e5, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_d152da58e5), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskClose_337_f9cef76730(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4 = False
def fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4(state, local_t2p_l9527_07c13327dd_0) -> float:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4"
    global _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4, unit_3059049e9250
    if not _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4:
        from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
        _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_89fe436dc4 = True
    with state._heap.frame(state, (local_t2p_l9527_07c13327dd_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l9527_07c13327dd_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = 0.0
                if math.isnan(value_4):
                    value_4 = 0
                elif math.isinf(value_4):
                    value_4 = ((1 << 64) - 1) if value_4 > 0 else 0
                else:
                    value_4 = int(value_4)
                value_5 = int(value_4) & ((1 << 64) - 1)
                if value_5 < 0 or value_5 >= len(value_3.cells):
                    raise PortableFault(1, None)
                value_6 = value_3.cells[value_5].get()
                local_t2p_l9528_d7018e32c2_6 = _roots.bind(_Cell(value_6))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9528_d7018e32c2_6.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = value_10 != 0.0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l9528_d7018e32c2_6.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                    value_18 = value_17 == 0.0
                    value_12 = value_18
                if value_12:
                    with _roots.heap.statement_context:
                        value_19 = _roots.keep(None)
                        try:
                            value_21 = local_t2p_l9528_d7018e32c2_6.get()
                            _roots.operands[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _roots.operands[-1].append(value_22)
                            value_20 = value_22
                        except PortableFault as value_23:
                            value_19 = value_23
                            value_20 = None
                        value_24 = local_t2p_l9528_d7018e32c2_6.get()
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_3059049e9250.fn_t2p_rt_host_child_ts_hostChildPoll_888___2b28d9efa1(state, value_27)
                        _roots.operands[-1].append(value_28)
                        if value_19 is not None:
                            raise value_19
                        value_20._cell(2).value = value_28
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l9528_d7018e32c2_6.get()
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                value_34 = value_33 == 0.0
                if value_34:
                    value_35 = 0.0
                else:
                    value_35 = 1.0
                return value_35
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_1eace90c42(state, local_t2p_l9529_6a15f10ad6_0, local_t2p_l9530_cd0bf03e56_1) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_1eace90c42"
    with state._heap.frame(state, (local_t2p_l9529_6a15f10ad6_0, local_t2p_l9530_cd0bf03e56_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_5 = local_t2p_l9529_6a15f10ad6_0.get()
                            _roots.operands[-1].append(value_5)
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            _roots.operands[-1].append(value_6)
                            value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                            _roots.operands[-1].append(value_7)
                            value_8 = local_t2p_l9530_cd0bf03e56_1.get()
                            _roots.operands[-1].append(value_8)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_9 = value_7.invoke(value_8)
                    except _Thrown as value_4:
                        raise
                except BaseException as value_4:
                    value_3 = value_4
                if not isinstance(value_3, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_3):
                            with _roots.heap.statement_context:
                                value_10 = _roots.keep(None)
                                try:
                                    value_12 = local_t2p_l9529_6a15f10ad6_0.get()
                                    _roots.operands[-1].append(value_12)
                                    if value_12 is None:
                                        raise PortableFault(1, None)
                                    value_13 = value_12.get()
                                    _roots.operands[-1].append(value_13)
                                    value_11 = value_13
                                except PortableFault as value_14:
                                    value_10 = value_14
                                    value_11 = None
                                def value_15():
                                    def invoke(argument0):
                                        return fn_t2p_rt_node_child_tasks_ts_discard_1163__6304849980(state, _Cell(argument0))
                                    def clone():
                                        return value_15()
                                    return _Function(fn_t2p_rt_node_child_tasks_ts_discard_1163__6304849980, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_discard_1163__6304849980), (state, ))
                                value_16 = _roots.keep(value_15())
                                if value_10 is not None:
                                    raise value_10
                                value_11._cell(3).value = value_16
                    except BaseException as value_4:
                        value_3 = value_4
                if value_3 is not None:
                    raise value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf = False
def fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf(state, local_t2p_l9531_1d54a4e35d_0) -> bool:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf"
    global _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf, unit_3059049e9250, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf:
        from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_62b2c29aaf = True
    with state._heap.frame(state, (local_t2p_l9531_1d54a4e35d_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l9531_1d54a4e35d_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = 0.0
                if math.isnan(value_4):
                    value_4 = 0
                elif math.isinf(value_4):
                    value_4 = ((1 << 64) - 1) if value_4 > 0 else 0
                else:
                    value_4 = int(value_4)
                value_5 = int(value_4) & ((1 << 64) - 1)
                if value_5 < 0 or value_5 >= len(value_3.cells):
                    raise PortableFault(1, None)
                value_6 = value_3.cells[value_5].get()
                local_t2p_l9532_7bd37020cc_6 = _roots.bind(_Cell(value_6))
            finally:
                _roots.heap.poll()
            try:
                value_8 = local_t2p_l9532_7bd37020cc_6.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                local_t2p_l9533_7846ba72e1_10 = _roots.bind(_Cell(value_10))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    value_14 = local_t2p_l9532_7bd37020cc_6.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                value_17 = fn_t2p_rt_node_child_tasks_ts_empty_1086____5667d07e9a(state)
                _roots.operands[-1].append(value_17)
                if value_12 is not None:
                    raise value_12
                value_13._cell(2).value = value_17
            with _roots.heap.statement_context:
                value_18 = local_t2p_l9533_7846ba72e1_10.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = value_20 == 0.0
                if value_21:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l9533_7846ba72e1_10.get()
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = value_24 == 6.0
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l9532_7bd37020cc_6.get()
                        _roots.operands[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_3059049e9250.fn_t2p_rt_host_child_ts_hostChildRelease_11_c4198f82aa(state, value_29)
                    try:
                        value_31 = None
                        try:
                            value_33 = local_t2p_l9532_7bd37020cc_6.get()
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_32 = value_34
                        except PortableFault as value_35:
                            value_31 = value_35
                            value_32 = None
                        if value_31 is not None:
                            raise value_31
                        value_32._cell(0).value = 0.0
                    finally:
                        _roots.heap.poll()
                    try:
                        value_36 = None
                        try:
                            value_38 = local_t2p_l9532_7bd37020cc_6.get()
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_37 = value_39
                        except PortableFault as value_40:
                            value_36 = value_40
                            value_37 = None
                        if value_36 is not None:
                            raise value_36
                        value_37._cell(4).value = True
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_41 = local_t2p_l9532_7bd37020cc_6.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = fn_t2p_rt_node_child_tasks_ts_untrack_677___9984ff6b4d(state, value_42)
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l9532_7bd37020cc_6.get()
                        _roots.operands[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = local_t2p_l9532_7bd37020cc_6.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = local_t2p_l9533_7846ba72e1_10.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        def value_52(capture0, capture1):
                            def invoke():
                                return fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_1eace90c42(state, capture0, capture1)
                            def clone():
                                value_53 = capture0.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture1.get()
                                value_56 = _Cell(value_55)
                                return value_52(value_54, value_56)
                            return _Function(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_1eace90c42, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_1eace90c42), (state, capture0, capture1,))
                        value_57 = _roots.keep(value_52(value_49, value_51))
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskClose_337_f9cef76730(state, value_47, value_58)
                else:
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l9532_7bd37020cc_6.get()
                        _roots.operands[-1].append(value_60)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l9533_7846ba72e1_10.get()
                        _roots.operands[-1].append(value_63)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_64 = value_62.invoke(value_63)
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0 = False
def fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0(state, local_t2p_l9534_5e4df4c281_0, local_t2p_l9535_271d7a0af5_1):
    "Generated function: fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0"
    global _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0 = True
    with state._heap.frame(state, (local_t2p_l9534_5e4df4c281_0, local_t2p_l9535_271d7a0af5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9534_5e4df4c281_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l9535_271d7a0af5_1.get()
                _roots.operands[-1].append(value_4)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_5 = value_3.invoke(value_4)
            with _roots.heap.statement_context:
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_c3c42dbdea(state, local_t2p_l9536_797ec3e0b6_0, local_t2p_l9537_203b7e0619_1, local_t2p_l9538_92e07f4010_2) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_c3c42dbdea"
    with state._heap.frame(state, (local_t2p_l9536_797ec3e0b6_0, local_t2p_l9537_203b7e0619_1, local_t2p_l9538_92e07f4010_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9537_203b7e0619_1.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9536_797ec3e0b6_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9538_92e07f4010_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0(state, capture0, capture1)
                    def clone():
                        value_12 = capture0.get()
                        value_13 = value_12.clone() if value_12 is not None else None
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _Cell(value_15)
                        return value_11(value_14, value_16)
                    return _Function(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0, invoke, clone, state._function_code(fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_cc113aafe0), (state, capture0, capture1,))
                value_17 = _roots.keep(value_11(value_8, value_10))
                if value_6 is None:
                    raise PortableFault(1, None)
                value_18 = value_6.invoke(value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_9410313ab7(state, local_t2p_l9539_d1b06635d4_0) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_9410313ab7"
    with state._heap.frame(state, (local_t2p_l9539_d1b06635d4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9539_d1b06635d4_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_node_child_tasks_ts_retire_1210___e5354d8b34(state, value_3)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_d152da58e5(state) -> None:
    "Generated function: fn_t2p_rt_node_child_tasks_ts_t2p_static_fn_d152da58e5"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_child_tasks_ts_owned_644___i_9fccf51946(state):
    "Generated function: fn_t2p_rt_node_child_tasks_ts_owned_644___i_9fccf51946"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45837_1e7c4afa65_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45837_1e7c4afa65_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_child_tasks_ts_t2p_u7432705f_833cf4837a(state):
    "Generated function: fn_t2p_rt_node_child_tasks_ts_t2p_u7432705f_833cf4837a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_child_tasks_ts_owned_644___i_9fccf51946(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
