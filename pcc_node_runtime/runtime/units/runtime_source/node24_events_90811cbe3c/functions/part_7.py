# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369(state, local_t2p_l10602_c2fc79ca1e_0, local_t2p_l10603_073156f28b_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369, unit_7f4a941242ea, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_e as unit_7f4a941242ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_54_a33a409369 = True
    with state._heap.frame(state, (local_t2p_l10602_c2fc79ca1e_0, local_t2p_l10603_073156f28b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10603_073156f28b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("listener")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l10604_78cb4e257a_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("newListener")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l10602_c2fc79ca1e_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l10604_78cb4e257a_7.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_nil_1257____6770524f1b(state, value_17)
                        if value_18:
                            value_20 = local_t2p_l10603_073156f28b_1.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                            _roots.operands[-1].append(value_21)
                            value_19 = value_21
                        else:
                            value_22 = local_t2p_l10604_78cb4e257a_7.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_19 = value_23
                        value_24 = _Cell(value_19)
                        _roots.operands[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_11, value_14, value_24], 3))
                        local_t2p_l10605_190a605570_25 = _roots.bind(_Cell(value_25))
                    value_27 = _roots.keep(local_t2p_l10605_190a605570_25)
                    value_28 = _roots.keep(value_27)
                _roots.operands[0].append(value_28)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b(state, local_t2p_l10618_440fdb3dc8_0, local_t2p_l10619_0c1597901c_1, local_t2p_l10620_c9d585b91f_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b, unit_e35610c692a1
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_a as unit_e35610c692a1
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b = True
    with state._heap.frame(state, (local_t2p_l10618_440fdb3dc8_0, local_t2p_l10619_0c1597901c_1, local_t2p_l10620_c9d585b91f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l10619_0c1597901c_1.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = local_t2p_l10618_440fdb3dc8_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l10619_0c1597901c_1.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l10620_c9d585b91f_2.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_e35610c692a1.fn_t2p_rt_node24_events_ts_onceWrap_6440____8c939dbed7(state, value_9, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_6, value_17], 2))
                        local_t2p_l10621_4ab84d795f_18 = _roots.bind(_Cell(value_18))
                    value_20 = _roots.keep(local_t2p_l10621_4ab84d795f_18)
                    value_21 = _roots.keep(value_20)
                _roots.operands[0].append(value_21)
                return value_21
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_11_e045b62a0c(state, local_t2p_l10641_99bf195389_0):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_11_e045b62a0c"
    with state._heap.frame(state, (local_t2p_l10641_99bf195389_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l10641_99bf195389_0.get()
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l10642_23d186a5d5_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l10642_23d186a5d5_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d(state):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_77df2aa53d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("removeListener")
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_1)
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _roots.keep(_Vector([value_3], 1))
                        local_t2p_l10645_77103a62f2_4 = _roots.bind(_Cell(value_4))
                    value_6 = _roots.keep(local_t2p_l10645_77103a62f2_4)
                    value_7 = _roots.keep(value_6)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496(state, local_t2p_l10654_f6599f6fcd_0, local_t2p_l10655_351a80585d_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496 = True
    with state._heap.frame(state, (local_t2p_l10654_f6599f6fcd_0, local_t2p_l10655_351a80585d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l10654_f6599f6fcd_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l10655_351a80585d_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(0.0)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_5, value_10], 2))
                        local_t2p_l10656_ee326a2007_11 = _roots.bind(_Cell(value_11))
                    value_13 = _roots.keep(local_t2p_l10656_ee326a2007_11)
                    value_14 = _roots.keep(value_13)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c7adae1c61 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c7adae1c61(state, local_t2p_l10657_cadc65f537_0, local_t2p_l10658_d335f0782e_1, local_t2p_l10659_72e9b37ab4_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c7adae1c61"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c7adae1c61, unit_3f738d404a83, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c7adae1c61:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_c7adae1c61 = True
    with state._heap.frame(state, (local_t2p_l10657_cadc65f537_0, local_t2p_l10658_d335f0782e_1, local_t2p_l10659_72e9b37ab4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10657_cadc65f537_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("init")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l10660_b115a585bc_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l10660_b115a585bc_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("call")
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l10658_d335f0782e_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l10659_72e9b37ab4_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496(state, capture0, capture1)
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        return value_21(value_24, value_26)
                    return _Function(fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496, invoke, clone, state._function_code(fn_t2p_rt_node24_events_ts_t2p_static_fn_14_0f52d18496), (state, capture0, capture1,))
                value_27 = _roots.keep(value_21(value_18, value_20))
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell("EventEmitter.init.call")
                _roots.operands[-1].append(value_29)
                value_30 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_14, value_15, value_28, value_29)
                _roots.operands[-1].append(value_30)
            with _roots.heap.statement_context:
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
