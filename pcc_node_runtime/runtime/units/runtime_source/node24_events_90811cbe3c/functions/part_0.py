# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_limit_2643____d7c14b26c5 = False
def fn_t2p_rt_node24_events_ts_limit_2643____d7c14b26c5(state, local_t2p_l10466_012b937c30_0, local_t2p_l10467_ce98dfb9c9_1) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_limit_2643____d7c14b26c5"
    global _linked_fn_t2p_rt_node24_events_ts_limit_2643____d7c14b26c5, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_af82285761c5, unit_b469c5e5fcf3
    if not _linked_fn_t2p_rt_node24_events_ts_limit_2643____d7c14b26c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_1 as unit_af82285761c5
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        _linked_fn_t2p_rt_node24_events_ts_limit_2643____d7c14b26c5 = True
    with state._heap.frame(state, (local_t2p_l10466_012b937c30_0, local_t2p_l10467_ce98dfb9c9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10467_ce98dfb9c9_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 3
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l10466_012b937c30_0.get()
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("number")
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l10467_ce98dfb9c9_1.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_af82285761c5.fn_t2p_rt_node24_events_ts_invalid_2313____a927969cee(state, value_7, value_8, value_11)
                        _roots.operands[-1].append(value_12)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l10467_ce98dfb9c9_1.get()
                _roots.operands[-1].append(value_13)
                if value_13.tag != 3:
                    raise PortableFault(1, None)
                value_14 = value_13._read(0)
                value_15 = value_14 < 0.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l10467_ce98dfb9c9_1.get()
                    _roots.operands[-1].append(value_17)
                    if value_17.tag != 3:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    value_19 = local_t2p_l10467_ce98dfb9c9_1.get()
                    _roots.operands[-1].append(value_19)
                    if value_19.tag != 3:
                        raise PortableFault(1, None)
                    value_20 = value_19._read(0)
                    value_21 = value_18 != value_20
                    value_16 = value_21
                if value_16:
                    with _roots.heap.statement_context:
                        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l10466_012b937c30_0.get()
                        value_26 = "The value of \"" + value_25
                        value_27 = value_26 + "\" is out of range. It must be >= 0. Received "
                        value_28 = local_t2p_l10467_ce98dfb9c9_1.get()
                        _roots.operands[-1].append(value_28)
                        if value_28.tag != 3:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_30)
                        value_32 = value_27 + value_31
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_23, value_24, value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_35)
                        _roots.operands[-1].append(value_36)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_once_6859____b1ca32be6c = False
