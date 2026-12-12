# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430 = False
def fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, local_t2p_l10443_9580d2c07c_0, local_t2p_l10444_2aa8107aae_1, local_t2p_l10445_7ade5e4f0f_2, local_t2p_l10446_246deb47fa_3):
    "Generated function: fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430"
    global _linked_fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430 = True
    with state._heap.frame(state, (local_t2p_l10443_9580d2c07c_0, local_t2p_l10444_2aa8107aae_1, local_t2p_l10445_7ade5e4f0f_2, local_t2p_l10446_246deb47fa_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10443_9580d2c07c_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l10444_2aa8107aae_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l10447_1f8733cc0c_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l10447_1f8733cc0c_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l10443_9580d2c07c_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l10445_7ade5e4f0f_2.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.invoke()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l10446_246deb47fa_3.get()
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(True)
                _roots.operands[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_14, value_17, value_20, value_22, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_property_1535____8aa0ef77ba = False
def fn_t2p_rt_node24_events_ts_property_1535____8aa0ef77ba(state, local_t2p_l10451_8a9a73f646_0, local_t2p_l10452_2b9e9ccf4c_1):
    "Generated function: fn_t2p_rt_node24_events_ts_property_1535____8aa0ef77ba"
    global _linked_fn_t2p_rt_node24_events_ts_property_1535____8aa0ef77ba, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node24_events_ts_property_1535____8aa0ef77ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node24_events_ts_property_1535____8aa0ef77ba = True
    with state._heap.frame(state, (local_t2p_l10451_8a9a73f646_0, local_t2p_l10452_2b9e9ccf4c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l10453_15e04c6d3a_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10454_898db58499_4 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = local_t2p_l10454_898db58499_4
                            value_7 = local_t2p_l10451_8a9a73f646_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l10453_15e04c6d3a_3.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = local_t2p_l10451_8a9a73f646_0.get()
                                _roots.operands[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = local_t2p_l10454_898db58499_4
                                value_20 = _roots.keep(value_19)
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
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = local_t2p_l10452_2b9e9ccf4c_1.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l10454_898db58499_4
                                value_27 = _roots.keep(value_26)
                                if math.isnan(value_27):
                                    value_27 = 0
                                elif math.isinf(value_27):
                                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                else:
                                    value_27 = int(value_27)
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                if value_28 < 0 or value_28 >= len(value_25.cells):
                                    raise PortableFault(1, None)
                                value_29 = value_25.cells[value_28].get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_16, value_23, value_31)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l10454_898db58499_4
                                value_34 = value_33 + 1.0
                                local_t2p_l10454_898db58499_4 = value_34
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_35 = local_t2p_l10453_15e04c6d3a_3.get()
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_jsEmitterComplet_c603475eb8 = False
def fn_t2p_rt_node24_events_ts_jsEmitterComplet_c603475eb8(state, local_t2p_l10580_215bb1014f_0, local_t2p_l10581_1bfa094eb9_1, local_t2p_l10582_249778e3be_2) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_jsEmitterComplet_c603475eb8"
    global _linked_fn_t2p_rt_node24_events_ts_jsEmitterComplet_c603475eb8, unit_273e188b9448, unit_37fa0439de43
    if not _linked_fn_t2p_rt_node24_events_ts_jsEmitterComplet_c603475eb8:
        from pcc_node_runtime.runtime.units.runtime_source import node24_event_metadata_832ca79062 as unit_273e188b9448
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_37fa0439de43
        _linked_fn_t2p_rt_node24_events_ts_jsEmitterComplet_c603475eb8 = True
    with state._heap.frame(state, (local_t2p_l10580_215bb1014f_0, local_t2p_l10581_1bfa094eb9_1, local_t2p_l10582_249778e3be_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10580_215bb1014f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10581_1bfa094eb9_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10582_249778e3be_2.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11():
                    def invoke():
                        return unit_273e188b9448.fn_t2p_rt_node24_event_metadata_ts_jsEmitte_c09eb162a1(state)
                    def clone():
                        return value_11()
                    return _Function(unit_273e188b9448.fn_t2p_rt_node24_event_metadata_ts_jsEmitte_c09eb162a1, invoke, clone, state._function_code(unit_273e188b9448.fn_t2p_rt_node24_event_metadata_ts_jsEmitte_c09eb162a1), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_37fa0439de43.fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b(state, value_5, value_8, value_10, value_13)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef(state, local_t2p_l10611_5ff5b7250f_0, local_t2p_l10612_5815ac3339_1, local_t2p_l10613_7d7254efd9_2, local_t2p_l10614_f0770d7b8e_3, local_t2p_l10615_4f01ddaa6a_4, local_t2p_l10616_b936c2832e_5, local_t2p_l10617_0e35754175_6):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef, unit_60442216a399, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_5 as unit_60442216a399
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_65_4618de60ef = True
    with state._heap.frame(state, (local_t2p_l10611_5ff5b7250f_0, local_t2p_l10612_5815ac3339_1, local_t2p_l10613_7d7254efd9_2, local_t2p_l10614_f0770d7b8e_3, local_t2p_l10615_4f01ddaa6a_4, local_t2p_l10616_b936c2832e_5, local_t2p_l10617_0e35754175_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l10614_f0770d7b8e_3.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l10614_f0770d7b8e_3.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_11.value = True
            with _roots.heap.statement_context:
                value_12 = local_t2p_l10611_5ff5b7250f_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("removeListener")
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l10612_5815ac3339_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l10615_4f01ddaa6a_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0, capture1):
                    def invoke():
                        return unit_60442216a399.fn_t2p_rt_node24_events_ts_t2p_static_fn_67_5f21e8aaa7(state, capture0, capture1)
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        return value_21(value_24, value_26)
                    return _Function(unit_60442216a399.fn_t2p_rt_node24_events_ts_t2p_static_fn_67_5f21e8aaa7, invoke, clone, state._function_code(unit_60442216a399.fn_t2p_rt_node24_events_ts_t2p_static_fn_67_5f21e8aaa7), (state, capture0, capture1,))
                value_27 = _roots.keep(value_21(value_18, value_20))
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell("target.removeListener")
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_14, value_15, value_28, value_29)
                _roots.operands[-1].append(value_30)
            with _roots.heap.statement_context:
                value_31 = local_t2p_l10613_7d7254efd9_2.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l10611_5ff5b7250f_0.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l10617_0e35754175_6.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_33, value_36, value_38)
                _roots.operands[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1b5b1cb6f7 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1b5b1cb6f7(state, local_t2p_l10679_d114a26620_0, local_t2p_l10680_b04fa71a65_1, local_t2p_l10681_d864143878_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1b5b1cb6f7"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1b5b1cb6f7, unit_47baa0ffc110, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1b5b1cb6f7:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_0 as unit_47baa0ffc110
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1b5b1cb6f7 = True
    with state._heap.frame(state, (local_t2p_l10679_d114a26620_0, local_t2p_l10680_b04fa71a65_1, local_t2p_l10681_d864143878_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10679_d114a26620_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10680_b04fa71a65_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10681_d864143878_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10681_d864143878_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(1.0)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_47baa0ffc110.fn_t2p_rt_node24_events_ts_once_6859____b1ca32be6c(state, value_5, value_8, value_13, value_18, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value
