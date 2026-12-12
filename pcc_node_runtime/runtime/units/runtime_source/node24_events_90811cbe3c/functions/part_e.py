# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node24_events_ts_nil_1257____6770524f1b(state, local_t2p_l10448_1352be459e_0) -> bool:
    "Generated function: fn_t2p_rt_node24_events_ts_nil_1257____6770524f1b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l10448_1352be459e_0.get()
            value_3 = _storage._read_tag_37f69ecb266d05(value_2, None)
            value_4 = value_3 == 0
            value_5 = value_4
            if not value_4:
                value_6 = local_t2p_l10448_1352be459e_0.get()
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, None)
                value_8 = value_7 == 1
                value_5 = value_8
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l10448_1352be459e_0, _leaf_result))

_linked_fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5 = False
def fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5(state, local_t2p_l10457_b4dab7c819_0, local_t2p_l10458_093641edac_1, local_t2p_l10459_9f14ab65d1_2):
    "Generated function: fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5"
    global _linked_fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5, unit_73e301235121, unit_8bbb157562b1, unit_af82285761c5
    if not _linked_fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_1 as unit_af82285761c5
        _linked_fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5 = True
    with state._heap.frame(state, (local_t2p_l10457_b4dab7c819_0, local_t2p_l10458_093641edac_1, local_t2p_l10459_9f14ab65d1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10460_9130827650_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l10460_9130827650_3
                            value_6 = local_t2p_l10457_b4dab7c819_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_5 < value_10
                            value_12 = value_11
                        finally:
                            _roots.heap.poll()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_13 = local_t2p_l10457_b4dab7c819_0.get()
                                    if value_13 is None:
                                        raise PortableFault(1, None)
                                    value_14 = value_13.get()
                                    value_15 = local_t2p_l10460_9130827650_3
                                    value_16 = value_15
                                    if math.isnan(value_16):
                                        value_16 = 0
                                    elif math.isinf(value_16):
                                        value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                                    else:
                                        value_16 = int(value_16)
                                    value_17 = int(value_16) & ((1 << 64) - 1)
                                    if value_17 < 0 or value_17 >= len(value_14.cells):
                                        raise PortableFault(1, None)
                                    value_18 = value_14.cells[value_17].get()
                                    local_t2p_l10461_29db678c5d_18 = _roots.bind(_Cell(value_18))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_20 = local_t2p_l10461_29db678c5d_18.get()
                                    _roots.operands[-1].append(value_20)
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    _roots.operands[-1].append(value_21)
                                    value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                                    value_23 = local_t2p_l10458_093641edac_1.get()
                                    value_24 = value_22 == value_23
                                    if value_24:
                                        def value_25():
                                            nonlocal local_t2p_l10460_9130827650_3
                                            with _roots.heap.statement_context:
                                                value_26 = local_t2p_l10461_29db678c5d_18.get()
                                                _roots.operands[-1].append(value_26)
                                                if value_26 is None:
                                                    raise PortableFault(1, None)
                                                value_27 = value_26.get()
                                                _roots.operands[-1].append(value_27)
                                                value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                                                value_29 = _Cell(value_28)
                                                _roots.operands[-1].append(value_29)
                                                value_30 = local_t2p_l10461_29db678c5d_18.get()
                                                _roots.operands[-1].append(value_30)
                                                if value_30 is None:
                                                    raise PortableFault(1, None)
                                                value_31 = value_30.get()
                                                _roots.operands[-1].append(value_31)
                                                value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                                                value_33 = _Cell(value_32)
                                                _roots.operands[-1].append(value_33)
                                                value_34 = local_t2p_l10461_29db678c5d_18.get()
                                                _roots.operands[-1].append(value_34)
                                                if value_34 is None:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34.get()
                                                _roots.operands[-1].append(value_35)
                                                value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                                                value_37 = _Cell(value_36)
                                                _roots.operands[-1].append(value_37)
                                                value_38 = local_t2p_l10461_29db678c5d_18.get()
                                                _roots.operands[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _roots.operands[-1].append(value_39)
                                                value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                                                value_41 = _Cell(value_40)
                                                _roots.operands[-1].append(value_41)
                                                value_42 = _Cell(True)
                                                _roots.operands[-1].append(value_42)
                                                value_43 = local_t2p_l10459_9f14ab65d1_2.get()
                                                _roots.operands[-1].append(value_43)
                                                value_44 = _Cell(value_43)
                                                _roots.operands[-1].append(value_44)
                                                def value_45(capture0):
                                                    def invoke(argument1, argument2, argument3, argument4):
                                                        return unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_21_9ec7b99a4f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_46 = capture0.get()
                                                        value_47 = value_46.clone() if value_46 is not None else None
                                                        value_48 = _Cell(value_47)
                                                        return value_45(value_48)
                                                    return _Function(unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_21_9ec7b99a4f, invoke, clone, state._function_code(unit_af82285761c5.fn_t2p_rt_node24_events_ts_t2p_static_fn_21_9ec7b99a4f), (state, capture0,))
                                                value_49 = _roots.keep(value_45(value_44))
                                                value_50 = _Cell(value_49)
                                                _roots.operands[-1].append(value_50)
                                                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_29, value_33, value_37, value_41, value_42, value_50)
                                                _roots.operands[-1].append(value_51)
                                                raise _Return(value_51)
                                        value_25()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_52 = local_t2p_l10460_9130827650_3
                                value_53 = value_52 + 1.0
                                local_t2p_l10460_9130827650_3 = value_53
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_54 = local_t2p_l10458_093641edac_1.get()
                value_55 = "t2p: Node24 emitter callable metadata is absent: " + value_54
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_56)
                _roots.operands[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_6e5372dd99 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_17_6e5372dd99(state, local_t2p_l10723_70d2d57cef_0, local_t2p_l10724_60116007fc_1, local_t2p_l10725_3fd5c9d6d2_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_17_6e5372dd99"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_6e5372dd99, unit_de618a50001c
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_6e5372dd99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_6e5372dd99 = True
    with state._heap.frame(state, (local_t2p_l10723_70d2d57cef_0, local_t2p_l10724_60116007fc_1, local_t2p_l10725_3fd5c9d6d2_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10723_70d2d57cef_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10723_70d2d57cef_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_8, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value
