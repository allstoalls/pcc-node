# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96 = False
def fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96(state, local_t2p_l10468_b8e9e645be_0, local_t2p_l10469_ddaa83f29b_1) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96"
    global _linked_fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96 = True
    with state._heap.frame(state, (local_t2p_l10468_b8e9e645be_0, local_t2p_l10469_ddaa83f29b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10468_b8e9e645be_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l10470_2c1c084b67_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_10 = local_t2p_l10470_2c1c084b67_6.get()
                            _roots.operands[-1].append(value_10)
                            value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(0.0)
                            _roots.operands[-1].append(value_13)
                            value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_12, value_13)
                            local_t2p_l10471_46c0e9face_14 = value_14
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_16 = local_t2p_l10471_46c0e9face_14
                                    value_17 = value_16 >= 0.0
                                    value_18 = value_17
                                finally:
                                    _roots.heap.poll()
                                if not value_18:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_19 = local_t2p_l10469_ddaa83f29b_1.get()
                                        _roots.operands[-1].append(value_19)
                                        value_20 = local_t2p_l10470_2c1c084b67_6.get()
                                        _roots.operands[-1].append(value_20)
                                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                        _roots.operands[-1].append(value_21)
                                        value_22 = _Cell(value_21)
                                        _roots.operands[-1].append(value_22)
                                        value_23 = local_t2p_l10471_46c0e9face_14
                                        value_24 = _Cell(value_23)
                                        _roots.operands[-1].append(value_24)
                                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_22, value_24)
                                        _roots.operands[-1].append(value_25)
                                        if value_19 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_19.invoke(value_25)
                                    with _roots.heap.statement_context:
                                        value_27 = local_t2p_l10470_2c1c084b67_6.get()
                                        _roots.operands[-1].append(value_27)
                                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                        _roots.operands[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _roots.operands[-1].append(value_29)
                                        value_30 = local_t2p_l10471_46c0e9face_14
                                        value_31 = value_30 + 1.0
                                        value_32 = _Cell(value_31)
                                        _roots.operands[-1].append(value_32)
                                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_29, value_32)
                                        local_t2p_l10471_46c0e9face_14 = value_33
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
                    except _Thrown as value_9:
                        if value_9.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l10472_8ca54a38a3_33 = _roots.bind(_Cell(value_9.value))
                                with _roots.heap.statement_context:
                                    value_35 = _roots.keep(None)
                                    try:
                                        try:
                                            def value_37():
                                                with _roots.heap.statement_context:
                                                    value_38 = local_t2p_l10470_2c1c084b67_6.get()
                                                    _roots.operands[-1].append(value_38)
                                                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                                    _roots.operands[-1].append(value_39)
                                                    value_40 = _Cell(value_39)
                                                    _roots.operands[-1].append(value_40)
                                                    value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_40)
                                            value_37()
                                        except _Thrown as value_36:
                                            if value_36.type_key == "_exception_37f69ecb266d05":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l10473_03a29ead58_41 = _roots.bind(_Cell(value_36.value))
                                            else:
                                                raise
                                    except BaseException as value_36:
                                        value_35 = value_36
                                    if not isinstance(value_35, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_35):
                                                pass
                                        except BaseException as value_36:
                                            value_35 = value_36
                                    if value_35 is not None:
                                        raise value_35
                                with _roots.heap.statement_context:
                                    value_43 = local_t2p_l10472_8ca54a38a3_33.get()
                                    _roots.operands[-1].append(value_43)
                                    value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_45)
                                    _roots.operands[-1].append(value_46)
                        else:
                            raise
                except BaseException as value_9:
                    value_8 = value_9
                if not isinstance(value_8, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_8):
                            pass
                    except BaseException as value_9:
                        value_8 = value_9
                if value_8 is not None:
                    raise value_8
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_events_ts_t2p_static_fn_67_5f21e8aaa7(state, local_t2p_l10608_03f850a098_0, local_t2p_l10609_3809d9ece6_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_67_5f21e8aaa7"
    with state._heap.frame(state, (local_t2p_l10608_03f850a098_0, local_t2p_l10609_3809d9ece6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l10608_03f850a098_0.get()
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        value_5 = _Cell(value_4)
                        value_6 = local_t2p_l10609_3809d9ece6_1.get()
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        value_9 = _Cell(value_8)
                        value_10 = _Vector([value_5, value_9], 2)
                        local_t2p_l10610_072e70b2b1_10 = _roots.bind(_Cell(value_10))
                    finally:
                        _roots.heap.poll()
                    value_12 = _roots.keep(local_t2p_l10610_072e70b2b1_10)
                    value_13 = _roots.keep(value_12)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b(state, local_t2p_l10624_f0e17a3c87_0, local_t2p_l10625_e4539b6de1_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b, unit_e45cabf4fb24
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_b as unit_e45cabf4fb24
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_77_af040b7c2b = True
    with state._heap.frame(state, (local_t2p_l10624_f0e17a3c87_0, local_t2p_l10625_e4539b6de1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l10624_f0e17a3c87_0.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        value_7 = _Cell(value_6)
                        value_8 = _Vector([value_7], 1)
                        local_t2p_l10626_f375870698_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l10626_f375870698_8)
                    value_11 = _roots.keep(value_10)
                local_t2p_l10627_d49642034b_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l10625_e4539b6de1_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l10627_d49642034b_11.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_t2p_static_fn_78_9838886cc2(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_t2p_static_fn_78_9838886cc2, invoke, clone, state._function_code(unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_t2p_static_fn_78_9838886cc2), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96(state, value_15, value_22)
            try:
                value_24 = local_t2p_l10627_d49642034b_11.get()
                _roots.operands[0].append(value_24)
                return value_24
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_b68d1d8765 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_14_b68d1d8765(state, local_t2p_l10664_4c526c98d4_0, local_t2p_l10665_eff174c04d_1, local_t2p_l10666_6ac3e4dc3d_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_14_b68d1d8765"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_b68d1d8765, unit_e35610c692a1
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_b68d1d8765:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_a as unit_e35610c692a1
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_14_b68d1d8765 = True
    with state._heap.frame(state, (local_t2p_l10664_4c526c98d4_0, local_t2p_l10665_eff174c04d_1, local_t2p_l10666_6ac3e4dc3d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10664_4c526c98d4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10665_eff174c04d_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_e35610c692a1.fn_t2p_rt_node24_events_ts_maxListeners_483_dfa37fb974(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_0e40186420 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_15_0e40186420(state, local_t2p_l10670_ad843b73e6_0, local_t2p_l10671_72b808990c_1, local_t2p_l10672_87babeadeb_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_15_0e40186420"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_0e40186420, unit_978244ecfe9e, unit_f7fb2c430173
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_0e40186420:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_6 as unit_f7fb2c430173
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_0e40186420 = True
    with state._heap.frame(state, (local_t2p_l10670_ad843b73e6_0, local_t2p_l10671_72b808990c_1, local_t2p_l10672_87babeadeb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10670_ad843b73e6_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10671_72b808990c_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10672_87babeadeb_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10672_87babeadeb_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(1.0)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(False)
                _roots.operands[-1].append(value_19)
                value_20 = unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_add_5029____a2674210b7(state, value_5, value_8, value_13, value_18, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_877ae4c8ed = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_15_877ae4c8ed(state, local_t2p_l10682_4c7333bafc_0, local_t2p_l10683_725e4c97dc_1, local_t2p_l10684_745426607a_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_15_877ae4c8ed"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_877ae4c8ed, unit_978244ecfe9e, unit_e45cabf4fb24
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_877ae4c8ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_b as unit_e45cabf4fb24
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_877ae4c8ed = True
    with state._heap.frame(state, (local_t2p_l10682_4c7333bafc_0, local_t2p_l10683_725e4c97dc_1, local_t2p_l10684_745426607a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10682_4c7333bafc_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10683_725e4c97dc_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10684_745426607a_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10684_745426607a_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(1.0)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_e45cabf4fb24.fn_t2p_rt_node24_events_ts_remove_8776____c2f81fec79(state, value_5, value_8, value_13, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_7d1877eb5e = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_15_7d1877eb5e(state, local_t2p_l10691_ab25558f48_0, local_t2p_l10692_d4c21376f5_1, local_t2p_l10693_b7139744e9_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_15_7d1877eb5e"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_7d1877eb5e, unit_89f6078fa493, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_7d1877eb5e:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_f as unit_89f6078fa493
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_7d1877eb5e = True
    with state._heap.frame(state, (local_t2p_l10691_ab25558f48_0, local_t2p_l10692_d4c21376f5_1, local_t2p_l10693_b7139744e9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10691_ab25558f48_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10692_d4c21376f5_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10693_b7139744e9_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(False)
                _roots.operands[-1].append(value_14)
                value_15 = unit_89f6078fa493.fn_t2p_rt_node24_events_ts_listeners_11984__b3badb87f3(state, value_5, value_8, value_13, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_8026621298 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_17_8026621298(state, local_t2p_l10713_a229e5a3e5_0, local_t2p_l10714_dc7ce0c5f8_1, local_t2p_l10715_aff6786bba_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_17_8026621298"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_8026621298, unit_47baa0ffc110, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_8026621298:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_0 as unit_47baa0ffc110
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_8026621298 = True
    with state._heap.frame(state, (local_t2p_l10713_a229e5a3e5_0, local_t2p_l10714_dc7ce0c5f8_1, local_t2p_l10715_aff6786bba_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10715_aff6786bba_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l10716_06e52161aa_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = _Cell("defaultMaxListeners")
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l10716_06e52161aa_7.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_47baa0ffc110.fn_t2p_rt_node24_events_ts_limit_2643____d7c14b26c5(state, value_9, value_12)
            try:
                value_14 = None
                try:
                    value_16 = local_t2p_l10713_a229e5a3e5_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l10716_06e52161aa_7.get()
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                if value_14 is not None:
                    raise value_14
                value_15._cell(7).value = _storage._store_37f69ecb266d05(value_15._cell(7).value, value_20)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
