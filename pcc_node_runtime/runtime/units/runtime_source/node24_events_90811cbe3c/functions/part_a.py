# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_maxListeners_483_dfa37fb974 = False
def fn_t2p_rt_node24_events_ts_maxListeners_483_dfa37fb974(state, local_t2p_l10491_c978586f2e_0, local_t2p_l10492_64768c1a97_1):
    "Generated function: fn_t2p_rt_node24_events_ts_maxListeners_483_dfa37fb974"
    global _linked_fn_t2p_rt_node24_events_ts_maxListeners_483_dfa37fb974, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node24_events_ts_maxListeners_483_dfa37fb974:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node24_events_ts_maxListeners_483_dfa37fb974 = True
    with state._heap.frame(state, (local_t2p_l10491_c978586f2e_0, local_t2p_l10492_64768c1a97_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10492_64768c1a97_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("_maxListeners")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 0
                if value_9:
                    value_11 = local_t2p_l10491_c978586f2e_0.get()
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    _roots.operands[-1].append(value_13)
                    value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                    _roots.operands[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell("defaultMaxListeners")
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                    _roots.operands[-1].append(value_17)
                    value_10 = value_17
                else:
                    value_18 = local_t2p_l10492_64768c1a97_1.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell("_maxListeners")
                    _roots.operands[-1].append(value_21)
                    value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                    _roots.operands[-1].append(value_22)
                    value_10 = value_22
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_onceWrap_6440____8c939dbed7 = False
def fn_t2p_rt_node24_events_ts_onceWrap_6440____8c939dbed7(state, local_t2p_l10503_881b1439aa_0, local_t2p_l10504_a39a074ce6_1, local_t2p_l10505_4bcc94725e_2):
    "Generated function: fn_t2p_rt_node24_events_ts_onceWrap_6440____8c939dbed7"
    global _linked_fn_t2p_rt_node24_events_ts_onceWrap_6440____8c939dbed7, unit_3f738d404a83, unit_51fda80c043a, unit_8bbb157562b1, unit_f7fb2c430173
    if not _linked_fn_t2p_rt_node24_events_ts_onceWrap_6440____8c939dbed7:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_6 as unit_f7fb2c430173
        _linked_fn_t2p_rt_node24_events_ts_onceWrap_6440____8c939dbed7 = True
    with state._heap.frame(state, (local_t2p_l10503_881b1439aa_0, local_t2p_l10504_a39a074ce6_1, local_t2p_l10505_4bcc94725e_2,)) as _roots:
        try:
            try:
                local_t2p_l10506_f7779a7027_3 = _roots.bind(_Cell(False))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                local_t2p_l10507_343330d947_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = _Cell("onceWrapper")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l10503_881b1439aa_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l10504_a39a074ce6_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10505_4bcc94725e_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _roots.keep(local_t2p_l10506_f7779a7027_3)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(local_t2p_l10507_343330d947_5)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return unit_3f738d404a83.fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _storage._copy_37f69ecb266d05(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _storage._copy_37f69ecb266d05(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture3.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture4.get()
                        value_34 = _Cell(value_33)
                        return value_21(value_24, value_27, value_30, value_32, value_34)
                    return _Function(unit_3f738d404a83.fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef, invoke, clone, state._function_code(unit_3f738d404a83.fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef), (state, capture0, capture1, capture2, capture3, capture4,))
                value_35 = _roots.keep(value_21(value_10, value_13, value_16, value_18, value_20))
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_7137dd883e(state, value_7, value_36)
                _roots.operands[-1].append(value_37)
                local_t2p_l10507_343330d947_5.value = _storage._store_37f69ecb266d05(local_t2p_l10507_343330d947_5.value, value_37)
            with _roots.heap.statement_context:
                value_38 = local_t2p_l10507_343330d947_5.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("listener")
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l10505_4bcc94725e_2.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_40, value_41, value_44)
            try:
                value_46 = local_t2p_l10507_343330d947_5.get()
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2(state, local_t2p_l10643_fae4560459_0, local_t2p_l10644_21ae4197ef_1) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2, unit_3f738d404a83, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_a7057884c31b
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_7 as unit_a7057884c31b
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_2542bb81d2 = True
    with state._heap.frame(state, (local_t2p_l10643_fae4560459_0, local_t2p_l10644_21ae4197ef_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10644_21ae4197ef_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("removeListener")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_5, value_8)
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l10643_fae4560459_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("removeAllListeners")
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l10644_21ae4197ef_1.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        def value_18(capture0):
                            def invoke():
                                return unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_e045b62a0c(state, capture0)
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_37f69ecb266d05(value_19, True)
                                value_21 = _Cell(value_20)
                                return value_18(value_21)
                            return _Function(unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_e045b62a0c, invoke, clone, state._function_code(unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_11_e045b62a0c), (state, capture0,))
                        value_22 = _roots.keep(value_18(value_17))
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("this.removeAllListeners")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_13, value_14, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value
