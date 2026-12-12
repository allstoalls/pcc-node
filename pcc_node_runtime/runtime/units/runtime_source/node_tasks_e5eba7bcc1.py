# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_tasks_ts_JsNodeTaskSource_33_bcfa92dc1d(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566373436313733366237333566373437335f7334613733346536663634363535343631373336623533366637353732363336353566333333333331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_jobs_5d9a17cb70(self):
        return self._cell(0)

    @property
    def _slot_cursor_46a4eebd20(self):
        return self._cell(1)

    @property
    def _slot_scheduled_6aef76c6cb(self):
        return self._cell(2)

    @property
    def _slot_receiving_5edfeacf4e(self):
        return self._cell(3)

    @property
    def _slot_referenced_b310be061b(self):
        return self._cell(4)

    @property
    def _slot_open_2348f99874(self):
        return self._cell(5)

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(6)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(7)

    @property
    def _slot_provider_5c4c196434(self):
        return self._cell(8)

class Type_t2p_rt_node_tasks_ts_JsNodeTaskProvider__55c89161c3(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566373436313733366237333566373437335f7334613733346536663634363535343631373336623530373236663736363936343635373235663331333033303334"
    __slots__ = ()
Type_t2p_rt_node_tasks_ts_JsNodeTaskProvider__55c89161c3._empty_0 = Type_t2p_rt_node_tasks_ts_JsNodeTaskProvider__55c89161c3(0, ())

class Type_t2p_rt_node_tasks_ts_CloseTask_1224____93590e57f3(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566373436313733366237333566373437335f7334333663366637333635353436313733366235663331333233323334"
    __slots__ = ()
Type_t2p_rt_node_tasks_ts_CloseTask_1224____93590e57f3._empty_0 = Type_t2p_rt_node_tasks_ts_CloseTask_1224____93590e57f3(0, ())

def fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff(state) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskSource_15_05c9a045ee = False
def fn_t2p_rt_node_tasks_ts_jsNodeTaskSource_15_05c9a045ee(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskSource_15_05c9a045ee"
    global _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskSource_15_05c9a045ee, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskSource_15_05c9a045ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskSource_15_05c9a045ee = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = _Vector([], 0)
                                local_t2p_l8960_fb71746282_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l8960_fb71746282_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_5)
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff, invoke, clone, state._function_code(fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = Type_t2p_rt_node_tasks_ts_JsNodeTaskProvider__55c89161c3._empty_0
                        _roots.operands[-1].append(value_8)
                        value_9 = _roots.keep(Type_t2p_rt_node_tasks_ts_JsNodeTaskSource_33_bcfa92dc1d(value_4, 0.0, False, False, False, True, value_5, value_7, value_8))
                        local_t2p_l8961_e8b17049f6_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l8961_e8b17049f6_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l8962_44b8ba9174_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l8962_44b8ba9174_12.get()
                _roots.operands[-1].append(value_16)
                value_17 = _roots.keep(value_15.capacity)
                try:
                    value_15.cells.append(_Cell(value_16))
                    value_18 = _roots.keep(len(value_15.cells))
                    value_15.capacity = value_17 if value_18 <= value_17 else max(value_18, max(1, value_17 * 2))
                    if value_15.capacity != value_17:
                        value_15.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_19 = local_t2p_l8962_44b8ba9174_12.get()
                _roots.operands[0].append(value_19)
                return value_19
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTaskInbox_186_d1b9b04e05(state, local_t2p_l8963_183b946f99_0, local_t2p_l8964_7a76c91a2f_1, local_t2p_l8965_bf62d1b805_2):
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskInbox_186_d1b9b04e05"
    with state._heap.frame(state, (local_t2p_l8963_183b946f99_0, local_t2p_l8964_7a76c91a2f_1, local_t2p_l8965_bf62d1b805_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = fn_t2p_rt_node_tasks_ts_jsNodeTaskSource_15_05c9a045ee(state)
                _roots.operands[-1].append(value_4)
                local_t2p_l8966_b50618e6c5_4 = _roots.bind(_Cell(value_4))
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l8966_b50618e6c5_4.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l8963_183b946f99_0.get()
                value_12 = value_11
                value_13 = local_t2p_l8964_7a76c91a2f_1.get()
                value_14 = value_13
                value_15 = local_t2p_l8965_bf62d1b805_2.get()
                value_16 = value_15
                value_17 = Type_t2p_rt_node_tasks_ts_JsNodeTaskProvider__55c89161c3(1, (value_12, value_14, value_16,))
                if value_6 is not None:
                    raise value_6
                value_7._cell(8).value = _storage._store_b8f956f15fbe51(value_7._cell(8).value, value_17)
            finally:
                _roots.heap.poll()
            try:
                value_18 = local_t2p_l8966_b50618e6c5_4.get()
                _roots.operands[0].append(value_18)
                return value_18
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTaskSignal_20_34e3c5f709(state, local_t2p_l8967_1d60a35ef5_0) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskSignal_20_34e3c5f709"
    with state._heap.frame(state, (local_t2p_l8967_1d60a35ef5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8967_1d60a35ef5_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                if value_4:
                    try:
                        value_5 = None
                        try:
                            value_7 = local_t2p_l8967_1d60a35ef5_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_6 = value_8
                        except PortableFault as value_9:
                            value_5 = value_9
                            value_6 = None
                        if value_5 is not None:
                            raise value_5
                        value_6._cell(2).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_pendingCount_2197___c1253f6c0e(state, local_t2p_l8968_048c4f4ee8_0) -> float:
    "Generated function: fn_t2p_rt_node_tasks_ts_pendingCount_2197___c1253f6c0e"
    with state._heap.frame(state, (local_t2p_l8968_048c4f4ee8_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l8968_048c4f4ee8_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[8].get() if value_3._addressed & (1 << 8) else value_3._fields[8])
                value_5 = _storage._copy_b8f956f15fbe51(value_4, False)
                local_t2p_l8969_eb83463e24_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8969_eb83463e24_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_b8f956f15fbe51(value_7, _roots.operands[-1])
                value_9 = value_8 == 1
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l8969_eb83463e24_5.get()
                        _roots.operands[-1].append(value_10)
                        if value_10.tag != 1:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        _roots.operands[-1].append(value_11)
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.invoke()
                        return value_12
                else:
                    pass
            try:
                value_13 = local_t2p_l8968_048c4f4ee8_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = local_t2p_l8968_048c4f4ee8_0.get()
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                value_23 = value_19 - value_22
                return value_23
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTaskStart_240_b580f8fb4e(state, local_t2p_l8970_166184e360_0) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskStart_240_b580f8fb4e"
    with state._heap.frame(state, (local_t2p_l8970_166184e360_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8970_166184e360_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l8970_166184e360_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(3).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8970_166184e360_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_node_tasks_ts_pendingCount_2197___c1253f6c0e(state, value_12)
                value_14 = value_13 > 0.0
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l8970_166184e360_0.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_16 = value_18
                        except PortableFault as value_19:
                            value_15 = value_19
                            value_16 = None
                        if value_15 is not None:
                            raise value_15
                        value_16._cell(2).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTaskStop_2578_a701560818(state, local_t2p_l8971_bc0f876e29_0) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskStop_2578_a701560818"
    with state._heap.frame(state, (local_t2p_l8971_bc0f876e29_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l8971_bc0f876e29_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(3).value = False
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTaskRef_2672__12d31cb3e5(state, local_t2p_l8972_c9007f9cfc_0, local_t2p_l8973_a9595eda2e_1) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskRef_2672__12d31cb3e5"
    with state._heap.frame(state, (local_t2p_l8972_c9007f9cfc_0, local_t2p_l8973_a9595eda2e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8972_c9007f9cfc_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                if value_5:
                    try:
                        value_6 = None
                        try:
                            value_8 = local_t2p_l8972_c9007f9cfc_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_7 = value_9
                        except PortableFault as value_10:
                            value_6 = value_10
                            value_7 = None
                        value_11 = local_t2p_l8973_a9595eda2e_1.get()
                        if value_6 is not None:
                            raise value_6
                        value_7._cell(4).value = value_11
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTaskHasRef_28_ea27da1169(state, local_t2p_l8974_a8d45cc116_0) -> bool:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskHasRef_28_ea27da1169"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l8974_a8d45cc116_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l8974_a8d45cc116_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                value_5 = value_8
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8974_a8d45cc116_0, _leaf_result))

_linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskPost_2923_631e897e74 = False
def fn_t2p_rt_node_tasks_ts_jsNodeTaskPost_2923_631e897e74(state, local_t2p_l8975_735039f4f1_0, local_t2p_l8976_579a977059_1) -> bool:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskPost_2923_631e897e74"
    global _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskPost_2923_631e897e74, unit_73e301235121
    if not _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskPost_2923_631e897e74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskPost_2923_631e897e74 = True
    with state._heap.frame(state, (local_t2p_l8975_735039f4f1_0, local_t2p_l8976_579a977059_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8975_735039f4f1_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8975_735039f4f1_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[8].get() if value_8._addressed & (1 << 8) else value_8._fields[8])
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_b8f956f15fbe51(value_9, _roots.operands[-1])
                value_11 = value_10 == 1
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: post through the task source inbox owner")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8975_735039f4f1_0.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l8976_579a977059_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(value_17.capacity)
                try:
                    value_17.cells.append(_Cell(value_18))
                    value_20 = _roots.keep(len(value_17.cells))
                    value_17.capacity = value_19 if value_20 <= value_19 else max(value_20, max(1, value_19 * 2))
                    if value_17.capacity != value_19:
                        value_17.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l8975_735039f4f1_0.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                if value_21 is not None:
                    raise value_21
                value_22._cell(2).value = True
            finally:
                _roots.heap.poll()
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTaskClose_337_f9cef76730(state, local_t2p_l8977_8e9d1fef8e_0, local_t2p_l8978_169e11ac19_1) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskClose_337_f9cef76730"
    with state._heap.frame(state, (local_t2p_l8977_8e9d1fef8e_0, local_t2p_l8978_169e11ac19_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8977_8e9d1fef8e_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l8977_8e9d1fef8e_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                if value_7 is not None:
                    raise value_7
                value_8._cell(5).value = False
            finally:
                _roots.heap.poll()
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l8977_8e9d1fef8e_0.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                if value_12 is not None:
                    raise value_12
                value_13._cell(4).value = False
            finally:
                _roots.heap.poll()
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l8977_8e9d1fef8e_0.get()
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                if value_17 is not None:
                    raise value_17
                value_18._cell(2).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l8979_68e80f2bde_22 = _roots.bind(_Cell(value_22))
                    finally:
                        _roots.heap.poll()
                    value_24 = _roots.keep(local_t2p_l8979_68e80f2bde_22)
                    value_25 = _roots.keep(value_24)
                local_t2p_l8980_aa313b158a_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8981_158537e77e_26 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_28 = local_t2p_l8981_158537e77e_26
                            value_29 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = len(value_30.cells)
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            value_33 = float(value_32)
                            value_34 = value_28 < value_33
                            value_35 = value_34
                        finally:
                            _roots.heap.poll()
                        if not value_35:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_36 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = local_t2p_l8981_158537e77e_26
                                value_39 = _roots.keep(value_38)
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_37.cells[value_40].get()
                                _roots.operands[-1].append(value_41)
                                value_42 = local_t2p_l8977_8e9d1fef8e_0.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _reference_identity(value_41) != _reference_identity(value_42)
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l8980_aa313b158a_25.get()
                                        _roots.operands[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                                        _roots.operands[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _roots.operands[-1].append(value_47)
                                        value_48 = local_t2p_l8981_158537e77e_26
                                        value_49 = _roots.keep(value_48)
                                        if math.isnan(value_49):
                                            value_49 = 0
                                        elif math.isinf(value_49):
                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                        else:
                                            value_49 = int(value_49)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        if value_50 < 0 or value_50 >= len(value_47.cells):
                                            raise PortableFault(1, None)
                                        value_51 = value_47.cells[value_50].get()
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _roots.keep(value_45.capacity)
                                        try:
                                            value_45.cells.append(_Cell(value_51))
                                            value_53 = _roots.keep(len(value_45.cells))
                                            value_45.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                            if value_45.capacity != value_52:
                                                value_45.owner = object()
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
                                value_54 = local_t2p_l8981_158537e77e_26
                                value_55 = value_54 + 1.0
                                local_t2p_l8981_158537e77e_26 = value_55
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_56 = local_t2p_l8980_aa313b158a_25.get()
                state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.value = value_56
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_57 = local_t2p_l8977_8e9d1fef8e_0.get()
                _roots.operands[-1].append(value_57)
                value_58 = value_57
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l8977_8e9d1fef8e_0.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l8978_169e11ac19_1.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                def value_63(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_node_tasks_ts_t2p_static_fn_3737__37a7d5fc9d(state, capture0, capture1)
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = value_66.clone() if value_66 is not None else None
                        value_68 = _Cell(value_67)
                        return value_63(value_65, value_68)
                    return _Function(fn_t2p_rt_node_tasks_ts_t2p_static_fn_3737__37a7d5fc9d, invoke, clone, state._function_code(fn_t2p_rt_node_tasks_ts_t2p_static_fn_3737__37a7d5fc9d), (state, capture0, capture1,))
                value_69 = _roots.keep(value_63(value_60, value_62))
                value_70 = value_69
                _roots.operands[-1].append(value_70)
                value_71 = Type_t2p_rt_node_tasks_ts_CloseTask_1224____93590e57f3(1, (value_58, value_70,))
                _roots.operands[-1].append(value_71)
                local_t2p_l8982_f42d8ad2c8_71 = _roots.bind(_Cell(value_71))
            with _roots.heap.statement_context:
                value_73 = state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.get()
                _roots.operands[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _roots.operands[-1].append(value_74)
                value_75 = local_t2p_l8982_f42d8ad2c8_71.get()
                _roots.operands[-1].append(value_75)
                value_76 = _storage._copy_7f7f39e5c9509e(value_75, False)
                _roots.operands[-1].append(value_76)
                value_77 = _roots.keep(value_74.capacity)
                try:
                    value_74.cells.append(_Cell(value_76))
                    value_78 = _roots.keep(len(value_74.cells))
                    value_74.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                    if value_74.capacity != value_77:
                        value_74.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTaskLeaseCoun_d680986a69(state) -> float:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskLeaseCoun_d680986a69"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = _roots.keep(len(value_2.cells))
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                value_6 = state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(len(value_7.cells))
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                value_11 = value_5 + value_10
                value_12 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                value_13 = value_12 < 0.0
                if value_13:
                    value_14 = 0.0
                else:
                    value_15 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                    value_16 = value_15 + 1.0
                    value_14 = value_16
                value_17 = value_11 + value_14
                value_18 = state.global_t2p_rt_node_tasks_ts_activeClosing_1437__f7a37783b8.get()
                value_19 = value_17 + value_18
                return value_19
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d = False
def fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d(state, local_t2p_l8983_87911e8ea3_0) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d"
    global _linked_fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d = True
    with state._heap.frame(state, (local_t2p_l8983_87911e8ea3_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l8983_87911e8ea3_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(5).value = False
            finally:
                _roots.heap.poll()
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l8983_87911e8ea3_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                if value_7 is not None:
                    raise value_7
                value_8._cell(4).value = False
            finally:
                _roots.heap.poll()
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l8983_87911e8ea3_0.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                if value_12 is not None:
                    raise value_12
                value_13._cell(3).value = False
            finally:
                _roots.heap.poll()
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l8983_87911e8ea3_0.get()
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                if value_17 is not None:
                    raise value_17
                value_18._cell(2).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_22 = _roots.keep(None)
                try:
                    value_24 = local_t2p_l8983_87911e8ea3_0.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                with _roots.heap.scope_context:
                    try:
                        value_27 = _Vector([], 0)
                        local_t2p_l8984_27f876b338_27 = _roots.bind(_Cell(value_27))
                    finally:
                        _roots.heap.poll()
                    value_29 = _roots.keep(local_t2p_l8984_27f876b338_27)
                    value_30 = _roots.keep(value_29)
                if value_22 is not None:
                    raise value_22
                value_23._cell(0).value = value_30
            try:
                value_31 = None
                try:
                    value_33 = local_t2p_l8983_87911e8ea3_0.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                if value_31 is not None:
                    raise value_31
                value_32._cell(1).value = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_36 = None
                try:
                    value_38 = local_t2p_l8983_87911e8ea3_0.get()
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                value_41 = Type_t2p_rt_node_tasks_ts_JsNodeTaskProvider__55c89161c3._empty_0
                if value_36 is not None:
                    raise value_36
                value_37._cell(8).value = _storage._store_b8f956f15fbe51(value_37._cell(8).value, value_41)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_42 = _roots.keep(None)
                try:
                    value_44 = local_t2p_l8983_87911e8ea3_0.get()
                    _roots.operands[-1].append(value_44)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _roots.operands[-1].append(value_45)
                    value_43 = value_45
                except PortableFault as value_46:
                    value_42 = value_46
                    value_43 = None
                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_47)
                if value_42 is not None:
                    raise value_42
                value_43._cell(6).value = _storage._store_37f69ecb266d05(value_43._cell(6).value, value_47)
            try:
                value_48 = local_t2p_l8983_87911e8ea3_0.get()
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = (value_49._fields[7].get() if value_49._addressed & (1 << 7) else value_49._fields[7])
                local_t2p_l8985_9af7dabf29_50 = _roots.bind(_Cell(value_50))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_52 = _roots.keep(None)
                try:
                    value_54 = local_t2p_l8983_87911e8ea3_0.get()
                    _roots.operands[-1].append(value_54)
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    _roots.operands[-1].append(value_55)
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                def value_57():
                    def invoke():
                        return fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff(state)
                    def clone():
                        return value_57()
                    return _Function(fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff, invoke, clone, state._function_code(fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff), (state, ))
                value_58 = _roots.keep(value_57())
                if value_52 is not None:
                    raise value_52
                value_53._cell(7).value = value_58
            with _roots.heap.statement_context:
                value_59 = local_t2p_l8985_9af7dabf29_50.get()
                _roots.operands[-1].append(value_59)
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.invoke()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTasksRetire_4_c52072332a(state) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTasksRetire_4_c52072332a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8986_9e1594119c_0 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_2 = local_t2p_l8986_9e1594119c_0
                            value_3 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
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
                            with _roots.heap.statement_context:
                                value_10 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                                _roots.operands[-1].append(value_10)
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                _roots.operands[-1].append(value_11)
                                value_12 = local_t2p_l8986_9e1594119c_0
                                value_13 = _roots.keep(value_12)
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
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d(state, value_16)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_18 = local_t2p_l8986_9e1594119c_0
                                value_19 = value_18 + 1.0
                                local_t2p_l8986_9e1594119c_0 = value_19
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8987_7111f1d215_19 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l8987_7111f1d215_19
                            value_22 = state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            _roots.heap.poll()
                        if not value_28:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.get()
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_31 = local_t2p_l8987_7111f1d215_19
                                    value_32 = value_31
                                    if math.isnan(value_32):
                                        value_32 = 0
                                    elif math.isinf(value_32):
                                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                    else:
                                        value_32 = int(value_32)
                                    value_33 = int(value_32) & ((1 << 64) - 1)
                                    if value_33 < 0 or value_33 >= len(value_30.cells):
                                        raise PortableFault(1, None)
                                    value_34 = value_30.cells[value_33].get()
                                    value_35 = _storage._copy_7f7f39e5c9509e(value_34, False)
                                    local_t2p_l8988_929a1b6b56_35 = _roots.bind(_Cell(value_35))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_37 = local_t2p_l8988_929a1b6b56_35.get()
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _storage._read_tag_7f7f39e5c9509e(value_37, _roots.operands[-1])
                                    value_39 = value_38 == 1
                                    if value_39:
                                        def value_40():
                                            nonlocal local_t2p_l8987_7111f1d215_19
                                            with _roots.heap.statement_context:
                                                value_41 = local_t2p_l8988_929a1b6b56_35.get()
                                                _roots.operands[-1].append(value_41)
                                                if value_41.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_42 = value_41._read(0)
                                                _roots.operands[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _roots.operands[-1].append(value_43)
                                                value_44 = fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d(state, value_43)
                                        value_40()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l8987_7111f1d215_19
                                value_46 = value_45 + 1.0
                                local_t2p_l8987_7111f1d215_19 = value_46
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8989_2bd89d2793_46 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_48 = local_t2p_l8989_2bd89d2793_46
                            value_49 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                            value_50 = value_48 <= value_49
                            value_51 = value_50
                        finally:
                            _roots.heap.poll()
                        if not value_51:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_52 = state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88.get()
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    value_54 = local_t2p_l8989_2bd89d2793_46
                                    value_55 = value_54
                                    if math.isnan(value_55):
                                        value_55 = 0
                                    elif math.isinf(value_55):
                                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                                    else:
                                        value_55 = int(value_55)
                                    value_56 = int(value_55) & ((1 << 64) - 1)
                                    if value_56 < 0 or value_56 >= len(value_53.cells):
                                        raise PortableFault(1, None)
                                    value_57 = value_53.cells[value_56].get()
                                    value_58 = _storage._copy_7f7f39e5c9509e(value_57, False)
                                    local_t2p_l8990_bee7e11d3a_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l8990_bee7e11d3a_58.get()
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _storage._read_tag_7f7f39e5c9509e(value_60, _roots.operands[-1])
                                    value_62 = value_61 == 1
                                    if value_62:
                                        def value_63():
                                            nonlocal local_t2p_l8989_2bd89d2793_46
                                            with _roots.heap.statement_context:
                                                value_64 = local_t2p_l8990_bee7e11d3a_58.get()
                                                _roots.operands[-1].append(value_64)
                                                if value_64.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_65 = value_64._read(0)
                                                _roots.operands[-1].append(value_65)
                                                value_66 = _Cell(value_65)
                                                _roots.operands[-1].append(value_66)
                                                value_67 = fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d(state, value_66)
                                        value_63()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_68 = local_t2p_l8989_2bd89d2793_46
                                value_69 = value_68 + 1.0
                                local_t2p_l8989_2bd89d2793_46 = value_69
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_70 = state.global_t2p_rt_node_tasks_ts_activeCloseTask_145_bc0104f519.get()
                value_71 = _storage._copy_7f7f39e5c9509e(value_70, False)
                local_t2p_l8991_72468b91fc_71 = _roots.bind(_Cell(value_71))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_73 = local_t2p_l8991_72468b91fc_71.get()
                _roots.operands[-1].append(value_73)
                value_74 = _storage._read_tag_7f7f39e5c9509e(value_73, _roots.operands[-1])
                value_75 = value_74 == 1
                if value_75:
                    with _roots.heap.statement_context:
                        value_76 = local_t2p_l8991_72468b91fc_71.get()
                        _roots.operands[-1].append(value_76)
                        if value_76.tag != 1:
                            raise PortableFault(1, None)
                        value_77 = value_76._read(0)
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = fn_t2p_rt_node_tasks_ts_retireSource_4096___da6de2cc0d(state, value_78)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_80 = _Vector([], 0)
                        local_t2p_l8992_17b7f4b474_80 = _roots.bind(_Cell(value_80))
                    finally:
                        _roots.heap.poll()
                    value_82 = _roots.keep(local_t2p_l8992_17b7f4b474_80)
                    value_83 = _roots.keep(value_82)
                state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.value = value_83
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_84 = _Vector([], 0)
                        local_t2p_l8993_591b43704d_84 = _roots.bind(_Cell(value_84))
                    finally:
                        _roots.heap.poll()
                    value_86 = _roots.keep(local_t2p_l8993_591b43704d_84)
                    value_87 = _roots.keep(value_86)
                state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.value = value_87
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_88 = _Vector([], 0)
                        local_t2p_l8994_6036313b99_88 = _roots.bind(_Cell(value_88))
                    finally:
                        _roots.heap.poll()
                    value_90 = _roots.keep(local_t2p_l8994_6036313b99_88)
                    value_91 = _roots.keep(value_90)
                state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88.value = value_91
            try:
                value_92 = -(1.0)
                state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.value = value_92
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTasksPending__f5ad4f9e46(state) -> bool:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTasksPending__f5ad4f9e46"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = _roots.keep(len(value_2.cells))
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                value_6 = value_5 != 0.0
                value_7 = value_6
                if not value_6:
                    value_8 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                    value_9 = value_8 >= 0.0
                    value_7 = value_9
                if value_7:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8995_65b2c6da0a_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l8995_65b2c6da0a_9
                            value_12 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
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
                            with _roots.heap.statement_context:
                                value_19 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l8995_65b2c6da0a_9
                                value_22 = _roots.keep(value_21)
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
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                                if value_26:
                                    try:
                                        return True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l8995_65b2c6da0a_9
                                value_28 = value_27 + 1.0
                                local_t2p_l8995_65b2c6da0a_9 = value_28
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_jsNodeTasksReferenc_d30fc16c3f(state) -> bool:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTasksReferenc_d30fc16c3f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = _roots.keep(len(value_2.cells))
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                value_6 = value_5 != 0.0
                value_7 = value_6
                if not value_6:
                    value_8 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                    value_9 = value_8 >= 0.0
                    value_7 = value_9
                if value_7:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8996_2f3b82907c_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l8996_2f3b82907c_9
                            value_12 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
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
                            with _roots.heap.statement_context:
                                value_19 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l8996_2f3b82907c_9
                                value_22 = _roots.keep(value_21)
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
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
                                if value_26:
                                    try:
                                        return True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l8996_2f3b82907c_9
                                value_28 = value_27 + 1.0
                                local_t2p_l8996_2f3b82907c_9 = value_28
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tasks_ts_runSource_5552____5933a3d840 = False
def fn_t2p_rt_node_tasks_ts_runSource_5552____5933a3d840(state, local_t2p_l8997_f257793225_0) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_runSource_5552____5933a3d840"
    global _linked_fn_t2p_rt_node_tasks_ts_runSource_5552____5933a3d840, unit_e17f2f9c3af6
    if not _linked_fn_t2p_rt_node_tasks_ts_runSource_5552____5933a3d840:
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        _linked_fn_t2p_rt_node_tasks_ts_runSource_5552____5933a3d840 = True
    with state._heap.frame(state, (local_t2p_l8997_f257793225_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l8997_f257793225_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(2).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8997_f257793225_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_node_tasks_ts_pendingCount_2197___c1253f6c0e(state, value_8)
                local_t2p_l8998_a0a3794f28_9 = value_9
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8998_a0a3794f28_9
                value_12 = value_11 < 1000.0
                if value_12:
                    try:
                        local_t2p_l8998_a0a3794f28_9 = 1000.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                local_t2p_l8999_d5be485633_12 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_16 = local_t2p_l8997_f257793225_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                                    value_19 = value_18
                                finally:
                                    _roots.heap.poll()
                                if not value_19:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_20 = local_t2p_l8998_a0a3794f28_9
                                            value_21 = value_20 == 0.0
                                            if value_21:
                                                def value_22():
                                                    nonlocal local_t2p_l8998_a0a3794f28_9, local_t2p_l8999_d5be485633_12
                                                    try:
                                                        value_23 = None
                                                        try:
                                                            value_25 = local_t2p_l8997_f257793225_0.get()
                                                            if value_25 is None:
                                                                raise PortableFault(1, None)
                                                            value_26 = value_25.get()
                                                            value_24 = value_26
                                                        except PortableFault as value_27:
                                                            value_23 = value_27
                                                            value_24 = None
                                                        if value_23 is not None:
                                                            raise value_23
                                                        value_24._cell(2).value = True
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                value_22()
                                            else:
                                                pass
                                        try:
                                            value_28 = local_t2p_l8998_a0a3794f28_9
                                            value_29 = value_28 - 1.0
                                            local_t2p_l8998_a0a3794f28_9 = value_29
                                        finally:
                                            _roots.heap.poll()
                                        try:
                                            value_30 = local_t2p_l8997_f257793225_0.get()
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            value_32 = (value_31._fields[8].get() if value_31._addressed & (1 << 8) else value_31._fields[8])
                                            value_33 = _storage._copy_b8f956f15fbe51(value_32, False)
                                            local_t2p_l9000_9d99330696_33 = _roots.bind(_Cell(value_33))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_35 = local_t2p_l9000_9d99330696_33.get()
                                            _roots.operands[-1].append(value_35)
                                            value_36 = _storage._read_tag_b8f956f15fbe51(value_35, _roots.operands[-1])
                                            value_37 = value_36 == 1
                                            if value_37:
                                                def value_38():
                                                    nonlocal local_t2p_l8998_a0a3794f28_9, local_t2p_l8999_d5be485633_12
                                                    with _roots.heap.statement_context:
                                                        value_39 = local_t2p_l9000_9d99330696_33.get()
                                                        _roots.operands[-1].append(value_39)
                                                        if value_39.tag != 1:
                                                            raise PortableFault(1, None)
                                                        value_40 = value_39._read(1)
                                                        _roots.operands[-1].append(value_40)
                                                        if value_40 is None:
                                                            raise PortableFault(1, None)
                                                        value_41 = value_40.invoke()
                                                        local_t2p_l9001_7febbc696b_41 = value_41
                                                    with _roots.heap.statement_context:
                                                        value_43 = local_t2p_l9001_7febbc696b_41
                                                        value_44 = value_43 == 0.0
                                                        value_45 = value_44
                                                        if not value_44:
                                                            value_46 = local_t2p_l8997_f257793225_0.get()
                                                            _roots.operands[-1].append(value_46)
                                                            if value_46 is None:
                                                                raise PortableFault(1, None)
                                                            value_47 = value_46.get()
                                                            _roots.operands[-1].append(value_47)
                                                            value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                                                            value_49 = _roots.keep(not (value_48))
                                                            value_50 = value_49
                                                            if value_49:
                                                                value_51 = local_t2p_l9001_7febbc696b_41
                                                                value_52 = value_51 != 2.0
                                                                value_50 = value_52
                                                            value_45 = value_50
                                                        if value_45:
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_53 = local_t2p_l9000_9d99330696_33.get()
                                                        _roots.operands[-1].append(value_53)
                                                        if value_53.tag != 1:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53._read(2)
                                                        _roots.operands[-1].append(value_54)
                                                        if value_54 is None:
                                                            raise PortableFault(1, None)
                                                        value_55 = value_54.invoke()
                                                        if value_55:
                                                            with _roots.heap.statement_context:
                                                                value_56 = _Cell(False)
                                                                _roots.operands[-1].append(value_56)
                                                                value_57 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_56)
                                                        else:
                                                            pass
                                                value_38()
                                            else:
                                                def value_58():
                                                    nonlocal local_t2p_l8998_a0a3794f28_9, local_t2p_l8999_d5be485633_12
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_59 = local_t2p_l8997_f257793225_0.get()
                                                            _roots.operands[-1].append(value_59)
                                                            if value_59 is None:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59.get()
                                                            _roots.operands[-1].append(value_60)
                                                            value_61 = (value_60._fields[3].get() if value_60._addressed & (1 << 3) else value_60._fields[3])
                                                            value_62 = _roots.keep(not (value_61))
                                                            value_63 = value_62
                                                            if not value_62:
                                                                value_64 = local_t2p_l8997_f257793225_0.get()
                                                                _roots.operands[-1].append(value_64)
                                                                if value_64 is None:
                                                                    raise PortableFault(1, None)
                                                                value_65 = value_64.get()
                                                                _roots.operands[-1].append(value_65)
                                                                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                                                value_67 = local_t2p_l8997_f257793225_0.get()
                                                                _roots.operands[-1].append(value_67)
                                                                if value_67 is None:
                                                                    raise PortableFault(1, None)
                                                                value_68 = value_67.get()
                                                                _roots.operands[-1].append(value_68)
                                                                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                                                                _roots.operands[-1].append(value_69)
                                                                if value_69 is None:
                                                                    raise PortableFault(1, None)
                                                                value_70 = value_69.get()
                                                                _roots.operands[-1].append(value_70)
                                                                value_71 = _roots.keep(len(value_70.cells))
                                                                value_72 = int(value_71) & ((1 << 64) - 1)
                                                                value_73 = float(value_72)
                                                                value_74 = value_66 >= value_73
                                                                value_63 = value_74
                                                            if value_63:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                                        try:
                                                            value_75 = local_t2p_l8997_f257793225_0.get()
                                                            if value_75 is None:
                                                                raise PortableFault(1, None)
                                                            value_76 = value_75.get()
                                                            value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                                            if value_77 is None:
                                                                raise PortableFault(1, None)
                                                            value_78 = value_77.get()
                                                            value_79 = local_t2p_l8997_f257793225_0.get()
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                                                            value_82 = value_81
                                                            if math.isnan(value_82):
                                                                value_82 = 0
                                                            elif math.isinf(value_82):
                                                                value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                            else:
                                                                value_82 = int(value_82)
                                                            value_83 = int(value_82) & ((1 << 64) - 1)
                                                            if value_83 < 0 or value_83 >= len(value_78.cells):
                                                                raise PortableFault(1, None)
                                                            value_84 = value_78.cells[value_83].get()
                                                            local_t2p_l9002_78eb36ec59_84 = _roots.bind(_Cell(value_84))
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            value_86 = _roots.keep(None)
                                                            try:
                                                                value_88 = local_t2p_l8997_f257793225_0.get()
                                                                _roots.operands[-1].append(value_88)
                                                                if value_88 is None:
                                                                    raise PortableFault(1, None)
                                                                value_89 = value_88.get()
                                                                _roots.operands[-1].append(value_89)
                                                                value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                                                                _roots.operands[-1].append(value_90)
                                                                if value_90 is None:
                                                                    raise PortableFault(1, None)
                                                                value_91 = value_90.get()
                                                                _roots.operands[-1].append(value_91)
                                                                value_87 = value_91
                                                            except PortableFault as value_92:
                                                                value_86 = value_92
                                                                value_87 = None
                                                            value_93 = local_t2p_l8997_f257793225_0.get()
                                                            _roots.operands[-1].append(value_93)
                                                            if value_93 is None:
                                                                raise PortableFault(1, None)
                                                            value_94 = value_93.get()
                                                            _roots.operands[-1].append(value_94)
                                                            value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                                            value_96 = _roots.keep(value_95)
                                                            if math.isnan(value_96):
                                                                value_96 = 0
                                                            elif math.isinf(value_96):
                                                                value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                                            else:
                                                                value_96 = int(value_96)
                                                            value_97 = int(value_96) & ((1 << 64) - 1)
                                                            def value_98():
                                                                def invoke():
                                                                    return fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff(state)
                                                                def clone():
                                                                    return value_98()
                                                                return _Function(fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff, invoke, clone, state._function_code(fn_t2p_rt_node_tasks_ts_emptyTask_1535____35c01216ff), (state, ))
                                                            value_99 = _roots.keep(value_98())
                                                            if value_86 is not None:
                                                                raise value_86
                                                            if value_97 < 0 or value_97 >= len(value_87.cells):
                                                                raise PortableFault(1, None)
                                                            value_87.cells[value_97].value = value_99
                                                        try:
                                                            value_100 = None
                                                            try:
                                                                value_102 = local_t2p_l8997_f257793225_0.get()
                                                                if value_102 is None:
                                                                    raise PortableFault(1, None)
                                                                value_103 = value_102.get()
                                                                value_101 = value_103
                                                            except PortableFault as value_104:
                                                                value_100 = value_104
                                                                value_101 = None
                                                            value_105 = local_t2p_l8997_f257793225_0.get()
                                                            if value_105 is None:
                                                                raise PortableFault(1, None)
                                                            value_106 = value_105.get()
                                                            value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                                                            value_108 = value_107 + 1.0
                                                            if value_100 is not None:
                                                                raise value_100
                                                            value_101._cell(1).value = value_108
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            value_109 = local_t2p_l9002_78eb36ec59_84.get()
                                                            _roots.operands[-1].append(value_109)
                                                            if value_109 is None:
                                                                raise PortableFault(1, None)
                                                            value_110 = value_109.invoke()
                                                        with _roots.heap.statement_context:
                                                            value_111 = _Cell(False)
                                                            _roots.operands[-1].append(value_111)
                                                            value_112 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_111)
                                                value_58()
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
                        try:
                            local_t2p_l8999_d5be485633_12 = True
                        finally:
                            _roots.heap.poll()
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            with _roots.heap.statement_context:
                                value_113 = local_t2p_l8999_d5be485633_12
                                value_114 = _roots.keep(not (value_113))
                                value_115 = value_114
                                if value_114:
                                    value_116 = local_t2p_l8997_f257793225_0.get()
                                    _roots.operands[-1].append(value_116)
                                    if value_116 is None:
                                        raise PortableFault(1, None)
                                    value_117 = value_116.get()
                                    _roots.operands[-1].append(value_117)
                                    value_118 = (value_117._fields[5].get() if value_117._addressed & (1 << 5) else value_117._fields[5])
                                    value_115 = value_118
                                if value_115:
                                    try:
                                        value_119 = None
                                        try:
                                            value_121 = local_t2p_l8997_f257793225_0.get()
                                            if value_121 is None:
                                                raise PortableFault(1, None)
                                            value_122 = value_121.get()
                                            value_120 = value_122
                                        except PortableFault as value_123:
                                            value_119 = value_123
                                            value_120 = None
                                        if value_119 is not None:
                                            raise value_119
                                        value_120._cell(2).value = True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_124 = local_t2p_l8997_f257793225_0.get()
                                _roots.operands[-1].append(value_124)
                                if value_124 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_124.get()
                                _roots.operands[-1].append(value_125)
                                value_126 = (value_125._fields[1].get() if value_125._addressed & (1 << 1) else value_125._fields[1])
                                value_127 = local_t2p_l8997_f257793225_0.get()
                                _roots.operands[-1].append(value_127)
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127.get()
                                _roots.operands[-1].append(value_128)
                                value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                                _roots.operands[-1].append(value_129)
                                if value_129 is None:
                                    raise PortableFault(1, None)
                                value_130 = value_129.get()
                                _roots.operands[-1].append(value_130)
                                value_131 = _roots.keep(len(value_130.cells))
                                value_132 = int(value_131) & ((1 << 64) - 1)
                                value_133 = float(value_132)
                                value_134 = value_126 == value_133
                                if value_134:
                                    with _roots.heap.statement_context:
                                        value_135 = _roots.keep(None)
                                        try:
                                            value_137 = local_t2p_l8997_f257793225_0.get()
                                            _roots.operands[-1].append(value_137)
                                            if value_137 is None:
                                                raise PortableFault(1, None)
                                            value_138 = value_137.get()
                                            _roots.operands[-1].append(value_138)
                                            value_136 = value_138
                                        except PortableFault as value_139:
                                            value_135 = value_139
                                            value_136 = None
                                        def value_140():
                                            nonlocal local_t2p_l8998_a0a3794f28_9, local_t2p_l8999_d5be485633_12
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_141 = _Vector([], 0)
                                                    local_t2p_l9003_accb0a0985_141 = _roots.bind(_Cell(value_141))
                                                finally:
                                                    _roots.heap.poll()
                                                value_143 = _roots.keep(local_t2p_l9003_accb0a0985_141)
                                                value_144 = _roots.keep(value_143)
                                            return value_144
                                        value_145 = _roots.keep(value_140())
                                        if value_135 is not None:
                                            raise value_135
                                        value_136._cell(0).value = value_145
                                    try:
                                        value_146 = None
                                        try:
                                            value_148 = local_t2p_l8997_f257793225_0.get()
                                            if value_148 is None:
                                                raise PortableFault(1, None)
                                            value_149 = value_148.get()
                                            value_147 = value_149
                                        except PortableFault as value_150:
                                            value_146 = value_150
                                            value_147 = None
                                        if value_146 is not None:
                                            raise value_146
                                        value_147._cell(1).value = 0.0
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    with _roots.heap.statement_context:
                                        value_151 = local_t2p_l8997_f257793225_0.get()
                                        _roots.operands[-1].append(value_151)
                                        if value_151 is None:
                                            raise PortableFault(1, None)
                                        value_152 = value_151.get()
                                        _roots.operands[-1].append(value_152)
                                        value_153 = (value_152._fields[5].get() if value_152._addressed & (1 << 5) else value_152._fields[5])
                                        value_154 = value_153
                                        if value_153:
                                            value_155 = local_t2p_l8997_f257793225_0.get()
                                            _roots.operands[-1].append(value_155)
                                            if value_155 is None:
                                                raise PortableFault(1, None)
                                            value_156 = value_155.get()
                                            _roots.operands[-1].append(value_156)
                                            value_157 = (value_156._fields[1].get() if value_156._addressed & (1 << 1) else value_156._fields[1])
                                            value_158 = value_157 >= 1024.0
                                            value_154 = value_158
                                        value_159 = value_154
                                        if value_154:
                                            value_160 = local_t2p_l8997_f257793225_0.get()
                                            _roots.operands[-1].append(value_160)
                                            if value_160 is None:
                                                raise PortableFault(1, None)
                                            value_161 = value_160.get()
                                            _roots.operands[-1].append(value_161)
                                            value_162 = (value_161._fields[1].get() if value_161._addressed & (1 << 1) else value_161._fields[1])
                                            value_163 = value_162 * 2.0
                                            value_164 = local_t2p_l8997_f257793225_0.get()
                                            _roots.operands[-1].append(value_164)
                                            if value_164 is None:
                                                raise PortableFault(1, None)
                                            value_165 = value_164.get()
                                            _roots.operands[-1].append(value_165)
                                            value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                                            _roots.operands[-1].append(value_166)
                                            if value_166 is None:
                                                raise PortableFault(1, None)
                                            value_167 = value_166.get()
                                            _roots.operands[-1].append(value_167)
                                            value_168 = _roots.keep(len(value_167.cells))
                                            value_169 = int(value_168) & ((1 << 64) - 1)
                                            value_170 = float(value_169)
                                            value_171 = value_163 >= value_170
                                            value_159 = value_171
                                        if value_159:
                                            def value_172():
                                                nonlocal local_t2p_l8998_a0a3794f28_9, local_t2p_l8999_d5be485633_12
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_173 = _Vector([], 0)
                                                                local_t2p_l9004_89423af7bf_173 = _roots.bind(_Cell(value_173))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_175 = _roots.keep(local_t2p_l9004_89423af7bf_173)
                                                            value_176 = _roots.keep(value_175)
                                                        local_t2p_l9005_156d2bafa2_176 = _roots.bind(_Cell(value_176))
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            value_178 = local_t2p_l8997_f257793225_0.get()
                                                            if value_178 is None:
                                                                raise PortableFault(1, None)
                                                            value_179 = value_178.get()
                                                            value_180 = (value_179._fields[1].get() if value_179._addressed & (1 << 1) else value_179._fields[1])
                                                            local_t2p_l9006_cc542106e7_180 = value_180
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_182 = local_t2p_l9006_cc542106e7_180
                                                                    value_183 = local_t2p_l8997_f257793225_0.get()
                                                                    if value_183 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_184 = value_183.get()
                                                                    value_185 = (value_184._fields[0].get() if value_184._addressed & (1 << 0) else value_184._fields[0])
                                                                    if value_185 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_186 = value_185.get()
                                                                    value_187 = len(value_186.cells)
                                                                    value_188 = int(value_187) & ((1 << 64) - 1)
                                                                    value_189 = float(value_188)
                                                                    value_190 = value_182 < value_189
                                                                    value_191 = value_190
                                                                finally:
                                                                    _roots.heap.poll()
                                                                if not value_191:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_192 = local_t2p_l9005_156d2bafa2_176.get()
                                                                        _roots.operands[-1].append(value_192)
                                                                        if value_192 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_193 = value_192.get()
                                                                        _roots.operands[-1].append(value_193)
                                                                        value_194 = local_t2p_l8997_f257793225_0.get()
                                                                        _roots.operands[-1].append(value_194)
                                                                        if value_194 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_195 = value_194.get()
                                                                        _roots.operands[-1].append(value_195)
                                                                        value_196 = (value_195._fields[0].get() if value_195._addressed & (1 << 0) else value_195._fields[0])
                                                                        _roots.operands[-1].append(value_196)
                                                                        if value_196 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_197 = value_196.get()
                                                                        _roots.operands[-1].append(value_197)
                                                                        value_198 = local_t2p_l9006_cc542106e7_180
                                                                        value_199 = _roots.keep(value_198)
                                                                        if math.isnan(value_199):
                                                                            value_199 = 0
                                                                        elif math.isinf(value_199):
                                                                            value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                                                                        else:
                                                                            value_199 = int(value_199)
                                                                        value_200 = int(value_199) & ((1 << 64) - 1)
                                                                        if value_200 < 0 or value_200 >= len(value_197.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_201 = value_197.cells[value_200].get()
                                                                        _roots.operands[-1].append(value_201)
                                                                        value_202 = _roots.keep(value_193.capacity)
                                                                        try:
                                                                            value_193.cells.append(_Cell(value_201))
                                                                            value_203 = _roots.keep(len(value_193.cells))
                                                                            value_193.capacity = value_202 if value_203 <= value_202 else max(value_203, max(1, value_202 * 2))
                                                                            if value_193.capacity != value_202:
                                                                                value_193.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_204 = local_t2p_l9006_cc542106e7_180
                                                                        value_205 = value_204 + 1.0
                                                                        local_t2p_l9006_cc542106e7_180 = value_205
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                                    try:
                                                        value_206 = None
                                                        try:
                                                            value_208 = local_t2p_l8997_f257793225_0.get()
                                                            if value_208 is None:
                                                                raise PortableFault(1, None)
                                                            value_209 = value_208.get()
                                                            value_207 = value_209
                                                        except PortableFault as value_210:
                                                            value_206 = value_210
                                                            value_207 = None
                                                        value_211 = local_t2p_l9005_156d2bafa2_176.get()
                                                        if value_206 is not None:
                                                            raise value_206
                                                        value_207._cell(0).value = value_211
                                                    finally:
                                                        _roots.heap.poll()
                                                    try:
                                                        value_212 = None
                                                        try:
                                                            value_214 = local_t2p_l8997_f257793225_0.get()
                                                            if value_214 is None:
                                                                raise PortableFault(1, None)
                                                            value_215 = value_214.get()
                                                            value_213 = value_215
                                                        except PortableFault as value_216:
                                                            value_212 = value_216
                                                            value_213 = None
                                                        if value_212 is not None:
                                                            raise value_212
                                                        value_213._cell(1).value = 0.0
                                                    finally:
                                                        _roots.heap.poll()
                                            value_172()
                                        else:
                                            pass
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskTurn_7052_34a78d239e = False
def fn_t2p_rt_node_tasks_ts_jsNodeTaskTurn_7052_34a78d239e(state) -> bool:
    "Generated function: fn_t2p_rt_node_tasks_ts_jsNodeTaskTurn_7052_34a78d239e"
    global _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskTurn_7052_34a78d239e, unit_8bbb157562b1, unit_e17f2f9c3af6, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskTurn_7052_34a78d239e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_tasks_ts_jsNodeTaskTurn_7052_34a78d239e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_tasks_ts_running_1510____6658dc486e.get()
                value_2 = value_1
                if not value_1:
                    value_3 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021(state)
                    value_2 = value_3
                if value_2:
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            try:
                state.global_t2p_rt_node_tasks_ts_running_1510____6658dc486e.value = True
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l9007_619f57dea1_3 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = _Cell(True)
                                _roots.operands[-1].append(value_7)
                                value_8 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_7)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_9 = _Vector([], 0)
                                        local_t2p_l9008_d66c6d4e1d_9 = _roots.bind(_Cell(value_9))
                                    finally:
                                        _roots.heap.poll()
                                    value_11 = _roots.keep(local_t2p_l9008_d66c6d4e1d_9)
                                    value_12 = _roots.keep(value_11)
                                local_t2p_l9009_db7789d067_12 = _roots.bind(_Cell(value_12))
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l9010_3abb8e8358_13 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_15 = local_t2p_l9010_3abb8e8358_13
                                            value_16 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                                            if value_16 is None:
                                                raise PortableFault(1, None)
                                            value_17 = value_16.get()
                                            value_18 = len(value_17.cells)
                                            value_19 = int(value_18) & ((1 << 64) - 1)
                                            value_20 = float(value_19)
                                            value_21 = value_15 < value_20
                                            value_22 = value_21
                                        finally:
                                            _roots.heap.poll()
                                        if not value_22:
                                            break
                                        try:
                                            def value_23():
                                                nonlocal local_t2p_l9007_619f57dea1_3, local_t2p_l9010_3abb8e8358_13
                                                with _roots.heap.statement_context:
                                                    value_24 = local_t2p_l9009_db7789d067_12.get()
                                                    _roots.operands[-1].append(value_24)
                                                    if value_24 is None:
                                                        raise PortableFault(1, None)
                                                    value_25 = value_24.get()
                                                    _roots.operands[-1].append(value_25)
                                                    value_26 = state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.get()
                                                    _roots.operands[-1].append(value_26)
                                                    if value_26 is None:
                                                        raise PortableFault(1, None)
                                                    value_27 = value_26.get()
                                                    _roots.operands[-1].append(value_27)
                                                    value_28 = local_t2p_l9010_3abb8e8358_13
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
                                            value_23()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_34():
                                                nonlocal local_t2p_l9007_619f57dea1_3, local_t2p_l9010_3abb8e8358_13
                                                try:
                                                    value_35 = local_t2p_l9010_3abb8e8358_13
                                                    value_36 = value_35 + 1.0
                                                    local_t2p_l9010_3abb8e8358_13 = value_36
                                                finally:
                                                    _roots.heap.poll()
                                            value_34()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l9011_451451d09d_36 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_38 = local_t2p_l9011_451451d09d_36
                                            value_39 = local_t2p_l9009_db7789d067_12.get()
                                            if value_39 is None:
                                                raise PortableFault(1, None)
                                            value_40 = value_39.get()
                                            value_41 = len(value_40.cells)
                                            value_42 = int(value_41) & ((1 << 64) - 1)
                                            value_43 = float(value_42)
                                            value_44 = value_38 < value_43
                                            value_45 = value_44
                                        finally:
                                            _roots.heap.poll()
                                        if not value_45:
                                            break
                                        try:
                                            def value_46():
                                                nonlocal local_t2p_l9007_619f57dea1_3, local_t2p_l9011_451451d09d_36
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_47 = local_t2p_l9009_db7789d067_12.get()
                                                        if value_47 is None:
                                                            raise PortableFault(1, None)
                                                        value_48 = value_47.get()
                                                        value_49 = local_t2p_l9011_451451d09d_36
                                                        value_50 = value_49
                                                        if math.isnan(value_50):
                                                            value_50 = 0
                                                        elif math.isinf(value_50):
                                                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                                        else:
                                                            value_50 = int(value_50)
                                                        value_51 = int(value_50) & ((1 << 64) - 1)
                                                        if value_51 < 0 or value_51 >= len(value_48.cells):
                                                            raise PortableFault(1, None)
                                                        value_52 = value_48.cells[value_51].get()
                                                        local_t2p_l9012_718a44fb99_52 = _roots.bind(_Cell(value_52))
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_54 = local_t2p_l9012_718a44fb99_52.get()
                                                        _roots.operands[-1].append(value_54)
                                                        if value_54 is None:
                                                            raise PortableFault(1, None)
                                                        value_55 = value_54.get()
                                                        _roots.operands[-1].append(value_55)
                                                        value_56 = (value_55._fields[5].get() if value_55._addressed & (1 << 5) else value_55._fields[5])
                                                        value_57 = value_56
                                                        if value_56:
                                                            value_58 = local_t2p_l9012_718a44fb99_52.get()
                                                            _roots.operands[-1].append(value_58)
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            _roots.operands[-1].append(value_59)
                                                            value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                                                            value_57 = value_60
                                                        if value_57:
                                                            try:
                                                                local_t2p_l9007_619f57dea1_3 = True
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.statement_context:
                                                                value_61 = local_t2p_l9012_718a44fb99_52.get()
                                                                _roots.operands[-1].append(value_61)
                                                                value_62 = _Cell(value_61)
                                                                _roots.operands[-1].append(value_62)
                                                                value_63 = fn_t2p_rt_node_tasks_ts_runSource_5552____5933a3d840(state, value_62)
                                                        else:
                                                            pass
                                            value_46()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_64():
                                                nonlocal local_t2p_l9007_619f57dea1_3, local_t2p_l9011_451451d09d_36
                                                try:
                                                    value_65 = local_t2p_l9011_451451d09d_36
                                                    value_66 = value_65 + 1.0
                                                    local_t2p_l9011_451451d09d_36 = value_66
                                                finally:
                                                    _roots.heap.poll()
                                            value_64()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_67 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                                value_68 = value_67 < 0.0
                                if value_68:
                                    try:
                                        value_69 = state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.get()
                                        state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88.value = value_69
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        def value_70():
                                            nonlocal local_t2p_l9007_619f57dea1_3
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_71 = _Vector([], 0)
                                                    local_t2p_l9013_88059b3968_71 = _roots.bind(_Cell(value_71))
                                                finally:
                                                    _roots.heap.poll()
                                                value_73 = _roots.keep(local_t2p_l9013_88059b3968_71)
                                                value_74 = _roots.keep(value_73)
                                            return value_74
                                        value_75 = _roots.keep(value_70())
                                        state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.value = value_75
                                    try:
                                        value_76 = state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88.get()
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        value_78 = len(value_77.cells)
                                        value_79 = int(value_78) & ((1 << 64) - 1)
                                        value_80 = float(value_79)
                                        value_81 = value_80 - 1.0
                                        state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.value = value_81
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_82 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                                        value_83 = value_82 >= 0.0
                                        value_84 = value_83
                                    finally:
                                        _roots.heap.poll()
                                    if not value_84:
                                        break
                                    try:
                                        def value_85():
                                            nonlocal local_t2p_l9007_619f57dea1_3
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_86 = state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88.get()
                                                    if value_86 is None:
                                                        raise PortableFault(1, None)
                                                    value_87 = value_86.get()
                                                    value_88 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                                                    value_89 = value_88
                                                    if math.isnan(value_89):
                                                        value_89 = 0
                                                    elif math.isinf(value_89):
                                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                    else:
                                                        value_89 = int(value_89)
                                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                                    if value_90 < 0 or value_90 >= len(value_87.cells):
                                                        raise PortableFault(1, None)
                                                    value_91 = value_87.cells[value_90].get()
                                                    value_92 = _storage._copy_7f7f39e5c9509e(value_91, False)
                                                    local_t2p_l9014_2279ca7bb0_92 = _roots.bind(_Cell(value_92))
                                                finally:
                                                    _roots.heap.poll()
                                                try:
                                                    value_94 = None
                                                    try:
                                                        value_96 = state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88.get()
                                                        if value_96 is None:
                                                            raise PortableFault(1, None)
                                                        value_97 = value_96.get()
                                                        value_95 = value_97
                                                    except PortableFault as value_98:
                                                        value_94 = value_98
                                                        value_95 = None
                                                    value_99 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                                                    value_100 = value_99
                                                    if math.isnan(value_100):
                                                        value_100 = 0
                                                    elif math.isinf(value_100):
                                                        value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                                    else:
                                                        value_100 = int(value_100)
                                                    value_101 = int(value_100) & ((1 << 64) - 1)
                                                    value_102 = Type_t2p_rt_node_tasks_ts_CloseTask_1224____93590e57f3._empty_0
                                                    if value_94 is not None:
                                                        raise value_94
                                                    if value_101 < 0 or value_101 >= len(value_95.cells):
                                                        raise PortableFault(1, None)
                                                    value_95.cells[value_101].value = _storage._store_7f7f39e5c9509e(value_95.cells[value_101].value, value_102)
                                                finally:
                                                    _roots.heap.poll()
                                                try:
                                                    value_103 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                                                    value_104 = value_103 - 1.0
                                                    state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.value = value_104
                                                finally:
                                                    _roots.heap.poll()
                                                try:
                                                    local_t2p_l9007_619f57dea1_3 = True
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_105 = local_t2p_l9014_2279ca7bb0_92.get()
                                                    _roots.operands[-1].append(value_105)
                                                    value_106 = _storage._read_tag_7f7f39e5c9509e(value_105, _roots.operands[-1])
                                                    value_107 = value_106 == 1
                                                    if value_107:
                                                        try:
                                                            value_108 = state.global_t2p_rt_node_tasks_ts_activeClosing_1437__f7a37783b8.get()
                                                            value_109 = value_108 + 1.0
                                                            state.global_t2p_rt_node_tasks_ts_activeClosing_1437__f7a37783b8.value = value_109
                                                        finally:
                                                            _roots.heap.poll()
                                                        try:
                                                            value_110 = local_t2p_l9014_2279ca7bb0_92.get()
                                                            value_111 = _storage._copy_7f7f39e5c9509e(value_110, False)
                                                            state.global_t2p_rt_node_tasks_ts_activeCloseTask_145_bc0104f519.value = _storage._store_7f7f39e5c9509e(state.global_t2p_rt_node_tasks_ts_activeCloseTask_145_bc0104f519.value, value_111)
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            value_112 = _roots.keep(None)
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_114 = local_t2p_l9014_2279ca7bb0_92.get()
                                                                        _roots.operands[-1].append(value_114)
                                                                        if value_114.tag != 1:
                                                                            raise PortableFault(1, None)
                                                                        value_115 = value_114._read(1)
                                                                        _roots.operands[-1].append(value_115)
                                                                        if value_115 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_116 = value_115.invoke()
                                                                    with _roots.heap.statement_context:
                                                                        value_117 = _Cell(False)
                                                                        _roots.operands[-1].append(value_117)
                                                                        value_118 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_117)
                                                                except _Thrown as value_113:
                                                                    raise
                                                            except BaseException as value_113:
                                                                value_112 = value_113
                                                            if not isinstance(value_112, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_112):
                                                                        with _roots.heap.statement_context:
                                                                            value_119 = _roots.keep(None)
                                                                            try:
                                                                                value_121 = local_t2p_l9014_2279ca7bb0_92.get()
                                                                                _roots.operands[-1].append(value_121)
                                                                                if value_121.tag != 1:
                                                                                    raise PortableFault(1, None)
                                                                                value_122 = value_121._read(0)
                                                                                _roots.operands[-1].append(value_122)
                                                                                if value_122 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_123 = value_122.get()
                                                                                _roots.operands[-1].append(value_123)
                                                                                value_120 = value_123
                                                                            except PortableFault as value_124:
                                                                                value_119 = value_124
                                                                                value_120 = None
                                                                            value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                                            _roots.operands[-1].append(value_125)
                                                                            if value_119 is not None:
                                                                                raise value_119
                                                                            value_120._cell(6).value = _storage._store_37f69ecb266d05(value_120._cell(6).value, value_125)
                                                                        try:
                                                                            value_126 = state.global_t2p_rt_node_tasks_ts_activeClosing_1437__f7a37783b8.get()
                                                                            value_127 = value_126 - 1.0
                                                                            state.global_t2p_rt_node_tasks_ts_activeClosing_1437__f7a37783b8.value = value_127
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        try:
                                                                            value_128 = Type_t2p_rt_node_tasks_ts_CloseTask_1224____93590e57f3._empty_0
                                                                            state.global_t2p_rt_node_tasks_ts_activeCloseTask_145_bc0104f519.value = _storage._store_7f7f39e5c9509e(state.global_t2p_rt_node_tasks_ts_activeCloseTask_145_bc0104f519.value, value_128)
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                except BaseException as value_113:
                                                                    value_112 = value_113
                                                            if value_112 is not None:
                                                                raise value_112
                                                    else:
                                                        pass
                                        value_85()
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
                                value_129 = local_t2p_l9007_619f57dea1_3
                                raise _Return(value_129)
                    except _Thrown as value_6:
                        raise
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            with _roots.heap.statement_context:
                                value_130 = state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.get()
                                value_131 = value_130 < 0.0
                                if value_131:
                                    with _roots.heap.statement_context:
                                        def value_132():
                                            nonlocal local_t2p_l9007_619f57dea1_3
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_133 = _Vector([], 0)
                                                    local_t2p_l9015_83d5120ca1_133 = _roots.bind(_Cell(value_133))
                                                finally:
                                                    _roots.heap.poll()
                                                value_135 = _roots.keep(local_t2p_l9015_83d5120ca1_133)
                                                value_136 = _roots.keep(value_135)
                                            return value_136
                                        value_137 = _roots.keep(value_132())
                                        state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88.value = value_137
                                else:
                                    pass
                            try:
                                state.global_t2p_rt_node_tasks_ts_running_1510____6658dc486e.value = False
                            finally:
                                _roots.heap.poll()
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_t2p_static_fn_3737__37a7d5fc9d(state, local_t2p_l9016_91cd6a31da_0, local_t2p_l9017_7a3ba8b528_1) -> None:
    "Generated function: fn_t2p_rt_node_tasks_ts_t2p_static_fn_3737__37a7d5fc9d"
    with state._heap.frame(state, (local_t2p_l9016_91cd6a31da_0, local_t2p_l9017_7a3ba8b528_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _roots.keep(None)
                try:
                    value_5 = local_t2p_l9016_91cd6a31da_0.get()
                    _roots.operands[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _roots.operands[-1].append(value_6)
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l9018_a79464e63b_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l9018_a79464e63b_8)
                    value_11 = _roots.keep(value_10)
                if value_3 is not None:
                    raise value_3
                value_4._cell(0).value = value_11
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l9016_91cd6a31da_0.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                if value_12 is not None:
                    raise value_12
                value_13._cell(1).value = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l9016_91cd6a31da_0.get()
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = Type_t2p_rt_node_tasks_ts_JsNodeTaskProvider__55c89161c3._empty_0
                if value_17 is not None:
                    raise value_17
                value_18._cell(8).value = _storage._store_b8f956f15fbe51(value_18._cell(8).value, value_22)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_23 = local_t2p_l9017_7a3ba8b528_1.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.invoke()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_sources_1186___init_0fbafef15c(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_sources_1186___init_0fbafef15c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45832_fa3f28894a_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45832_fa3f28894a_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_closing_1350___init_9a1ca8d531(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_closing_1350___init_9a1ca8d531"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45833_a56423fd69_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45833_a56423fd69_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_closingBatch_1380___e050418849(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_closingBatch_1380___e050418849"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45834_1cdfce7498_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45834_1cdfce7498_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_closingIndex_1415___4e85624411(state) -> float:
    "Generated function: fn_t2p_rt_node_tasks_ts_closingIndex_1415___4e85624411"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = -(1.0)
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tasks_ts_activeClosing_1437__732672497d(state) -> float:
    "Generated function: fn_t2p_rt_node_tasks_ts_activeClosing_1437__732672497d"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tasks_ts_activeCloseTask_145_ebb5e01799(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_activeCloseTask_145_ebb5e01799"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = Type_t2p_rt_node_tasks_ts_CloseTask_1224____93590e57f3._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tasks_ts_running_1510___init_a3ecaf002f(state) -> bool:
    "Generated function: fn_t2p_rt_node_tasks_ts_running_1510___init_a3ecaf002f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_31e81dae6a(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_31e81dae6a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tasks_ts_sources_1186___init_0fbafef15c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_d943813e84(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_d943813e84"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tasks_ts_closing_1350___init_9a1ca8d531(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_5589e1ce3b(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_5589e1ce3b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tasks_ts_closingBatch_1380___e050418849(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_b0dd8a668b(state) -> float:
    "Generated function: fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_b0dd8a668b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tasks_ts_closingIndex_1415___4e85624411(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_22f0a36fdd(state) -> float:
    "Generated function: fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_22f0a36fdd"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tasks_ts_activeClosing_1437__732672497d(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_0a2c67002a(state):
    "Generated function: fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_0a2c67002a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tasks_ts_activeCloseTask_145_ebb5e01799(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_5b3e853593(state) -> bool:
    "Generated function: fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_5b3e853593"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tasks_ts_running_1510___init_a3ecaf002f(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
