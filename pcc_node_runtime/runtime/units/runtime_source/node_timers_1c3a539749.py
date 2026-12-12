# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_timers_ts_TimerItem_497____1ff043ca4b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663734363936643635373237333566373437335f733534363936643635373234393734363536643566333433393337"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_start_cced28c6dc(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

    @property
    def _slot_referenced_b310be061b(self):
        return self._cell(2)

class Type_t2p_rt_node_timers_ts_TimerList_591____c58d041020(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663734363936643635373237333566373437335f733534363936643635373234633639373337343566333533393331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_expiry_c955506fc1(self):
        return self._cell(0)

    @property
    def _slot_id_a56145270c(self):
        return self._cell(1)

    @property
    def _slot_msecs_a8442ffc36(self):
        return self._cell(2)

    @property
    def _slot_items_5f3c4f8580(self):
        return self._cell(3)

    @property
    def _slot_cursor_46a4eebd20(self):
        return self._cell(4)

def fn_t2p_rt_node_timers_ts_emptyTimer_975____b483245c9f(state) -> None:
    "Generated function: fn_t2p_rt_node_timers_ts_emptyTimer_975____b483245c9f"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a = False
def fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a(state) -> None:
    "Generated function: fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a"
    global _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a, unit_8e554d95005e
    if not _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
                _roots.operands[-1].append(value_1)
                local_t2p_l9447_e6b3af3d9d_1 = _roots.bind(_Cell(value_1))
            try:
                value_3 = local_t2p_l9447_e6b3af3d9d_1.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = value_5 * 967296.0
                value_7 = local_t2p_l9447_e6b3af3d9d_1.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = value_6 + value_9
                local_t2p_l9448_9a47d2d8f9_10 = value_10
            finally:
                _roots.heap.poll()
            try:
                value_12 = local_t2p_l9447_e6b3af3d9d_1.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = value_14 * 4294.0
                value_16 = local_t2p_l9448_9a47d2d8f9_10
                value_17 = local_t2p_l9448_9a47d2d8f9_10
                if 1000000.0 == 0.0:
                    value_18 = float('nan')
                else:
                    try:
                        value_18 = math.fmod(value_17, 1000000.0)
                    except ValueError:
                        value_18 = float('nan')
                value_19 = value_16 - value_18
                if 1000000.0 == 0.0:
                    value_20 = float('nan') if value_19 == 0.0 or math.isnan(value_19) else math.copysign(float('inf'), value_19 * math.copysign(1.0, 1000000.0))
                else:
                    value_20 = value_19 / 1000000.0
                value_21 = value_15 + value_20
                state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670.value = value_21
            finally:
                _roots.heap.poll()
            try:
                state.global_t2p_rt_node_timers_ts_updated_930____57d7c41315.value = True
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_place_1365____70fcc02d54(state, local_t2p_l9449_a5bdc42545_0) -> None:
    "Generated function: fn_t2p_rt_node_timers_ts_place_1365____70fcc02d54"
    with state._heap.frame(state, (local_t2p_l9449_a5bdc42545_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l9450_861c1f7aae_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l9450_861c1f7aae_2)
                    value_5 = _roots.keep(value_4)
                local_t2p_l9451_1031c45195_5 = _roots.bind(_Cell(value_5))
            try:
                local_t2p_l9452_ce072a826d_6 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9453_4ba4b76a84_7 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l9453_4ba4b76a84_7
                            value_10 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            _roots.heap.poll()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l9453_4ba4b76a84_7
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    local_t2p_l9454_656fcbbe8d_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l9454_656fcbbe8d_22.get()
                                    _roots.operands[-1].append(value_24)
                                    value_25 = local_t2p_l9449_a5bdc42545_0.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _reference_identity(value_24) == _reference_identity(value_25)
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l9452_ce072a826d_6, local_t2p_l9453_4ba4b76a84_7
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_27()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_28 = local_t2p_l9452_ce072a826d_6
                                    value_29 = _roots.keep(not (value_28))
                                    value_30 = value_29
                                    if value_29:
                                        value_31 = local_t2p_l9449_a5bdc42545_0.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _roots.operands[-1].append(value_32)
                                        value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                        value_34 = local_t2p_l9454_656fcbbe8d_22.get()
                                        _roots.operands[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _roots.operands[-1].append(value_35)
                                        value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                        value_37 = value_33 < value_36
                                        value_38 = value_37
                                        if not value_37:
                                            value_39 = local_t2p_l9449_a5bdc42545_0.get()
                                            _roots.operands[-1].append(value_39)
                                            if value_39 is None:
                                                raise PortableFault(1, None)
                                            value_40 = value_39.get()
                                            _roots.operands[-1].append(value_40)
                                            value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                            value_42 = local_t2p_l9454_656fcbbe8d_22.get()
                                            _roots.operands[-1].append(value_42)
                                            if value_42 is None:
                                                raise PortableFault(1, None)
                                            value_43 = value_42.get()
                                            _roots.operands[-1].append(value_43)
                                            value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                            value_45 = value_41 == value_44
                                            value_46 = value_45
                                            if value_45:
                                                value_47 = local_t2p_l9449_a5bdc42545_0.get()
                                                _roots.operands[-1].append(value_47)
                                                if value_47 is None:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47.get()
                                                _roots.operands[-1].append(value_48)
                                                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                                value_50 = local_t2p_l9454_656fcbbe8d_22.get()
                                                _roots.operands[-1].append(value_50)
                                                if value_50 is None:
                                                    raise PortableFault(1, None)
                                                value_51 = value_50.get()
                                                _roots.operands[-1].append(value_51)
                                                value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                                                value_53 = value_49 < value_52
                                                value_46 = value_53
                                            value_38 = value_46
                                        value_30 = value_38
                                    if value_30:
                                        def value_54():
                                            nonlocal local_t2p_l9452_ce072a826d_6, local_t2p_l9453_4ba4b76a84_7
                                            with _roots.heap.statement_context:
                                                value_55 = local_t2p_l9451_1031c45195_5.get()
                                                _roots.operands[-1].append(value_55)
                                                if value_55 is None:
                                                    raise PortableFault(1, None)
                                                value_56 = value_55.get()
                                                _roots.operands[-1].append(value_56)
                                                value_57 = local_t2p_l9449_a5bdc42545_0.get()
                                                _roots.operands[-1].append(value_57)
                                                value_58 = _roots.keep(value_56.capacity)
                                                try:
                                                    value_56.cells.append(_Cell(value_57))
                                                    value_59 = _roots.keep(len(value_56.cells))
                                                    value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                                                    if value_56.capacity != value_58:
                                                        value_56.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            try:
                                                local_t2p_l9452_ce072a826d_6 = True
                                            finally:
                                                _roots.heap.poll()
                                        value_54()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l9451_1031c45195_5.get()
                                    _roots.operands[-1].append(value_60)
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = local_t2p_l9454_656fcbbe8d_22.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _roots.keep(value_61.capacity)
                                    try:
                                        value_61.cells.append(_Cell(value_62))
                                        value_64 = _roots.keep(len(value_61.cells))
                                        value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                        if value_61.capacity != value_63:
                                            value_61.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l9453_4ba4b76a84_7
                                value_66 = value_65 + 1.0
                                local_t2p_l9453_4ba4b76a84_7 = value_66
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_67 = local_t2p_l9452_ce072a826d_6
                value_68 = _roots.keep(not (value_67))
                if value_68:
                    with _roots.heap.statement_context:
                        value_69 = local_t2p_l9451_1031c45195_5.get()
                        _roots.operands[-1].append(value_69)
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l9449_a5bdc42545_0.get()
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
                else:
                    pass
            try:
                value_74 = local_t2p_l9451_1031c45195_5.get()
                state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.value = value_74
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_drop_1807____f49e9c3acd(state, local_t2p_l9455_c0366804c0_0) -> None:
    "Generated function: fn_t2p_rt_node_timers_ts_drop_1807____f49e9c3acd"
    with state._heap.frame(state, (local_t2p_l9455_c0366804c0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l9456_8b215d408c_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l9456_8b215d408c_2)
                    value_5 = _roots.keep(value_4)
                local_t2p_l9457_f3ed07d2a3_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9458_61a6f83ac8_6 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l9458_61a6f83ac8_6
                            value_9 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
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
                                value_16 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l9458_61a6f83ac8_6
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
                                value_22 = local_t2p_l9455_c0366804c0_0.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _reference_identity(value_21) != _reference_identity(value_22)
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = local_t2p_l9457_f3ed07d2a3_5.get()
                                        _roots.operands[-1].append(value_24)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        _roots.operands[-1].append(value_25)
                                        value_26 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                                        _roots.operands[-1].append(value_26)
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        _roots.operands[-1].append(value_27)
                                        value_28 = local_t2p_l9458_61a6f83ac8_6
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
                                value_34 = local_t2p_l9458_61a6f83ac8_6
                                value_35 = value_34 + 1.0
                                local_t2p_l9458_61a6f83ac8_6 = value_35
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_36 = local_t2p_l9457_f3ed07d2a3_5.get()
                state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.value = value_36
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_timers_ts_jsNodeTimerInsert__0b7687dc34 = False
def fn_t2p_rt_node_timers_ts_jsNodeTimerInsert__0b7687dc34(state, local_t2p_l9459_b8e381ecb3_0, local_t2p_l9460_bc6a0f3163_1, local_t2p_l9461_1de0301d0e_2) -> None:
    "Generated function: fn_t2p_rt_node_timers_ts_jsNodeTimerInsert__0b7687dc34"
    global _linked_fn_t2p_rt_node_timers_ts_jsNodeTimerInsert__0b7687dc34, unit_73e301235121
    if not _linked_fn_t2p_rt_node_timers_ts_jsNodeTimerInsert__0b7687dc34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_timers_ts_jsNodeTimerInsert__0b7687dc34 = True
    with state._heap.frame(state, (local_t2p_l9459_b8e381ecb3_0, local_t2p_l9460_bc6a0f3163_1, local_t2p_l9461_1de0301d0e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_node_timers_ts_retired_950____514437aec8.get()
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("t2p: the Node timer source has retired")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                        _roots.operands[-1].append(value_6)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_rt_node_timers_ts_updated_930____57d7c41315.get()
                value_8 = _roots.keep(not (value_7))
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = fn_t2p_rt_node_timers_ts_jsNodeTimersUpdate_3876eba94a(state)
                else:
                    pass
            try:
                value_10 = local_t2p_l9459_b8e381ecb3_0.get()
                local_t2p_l9462_8788436e64_10 = value_10
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_12 = local_t2p_l9462_8788436e64_10
                value_13 = value_12 >= 1.0
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l9462_8788436e64_10
                    value_16 = value_15 <= 2147483647.0
                    value_14 = value_16
                value_17 = _roots.keep(not (value_14))
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l9462_8788436e64_10
                        value_19 = value_18 > 2147483647.0
                        if value_19:
                            with _roots.heap.statement_context:
                                value_20 = _Cell("t2p: TimeoutOverflowWarning requires the original process warning protocol")
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                                _roots.operands[-1].append(value_21)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    try:
                        local_t2p_l9462_8788436e64_10 = 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_22 = local_t2p_l9462_8788436e64_10
                value_23 = local_t2p_l9462_8788436e64_10
                if 1.0 == 0.0:
                    value_24 = float('nan')
                else:
                    try:
                        value_24 = math.fmod(value_23, 1.0)
                    except ValueError:
                        value_24 = float('nan')
                value_25 = value_22 - value_24
                local_t2p_l9463_2eae7aa1c2_25 = value_25
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_27 = local_t2p_l9460_bc6a0f3163_1.get()
                if value_27:
                    try:
                        value_28 = state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8.get()
                        value_29 = value_28 + 1.0
                        state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8.value = value_29
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_30 = state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670.get()
                        value_31 = local_t2p_l9461_1de0301d0e_2.get()
                        value_32 = local_t2p_l9460_bc6a0f3163_1.get()
                        value_33 = Type_t2p_rt_node_timers_ts_TimerItem_497____1ff043ca4b(value_30, value_31, value_32)
                        local_t2p_l9464_2e18119709_33 = _roots.bind(_Cell(value_33))
                    finally:
                        _roots.heap.poll()
                    value_35 = _roots.keep(local_t2p_l9464_2e18119709_33)
                    value_36 = _roots.keep(value_35)
                local_t2p_l9465_57943725ee_36 = _roots.bind(_Cell(value_36))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9466_5980928689_37 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_39 = local_t2p_l9466_5980928689_37
                            value_40 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = len(value_41.cells)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            value_44 = float(value_43)
                            value_45 = value_39 < value_44
                            value_46 = value_45
                        finally:
                            _roots.heap.poll()
                        if not value_46:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_47 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                                _roots.operands[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = local_t2p_l9466_5980928689_37
                                value_50 = _roots.keep(value_49)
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
                                _roots.operands[-1].append(value_52)
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                _roots.operands[-1].append(value_53)
                                value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                                value_55 = local_t2p_l9463_2eae7aa1c2_25
                                value_56 = value_54 == value_55
                                if value_56:
                                    with _roots.heap.statement_context:
                                        value_57 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                                        _roots.operands[-1].append(value_57)
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        _roots.operands[-1].append(value_58)
                                        value_59 = local_t2p_l9466_5980928689_37
                                        value_60 = _roots.keep(value_59)
                                        if math.isnan(value_60):
                                            value_60 = 0
                                        elif math.isinf(value_60):
                                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                        else:
                                            value_60 = int(value_60)
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        if value_61 < 0 or value_61 >= len(value_58.cells):
                                            raise PortableFault(1, None)
                                        value_62 = value_58.cells[value_61].get()
                                        _roots.operands[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _roots.operands[-1].append(value_63)
                                        value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                                        _roots.operands[-1].append(value_64)
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _roots.operands[-1].append(value_65)
                                        value_66 = local_t2p_l9465_57943725ee_36.get()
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
                                    try:
                                        return None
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
                                value_69 = local_t2p_l9466_5980928689_37
                                value_70 = value_69 + 1.0
                                local_t2p_l9466_5980928689_37 = value_70
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_71 = state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670.get()
                        value_72 = local_t2p_l9463_2eae7aa1c2_25
                        value_73 = value_71 + value_72
                        value_74 = state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6.get()
                        value_75 = local_t2p_l9463_2eae7aa1c2_25
                        with _roots.heap.scope_context:
                            try:
                                value_76 = local_t2p_l9465_57943725ee_36.get()
                                value_77 = _Cell(value_76)
                                value_78 = _Vector([value_77], 1)
                                local_t2p_l9467_bf97c7c8e6_78 = _roots.bind(_Cell(value_78))
                            finally:
                                _roots.heap.poll()
                            value_80 = _roots.keep(local_t2p_l9467_bf97c7c8e6_78)
                            value_81 = _roots.keep(value_80)
                        value_82 = _roots.keep(Type_t2p_rt_node_timers_ts_TimerList_591____c58d041020(value_73, value_74, value_75, value_81, 0.0))
                        local_t2p_l9468_c1b6093ec3_82 = _roots.bind(_Cell(value_82))
                    value_84 = _roots.keep(local_t2p_l9468_c1b6093ec3_82)
                    value_85 = _roots.keep(value_84)
                local_t2p_l9469_52c3fe665d_85 = _roots.bind(_Cell(value_85))
            try:
                value_87 = state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6.get()
                value_88 = value_87 + 1.0
                state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6.value = value_88
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_89 = local_t2p_l9469_52c3fe665d_85.get()
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = fn_t2p_rt_node_timers_ts_place_1365____70fcc02d54(state, value_90)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_timers_ts_serve_3328____80222e905a = False
def fn_t2p_rt_node_timers_ts_serve_3328____80222e905a(state, local_t2p_l9470_5c74c86327_0) -> bool:
    "Generated function: fn_t2p_rt_node_timers_ts_serve_3328____80222e905a"
    global _linked_fn_t2p_rt_node_timers_ts_serve_3328____80222e905a, unit_e17f2f9c3af6
    if not _linked_fn_t2p_rt_node_timers_ts_serve_3328____80222e905a:
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        _linked_fn_t2p_rt_node_timers_ts_serve_3328____80222e905a = True
    with state._heap.frame(state, (local_t2p_l9470_5c74c86327_0,)) as _roots:
        try:
            try:
                local_t2p_l9471_8955404d3c_1 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_3 = local_t2p_l9470_5c74c86327_0.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                        value_6 = local_t2p_l9470_5c74c86327_0.get()
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = len(value_9.cells)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = value_5 < value_12
                        value_14 = value_13
                    finally:
                        _roots.heap.poll()
                    if not value_14:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_15 = local_t2p_l9470_5c74c86327_0.get()
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                value_19 = local_t2p_l9470_5c74c86327_0.get()
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_18.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_18.cells[value_23].get()
                                local_t2p_l9472_6b29a1c496_24 = _roots.bind(_Cell(value_24))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_26 = state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670.get()
                                value_27 = local_t2p_l9472_6b29a1c496_24.get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                value_30 = value_26 - value_29
                                value_31 = local_t2p_l9470_5c74c86327_0.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                value_34 = value_30 < value_33
                                if value_34:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_35 = local_t2p_l9472_6b29a1c496_24.get()
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                            value_38 = local_t2p_l9470_5c74c86327_0.get()
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                                            value_41 = value_37 + value_40
                                            local_t2p_l9473_97ae6c749f_41 = value_41
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_43 = _roots.keep(None)
                                            try:
                                                value_45 = local_t2p_l9470_5c74c86327_0.get()
                                                _roots.operands[-1].append(value_45)
                                                if value_45 is None:
                                                    raise PortableFault(1, None)
                                                value_46 = value_45.get()
                                                _roots.operands[-1].append(value_46)
                                                value_44 = value_46
                                            except PortableFault as value_47:
                                                value_43 = value_47
                                                value_44 = None
                                            value_48 = local_t2p_l9473_97ae6c749f_41
                                            value_49 = state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670.get()
                                            value_50 = value_49 + 1.0
                                            value_51 = value_48 > value_50
                                            if value_51:
                                                value_53 = local_t2p_l9473_97ae6c749f_41
                                                value_52 = value_53
                                            else:
                                                value_54 = state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670.get()
                                                value_55 = value_54 + 1.0
                                                value_52 = value_55
                                            if value_43 is not None:
                                                raise value_43
                                            value_44._cell(0).value = value_52
                                        try:
                                            value_56 = None
                                            try:
                                                value_58 = local_t2p_l9470_5c74c86327_0.get()
                                                if value_58 is None:
                                                    raise PortableFault(1, None)
                                                value_59 = value_58.get()
                                                value_57 = value_59
                                            except PortableFault as value_60:
                                                value_56 = value_60
                                                value_57 = None
                                            value_61 = state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6.get()
                                            if value_56 is not None:
                                                raise value_56
                                            value_57._cell(1).value = value_61
                                        finally:
                                            _roots.heap.poll()
                                        try:
                                            value_62 = state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6.get()
                                            value_63 = value_62 + 1.0
                                            state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6.value = value_63
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            def value_64():
                                                nonlocal local_t2p_l9471_8955404d3c_1, local_t2p_l9473_97ae6c749f_41
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_65 = _Vector([], 0)
                                                        local_t2p_l9474_99cd528d73_65 = _roots.bind(_Cell(value_65))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_67 = _roots.keep(local_t2p_l9474_99cd528d73_65)
                                                    value_68 = _roots.keep(value_67)
                                                return value_68
                                            value_69 = _roots.keep(value_64())
                                            local_t2p_l9475_3a3a8eaff4_69 = _roots.bind(_Cell(value_69))
                                        with _roots.heap.statement_context:
                                            def value_71():
                                                nonlocal local_t2p_l9471_8955404d3c_1, local_t2p_l9473_97ae6c749f_41
                                                try:
                                                    value_72 = local_t2p_l9470_5c74c86327_0.get()
                                                    if value_72 is None:
                                                        raise PortableFault(1, None)
                                                    value_73 = value_72.get()
                                                    value_74 = (value_73._fields[4].get() if value_73._addressed & (1 << 4) else value_73._fields[4])
                                                    local_t2p_l9476_cf6d8fec33_74 = value_74
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_76 = local_t2p_l9476_cf6d8fec33_74
                                                            value_77 = local_t2p_l9470_5c74c86327_0.get()
                                                            if value_77 is None:
                                                                raise PortableFault(1, None)
                                                            value_78 = value_77.get()
                                                            value_79 = (value_78._fields[3].get() if value_78._addressed & (1 << 3) else value_78._fields[3])
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            value_81 = len(value_80.cells)
                                                            value_82 = int(value_81) & ((1 << 64) - 1)
                                                            value_83 = float(value_82)
                                                            value_84 = value_76 < value_83
                                                            value_85 = value_84
                                                        finally:
                                                            _roots.heap.poll()
                                                        if not value_85:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_86 = local_t2p_l9475_3a3a8eaff4_69.get()
                                                                _roots.operands[-1].append(value_86)
                                                                if value_86 is None:
                                                                    raise PortableFault(1, None)
                                                                value_87 = value_86.get()
                                                                _roots.operands[-1].append(value_87)
                                                                value_88 = local_t2p_l9470_5c74c86327_0.get()
                                                                _roots.operands[-1].append(value_88)
                                                                if value_88 is None:
                                                                    raise PortableFault(1, None)
                                                                value_89 = value_88.get()
                                                                _roots.operands[-1].append(value_89)
                                                                value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                                                                _roots.operands[-1].append(value_90)
                                                                if value_90 is None:
                                                                    raise PortableFault(1, None)
                                                                value_91 = value_90.get()
                                                                _roots.operands[-1].append(value_91)
                                                                value_92 = local_t2p_l9476_cf6d8fec33_74
                                                                value_93 = _roots.keep(value_92)
                                                                if math.isnan(value_93):
                                                                    value_93 = 0
                                                                elif math.isinf(value_93):
                                                                    value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                                                else:
                                                                    value_93 = int(value_93)
                                                                value_94 = int(value_93) & ((1 << 64) - 1)
                                                                if value_94 < 0 or value_94 >= len(value_91.cells):
                                                                    raise PortableFault(1, None)
                                                                value_95 = value_91.cells[value_94].get()
                                                                _roots.operands[-1].append(value_95)
                                                                value_96 = _roots.keep(value_87.capacity)
                                                                try:
                                                                    value_87.cells.append(_Cell(value_95))
                                                                    value_97 = _roots.keep(len(value_87.cells))
                                                                    value_87.capacity = value_96 if value_97 <= value_96 else max(value_97, max(1, value_96 * 2))
                                                                    if value_87.capacity != value_96:
                                                                        value_87.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_98 = local_t2p_l9476_cf6d8fec33_74
                                                                value_99 = value_98 + 1.0
                                                                local_t2p_l9476_cf6d8fec33_74 = value_99
                                                            finally:
                                                                _roots.heap.poll()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_71()
                                        try:
                                            value_100 = None
                                            try:
                                                value_102 = local_t2p_l9470_5c74c86327_0.get()
                                                if value_102 is None:
                                                    raise PortableFault(1, None)
                                                value_103 = value_102.get()
                                                value_101 = value_103
                                            except PortableFault as value_104:
                                                value_100 = value_104
                                                value_101 = None
                                            value_105 = local_t2p_l9475_3a3a8eaff4_69.get()
                                            if value_100 is not None:
                                                raise value_100
                                            value_101._cell(3).value = value_105
                                        finally:
                                            _roots.heap.poll()
                                        try:
                                            value_106 = None
                                            try:
                                                value_108 = local_t2p_l9470_5c74c86327_0.get()
                                                if value_108 is None:
                                                    raise PortableFault(1, None)
                                                value_109 = value_108.get()
                                                value_107 = value_109
                                            except PortableFault as value_110:
                                                value_106 = value_110
                                                value_107 = None
                                            if value_106 is not None:
                                                raise value_106
                                            value_107._cell(4).value = 0.0
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_111 = local_t2p_l9470_5c74c86327_0.get()
                                            _roots.operands[-1].append(value_111)
                                            value_112 = _Cell(value_111)
                                            _roots.operands[-1].append(value_112)
                                            value_113 = fn_t2p_rt_node_timers_ts_place_1365____70fcc02d54(state, value_112)
                                        with _roots.heap.statement_context:
                                            value_114 = local_t2p_l9471_8955404d3c_1
                                            raise _Return(value_114)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_115 = local_t2p_l9471_8955404d3c_1
                                if value_115:
                                    with _roots.heap.statement_context:
                                        value_116 = _Cell(False)
                                        _roots.operands[-1].append(value_116)
                                        value_117 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_116)
                                else:
                                    try:
                                        local_t2p_l9471_8955404d3c_1 = True
                                    finally:
                                        _roots.heap.poll()
                            try:
                                value_118 = None
                                try:
                                    value_120 = local_t2p_l9470_5c74c86327_0.get()
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120.get()
                                    value_119 = value_121
                                except PortableFault as value_122:
                                    value_118 = value_122
                                    value_119 = None
                                value_123 = local_t2p_l9470_5c74c86327_0.get()
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_124 = value_123.get()
                                value_125 = (value_124._fields[4].get() if value_124._addressed & (1 << 4) else value_124._fields[4])
                                value_126 = value_125 + 1.0
                                if value_118 is not None:
                                    raise value_118
                                value_119._cell(4).value = value_126
                            finally:
                                _roots.heap.poll()
                            try:
                                value_127 = local_t2p_l9472_6b29a1c496_24.get()
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127.get()
                                value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                                local_t2p_l9477_6e60da2962_129 = _roots.bind(_Cell(value_129))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_131 = _roots.keep(None)
                                try:
                                    value_133 = local_t2p_l9472_6b29a1c496_24.get()
                                    _roots.operands[-1].append(value_133)
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    _roots.operands[-1].append(value_134)
                                    value_132 = value_134
                                except PortableFault as value_135:
                                    value_131 = value_135
                                    value_132 = None
                                def value_136():
                                    def invoke():
                                        return fn_t2p_rt_node_timers_ts_emptyTimer_975____b483245c9f(state)
                                    def clone():
                                        return value_136()
                                    return _Function(fn_t2p_rt_node_timers_ts_emptyTimer_975____b483245c9f, invoke, clone, state._function_code(fn_t2p_rt_node_timers_ts_emptyTimer_975____b483245c9f), (state, ))
                                value_137 = _roots.keep(value_136())
                                if value_131 is not None:
                                    raise value_131
                                value_132._cell(1).value = value_137
                            with _roots.heap.statement_context:
                                value_138 = _roots.keep(None)
                                try:
                                    try:
                                        def value_140():
                                            nonlocal local_t2p_l9471_8955404d3c_1
                                            with _roots.heap.statement_context:
                                                value_141 = local_t2p_l9477_6e60da2962_129.get()
                                                _roots.operands[-1].append(value_141)
                                                if value_141 is None:
                                                    raise PortableFault(1, None)
                                                value_142 = value_141.invoke()
                                        value_140()
                                    except _Thrown as value_139:
                                        raise
                                except BaseException as value_139:
                                    value_138 = value_139
                                if not isinstance(value_138, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_138):
                                            def value_143():
                                                nonlocal local_t2p_l9471_8955404d3c_1
                                                with _roots.heap.statement_context:
                                                    value_144 = local_t2p_l9472_6b29a1c496_24.get()
                                                    _roots.operands[-1].append(value_144)
                                                    if value_144 is None:
                                                        raise PortableFault(1, None)
                                                    value_145 = value_144.get()
                                                    _roots.operands[-1].append(value_145)
                                                    value_146 = (value_145._fields[2].get() if value_145._addressed & (1 << 2) else value_145._fields[2])
                                                    if value_146:
                                                        try:
                                                            value_147 = state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8.get()
                                                            value_148 = value_147 - 1.0
                                                            state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8.value = value_148
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                            value_143()
                                    except BaseException as value_139:
                                        value_138 = value_139
                                if value_138 is not None:
                                    raise value_138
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
                value_149 = local_t2p_l9470_5c74c86327_0.get()
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                value_151 = fn_t2p_rt_node_timers_ts_drop_1807____f49e9c3acd(state, value_150)
            with _roots.heap.statement_context:
                value_152 = local_t2p_l9471_8955404d3c_1
                raise _Return(value_152)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_timers_ts_jsNodeTimersRun_43_9dfc5d00d6 = False
def fn_t2p_rt_node_timers_ts_jsNodeTimersRun_43_9dfc5d00d6(state) -> bool:
    "Generated function: fn_t2p_rt_node_timers_ts_jsNodeTimersRun_43_9dfc5d00d6"
    global _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersRun_43_9dfc5d00d6, unit_e17f2f9c3af6
    if not _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersRun_43_9dfc5d00d6:
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersRun_43_9dfc5d00d6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_timers_ts_retired_950____514437aec8.get()
                if value_1:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                local_t2p_l9478_f547fdc96f_1 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l9479_be1f83c591_2 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_4 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        value_6 = len(value_5.cells)
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = value_8 != 0.0
                        value_10 = value_9
                        if value_9:
                            value_11 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = 0.0
                            if math.isnan(value_13):
                                value_13 = 0
                            elif math.isinf(value_13):
                                value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                            else:
                                value_13 = int(value_13)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            if value_14 < 0 or value_14 >= len(value_12.cells):
                                raise PortableFault(1, None)
                            value_15 = value_12.cells[value_14].get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            value_18 = state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670.get()
                            value_19 = value_17 <= value_18
                            value_10 = value_19
                        value_20 = value_10
                    finally:
                        _roots.heap.poll()
                    if not value_20:
                        break
                    try:
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l9479_be1f83c591_2
                            if value_21:
                                with _roots.heap.statement_context:
                                    value_22 = _Cell(False)
                                    _roots.operands[-1].append(value_22)
                                    value_23 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeCheckpoint_75_1aa6bd776a(state, value_22)
                            else:
                                try:
                                    local_t2p_l9479_be1f83c591_2 = True
                                finally:
                                    _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_24 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                            _roots.operands[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _roots.keep(0.0)
                            if math.isnan(value_26):
                                value_26 = 0
                            elif math.isinf(value_26):
                                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                            else:
                                value_26 = int(value_26)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            if value_27 < 0 or value_27 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_28 = value_25.cells[value_27].get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = fn_t2p_rt_node_timers_ts_serve_3328____80222e905a(state, value_29)
                            if value_30:
                                try:
                                    local_t2p_l9478_f547fdc96f_1 = True
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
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
                value_31 = local_t2p_l9478_f547fdc96f_1
                return value_31
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_jsNodeTimersPendin_b9e0a8b6b9(state) -> bool:
    "Generated function: fn_t2p_rt_node_timers_ts_jsNodeTimersPendin_b9e0a8b6b9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_node_timers_ts_retired_950____514437aec8.get()
            value_2 = not (value_1)
            value_3 = value_2
            if value_2:
                value_4 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 != 0.0
                value_3 = value_9
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_timers_ts_jsNodeTimersRefere_d6d9c32ed5(state) -> bool:
    "Generated function: fn_t2p_rt_node_timers_ts_jsNodeTimersRefere_d6d9c32ed5"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_node_timers_ts_retired_950____514437aec8.get()
            value_2 = not (value_1)
            value_3 = value_2
            if value_2:
                value_4 = state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8.get()
                value_5 = value_4 > 0.0
                value_3 = value_5
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_node_timers_ts_jsNodeTimersDeadli_8263645e57 = False
def fn_t2p_rt_node_timers_ts_jsNodeTimersDeadli_8263645e57(state):
    "Generated function: fn_t2p_rt_node_timers_ts_jsNodeTimersDeadli_8263645e57"
    global _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersDeadli_8263645e57, unit_73e301235121, unit_8e554d95005e
    if not _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersDeadli_8263645e57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        _linked_fn_t2p_rt_node_timers_ts_jsNodeTimersDeadli_8263645e57 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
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
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: no Node timer deadline is pending")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_9 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(0.0, 0.0)
                                local_t2p_l9480_684a1ad1bf_9 = _roots.bind(_Cell(value_9))
                            finally:
                                _roots.heap.poll()
                            value_11 = _roots.keep(local_t2p_l9480_684a1ad1bf_9)
                            value_12 = _roots.keep(value_11)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            try:
                value_13 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = 0.0
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_17 = value_14.cells[value_16].get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                local_t2p_l9481_4aa293631b_19 = value_19
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_21 = local_t2p_l9481_4aa293631b_19
                value_22 = value_21 >= 0.0
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l9481_4aa293631b_19
                    value_25 = value_24 <= 9000000000.0
                    value_23 = value_25
                value_26 = _roots.keep(not (value_23))
                if value_26:
                    with _roots.heap.statement_context:
                        value_27 = _Cell("t2p: Node timer deadline exceeds the native monotonic clock range")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_27)
                        _roots.operands[-1].append(value_28)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_29 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(0.0, 0.0)
                                local_t2p_l9482_782e24c13b_29 = _roots.bind(_Cell(value_29))
                            finally:
                                _roots.heap.poll()
                            value_31 = _roots.keep(local_t2p_l9482_782e24c13b_29)
                            value_32 = _roots.keep(value_31)
                        _roots.operands[0].append(value_32)
                        return value_32
                else:
                    pass
            try:
                value_33 = local_t2p_l9481_4aa293631b_19
                value_34 = value_33 * 1000000.0
                local_t2p_l9483_3e949f7756_34 = value_34
            finally:
                _roots.heap.poll()
            try:
                value_36 = local_t2p_l9483_3e949f7756_34
                if 4294967296.0 == 0.0:
                    value_37 = float('nan')
                else:
                    try:
                        value_37 = math.fmod(value_36, 4294967296.0)
                    except ValueError:
                        value_37 = float('nan')
                local_t2p_l9484_4112133a3a_37 = value_37
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_39 = local_t2p_l9484_4112133a3a_37
                        value_40 = local_t2p_l9483_3e949f7756_34
                        value_41 = local_t2p_l9484_4112133a3a_37
                        value_42 = value_40 - value_41
                        if 4294967296.0 == 0.0:
                            value_43 = float('nan') if value_42 == 0.0 or math.isnan(value_42) else math.copysign(float('inf'), value_42 * math.copysign(1.0, 4294967296.0))
                        else:
                            value_43 = value_42 / 4294967296.0
                        value_44 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_39, value_43)
                        local_t2p_l9485_bd986de494_44 = _roots.bind(_Cell(value_44))
                    finally:
                        _roots.heap.poll()
                    value_46 = _roots.keep(local_t2p_l9485_bd986de494_44)
                    value_47 = _roots.keep(value_46)
                _roots.operands[0].append(value_47)
                return value_47
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_jsNodeTimersRetire_2243ed7e08(state) -> None:
    "Generated function: fn_t2p_rt_node_timers_ts_jsNodeTimersRetire_2243ed7e08"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_timers_ts_retired_950____514437aec8.get()
                if value_1:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                state.global_t2p_rt_node_timers_ts_retired_950____514437aec8.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9486_20bc6db1d7_1 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l9486_20bc6db1d7_1
                            value_4 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            _roots.heap.poll()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_11 = state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.get()
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    value_13 = local_t2p_l9486_20bc6db1d7_1
                                    value_14 = value_13
                                    if math.isnan(value_14):
                                        value_14 = 0
                                    elif math.isinf(value_14):
                                        value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                    else:
                                        value_14 = int(value_14)
                                    value_15 = int(value_14) & ((1 << 64) - 1)
                                    if value_15 < 0 or value_15 >= len(value_12.cells):
                                        raise PortableFault(1, None)
                                    value_16 = value_12.cells[value_15].get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                                    local_t2p_l9487_9fafe1403a_18 = _roots.bind(_Cell(value_18))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l9488_7449c829d1_19 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_21 = local_t2p_l9488_7449c829d1_19
                                                value_22 = local_t2p_l9487_9fafe1403a_18.get()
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
                                                def value_29():
                                                    nonlocal local_t2p_l9486_20bc6db1d7_1, local_t2p_l9488_7449c829d1_19
                                                    with _roots.heap.statement_context:
                                                        value_30 = _roots.keep(None)
                                                        try:
                                                            value_32 = local_t2p_l9487_9fafe1403a_18.get()
                                                            _roots.operands[-1].append(value_32)
                                                            if value_32 is None:
                                                                raise PortableFault(1, None)
                                                            value_33 = value_32.get()
                                                            _roots.operands[-1].append(value_33)
                                                            value_34 = local_t2p_l9488_7449c829d1_19
                                                            value_35 = _roots.keep(value_34)
                                                            if math.isnan(value_35):
                                                                value_35 = 0
                                                            elif math.isinf(value_35):
                                                                value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                                            else:
                                                                value_35 = int(value_35)
                                                            value_36 = int(value_35) & ((1 << 64) - 1)
                                                            if value_36 < 0 or value_36 >= len(value_33.cells):
                                                                raise PortableFault(1, None)
                                                            value_37 = value_33.cells[value_36].get()
                                                            _roots.operands[-1].append(value_37)
                                                            if value_37 is None:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37.get()
                                                            _roots.operands[-1].append(value_38)
                                                            value_31 = value_38
                                                        except PortableFault as value_39:
                                                            value_30 = value_39
                                                            value_31 = None
                                                        def value_40():
                                                            def invoke():
                                                                return fn_t2p_rt_node_timers_ts_emptyTimer_975____b483245c9f(state)
                                                            def clone():
                                                                return value_40()
                                                            return _Function(fn_t2p_rt_node_timers_ts_emptyTimer_975____b483245c9f, invoke, clone, state._function_code(fn_t2p_rt_node_timers_ts_emptyTimer_975____b483245c9f), (state, ))
                                                        value_41 = _roots.keep(value_40())
                                                        if value_30 is not None:
                                                            raise value_30
                                                        value_31._cell(1).value = value_41
                                                value_29()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_42():
                                                    nonlocal local_t2p_l9486_20bc6db1d7_1, local_t2p_l9488_7449c829d1_19
                                                    try:
                                                        value_43 = local_t2p_l9488_7449c829d1_19
                                                        value_44 = value_43 + 1.0
                                                        local_t2p_l9488_7449c829d1_19 = value_44
                                                    finally:
                                                        _roots.heap.poll()
                                                value_42()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l9486_20bc6db1d7_1
                                value_46 = value_45 + 1.0
                                local_t2p_l9486_20bc6db1d7_1 = value_46
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_47 = _Vector([], 0)
                        local_t2p_l9489_68336e8d16_47 = _roots.bind(_Cell(value_47))
                    finally:
                        _roots.heap.poll()
                    value_49 = _roots.keep(local_t2p_l9489_68336e8d16_47)
                    value_50 = _roots.keep(value_49)
                state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.value = value_50
            try:
                state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8.value = 0.0
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_queue_843___initia_941d104d0d(state):
    "Generated function: fn_t2p_rt_node_timers_ts_queue_843___initia_941d104d0d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45836_761caaf3b7_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45836_761caaf3b7_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_nextListId_871___i_7bf091da11(state) -> float:
    "Generated function: fn_t2p_rt_node_timers_ts_nextListId_871___i_7bf091da11"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_timers_ts_referencedCount_89_8e0e84cd01(state) -> float:
    "Generated function: fn_t2p_rt_node_timers_ts_referencedCount_89_8e0e84cd01"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_timers_ts_loopNow_914___init_ad4cab4c95(state) -> float:
    "Generated function: fn_t2p_rt_node_timers_ts_loopNow_914___init_ad4cab4c95"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_timers_ts_updated_930___init_4632717e21(state) -> bool:
    "Generated function: fn_t2p_rt_node_timers_ts_updated_930___init_4632717e21"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_timers_ts_retired_950___init_c80e9666fe(state) -> bool:
    "Generated function: fn_t2p_rt_node_timers_ts_retired_950___init_c80e9666fe"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_6dade91713(state):
    "Generated function: fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_6dade91713"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_timers_ts_queue_843___initia_941d104d0d(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_d5e7ac4065(state) -> float:
    "Generated function: fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_d5e7ac4065"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_timers_ts_nextListId_871___i_7bf091da11(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_5acd1f0116(state) -> float:
    "Generated function: fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_5acd1f0116"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_timers_ts_referencedCount_89_8e0e84cd01(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_c0a315e168(state) -> float:
    "Generated function: fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_c0a315e168"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_timers_ts_loopNow_914___init_ad4cab4c95(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_55b56240f8(state) -> bool:
    "Generated function: fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_55b56240f8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_timers_ts_updated_930___init_4632717e21(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_b7efe7cbad(state) -> bool:
    "Generated function: fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_b7efe7cbad"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_timers_ts_retired_950___init_c80e9666fe(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
