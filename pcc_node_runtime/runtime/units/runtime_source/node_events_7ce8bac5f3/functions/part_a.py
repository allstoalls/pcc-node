# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeHasEvent_358_4a52da3db3 = False
def fn_t2p_rt_node_events_ts_jsNodeHasEvent_358_4a52da3db3(state, local_t2p_l8250_2d41649189_0) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeHasEvent_358_4a52da3db3"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeHasEvent_358_4a52da3db3, unit_d6ad5c721262
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeHasEvent_358_4a52da3db3:
        from pcc_node_runtime.runtime.units.runtime_source import node_events_7ce8bac5f3 as unit_d6ad5c721262
        _linked_fn_t2p_rt_node_events_ts_jsNodeHasEvent_358_4a52da3db3 = True
    with state._heap.frame(state, (local_t2p_l8250_2d41649189_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8250_2d41649189_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = state.global_t2p_rt_node_events_ts_events_2557____a4d3817152.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = local_t2p_l8250_2d41649189_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _roots.operands[-1].append(value_8)
                    if not isinstance(value_6, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_6.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                    value_9 = id(value_8) in value_6.entries
                    value_5 = value_9
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_ignoreRemoved_8509_b5dba091aa(state, local_t2p_l8305_48dedec651_0, local_t2p_l8306_74e1a4f7be_1, local_t2p_l8307_f5bd32d237_2, local_t2p_l8308_7c5e99fe4e_3) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_ignoreRemoved_8509_b5dba091aa"
    with state._heap.frame(state, (local_t2p_l8305_48dedec651_0, local_t2p_l8306_74e1a4f7be_1, local_t2p_l8307_f5bd32d237_2, local_t2p_l8308_7c5e99fe4e_3,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b = False
def fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b(state, local_t2p_l8319_22c6f57ce9_0, local_t2p_l8320_9f16037989_1) -> float:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b, unit_5b21311afb88
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        _linked_fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b = True
    with state._heap.frame(state, (local_t2p_l8319_22c6f57ce9_0, local_t2p_l8320_9f16037989_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8319_22c6f57ce9_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l8320_9f16037989_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, value_4, value_6)
                local_t2p_l8321_8f2726c211_7 = value_7
            with _roots.heap.statement_context:
                value_9 = local_t2p_l8321_8f2726c211_7
                value_10 = value_9 < 0.0
                if value_10:
                    value_11 = 0.0
                else:
                    value_12 = local_t2p_l8319_22c6f57ce9_0.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = local_t2p_l8321_8f2726c211_7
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
                    value_11 = value_21
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_removeRoot_12319___f62b2bee8b(state, local_t2p_l8361_de8bf9000c_0, local_t2p_l8362_7cbc20e91d_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_removeRoot_12319___f62b2bee8b"
    with state._heap.frame(state, (local_t2p_l8361_de8bf9000c_0, local_t2p_l8362_7cbc20e91d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l8363_fdd532bd87_3 = _roots.bind(_Cell(value_3))
                    finally:
                        _roots.heap.poll()
                    value_5 = _roots.keep(local_t2p_l8363_fdd532bd87_3)
                    value_6 = _roots.keep(value_5)
                local_t2p_l8364_7b32179f50_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8365_ce9c0fddf1_7 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l8365_ce9c0fddf1_7
                            value_10 = local_t2p_l8361_de8bf9000c_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_9 < value_16
                            value_18 = value_17
                        finally:
                            _roots.heap.poll()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l8361_de8bf9000c_0.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l8365_ce9c0fddf1_7
                                value_24 = _roots.keep(value_23)
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_22.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_22.cells[value_25].get()
                                _roots.operands[-1].append(value_26)
                                value_27 = local_t2p_l8362_7cbc20e91d_1.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = _reference_identity(value_26) != _reference_identity(value_27)
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_29 = local_t2p_l8364_7b32179f50_6.get()
                                        _roots.operands[-1].append(value_29)
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _roots.operands[-1].append(value_30)
                                        value_31 = local_t2p_l8361_de8bf9000c_0.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _roots.operands[-1].append(value_32)
                                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                        _roots.operands[-1].append(value_33)
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        _roots.operands[-1].append(value_34)
                                        value_35 = local_t2p_l8365_ce9c0fddf1_7
                                        value_36 = _roots.keep(value_35)
                                        if math.isnan(value_36):
                                            value_36 = 0
                                        elif math.isinf(value_36):
                                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                        else:
                                            value_36 = int(value_36)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        if value_37 < 0 or value_37 >= len(value_34.cells):
                                            raise PortableFault(1, None)
                                        value_38 = value_34.cells[value_37].get()
                                        _roots.operands[-1].append(value_38)
                                        value_39 = _roots.keep(value_30.capacity)
                                        try:
                                            value_30.cells.append(_Cell(value_38))
                                            value_40 = _roots.keep(len(value_30.cells))
                                            value_30.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                                            if value_30.capacity != value_39:
                                                value_30.owner = object()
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
                                value_41 = local_t2p_l8365_ce9c0fddf1_7
                                value_42 = value_41 + 1.0
                                local_t2p_l8365_ce9c0fddf1_7 = value_42
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_43 = None
                try:
                    value_45 = local_t2p_l8361_de8bf9000c_0.get()
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    value_44 = value_46
                except PortableFault as value_47:
                    value_43 = value_47
                    value_44 = None
                value_48 = local_t2p_l8364_7b32179f50_6.get()
                if value_43 is not None:
                    raise value_43
                value_44._cell(1).value = value_48
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc = False
def fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc(state, local_t2p_l8389_16bcf5d55d_0, local_t2p_l8390_2d85e9ca42_1, local_t2p_l8391_0a439cb3e1_2) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc, unit_49c1a88cceb2, unit_5b21311afb88
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3 import types as unit_49c1a88cceb2
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        _linked_fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc = True
    with state._heap.frame(state, (local_t2p_l8389_16bcf5d55d_0, local_t2p_l8390_2d85e9ca42_1, local_t2p_l8391_0a439cb3e1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8389_16bcf5d55d_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8390_2d85e9ca42_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_handlerIndex_13410_f3b2dc4746(state, value_5, value_7)
                local_t2p_l8392_4045286c77_8 = value_8
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8392_4045286c77_8
                value_11 = value_10 < 0.0
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l8389_16bcf5d55d_0.get()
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
                        with _roots.heap.scope_context:
                            try:
                                value_16 = local_t2p_l8390_2d85e9ca42_1.get()
                                value_17 = local_t2p_l8391_0a439cb3e1_2.get()
                                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                value_19 = unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_EventHandler_1619__a42f68916b(value_16, value_18)
                                local_t2p_l8393_7c48009fe9_19 = _roots.bind(_Cell(value_19))
                            finally:
                                _roots.heap.poll()
                            value_21 = _roots.keep(local_t2p_l8393_7c48009fe9_19)
                            value_22 = _roots.keep(value_21)
                        value_23 = _roots.keep(value_15.capacity)
                        try:
                            value_15.cells.append(_Cell(value_22))
                            value_24 = _roots.keep(len(value_15.cells))
                            value_15.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                            if value_15.capacity != value_23:
                                value_15.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    try:
                        value_25 = None
                        try:
                            value_27 = local_t2p_l8389_16bcf5d55d_0.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = local_t2p_l8392_4045286c77_8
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
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            value_26 = value_35
                        except PortableFault as value_36:
                            value_25 = value_36
                            value_26 = None
                        value_37 = local_t2p_l8391_0a439cb3e1_2.get()
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        if value_25 is not None:
                            raise value_25
                        value_26._cell(1).value = _storage._store_37f69ecb266d05(value_26._cell(1).value, value_38)
                    finally:
                        _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
