# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_immediate_6415____dd9b8d9b3a = False
def fn_t2p_rt_node_events_ts_immediate_6415____dd9b8d9b3a(state, local_t2p_l8279_53b707878f_0) -> bool:
    "Generated function: fn_t2p_rt_node_events_ts_immediate_6415____dd9b8d9b3a"
    global _linked_fn_t2p_rt_node_events_ts_immediate_6415____dd9b8d9b3a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_events_ts_immediate_6415____dd9b8d9b3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_events_ts_immediate_6415____dd9b8d9b3a = True
    with state._heap.frame(state, (local_t2p_l8279_53b707878f_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l8279_53b707878f_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _storage._copy_a23f0f416c0c47(value_4, False)
                local_t2p_l8280_f1f7e67034_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8280_f1f7e67034_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_a23f0f416c0c47(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 0
                if value_10:
                    try:
                        value_11 = local_t2p_l8279_53b707878f_0.get()
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        value_13 = (value_12._fields[7].get() if value_12._addressed & (1 << 7) else value_12._fields[7])
                        return value_13
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8279_53b707878f_0.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l8280_f1f7e67034_5.get()
                _roots.operands[-1].append(value_19)
                if value_19.tag != 1:
                    raise PortableFault(1, None)
                value_20 = value_19.cells[4].get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_22)
                _roots.operands[-1].append(value_23)
                local_t2p_l8281_5eeef29081_23 = _roots.bind(_Cell(value_23))
            try:
                value_25 = local_t2p_l8281_5eeef29081_23.get()
                value_26 = _storage._read_tag_37f69ecb266d05(value_25, None)
                value_27 = value_26 == 2
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l8281_5eeef29081_23.get()
                    if value_29.tag != 2:
                        raise PortableFault(1, None)
                    value_30 = value_29._read(0)
                    value_28 = value_30
                return value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
