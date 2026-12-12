# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_stopForListener_8_6b64268dbe = False
def fn_t2p_rt_port_objects_ts_stopForListener_8_6b64268dbe(state, local_t2p_l9621_4ad2054c92_0, local_t2p_l9622_cf1e337cdf_1) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_stopForListener_8_6b64268dbe"
    global _linked_fn_t2p_rt_port_objects_ts_stopForListener_8_6b64268dbe, unit_72718de1863b, unit_8927ce87390f, unit_d967e2834616
    if not _linked_fn_t2p_rt_port_objects_ts_stopForListener_8_6b64268dbe:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        _linked_fn_t2p_rt_port_objects_ts_stopForListener_8_6b64268dbe = True
    with state._heap.frame(state, (local_t2p_l9621_4ad2054c92_0, local_t2p_l9622_cf1e337cdf_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9622_cf1e337cdf_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l9622_cf1e337cdf_1.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 3:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    value_9 = value_8 == 0.0
                    value_6 = value_9
                if value_6:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l9621_4ad2054c92_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_12)
                        _roots.operands[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(0.0)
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
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortStop_3600___b3818ef6d8(state, value_18)
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l9621_4ad2054c92_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell("unref")
                        _roots.operands[-1].append(value_23)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l9623_79b62870fb_24 = _roots.bind(_Cell(value_24))
                            finally:
                                _roots.heap.poll()
                            value_26 = _roots.keep(local_t2p_l9623_79b62870fb_24)
                            value_27 = _roots.keep(value_26)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell("port")
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_22, value_23, value_28, value_29)
                        _roots.operands[-1].append(value_30)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05(state, local_t2p_l9687_5739d23c93_0, local_t2p_l9688_1c5dbbe921_1, local_t2p_l9689_03827097c6_2, local_t2p_l9690_7721a6d5cb_3):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_990_7a471a1f05 = True
    with state._heap.frame(state, (local_t2p_l9687_5739d23c93_0, local_t2p_l9688_1c5dbbe921_1, local_t2p_l9689_03827097c6_2, local_t2p_l9690_7721a6d5cb_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9690_7721a6d5cb_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(1.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l9691_0b49e63d09_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l9691_0b49e63d09_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 4
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l9691_0b49e63d09_8.get()
                    _roots.operands[-1].append(value_14)
                    if value_14.tag != 4:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    value_16 = value_15 == "message"
                    value_13 = value_16
                if value_13:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l9687_5739d23c93_0.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l9690_7721a6d5cb_3.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(0.0)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_21, value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = fn_t2p_rt_port_objects_ts_stopForListener_8_6b64268dbe(state, value_19, value_24)
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l9688_1c5dbbe921_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l9689_03827097c6_2.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l9690_7721a6d5cb_3.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_28, value_31, value_33)
                _roots.operands[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