def fn_t2p_rt_node24_events_ts_once_6859____b1ca32be6c(state, local_t2p_l10508_7b2f8e0899_0, local_t2p_l10509_5751fe3ba9_1, local_t2p_l10510_3d3d5375e8_2, local_t2p_l10511_6e8f6d69c0_3, local_t2p_l10512_27783d2fc9_4):
    "Generated function: fn_t2p_rt_node24_events_ts_once_6859____b1ca32be6c"
    global _linked_fn_t2p_rt_node24_events_ts_once_6859____b1ca32be6c, unit_3f738d404a83, unit_a7057884c31b, unit_af82285761c5
    if not _linked_fn_t2p_rt_node24_events_ts_once_6859____b1ca32be6c:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_7 as unit_a7057884c31b
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_1 as unit_af82285761c5
        _linked_fn_t2p_rt_node24_events_ts_once_6859____b1ca32be6c = True
    with state._heap.frame(state, (local_t2p_l10508_7b2f8e0899_0, local_t2p_l10509_5751fe3ba9_1, local_t2p_l10510_3d3d5375e8_2, local_t2p_l10511_6e8f6d69c0_3, local_t2p_l10512_27783d2fc9_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10511_6e8f6d69c0_3.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_af82285761c5.fn_t2p_rt_node24_events_ts_listener_2534____d34319f27a(state, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l10509_5751fe3ba9_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l10512_27783d2fc9_4.get()
                if value_13:
                    value_14 = "prependListener"
                else:
                    value_14 = "on"
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l10509_5751fe3ba9_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l10510_3d3d5375e8_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l10511_6e8f6d69c0_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                def value_25(capture0, capture1, capture2):
                    def invoke():
                        return unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b(state, capture0, capture1, capture2)
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _storage._copy_37f69ecb266d05(value_26, True)
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _storage._copy_37f69ecb266d05(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _storage._copy_37f69ecb266d05(value_32, True)
                        value_34 = _Cell(value_33)
                        return value_25(value_28, value_31, value_34)
                    return _Function(unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b, invoke, clone, state._function_code(unit_a7057884c31b.fn_t2p_rt_node24_events_ts_t2p_static_fn_70_2df5ecaa0b), (state, capture0, capture1, capture2,))
                value_35 = _roots.keep(value_25(value_18, value_21, value_24))
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l10512_27783d2fc9_4.get()
                if value_37:
                    value_38 = "this.prependListener"
                else:
                    value_38 = "this.on"
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_12, value_15, value_36, value_39)
                _roots.operands[-1].append(value_40)
            try:
                value_41 = local_t2p_l10509_5751fe3ba9_1.get()
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_captureResult_71_22886c7df8 = False
def fn_t2p_rt_node24_events_ts_captureResult_71_22886c7df8(state, local_t2p_l10513_a61038d67f_0, local_t2p_l10514_bdf0a7134b_1, local_t2p_l10515_54768d24f9_2) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_captureResult_71_22886c7df8"
    global _linked_fn_t2p_rt_node24_events_ts_captureResult_71_22886c7df8, unit_73e301235121, unit_7f4a941242ea, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_node24_events_ts_captureResult_71_22886c7df8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_e as unit_7f4a941242ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node24_events_ts_captureResult_71_22886c7df8 = True
    with state._heap.frame(state, (local_t2p_l10513_a61038d67f_0, local_t2p_l10514_bdf0a7134b_1, local_t2p_l10515_54768d24f9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10515_54768d24f9_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_nil_1257____6770524f1b(state, value_6)
                value_8 = _roots.keep(not (value_7))
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l10514_bdf0a7134b_1.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _roots.operands[-1].append(value_12)
                    value_13 = local_t2p_l10513_a61038d67f_0.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_12, value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_19)
                    value_9 = value_20
                if value_9:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("t2p: Node24 EventEmitter capture-rejection scheduling needs its nextTick/error protocol")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                        _roots.operands[-1].append(value_22)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_listenerCount_12_c6134a570d = False
def fn_t2p_rt_node24_events_ts_listenerCount_12_c6134a570d(state, local_t2p_l10563_e778e4e4bb_0, local_t2p_l10564_f07dfe96c4_1, local_t2p_l10565_f22e3c6866_2):
    "Generated function: fn_t2p_rt_node24_events_ts_listenerCount_12_c6134a570d"
    global _linked_fn_t2p_rt_node24_events_ts_listenerCount_12_c6134a570d, unit_232313f05355, unit_7b3fe7ddb961, unit_7f4a941242ea, unit_8bbb157562b1, unit_ac2a4879f67a, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node24_events_ts_listenerCount_12_c6134a570d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_e as unit_7f4a941242ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node24_events_ts_listenerCount_12_c6134a570d = True
    with state._heap.frame(state, (local_t2p_l10563_e778e4e4bb_0, local_t2p_l10564_f07dfe96c4_1, local_t2p_l10565_f22e3c6866_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10563_e778e4e4bb_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("_events")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l10566_884be8be33_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l10566_884be8be33_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 0
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell(0.0)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l10566_884be8be33_8.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l10564_f07dfe96c4_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_17, value_20)
                _roots.operands[-1].append(value_21)
                local_t2p_l10567_c10175b855_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l10567_c10175b855_21.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_25)
                value_27 = value_26 == "function"
                if value_27:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l10565_f22e3c6866_2.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_nil_1257____6770524f1b(state, value_30)
                        if value_31:
                            with _roots.heap.statement_context:
                                value_32 = _Cell(1.0)
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_32)
                                _roots.operands[-1].append(value_33)
                                _roots.operands[0].append(value_33)
                                return value_33
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l10565_f22e3c6866_2.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = local_t2p_l10567_c10175b855_21.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_36, value_39)
                        value_41 = value_40
                        if not value_40:
                            value_42 = local_t2p_l10565_f22e3c6866_2.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = local_t2p_l10567_c10175b855_21.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell("listener")
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_47, value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _roots.operands[-1].append(value_50)
                            value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_44, value_50)
                            value_41 = value_51
                        if value_41:
                            value_52 = 1.0
                        else:
                            value_52 = 0.0
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_53)
                        _roots.operands[-1].append(value_54)
                        _roots.operands[0].append(value_54)
                        return value_54
                else:
                    pass
            with _roots.heap.statement_context:
                value_55 = local_t2p_l10567_c10175b855_21.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                value_57 = value_56 == 0
                if value_57:
                    with _roots.heap.statement_context:
                        value_58 = _Cell(0.0)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_58)
                        _roots.operands[-1].append(value_59)
                        _roots.operands[0].append(value_59)
                        return value_59
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l10565_f22e3c6866_2.get()
                _roots.operands[-1].append(value_60)
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_nil_1257____6770524f1b(state, value_62)
                if value_63:
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l10567_c10175b855_21.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("length")
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_66, value_67)
                        _roots.operands[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
                else:
                    pass
            try:
                local_t2p_l10568_897583167d_68 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_70 = local_t2p_l10567_c10175b855_21.get()
                _roots.operands[-1].append(value_70)
                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell("length")
                _roots.operands[-1].append(value_73)
                value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_72, value_73)
                _roots.operands[-1].append(value_74)
                local_t2p_l10569_d02b98f574_74 = _roots.bind(_Cell(value_74))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10570_ddb8727dc7_75 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        with _roots.heap.statement_context:
                            value_77 = local_t2p_l10570_ddb8727dc7_75
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_78)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = local_t2p_l10569_d02b98f574_74.get()
                            _roots.operands[-1].append(value_81)
                            value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                            _roots.operands[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _roots.operands[-1].append(value_83)
                            value_84 = _Cell("Lt")
                            _roots.operands[-1].append(value_84)
                            value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_80, value_83, value_84)
                            value_86 = value_85
                        if not value_86:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_87 = local_t2p_l10567_c10175b855_21.get()
                                _roots.operands[-1].append(value_87)
                                value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                                _roots.operands[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _roots.operands[-1].append(value_89)
                                value_90 = local_t2p_l10570_ddb8727dc7_75
                                value_91 = _Cell(value_90)
                                _roots.operands[-1].append(value_91)
                                value_92 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_89, value_91)
                                _roots.operands[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _roots.operands[-1].append(value_93)
                                value_94 = local_t2p_l10565_f22e3c6866_2.get()
                                _roots.operands[-1].append(value_94)
                                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                _roots.operands[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _roots.operands[-1].append(value_96)
                                value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_93, value_96)
                                value_98 = value_97
                                if not value_97:
                                    value_99 = local_t2p_l10567_c10175b855_21.get()
                                    _roots.operands[-1].append(value_99)
                                    value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _roots.operands[-1].append(value_101)
                                    value_102 = local_t2p_l10570_ddb8727dc7_75
                                    value_103 = _Cell(value_102)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_101, value_103)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _roots.operands[-1].append(value_105)
                                    value_106 = _Cell("listener")
                                    _roots.operands[-1].append(value_106)
                                    value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_105, value_106)
                                    _roots.operands[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _roots.operands[-1].append(value_108)
                                    value_109 = local_t2p_l10565_f22e3c6866_2.get()
                                    _roots.operands[-1].append(value_109)
                                    value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                    _roots.operands[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _roots.operands[-1].append(value_111)
                                    value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_108, value_111)
                                    value_98 = value_112
                                if value_98:
                                    try:
                                        value_113 = local_t2p_l10568_897583167d_68
                                        value_114 = value_113 + 1.0
                                        local_t2p_l10568_897583167d_68 = value_114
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
                                value_115 = local_t2p_l10570_ddb8727dc7_75
                                value_116 = value_115 + 1.0
                                local_t2p_l10570_ddb8727dc7_75 = value_116
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_117 = local_t2p_l10568_897583167d_68
                value_118 = _Cell(value_117)
                _roots.operands[-1].append(value_118)
                value_119 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_118)
                _roots.operands[-1].append(value_119)
                _roots.operands[0].append(value_119)
                return value_119
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_ccb3123d7c = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_15_ccb3123d7c(state, local_t2p_l10688_c39fb5ddbe_0, local_t2p_l10689_699abf3e99_1, local_t2p_l10690_4fa2f5a02d_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_15_ccb3123d7c"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_ccb3123d7c, unit_89f6078fa493, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_ccb3123d7c:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_f as unit_89f6078fa493
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_ccb3123d7c = True
    with state._heap.frame(state, (local_t2p_l10688_c39fb5ddbe_0, local_t2p_l10689_699abf3e99_1, local_t2p_l10690_4fa2f5a02d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10688_c39fb5ddbe_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10689_699abf3e99_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10690_4fa2f5a02d_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(True)
                _roots.operands[-1].append(value_14)
                value_15 = unit_89f6078fa493.fn_t2p_rt_node24_events_ts_listeners_11984__b3badb87f3(state, value_5, value_8, value_13, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value
