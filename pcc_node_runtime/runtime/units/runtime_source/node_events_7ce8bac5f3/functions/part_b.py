# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventTarget__663448fb2f = False
def fn_t2p_rt_node_events_ts_jsNodeEventTarget__663448fb2f(state, local_t2p_l8264_9c299c9478_0):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventTarget__663448fb2f"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventTarget__663448fb2f, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventTarget__663448fb2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventTarget__663448fb2f = True
    with state._heap.frame(state, (local_t2p_l8264_9c299c9478_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l8264_9c299c9478_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _storage._copy_a23f0f416c0c47(value_4, False)
                local_t2p_l8265_ff5c2f438c_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8265_ff5c2f438c_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_a23f0f416c0c47(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 1
                if value_10:
                    value_12 = local_t2p_l8264_9c299c9478_0.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = local_t2p_l8265_ff5c2f438c_5.get()
                    _roots.operands[-1].append(value_17)
                    if value_17.tag != 1:
                        raise PortableFault(1, None)
                    value_18 = value_17.cells[1].get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_16, value_20)
                    _roots.operands[-1].append(value_21)
                    value_11 = value_21
                else:
                    value_22 = local_t2p_l8264_9c299c9478_0.get()
                    _roots.operands[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_11 = value_25
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943 = False
def fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943(state, local_t2p_l8271_90ac9e1c71_0, local_t2p_l8272_26abd4095d_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943, unit_c5b759cbee62, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventSetActi_7f7ac5f943 = True
    with state._heap.frame(state, (local_t2p_l8271_90ac9e1c71_0, local_t2p_l8272_26abd4095d_1,)) as _roots:
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l8271_90ac9e1c71_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l8272_26abd4095d_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(5).value = value_8
            finally:
                _roots.heap.poll()
            try:
                value_9 = local_t2p_l8271_90ac9e1c71_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _storage._copy_a23f0f416c0c47(value_11, False)
                local_t2p_l8273_575fe03841_12 = _roots.bind(_Cell(value_12))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8273_575fe03841_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_a23f0f416c0c47(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = value_15.tag
                value_17 = value_16 == 1
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l8271_90ac9e1c71_0.get()
                        _roots.operands[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l8273_575fe03841_12.get()
                        _roots.operands[-1].append(value_23)
                        if value_23.tag != 1:
                            raise PortableFault(1, None)
                        value_24 = value_23.cells[2].get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l8272_26abd4095d_1.get()
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_22, value_26, value_30)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_jsNodeEventDefault_5fb903ac2f(state, local_t2p_l8294_efbd9854dc_0) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventDefault_5fb903ac2f"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l8294_efbd9854dc_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[9].get() if value_3._addressed & (1 << 9) else value_3._fields[9])
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l8294_efbd9854dc_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[10].get() if value_7._addressed & (1 << 10) else value_7._fields[10])
                value_5 = value_8
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8294_efbd9854dc_0, _leaf_result))

_linked_fn_t2p_rt_node_events_ts_clearPassive_17620_2c14cb5123 = False
def fn_t2p_rt_node_events_ts_clearPassive_17620_2c14cb5123(state, local_t2p_l8429_8ad231fc05_0) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_clearPassive_17620_2c14cb5123"
    global _linked_fn_t2p_rt_node_events_ts_clearPassive_17620_2c14cb5123, unit_54533631612d, unit_73e301235121, unit_978244ecfe9e, unit_c5b759cbee62, unit_c5fed1039dd5, unit_d6ad5c721262, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_events_ts_clearPassive_17620_2c14cb5123:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_node_runtime.runtime.units.runtime_source import node_events_7ce8bac5f3 as unit_d6ad5c721262
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_events_ts_clearPassive_17620_2c14cb5123 = True
    with state._heap.frame(state, (local_t2p_l8429_8ad231fc05_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8429_8ad231fc05_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = state.global_t2p_rt_node_events_ts_events_2557____a4d3817152.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = local_t2p_l8429_8ad231fc05_0.get()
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
                if value_5:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_10 = state.global_t2p_rt_node_events_ts_events_2557____a4d3817152.get()
                            _roots.operands[-1].append(value_10)
                            value_11 = local_t2p_l8429_8ad231fc05_0.get()
                            _roots.operands[-1].append(value_11)
                            if value_11.tag != 6:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_54533631612d.fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f(state)
                            _roots.operands[-1].append(value_13)
                            if not isinstance(value_10, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_10.check(state._heap, value_12, 1, "t2p: invalid weak-table handle")
                            value_14 = _roots.keep(value_10.entries.get(id(value_12)))
                            if value_14 is None:
                                value_15 = value_13
                            else:
                                value_15 = value_14[1]
                            value_16 = _roots.keep(value_15)
                            local_t2p_l8430_82bbb981a5_16 = _roots.bind(_Cell(value_16))
                        with _roots.heap.statement_context:
                            value_18 = local_t2p_l8430_82bbb981a5_16.get()
                            _roots.operands[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._copy_a23f0f416c0c47(value_20, False)
                            _roots.operands[-1].append(value_21)
                            value_22 = value_21.tag
                            value_23 = value_22 == 0
                            if value_23:
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l8430_82bbb981a5_16.get()
                                    _roots.operands[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
                                    if value_26:
                                        def value_27():
                                            try:
                                                value_28 = None
                                                try:
                                                    value_30 = local_t2p_l8430_82bbb981a5_16.get()
                                                    if value_30 is None:
                                                        raise PortableFault(1, None)
                                                    value_31 = value_30.get()
                                                    value_29 = value_31
                                                except PortableFault as value_32:
                                                    value_28 = value_32
                                                    value_29 = None
                                                if value_28 is not None:
                                                    raise value_28
                                                value_29._cell(6).value = False
                                            finally:
                                                _roots.heap.poll()
                                        value_27()
                                    else:
                                        pass
                                try:
                                    return None
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_33 = state.global_t2p_rt_node_events_ts_nativePassiveKey_9_d1a60dd720.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                value_35 = value_34 == 5
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l8429_8ad231fc05_0.get()
                    _roots.operands[-1].append(value_37)
                    value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                    value_39 = value_38 != 0
                    value_36 = value_39
                value_40 = value_36
                if value_36:
                    value_41 = local_t2p_l8429_8ad231fc05_0.get()
                    _roots.operands[-1].append(value_41)
                    value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                    value_43 = value_42 != 1
                    value_40 = value_43
                if value_40:
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l8429_8ad231fc05_0.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = state.global_t2p_rt_node_events_ts_nativePassiveKey_9_d1a60dd720.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_46, value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_51)
                        if value_52:
                            with _roots.heap.statement_context:
                                value_53 = local_t2p_l8429_8ad231fc05_0.get()
                                _roots.operands[-1].append(value_53)
                                value_54 = _storage._read_tag_37f69ecb266d05(value_53, _roots.operands[-1])
                                value_55 = value_54 != 6
                                if value_55:
                                    with _roots.heap.statement_context:
                                        value_56 = _Cell("t2p: primitive Event passive writes need native diagnostics")
                                        _roots.operands[-1].append(value_56)
                                        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_56)
                                        _roots.operands[-1].append(value_57)
                                    try:
                                        return None
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_58 = local_t2p_l8429_8ad231fc05_0.get()
                                _roots.operands[-1].append(value_58)
                                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                _roots.operands[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _roots.operands[-1].append(value_60)
                                value_61 = state.global_t2p_rt_node_events_ts_nativePassiveKey_9_d1a60dd720.get()
                                _roots.operands[-1].append(value_61)
                                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                _roots.operands[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(False)
                                _roots.operands[-1].append(value_64)
                                value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_60, value_63, value_66)
                        else:
                            pass
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_t2p_static_fn_9272_e31f50ac60(state, local_t2p_l8459_ceeb49a925_0, local_t2p_l8460_b427d13e9f_1, local_t2p_l8461_82caf51bc6_2) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_t2p_static_fn_9272_e31f50ac60"
    with state._heap.frame(state, (local_t2p_l8459_ceeb49a925_0, local_t2p_l8460_b427d13e9f_1, local_t2p_l8461_82caf51bc6_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8459_ceeb49a925_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[9].get() if value_5._addressed & (1 << 9) else value_5._fields[9])
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8461_82caf51bc6_2.get()
                value_8 = local_t2p_l8460_b427d13e9f_1.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_events_ts_events_2557___init_a98305bbb6(state):
    "Generated function: fn_t2p_rt_node_events_ts_events_2557___init_a98305bbb6"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _roots.keep(_WeakMap(state._heap))
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
