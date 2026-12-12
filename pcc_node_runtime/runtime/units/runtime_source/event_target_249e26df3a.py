# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_target_ts_key_2094____864ce32a31 = False
def fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, local_t2p_l9090_4671bc6eab_0):
    "Generated function: fn_t2p_rt_event_target_ts_key_2094____864ce32a31"
    global _linked_fn_t2p_rt_event_target_ts_key_2094____864ce32a31, unit_2850828febfe
    if not _linked_fn_t2p_rt_event_target_ts_key_2094____864ce32a31:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        _linked_fn_t2p_rt_event_target_ts_key_2094____864ce32a31 = True
    with state._heap.frame(state, (local_t2p_l9090_4671bc6eab_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9090_4671bc6eab_0.get()
                value_3 = "target_" + value_2
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_field_2177____1002ed9774 = False
def fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, local_t2p_l9091_abf3f3c501_0, local_t2p_l9092_a0f922d325_1):
    "Generated function: fn_t2p_rt_event_target_ts_field_2177____1002ed9774"
    global _linked_fn_t2p_rt_event_target_ts_field_2177____1002ed9774, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_target_ts_field_2177____1002ed9774:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_target_ts_field_2177____1002ed9774 = True
    with state._heap.frame(state, (local_t2p_l9091_abf3f3c501_0, local_t2p_l9092_a0f922d325_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9091_abf3f3c501_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9092_a0f922d325_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_5, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_put_2272____66b3be9d73 = False
def fn_t2p_rt_event_target_ts_put_2272____66b3be9d73(state, local_t2p_l9093_905030b0e9_0, local_t2p_l9094_0b6ee00181_1, local_t2p_l9095_9b13dc759f_2) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_put_2272____66b3be9d73"
    global _linked_fn_t2p_rt_event_target_ts_put_2272____66b3be9d73, unit_c5b759cbee62
    if not _linked_fn_t2p_rt_event_target_ts_put_2272____66b3be9d73:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        _linked_fn_t2p_rt_event_target_ts_put_2272____66b3be9d73 = True
    with state._heap.frame(state, (local_t2p_l9093_905030b0e9_0, local_t2p_l9094_0b6ee00181_1, local_t2p_l9095_9b13dc759f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9093_905030b0e9_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9094_0b6ee00181_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9095_9b13dc759f_2.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_6, value_10, value_13)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f = False
def fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f(state, local_t2p_l9096_83e4ba2f26_0, local_t2p_l9097_33055544ff_1, local_t2p_l9098_a1be7ea301_2):
    "Generated function: fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f"
    global _linked_fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f = True
    with state._heap.frame(state, (local_t2p_l9096_83e4ba2f26_0, local_t2p_l9097_33055544ff_1, local_t2p_l9098_a1be7ea301_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("ERR_INVALID_ARG_TYPE")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9096_83e4ba2f26_0.get()
                value_8 = "The \"" + value_7
                value_9 = value_8 + "\" argument must be "
                value_10 = local_t2p_l9097_33055544ff_1.get()
                value_11 = value_9 + value_10
                value_12 = value_11 + ". Received "
                value_13 = local_t2p_l9098_a1be7ea301_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_15)
                value_17 = value_12 + value_16
                value_18 = value_17 + ""
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_5, value_6, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_21)
                _roots.operands[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5 = False
def fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, local_t2p_l9099_00278250c4_0, local_t2p_l9100_b646fbb3ca_1) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5"
    global _linked_fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5, unit_2850828febfe, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5 = True
    with state._heap.frame(state, (local_t2p_l9099_00278250c4_0, local_t2p_l9100_b646fbb3ca_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l9101_943a69f000_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9099_00278250c4_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 != 1
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l9099_00278250c4_0.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                    value_11 = value_10 != 0
                    value_8 = value_11
                if value_8:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l9099_00278250c4_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("constructor")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l9101_943a69f000_3.value = _storage._store_37f69ecb266d05(local_t2p_l9101_943a69f000_3.value, value_16)
                else:
                    pass
            try:
                local_t2p_l9102_0890a41184_16 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_18 = local_t2p_l9101_943a69f000_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 != 1
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l9101_943a69f000_3.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                    value_24 = value_23 != 0
                    value_21 = value_24
                if value_21:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l9101_943a69f000_3.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l9100_b646fbb3ca_1.get()
                        if value_28:
                            value_30 = _Cell("node_target_brand")
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_30)
                            _roots.operands[-1].append(value_31)
                            value_29 = value_31
                        else:
                            value_32 = _Cell("brand")
                            _roots.operands[-1].append(value_32)
                            value_33 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_32)
                            _roots.operands[-1].append(value_33)
                            value_29 = value_33
                        value_34 = _Cell(value_29)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_27, value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_36)
                        local_t2p_l9102_0890a41184_16 = value_37
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l9102_0890a41184_16
                value_39 = _roots.keep(not (value_38))
                if value_39:
                    with _roots.heap.statement_context:
                        value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell("ERR_INVALID_THIS")
                        _roots.operands[-1].append(value_42)
                        value_43 = local_t2p_l9100_b646fbb3ca_1.get()
                        if value_43:
                            value_44 = "NodeEventTarget"
                        else:
                            value_44 = "EventTarget"
                        value_45 = "Value of \"this\" must be of type " + value_44
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_41, value_42, value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_48)
                        _roots.operands[-1].append(value_49)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d = False
def fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d(state, local_t2p_l9103_122851c6bd_0, local_t2p_l9104_96c1219560_1) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d"
    global _linked_fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d = True
    with state._heap.frame(state, (local_t2p_l9103_122851c6bd_0, local_t2p_l9104_96c1219560_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9103_122851c6bd_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = _roots.keep(len(value_4.cells))
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = local_t2p_l9104_96c1219560_1.get()
                value_9 = value_7 < value_8
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("ERR_MISSING_ARGS")
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l9104_96c1219560_1.get()
                        value_14 = value_13 == 2.0
                        if value_14:
                            value_15 = "The \"type\" and \"listener\" arguments must be specified"
                        else:
                            value_15 = "The \"event\" argument must be specified"
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_11, value_12, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_18)
                        _roots.operands[-1].append(value_19)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_state_3425____80029bbcf3 = False
def fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, local_t2p_l9105_d39133d05d_0):
    "Generated function: fn_t2p_rt_event_target_ts_state_3425____80029bbcf3"
    global _linked_fn_t2p_rt_event_target_ts_state_3425____80029bbcf3, unit_232313f05355, unit_73e301235121
    if not _linked_fn_t2p_rt_event_target_ts_state_3425____80029bbcf3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_event_target_ts_state_3425____80029bbcf3 = True
    with state._heap.frame(state, (local_t2p_l9105_d39133d05d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9105_d39133d05d_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = state.global_t2p_rt_event_target_ts_targets_1623____58b6f1771f.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = local_t2p_l9105_d39133d05d_0.get()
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
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l9106_6c3e68c85e_9 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_11 = local_t2p_l9106_6c3e68c85e_9
                                    value_12 = local_t2p_l9105_d39133d05d_0.get()
                                    if value_12.tag != 6:
                                        raise PortableFault(1, None)
                                    value_13 = value_12._read(0)
                                    if value_13 is None:
                                        raise PortableFault(1, None)
                                    value_14 = value_13.get()
                                    value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = len(value_16.cells)
                                    value_18 = int(value_17) & ((1 << 64) - 1)
                                    value_19 = float(value_18)
                                    value_20 = value_11 < value_19
                                    value_21 = value_20
                                finally:
                                    _roots.heap.poll()
                                if not value_21:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_22 = local_t2p_l9105_d39133d05d_0.get()
                                            if value_22.tag != 6:
                                                raise PortableFault(1, None)
                                            value_23 = value_22._read(0)
                                            if value_23 is None:
                                                raise PortableFault(1, None)
                                            value_24 = value_23.get()
                                            value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                                            if value_25 is None:
                                                raise PortableFault(1, None)
                                            value_26 = value_25.get()
                                            value_27 = local_t2p_l9106_6c3e68c85e_9
                                            value_28 = value_27
                                            if math.isnan(value_28):
                                                value_28 = 0
                                            elif math.isinf(value_28):
                                                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                            else:
                                                value_28 = int(value_28)
                                            value_29 = int(value_28) & ((1 << 64) - 1)
                                            if value_29 < 0 or value_29 >= len(value_26.cells):
                                                raise PortableFault(1, None)
                                            value_30 = value_26.cells[value_29].get()
                                            local_t2p_l9107_5b205ac13b_30 = _roots.bind(_Cell(value_30))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_32 = local_t2p_l9107_5b205ac13b_30.get()
                                            _roots.operands[-1].append(value_32)
                                            if value_32 is None:
                                                raise PortableFault(1, None)
                                            value_33 = value_32.get()
                                            _roots.operands[-1].append(value_33)
                                            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                            _roots.operands[-1].append(value_34)
                                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                            _roots.operands[-1].append(value_35)
                                            value_36 = _Cell(value_35)
                                            _roots.operands[-1].append(value_36)
                                            value_37 = _Cell("events")
                                            _roots.operands[-1].append(value_37)
                                            value_38 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_37)
                                            _roots.operands[-1].append(value_38)
                                            value_39 = _Cell(value_38)
                                            _roots.operands[-1].append(value_39)
                                            value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_36, value_39)
                                            value_41 = value_40
                                            if value_40:
                                                value_42 = local_t2p_l9107_5b205ac13b_30.get()
                                                _roots.operands[-1].append(value_42)
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _roots.operands[-1].append(value_43)
                                                value_44 = (value_43._fields[8].get() if value_43._addressed & (1 << 8) else value_43._fields[8])
                                                value_45 = value_44 == "EventTarget native listener Map"
                                                value_41 = value_45
                                            if value_41:
                                                def value_46():
                                                    nonlocal local_t2p_l9106_6c3e68c85e_9
                                                    with _roots.heap.statement_context:
                                                        value_47 = state.global_t2p_rt_event_target_ts_targets_1623____58b6f1771f.get()
                                                        _roots.operands[-1].append(value_47)
                                                        value_48 = local_t2p_l9105_d39133d05d_0.get()
                                                        _roots.operands[-1].append(value_48)
                                                        if value_48.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_48._read(0)
                                                        _roots.operands[-1].append(value_49)
                                                        value_50 = state.global_t2p_rt_event_target_ts_emptyTarget_1685__33e6aea2a9.get()
                                                        _roots.operands[-1].append(value_50)
                                                        if not isinstance(value_47, _WeakMap):
                                                            raise PortableFault(1, "t2p: invalid weak-table handle")
                                                        value_47.check(state._heap, value_49, 1, "t2p: invalid weak-table handle")
                                                        value_51 = _roots.keep(value_47.entries.get(id(value_49)))
                                                        if value_51 is None:
                                                            value_52 = value_50
                                                        else:
                                                            value_52 = value_51[1]
                                                        value_53 = _roots.keep(value_52)
                                                        raise _Return(value_53)
                                                value_46()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_54 = local_t2p_l9106_6c3e68c85e_9
                                        value_55 = value_54 + 1.0
                                        local_t2p_l9106_6c3e68c85e_9 = value_55
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = local_t2p_l9105_d39133d05d_0.get()
                _roots.operands[-1].append(value_56)
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("events")
                _roots.operands[-1].append(value_59)
                value_60 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_58, value_59)
                _roots.operands[-1].append(value_60)
            with _roots.heap.statement_context:
                value_61 = _Cell("t2p: EventTarget replaced native listener storage needs its Map protocol")
                _roots.operands[-1].append(value_61)
                value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_61)
                _roots.operands[-1].append(value_62)
            try:
                value_63 = state.global_t2p_rt_event_target_ts_emptyTarget_1685__33e6aea2a9.get()
                _roots.operands[0].append(value_63)
                return value_63
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e = False
def fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e(state, local_t2p_l9108_50412187c8_0, local_t2p_l9109_a253bf6ab7_1, local_t2p_l9110_8612205144_2):
    "Generated function: fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e"
    global _linked_fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e = True
    with state._heap.frame(state, (local_t2p_l9108_50412187c8_0, local_t2p_l9109_a253bf6ab7_1, local_t2p_l9110_8612205144_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9108_50412187c8_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9109_a253bf6ab7_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l9111_f554ad0202_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l9111_f554ad0202_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_13)
                value_15 = _roots.keep(not (value_14))
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l9109_a253bf6ab7_1.get()
                        value_17 = "this." + value_16
                        value_18 = value_17 + " is not a function"
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_19)
                        _roots.operands[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l9111_f554ad0202_9.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l9108_50412187c8_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l9110_8612205144_2.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_23, value_26, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b = False
def fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b(state, local_t2p_l9112_69e15aa25a_0, local_t2p_l9113_a17bb0009b_1, local_t2p_l9114_03291ea5b4_2):
    "Generated function: fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b"
    global _linked_fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b, unit_73e301235121, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b = True
    with state._heap.frame(state, (local_t2p_l9112_69e15aa25a_0, local_t2p_l9113_a17bb0009b_1, local_t2p_l9114_03291ea5b4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9112_69e15aa25a_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9113_a17bb0009b_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l9115_ada362fc1e_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l9115_ada362fc1e_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_13)
                value_15 = _roots.keep(not (value_14))
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("t2p: EventTarget native Symbol method diagnostics need their receiver profile")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l9115_ada362fc1e_9.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l9112_69e15aa25a_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l9114_03291ea5b4_2.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_20, value_23, value_25)
                _roots.operands[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_validListener_459_5c146cef9e = False
def fn_t2p_rt_event_target_ts_validListener_459_5c146cef9e(state, local_t2p_l9116_0ac54827f6_0) -> bool:
    "Generated function: fn_t2p_rt_event_target_ts_validListener_459_5c146cef9e"
    global _linked_fn_t2p_rt_event_target_ts_validListener_459_5c146cef9e, unit_8bbb157562b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_event_target_ts_validListener_459_5c146cef9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_event_target_ts_validListener_459_5c146cef9e = True
    with state._heap.frame(state, (local_t2p_l9116_0ac54827f6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9116_0ac54827f6_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_4)
                if value_5:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9116_0ac54827f6_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 != 0
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l9116_0ac54827f6_0.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                    value_12 = value_11 != 1
                    value_9 = value_12
                value_13 = value_9
                if value_9:
                    value_14 = local_t2p_l9116_0ac54827f6_0.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell("handleEvent")
                    _roots.operands[-1].append(value_17)
                    value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_19)
                    value_13 = value_20
                if value_13:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l9116_0ac54827f6_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 == 0
                value_24 = value_23
                if not value_23:
                    value_25 = local_t2p_l9116_0ac54827f6_0.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                    value_27 = value_26 == 1
                    value_24 = value_27
                if value_24:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l9116_0ac54827f6_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 6
                if value_30:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_31 = _Cell("listener")
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("an instance of EventListener")
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l9116_0ac54827f6_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f(state, value_31, value_32, value_35)
                _roots.operands[-1].append(value_36)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_normalizeOptions__7e009c3c7d = False
def fn_t2p_rt_event_target_ts_normalizeOptions__7e009c3c7d(state, local_t2p_l9117_229472ef2f_0):
    "Generated function: fn_t2p_rt_event_target_ts_normalizeOptions__7e009c3c7d"
    global _linked_fn_t2p_rt_event_target_ts_normalizeOptions__7e009c3c7d, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_normalizeOptions__7e009c3c7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_normalizeOptions__7e009c3c7d = True
    with state._heap.frame(state, (local_t2p_l9117_229472ef2f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 1
                if value_4:
                    try:
                        value_5 = state.global_t2p_rt_event_target_ts_emptyOptions_1733_268177ac6b.get()
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[0].append(value_6)
                        return value_6
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_10, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l9118_d24fc8cd11_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9118_d24fc8cd11_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 != 6
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = _Cell("t2p: missing event option storage")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                        _roots.operands[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 == 2
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l9118_d24fc8cd11_15.get()
                        _roots.operands[-1].append(value_25)
                        if value_25.tag != 6:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("capture")
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l9117_229472ef2f_0.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(True)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(True)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(True)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_27, value_28, value_31, value_32, value_33, value_34)
                    try:
                        value_36 = local_t2p_l9118_d24fc8cd11_15.get()
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[0].append(value_37)
                        return value_37
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._read_tag_37f69ecb266d05(value_38, _roots.operands[-1])
                value_40 = value_39 != 6
                if value_40:
                    with _roots.heap.statement_context:
                        value_41 = _Cell("options")
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell("of type object")
                        _roots.operands[-1].append(value_42)
                        value_43 = local_t2p_l9117_229472ef2f_0.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f(state, value_41, value_42, value_45)
                        _roots.operands[-1].append(value_46)
                        _roots.operands[0].append(value_46)
                        return value_46
                else:
                    pass
            with _roots.heap.statement_context:
                value_47 = local_t2p_l9118_d24fc8cd11_15.get()
                _roots.operands[-1].append(value_47)
                if value_47.tag != 6:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell("once")
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_51)
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell("once")
                _roots.operands[-1].append(value_54)
                value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_53, value_54)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_56)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_58)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(True)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(True)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(True)
                _roots.operands[-1].append(value_63)
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_49, value_50, value_60, value_61, value_62, value_63)
            with _roots.heap.statement_context:
                value_65 = local_t2p_l9118_d24fc8cd11_15.get()
                _roots.operands[-1].append(value_65)
                if value_65.tag != 6:
                    raise PortableFault(1, None)
                value_66 = value_65._read(0)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell("capture")
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_69)
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell("capture")
                _roots.operands[-1].append(value_72)
                value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_71, value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_74)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_76)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(True)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(True)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(True)
                _roots.operands[-1].append(value_81)
                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_67, value_68, value_78, value_79, value_80, value_81)
            with _roots.heap.statement_context:
                value_83 = local_t2p_l9118_d24fc8cd11_15.get()
                _roots.operands[-1].append(value_83)
                if value_83.tag != 6:
                    raise PortableFault(1, None)
                value_84 = value_83._read(0)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = _Cell("passive")
                _roots.operands[-1].append(value_86)
                value_87 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_87)
                value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell("passive")
                _roots.operands[-1].append(value_90)
                value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_89, value_90)
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_92)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_94)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(True)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(True)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(True)
                _roots.operands[-1].append(value_99)
                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_85, value_86, value_96, value_97, value_98, value_99)
            with _roots.heap.statement_context:
                value_101 = local_t2p_l9118_d24fc8cd11_15.get()
                _roots.operands[-1].append(value_101)
                if value_101.tag != 6:
                    raise PortableFault(1, None)
                value_102 = value_101._read(0)
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell("signal")
                _roots.operands[-1].append(value_104)
                value_105 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_105)
                value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = _Cell("signal")
                _roots.operands[-1].append(value_108)
                value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_107, value_108)
                _roots.operands[-1].append(value_109)
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(True)
                _roots.operands[-1].append(value_111)
                value_112 = _Cell(True)
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(True)
                _roots.operands[-1].append(value_113)
                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_103, value_104, value_110, value_111, value_112, value_113)
            with _roots.heap.statement_context:
                value_115 = local_t2p_l9118_d24fc8cd11_15.get()
                _roots.operands[-1].append(value_115)
                if value_115.tag != 6:
                    raise PortableFault(1, None)
                value_116 = value_115._read(0)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = _Cell("weak")
                _roots.operands[-1].append(value_118)
                value_119 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_119)
                value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = _Cell("weak")
                _roots.operands[-1].append(value_122)
                value_123 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_121, value_122)
                _roots.operands[-1].append(value_123)
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                value_125 = _Cell(True)
                _roots.operands[-1].append(value_125)
                value_126 = _Cell(True)
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(True)
                _roots.operands[-1].append(value_127)
                value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_117, value_118, value_124, value_125, value_126, value_127)
            with _roots.heap.statement_context:
                value_129 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_129)
                value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                _roots.operands[-1].append(value_130)
                value_131 = _Cell(value_130)
                _roots.operands[-1].append(value_131)
                value_132 = _Cell("resist")
                _roots.operands[-1].append(value_132)
                value_133 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_131, value_132)
                _roots.operands[-1].append(value_133)
                local_t2p_l9119_a9e0f0da8a_133 = _roots.bind(_Cell(value_133))
            with _roots.heap.statement_context:
                value_135 = local_t2p_l9118_d24fc8cd11_15.get()
                _roots.operands[-1].append(value_135)
                if value_135.tag != 6:
                    raise PortableFault(1, None)
                value_136 = value_135._read(0)
                _roots.operands[-1].append(value_136)
                value_137 = _Cell(value_136)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell("resistStopPropagation")
                _roots.operands[-1].append(value_138)
                value_139 = local_t2p_l9119_a9e0f0da8a_133.get()
                _roots.operands[-1].append(value_139)
                value_140 = _storage._read_tag_37f69ecb266d05(value_139, _roots.operands[-1])
                value_141 = value_140 == 1
                value_142 = value_141
                if not value_141:
                    value_143 = local_t2p_l9119_a9e0f0da8a_133.get()
                    _roots.operands[-1].append(value_143)
                    value_144 = _storage._read_tag_37f69ecb266d05(value_143, _roots.operands[-1])
                    value_145 = value_144 == 0
                    value_142 = value_145
                if value_142:
                    value_147 = _Cell(False)
                    _roots.operands[-1].append(value_147)
                    value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_147)
                    _roots.operands[-1].append(value_148)
                    value_146 = value_148
                else:
                    value_149 = local_t2p_l9119_a9e0f0da8a_133.get()
                    _roots.operands[-1].append(value_149)
                    value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                    _roots.operands[-1].append(value_150)
                    value_146 = value_150
                value_151 = _Cell(value_146)
                _roots.operands[-1].append(value_151)
                value_152 = _Cell(True)
                _roots.operands[-1].append(value_152)
                value_153 = _Cell(True)
                _roots.operands[-1].append(value_153)
                value_154 = _Cell(True)
                _roots.operands[-1].append(value_154)
                value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_137, value_138, value_151, value_152, value_153, value_154)
            with _roots.heap.statement_context:
                value_156 = local_t2p_l9118_d24fc8cd11_15.get()
                _roots.operands[-1].append(value_156)
                if value_156.tag != 6:
                    raise PortableFault(1, None)
                value_157 = value_156._read(0)
                _roots.operands[-1].append(value_157)
                value_158 = _Cell(value_157)
                _roots.operands[-1].append(value_158)
                value_159 = _Cell("isNodeStyleListener")
                _roots.operands[-1].append(value_159)
                value_160 = local_t2p_l9117_229472ef2f_0.get()
                _roots.operands[-1].append(value_160)
                value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                _roots.operands[-1].append(value_161)
                value_162 = _Cell(value_161)
                _roots.operands[-1].append(value_162)
                value_163 = _Cell("node_style")
                _roots.operands[-1].append(value_163)
                value_164 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_162, value_163)
                _roots.operands[-1].append(value_164)
                value_165 = _Cell(value_164)
                _roots.operands[-1].append(value_165)
                value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_165)
                value_167 = _Cell(value_166)
                _roots.operands[-1].append(value_167)
                value_168 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_167)
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(value_168)
                _roots.operands[-1].append(value_169)
                value_170 = _Cell(True)
                _roots.operands[-1].append(value_170)
                value_171 = _Cell(True)
                _roots.operands[-1].append(value_171)
                value_172 = _Cell(True)
                _roots.operands[-1].append(value_172)
                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_158, value_159, value_169, value_170, value_171, value_172)
            try:
                value_174 = local_t2p_l9118_d24fc8cd11_15.get()
                value_175 = _storage._copy_37f69ecb266d05(value_174, False)
                _roots.operands[0].append(value_175)
                return value_175
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_add_6174____5d6d8119df = False
def fn_t2p_rt_event_target_ts_add_6174____5d6d8119df(state, local_t2p_l9120_70230548ed_0, local_t2p_l9121_6d8574a508_1):
    "Generated function: fn_t2p_rt_event_target_ts_add_6174____5d6d8119df"
    global _linked_fn_t2p_rt_event_target_ts_add_6174____5d6d8119df, unit_0a5539e10ed5, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_event_target_ts_add_6174____5d6d8119df:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_7 as unit_0a5539e10ed5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_event_target_ts_add_6174____5d6d8119df = True
    with state._heap.frame(state, (local_t2p_l9120_70230548ed_0, local_t2p_l9121_6d8574a508_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9120_70230548ed_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9121_6d8574a508_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(2.0)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d(state, value_9, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l9121_6d8574a508_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(0.0)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l9122_7e26750d9b_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9121_6d8574a508_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(1.0)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l9123_b1c3c0c414_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l9121_6d8574a508_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(2.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l9124_dc9bec724a_25 = _roots.bind(_Cell(value_25))
            try:
                local_t2p_l9125_a1038c3d5e_26 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l9126_98e7124ee4_27 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l9127_c1b70f93bd_28 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l9128_20fba87a27_29 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l9129_153c2b89ab_30 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_32 = _Cell(False)
                _roots.operands[-1].append(value_32)
                value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_32)
                _roots.operands[-1].append(value_33)
                local_t2p_l9130_2bdd2a56ea_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                value_35 = local_t2p_l9124_dc9bec724a_25.get()
                _roots.operands[-1].append(value_35)
                value_36 = _storage._read_tag_37f69ecb266d05(value_35, _roots.operands[-1])
                value_37 = value_36 != 0
                if value_37:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_38 = local_t2p_l9124_dc9bec724a_25.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = fn_t2p_rt_event_target_ts_normalizeOptions__7e009c3c7d(state, value_40)
                            _roots.operands[-1].append(value_41)
                            local_t2p_l9131_46c8215208_41 = _roots.bind(_Cell(value_41))
                        with _roots.heap.statement_context:
                            value_43 = local_t2p_l9131_46c8215208_41.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell("once")
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_45, value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_48)
                            local_t2p_l9125_a1038c3d5e_26 = value_49
                        with _roots.heap.statement_context:
                            value_50 = local_t2p_l9131_46c8215208_41.get()
                            _roots.operands[-1].append(value_50)
                            value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = _Cell("capture")
                            _roots.operands[-1].append(value_53)
                            value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_52, value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _roots.operands[-1].append(value_55)
                            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_55)
                            local_t2p_l9126_98e7124ee4_27 = value_56
                        with _roots.heap.statement_context:
                            value_57 = local_t2p_l9131_46c8215208_41.get()
                            _roots.operands[-1].append(value_57)
                            value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = _Cell("passive")
                            _roots.operands[-1].append(value_60)
                            value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_59, value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _roots.operands[-1].append(value_62)
                            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_62)
                            local_t2p_l9127_c1b70f93bd_28 = value_63
                        with _roots.heap.statement_context:
                            value_64 = local_t2p_l9131_46c8215208_41.get()
                            _roots.operands[-1].append(value_64)
                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = _Cell("isNodeStyleListener")
                            _roots.operands[-1].append(value_67)
                            value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_66, value_67)
                            _roots.operands[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _roots.operands[-1].append(value_69)
                            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_69)
                            local_t2p_l9128_20fba87a27_29 = value_70
                        with _roots.heap.statement_context:
                            value_71 = local_t2p_l9131_46c8215208_41.get()
                            _roots.operands[-1].append(value_71)
                            value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                            _roots.operands[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _roots.operands[-1].append(value_73)
                            value_74 = _Cell("weak")
                            _roots.operands[-1].append(value_74)
                            value_75 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_73, value_74)
                            _roots.operands[-1].append(value_75)
                            local_t2p_l9130_2bdd2a56ea_33.value = _storage._store_37f69ecb266d05(local_t2p_l9130_2bdd2a56ea_33.value, value_75)
                        with _roots.heap.statement_context:
                            value_76 = local_t2p_l9131_46c8215208_41.get()
                            _roots.operands[-1].append(value_76)
                            value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                            _roots.operands[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = _Cell("resistStopPropagation")
                            _roots.operands[-1].append(value_79)
                            value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_78, value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _roots.operands[-1].append(value_81)
                            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_81)
                            local_t2p_l9129_153c2b89ab_30 = value_82
                        with _roots.heap.statement_context:
                            value_83 = local_t2p_l9131_46c8215208_41.get()
                            _roots.operands[-1].append(value_83)
                            value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                            _roots.operands[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell("signal")
                            _roots.operands[-1].append(value_86)
                            value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_85, value_86)
                            _roots.operands[-1].append(value_87)
                            local_t2p_l9132_c52e9f3f56_87 = _roots.bind(_Cell(value_87))
                        with _roots.heap.statement_context:
                            value_89 = local_t2p_l9132_c52e9f3f56_87.get()
                            _roots.operands[-1].append(value_89)
                            value_90 = _storage._read_tag_37f69ecb266d05(value_89, _roots.operands[-1])
                            value_91 = value_90 != 0
                            value_92 = value_91
                            if value_91:
                                value_93 = local_t2p_l9132_c52e9f3f56_87.get()
                                _roots.operands[-1].append(value_93)
                                value_94 = _storage._read_tag_37f69ecb266d05(value_93, _roots.operands[-1])
                                value_95 = value_94 != 6
                                value_96 = value_95
                                if not value_95:
                                    value_97 = local_t2p_l9132_c52e9f3f56_87.get()
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_99)
                                    value_96 = value_100
                                value_101 = value_96
                                if not value_96:
                                    value_102 = local_t2p_l9132_c52e9f3f56_87.get()
                                    _roots.operands[-1].append(value_102)
                                    value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _Cell("aborted")
                                    _roots.operands[-1].append(value_105)
                                    value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_105)
                                    _roots.operands[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _roots.operands[-1].append(value_107)
                                    value_108 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_104, value_107)
                                    value_109 = _roots.keep(not (value_108))
                                    value_101 = value_109
                                value_92 = value_101
                            if value_92:
                                with _roots.heap.statement_context:
                                    value_110 = _Cell("options.signal")
                                    _roots.operands[-1].append(value_110)
                                    value_111 = _Cell("an instance of AbortSignal")
                                    _roots.operands[-1].append(value_111)
                                    value_112 = local_t2p_l9132_c52e9f3f56_87.get()
                                    _roots.operands[-1].append(value_112)
                                    value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                                    _roots.operands[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _roots.operands[-1].append(value_114)
                                    value_115 = fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f(state, value_110, value_111, value_114)
                                    _roots.operands[-1].append(value_115)
                                    _roots.operands[0].append(value_115)
                                    return value_115
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_116 = local_t2p_l9132_c52e9f3f56_87.get()
                            _roots.operands[-1].append(value_116)
                            value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                            _roots.operands[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _roots.operands[-1].append(value_118)
                            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_118)
                            if value_119:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_120 = local_t2p_l9132_c52e9f3f56_87.get()
                                        _roots.operands[-1].append(value_120)
                                        value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                        _roots.operands[-1].append(value_121)
                                        value_122 = _Cell(value_121)
                                        _roots.operands[-1].append(value_122)
                                        value_123 = _Cell("aborted")
                                        _roots.operands[-1].append(value_123)
                                        value_124 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_122, value_123)
                                        _roots.operands[-1].append(value_124)
                                        value_125 = _Cell(value_124)
                                        _roots.operands[-1].append(value_125)
                                        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_125)
                                        if value_126:
                                            def value_127():
                                                nonlocal local_t2p_l9125_a1038c3d5e_26, local_t2p_l9126_98e7124ee4_27, local_t2p_l9127_c1b70f93bd_28, local_t2p_l9128_20fba87a27_29, local_t2p_l9129_153c2b89ab_30
                                                with _roots.heap.statement_context:
                                                    value_128 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                    _roots.operands[-1].append(value_128)
                                                    raise _Return(value_128)
                                            value_127()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                        _roots.operands[-1].append(value_129)
                                        value_130 = _Cell(value_129)
                                        _roots.operands[-1].append(value_130)
                                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                                        _roots.operands[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _roots.operands[-1].append(value_132)
                                        value_133 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_130, value_132)
                                        _roots.operands[-1].append(value_133)
                                        value_134 = _Cell(value_133)
                                        _roots.operands[-1].append(value_134)
                                        value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_134)
                                        _roots.operands[-1].append(value_135)
                                        local_t2p_l9133_04aafaba7f_135 = _roots.bind(_Cell(value_135))
                                    with _roots.heap.statement_context:
                                        value_137 = local_t2p_l9133_04aafaba7f_135.get()
                                        _roots.operands[-1].append(value_137)
                                        value_138 = _storage._read_tag_37f69ecb266d05(value_137, _roots.operands[-1])
                                        value_139 = value_138 != 6
                                        if value_139:
                                            def value_140():
                                                nonlocal local_t2p_l9125_a1038c3d5e_26, local_t2p_l9126_98e7124ee4_27, local_t2p_l9127_c1b70f93bd_28, local_t2p_l9128_20fba87a27_29, local_t2p_l9129_153c2b89ab_30
                                                with _roots.heap.statement_context:
                                                    value_141 = _Cell("t2p: missing abort option storage")
                                                    _roots.operands[-1].append(value_141)
                                                    value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_141)
                                                    _roots.operands[-1].append(value_142)
                                                    raise _Return(value_142)
                                            value_140()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_143 = local_t2p_l9133_04aafaba7f_135.get()
                                        _roots.operands[-1].append(value_143)
                                        if value_143.tag != 6:
                                            raise PortableFault(1, None)
                                        value_144 = value_143._read(0)
                                        _roots.operands[-1].append(value_144)
                                        value_145 = _Cell(value_144)
                                        _roots.operands[-1].append(value_145)
                                        value_146 = _Cell("once")
                                        _roots.operands[-1].append(value_146)
                                        value_147 = _Cell(True)
                                        _roots.operands[-1].append(value_147)
                                        value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_147)
                                        _roots.operands[-1].append(value_148)
                                        value_149 = _Cell(value_148)
                                        _roots.operands[-1].append(value_149)
                                        value_150 = _Cell(True)
                                        _roots.operands[-1].append(value_150)
                                        value_151 = _Cell(True)
                                        _roots.operands[-1].append(value_151)
                                        value_152 = _Cell(True)
                                        _roots.operands[-1].append(value_152)
                                        value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_145, value_146, value_149, value_150, value_151, value_152)
                                    with _roots.heap.statement_context:
                                        value_154 = local_t2p_l9133_04aafaba7f_135.get()
                                        _roots.operands[-1].append(value_154)
                                        if value_154.tag != 6:
                                            raise PortableFault(1, None)
                                        value_155 = value_154._read(0)
                                        _roots.operands[-1].append(value_155)
                                        value_156 = _Cell(value_155)
                                        _roots.operands[-1].append(value_156)
                                        value_157 = _Cell("weak")
                                        _roots.operands[-1].append(value_157)
                                        value_158 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_157)
                                        _roots.operands[-1].append(value_158)
                                        value_159 = _Cell(value_158)
                                        _roots.operands[-1].append(value_159)
                                        value_160 = local_t2p_l9120_70230548ed_0.get()
                                        _roots.operands[-1].append(value_160)
                                        value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                                        _roots.operands[-1].append(value_161)
                                        value_162 = _Cell(value_161)
                                        _roots.operands[-1].append(value_162)
                                        value_163 = _Cell(True)
                                        _roots.operands[-1].append(value_163)
                                        value_164 = _Cell(True)
                                        _roots.operands[-1].append(value_164)
                                        value_165 = _Cell(True)
                                        _roots.operands[-1].append(value_165)
                                        value_166 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_156, value_159, value_162, value_163, value_164, value_165)
                                    with _roots.heap.statement_context:
                                        value_167 = local_t2p_l9133_04aafaba7f_135.get()
                                        _roots.operands[-1].append(value_167)
                                        if value_167.tag != 6:
                                            raise PortableFault(1, None)
                                        value_168 = value_167._read(0)
                                        _roots.operands[-1].append(value_168)
                                        value_169 = _Cell(value_168)
                                        _roots.operands[-1].append(value_169)
                                        value_170 = _Cell("resist")
                                        _roots.operands[-1].append(value_170)
                                        value_171 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_170)
                                        _roots.operands[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _roots.operands[-1].append(value_172)
                                        value_173 = _Cell(True)
                                        _roots.operands[-1].append(value_173)
                                        value_174 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_173)
                                        _roots.operands[-1].append(value_174)
                                        value_175 = _Cell(value_174)
                                        _roots.operands[-1].append(value_175)
                                        value_176 = _Cell(True)
                                        _roots.operands[-1].append(value_176)
                                        value_177 = _Cell(True)
                                        _roots.operands[-1].append(value_177)
                                        value_178 = _Cell(True)
                                        _roots.operands[-1].append(value_178)
                                        value_179 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_169, value_172, value_175, value_176, value_177, value_178)
                                    with _roots.heap.statement_context:
                                        value_180 = local_t2p_l9120_70230548ed_0.get()
                                        _roots.operands[-1].append(value_180)
                                        value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                                        _roots.operands[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _roots.operands[-1].append(value_182)
                                        value_183 = local_t2p_l9122_7e26750d9b_15.get()
                                        _roots.operands[-1].append(value_183)
                                        value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                                        _roots.operands[-1].append(value_184)
                                        value_185 = _Cell(value_184)
                                        _roots.operands[-1].append(value_185)
                                        value_186 = local_t2p_l9123_b1c3c0c414_20.get()
                                        _roots.operands[-1].append(value_186)
                                        value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                        _roots.operands[-1].append(value_187)
                                        value_188 = _Cell(value_187)
                                        _roots.operands[-1].append(value_188)
                                        value_189 = local_t2p_l9131_46c8215208_41.get()
                                        _roots.operands[-1].append(value_189)
                                        value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                                        _roots.operands[-1].append(value_190)
                                        value_191 = _Cell(value_190)
                                        _roots.operands[-1].append(value_191)
                                        value_192 = fn_t2p_rt_event_target_ts_jsEventAbortCallb_fcd5cae685(state, value_182, value_185, value_188, value_191)
                                        _roots.operands[-1].append(value_192)
                                        local_t2p_l9134_4c0550ff26_192 = _roots.bind(_Cell(value_192))
                                    with _roots.heap.statement_context:
                                        value_194 = local_t2p_l9132_c52e9f3f56_87.get()
                                        _roots.operands[-1].append(value_194)
                                        value_195 = _storage._copy_37f69ecb266d05(value_194, False)
                                        _roots.operands[-1].append(value_195)
                                        value_196 = _Cell(value_195)
                                        _roots.operands[-1].append(value_196)
                                        value_197 = _Cell("addEventListener")
                                        _roots.operands[-1].append(value_197)
                                        value_198 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_196, value_197)
                                        _roots.operands[-1].append(value_198)
                                        local_t2p_l9135_991b13b38f_198 = _roots.bind(_Cell(value_198))
                                    with _roots.heap.statement_context:
                                        value_200 = local_t2p_l9135_991b13b38f_198.get()
                                        _roots.operands[-1].append(value_200)
                                        value_201 = _storage._copy_37f69ecb266d05(value_200, False)
                                        _roots.operands[-1].append(value_201)
                                        value_202 = _Cell(value_201)
                                        _roots.operands[-1].append(value_202)
                                        value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_202)
                                        value_204 = _roots.keep(not (value_203))
                                        if value_204:
                                            def value_205():
                                                nonlocal local_t2p_l9125_a1038c3d5e_26, local_t2p_l9126_98e7124ee4_27, local_t2p_l9127_c1b70f93bd_28, local_t2p_l9128_20fba87a27_29, local_t2p_l9129_153c2b89ab_30
                                                with _roots.heap.statement_context:
                                                    value_206 = _Cell("signal.addEventListener is not a function")
                                                    _roots.operands[-1].append(value_206)
                                                    value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_206)
                                                    _roots.operands[-1].append(value_207)
                                                    raise _Return(value_207)
                                            value_205()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_208 = local_t2p_l9135_991b13b38f_198.get()
                                        _roots.operands[-1].append(value_208)
                                        value_209 = _storage._copy_37f69ecb266d05(value_208, False)
                                        _roots.operands[-1].append(value_209)
                                        value_210 = _Cell(value_209)
                                        _roots.operands[-1].append(value_210)
                                        value_211 = local_t2p_l9132_c52e9f3f56_87.get()
                                        _roots.operands[-1].append(value_211)
                                        value_212 = _storage._copy_37f69ecb266d05(value_211, False)
                                        _roots.operands[-1].append(value_212)
                                        value_213 = _Cell(value_212)
                                        _roots.operands[-1].append(value_213)
                                        def value_214():
                                            nonlocal local_t2p_l9125_a1038c3d5e_26, local_t2p_l9126_98e7124ee4_27, local_t2p_l9127_c1b70f93bd_28, local_t2p_l9128_20fba87a27_29, local_t2p_l9129_153c2b89ab_30
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_215 = _Cell("abort")
                                                    _roots.operands[-1].append(value_215)
                                                    value_216 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_215)
                                                    _roots.operands[-1].append(value_216)
                                                    value_217 = _Cell(value_216)
                                                    _roots.operands[-1].append(value_217)
                                                    value_218 = local_t2p_l9134_4c0550ff26_192.get()
                                                    _roots.operands[-1].append(value_218)
                                                    value_219 = _storage._copy_37f69ecb266d05(value_218, False)
                                                    _roots.operands[-1].append(value_219)
                                                    value_220 = _Cell(value_219)
                                                    _roots.operands[-1].append(value_220)
                                                    value_221 = local_t2p_l9133_04aafaba7f_135.get()
                                                    _roots.operands[-1].append(value_221)
                                                    value_222 = _storage._copy_37f69ecb266d05(value_221, False)
                                                    _roots.operands[-1].append(value_222)
                                                    value_223 = _Cell(value_222)
                                                    _roots.operands[-1].append(value_223)
                                                    value_224 = _roots.keep(_Vector([value_217, value_220, value_223], 3))
                                                    local_t2p_l9136_bb6fcc0737_224 = _roots.bind(_Cell(value_224))
                                                value_226 = _roots.keep(local_t2p_l9136_bb6fcc0737_224)
                                                value_227 = _roots.keep(value_226)
                                            return value_227
                                        value_228 = _roots.keep(value_214())
                                        value_229 = _Cell(value_228)
                                        _roots.operands[-1].append(value_229)
                                        value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_210, value_213, value_229)
                                        _roots.operands[-1].append(value_230)
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_231 = local_t2p_l9123_b1c3c0c414_20.get()
                _roots.operands[-1].append(value_231)
                value_232 = _storage._copy_37f69ecb266d05(value_231, False)
                _roots.operands[-1].append(value_232)
                value_233 = _Cell(value_232)
                _roots.operands[-1].append(value_233)
                value_234 = fn_t2p_rt_event_target_ts_validListener_459_5c146cef9e(state, value_233)
                value_235 = _roots.keep(not (value_234))
                if value_235:
                    with _roots.heap.statement_context:
                        value_236 = _Cell("t2p: EventTarget null listeners need the Node warning owner")
                        _roots.operands[-1].append(value_236)
                        value_237 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_236)
                        _roots.operands[-1].append(value_237)
                        _roots.operands[0].append(value_237)
                        return value_237
                else:
                    pass
            with _roots.heap.statement_context:
                value_238 = local_t2p_l9122_7e26750d9b_15.get()
                _roots.operands[-1].append(value_238)
                value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                _roots.operands[-1].append(value_239)
                value_240 = _Cell(value_239)
                _roots.operands[-1].append(value_240)
                value_241 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_240)
                local_t2p_l9137_7af054f0f1_241 = value_241
            with _roots.heap.statement_context:
                value_243 = local_t2p_l9130_2bdd2a56ea_33.get()
                _roots.operands[-1].append(value_243)
                value_244 = _storage._copy_37f69ecb266d05(value_243, False)
                _roots.operands[-1].append(value_244)
                value_245 = _Cell(value_244)
                _roots.operands[-1].append(value_245)
                value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_245)
                if value_246:
                    with _roots.heap.statement_context:
                        value_247 = _Cell("t2p: EventTarget weak listeners need native weak retention and retirement")
                        _roots.operands[-1].append(value_247)
                        value_248 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_247)
                        _roots.operands[-1].append(value_248)
                        _roots.operands[0].append(value_248)
                        return value_248
                else:
                    pass
            with _roots.heap.statement_context:
                value_249 = local_t2p_l9120_70230548ed_0.get()
                _roots.operands[-1].append(value_249)
                value_250 = _storage._copy_37f69ecb266d05(value_249, False)
                _roots.operands[-1].append(value_250)
                value_251 = _Cell(value_250)
                _roots.operands[-1].append(value_251)
                value_252 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_251)
                _roots.operands[-1].append(value_252)
                value_253 = _Cell(value_252)
                _roots.operands[-1].append(value_253)
                value_254 = local_t2p_l9137_7af054f0f1_241
                value_255 = _Cell(value_254)
                _roots.operands[-1].append(value_255)
                value_256 = local_t2p_l9123_b1c3c0c414_20.get()
                _roots.operands[-1].append(value_256)
                value_257 = _storage._copy_37f69ecb266d05(value_256, False)
                _roots.operands[-1].append(value_257)
                value_258 = _Cell(value_257)
                _roots.operands[-1].append(value_258)
                value_259 = local_t2p_l9125_a1038c3d5e_26
                value_260 = _Cell(value_259)
                _roots.operands[-1].append(value_260)
                value_261 = local_t2p_l9126_98e7124ee4_27
                value_262 = _Cell(value_261)
                _roots.operands[-1].append(value_262)
                value_263 = local_t2p_l9127_c1b70f93bd_28
                value_264 = _Cell(value_263)
                _roots.operands[-1].append(value_264)
                value_265 = local_t2p_l9128_20fba87a27_29
                value_266 = _Cell(value_265)
                _roots.operands[-1].append(value_266)
                value_267 = local_t2p_l9129_153c2b89ab_30
                value_268 = _Cell(value_267)
                _roots.operands[-1].append(value_268)
                value_269 = local_t2p_l9130_2bdd2a56ea_33.get()
                _roots.operands[-1].append(value_269)
                value_270 = _storage._copy_37f69ecb266d05(value_269, False)
                _roots.operands[-1].append(value_270)
                value_271 = _Cell(value_270)
                _roots.operands[-1].append(value_271)
                value_272 = unit_0a5539e10ed5.fn_t2p_rt_node_events_ts_jsNodeAddWithWeak__840669b42d(state, value_253, value_255, value_258, value_260, value_262, value_264, value_266, value_268, value_271)
            with _roots.heap.statement_context:
                value_273 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_273)
                _roots.operands[0].append(value_273)
                return value_273
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_jsEventAbortCallb_fcd5cae685 = False
def fn_t2p_rt_event_target_ts_jsEventAbortCallb_fcd5cae685(state, local_t2p_l9138_0521af2003_0, local_t2p_l9139_1dd5cedf2a_1, local_t2p_l9140_cd4eb2b2ce_2, local_t2p_l9141_6e4d0bd1e1_3):
    "Generated function: fn_t2p_rt_event_target_ts_jsEventAbortCallb_fcd5cae685"
    global _linked_fn_t2p_rt_event_target_ts_jsEventAbortCallb_fcd5cae685, unit_6cb9d543971e
    if not _linked_fn_t2p_rt_event_target_ts_jsEventAbortCallb_fcd5cae685:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        _linked_fn_t2p_rt_event_target_ts_jsEventAbortCallb_fcd5cae685 = True
    with state._heap.frame(state, (local_t2p_l9138_0521af2003_0, local_t2p_l9139_1dd5cedf2a_1, local_t2p_l9140_cd4eb2b2ce_2, local_t2p_l9141_6e4d0bd1e1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("EventTarget.abortCallback")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9138_0521af2003_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9139_1dd5cedf2a_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l9140_cd4eb2b2ce_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l9141_6e4d0bd1e1_3.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_871_ede40b504f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_37f69ecb266d05(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _storage._copy_37f69ecb266d05(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture3.get()
                        value_29 = _storage._copy_37f69ecb266d05(value_28, True)
                        value_30 = _Cell(value_29)
                        return value_18(value_21, value_24, value_27, value_30)
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_871_ede40b504f, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_871_ede40b504f), (state, capture0, capture1, capture2, capture3,))
                value_31 = _roots.keep(value_18(value_8, value_11, value_14, value_17))
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_5, value_32)
                _roots.operands[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc = False
def fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc(state, local_t2p_l9142_ccbac68904_0, local_t2p_l9143_3a8ac63c88_1):
    "Generated function: fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc"
    global _linked_fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc, unit_7daeed7bac6d, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_4 as unit_7daeed7bac6d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc = True
    with state._heap.frame(state, (local_t2p_l9142_ccbac68904_0, local_t2p_l9143_3a8ac63c88_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9142_ccbac68904_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9143_3a8ac63c88_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(2.0)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d(state, value_9, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l9143_3a8ac63c88_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(1.0)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l9144_51c61b8c83_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9144_51c61b8c83_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = fn_t2p_rt_event_target_ts_validListener_459_5c146cef9e(state, value_19)
                value_21 = _roots.keep(not (value_20))
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l9143_3a8ac63c88_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(0.0)
                _roots.operands[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_24, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_27)
                local_t2p_l9145_f5630f3ab8_28 = value_28
            with _roots.heap.statement_context:
                value_30 = local_t2p_l9143_3a8ac63c88_1.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(2.0)
                _roots.operands[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_31, value_32)
                _roots.operands[-1].append(value_33)
                local_t2p_l9146_c52f336163_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                value_35 = local_t2p_l9146_c52f336163_33.get()
                _roots.operands[-1].append(value_35)
                value_36 = _storage._read_tag_37f69ecb266d05(value_35, _roots.operands[-1])
                value_37 = value_36 == 0
                value_38 = value_37
                if not value_37:
                    value_39 = local_t2p_l9146_c52f336163_33.get()
                    _roots.operands[-1].append(value_39)
                    value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                    value_41 = value_40 == 1
                    value_38 = value_41
                if value_38:
                    value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_43)
                    value_42 = value_43
                else:
                    value_44 = local_t2p_l9146_c52f336163_33.get()
                    _roots.operands[-1].append(value_44)
                    value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                    _roots.operands[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = _Cell("capture")
                    _roots.operands[-1].append(value_47)
                    value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_47)
                    _roots.operands[-1].append(value_48)
                    value_42 = value_48
                local_t2p_l9147_e0e6aae0d7_48 = _roots.bind(_Cell(value_42))
            try:
                value_50 = local_t2p_l9147_e0e6aae0d7_48.get()
                value_51 = _storage._read_tag_37f69ecb266d05(value_50, None)
                value_52 = value_51 == 2
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l9147_e0e6aae0d7_48.get()
                    if value_54.tag != 2:
                        raise PortableFault(1, None)
                    value_55 = value_54._read(0)
                    value_53 = value_55
                local_t2p_l9148_eceb0b5464_55 = value_53
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_57 = local_t2p_l9142_ccbac68904_0.get()
                _roots.operands[-1].append(value_57)
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l9145_f5630f3ab8_28
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l9144_51c61b8c83_15.get()
                _roots.operands[-1].append(value_64)
                value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l9148_eceb0b5464_55
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_7daeed7bac6d.fn_t2p_rt_node_events_ts_jsNodeRemove_12559_a92121d193(state, value_61, value_63, value_66, value_68)
            with _roots.heap.statement_context:
                value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_70)
                _roots.operands[0].append(value_70)
                return value_70
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58 = False
def fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58(state, local_t2p_l9149_0a864b561b_0, local_t2p_l9150_d0442c85e8_1):
    "Generated function: fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58"
    global _linked_fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58, unit_232313f05355, unit_2850828febfe, unit_3a9701d466b8, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58 = True
    with state._heap.frame(state, (local_t2p_l9149_0a864b561b_0, local_t2p_l9150_d0442c85e8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9149_0a864b561b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9150_d0442c85e8_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(1.0)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_event_target_ts_requireArgs_3160__80bc9e0d5d(state, value_9, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l9150_d0442c85e8_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(0.0)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l9151_d797e02d7c_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9151_d797e02d7c_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa(state)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, value_19, value_21)
                value_23 = _roots.keep(not (value_22))
                if value_23:
                    with _roots.heap.statement_context:
                        value_24 = _Cell("event")
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("an instance of Event")
                        _roots.operands[-1].append(value_25)
                        value_26 = local_t2p_l9151_d797e02d7c_15.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f(state, value_24, value_25, value_28)
                        _roots.operands[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l9151_d797e02d7c_15.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("dispatching")
                _roots.operands[-1].append(value_33)
                value_34 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_32, value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_37)
                if value_38:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l9151_d797e02d7c_15.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell("type")
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_41, value_42)
                            _roots.operands[-1].append(value_43)
                            local_t2p_l9152_e9d21574a5_43 = _roots.bind(_Cell(value_43))
                        with _roots.heap.statement_context:
                            value_45 = local_t2p_l9152_e9d21574a5_43.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _storage._read_tag_37f69ecb266d05(value_45, _roots.operands[-1])
                            value_47 = value_46 == 6
                            if value_47:
                                with _roots.heap.statement_context:
                                    value_48 = _Cell("t2p: recursive Event diagnostics need native object formatting")
                                    _roots.operands[-1].append(value_48)
                                    value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_48)
                                    _roots.operands[-1].append(value_49)
                                    _roots.operands[0].append(value_49)
                                    return value_49
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell("ERR_EVENT_RECURSION")
                            _roots.operands[-1].append(value_52)
                            value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStringGlobal_136703____75d2f86fd7(state)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            with _roots.heap.scope_context:
                                try:
                                    value_57 = local_t2p_l9152_e9d21574a5_43.get()
                                    value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                    value_59 = _Cell(value_58)
                                    value_60 = _Vector([value_59], 1)
                                    local_t2p_l9153_83bcf4ea1a_60 = _roots.bind(_Cell(value_60))
                                finally:
                                    _roots.heap.poll()
                                value_62 = _roots.keep(local_t2p_l9153_83bcf4ea1a_60)
                                value_63 = _roots.keep(value_62)
                            value_64 = _Cell(value_63)
                            _roots.operands[-1].append(value_64)
                            value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_54, value_56, value_64)
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_66)
                            value_68 = "The event \"" + value_67
                            value_69 = value_68 + "\" is already being dispatched"
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            value_71 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_51, value_52, value_70)
                            _roots.operands[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _roots.operands[-1].append(value_72)
                            value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_72)
                            _roots.operands[-1].append(value_73)
                            _roots.operands[0].append(value_73)
                            return value_73
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l9149_0a864b561b_0.get()
                _roots.operands[-1].append(value_74)
                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell("hybrid")
                _roots.operands[-1].append(value_77)
                value_78 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_76, value_77)
                _roots.operands[-1].append(value_78)
                local_t2p_l9154_05b1a73495_78 = _roots.bind(_Cell(value_78))
            with _roots.heap.statement_context:
                value_80 = local_t2p_l9151_d797e02d7c_15.get()
                _roots.operands[-1].append(value_80)
                value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell("type")
                _roots.operands[-1].append(value_83)
                value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_82, value_83)
                _roots.operands[-1].append(value_84)
                local_t2p_l9155_b5f83b51c9_84 = _roots.bind(_Cell(value_84))
            with _roots.heap.statement_context:
                value_86 = local_t2p_l9154_05b1a73495_78.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_88)
                value_90 = _roots.keep(not (value_89))
                if value_90:
                    with _roots.heap.statement_context:
                        value_91 = _Cell("this[kHybridDispatch] is not a function")
                        _roots.operands[-1].append(value_91)
                        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_91)
                        _roots.operands[-1].append(value_92)
                        _roots.operands[0].append(value_92)
                        return value_92
                else:
                    pass
            with _roots.heap.statement_context:
                value_93 = local_t2p_l9154_05b1a73495_78.get()
                _roots.operands[-1].append(value_93)
                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = local_t2p_l9149_0a864b561b_0.get()
                _roots.operands[-1].append(value_96)
                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                with _roots.heap.scope_context:
                    try:
                        value_99 = local_t2p_l9151_d797e02d7c_15.get()
                        value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                        value_101 = _Cell(value_100)
                        value_102 = local_t2p_l9155_b5f83b51c9_84.get()
                        value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                        value_104 = _Cell(value_103)
                        value_105 = local_t2p_l9151_d797e02d7c_15.get()
                        value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                        value_107 = _Cell(value_106)
                        value_108 = _Vector([value_101, value_104, value_107], 3)
                        local_t2p_l9156_28e72215a4_108 = _roots.bind(_Cell(value_108))
                    finally:
                        _roots.heap.poll()
                    value_110 = _roots.keep(local_t2p_l9156_28e72215a4_108)
                    value_111 = _roots.keep(value_110)
                value_112 = _Cell(value_111)
                _roots.operands[-1].append(value_112)
                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_95, value_98, value_112)
                _roots.operands[-1].append(value_113)
            with _roots.heap.statement_context:
                value_114 = local_t2p_l9151_d797e02d7c_15.get()
                _roots.operands[-1].append(value_114)
                value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell("defaultPrevented")
                _roots.operands[-1].append(value_117)
                value_118 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_116, value_117)
                _roots.operands[-1].append(value_118)
                local_t2p_l9157_38e42c5609_118 = _roots.bind(_Cell(value_118))
            with _roots.heap.statement_context:
                value_120 = local_t2p_l9157_38e42c5609_118.get()
                _roots.operands[-1].append(value_120)
                value_121 = _storage._read_tag_37f69ecb266d05(value_120, _roots.operands[-1])
                value_122 = value_121 == 2
                value_123 = value_122
                if value_122:
                    value_124 = local_t2p_l9157_38e42c5609_118.get()
                    _roots.operands[-1].append(value_124)
                    if value_124.tag != 2:
                        raise PortableFault(1, None)
                    value_125 = value_124._read(0)
                    value_123 = value_125
                value_126 = _roots.keep(not (value_123))
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_127)
                _roots.operands[-1].append(value_128)
                _roots.operands[0].append(value_128)
                return value_128
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1 = False
def fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1(state, local_t2p_l9158_5472d421f7_0):
    "Generated function: fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1"
    global _linked_fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1, unit_0c013d66158f, unit_232313f05355, unit_3a9701d466b8, unit_5b21311afb88, unit_73e301235121, unit_c5b759cbee62, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1 = True
    with state._heap.frame(state, (local_t2p_l9158_5472d421f7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9158_5472d421f7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("t2p: EventTarget construction needs its allocated receiver")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                        _roots.operands[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9158_5472d421f7_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e(state, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l9159_be17f81614_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = state.global_t2p_rt_event_target_ts_targets_1623____58b6f1771f.get()
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l9158_5472d421f7_0.get()
                _roots.operands[-1].append(value_13)
                if value_13.tag != 6:
                    raise PortableFault(1, None)
                value_14 = value_13._read(0)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l9159_be17f81614_10.get()
                _roots.operands[-1].append(value_15)
                if not isinstance(value_12, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                value_12.set_entry(value_14, value_15)
            with _roots.heap.statement_context:
                value_16 = _Cell("EventTarget.instance")
                _roots.operands[-1].append(value_16)
                value_17 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919(state, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l9160_96eb405dc3_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9161_787a29d988_18 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l9161_787a29d988_18
                            value_21 = local_t2p_l9160_96eb405dc3_17.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            _roots.heap.poll()
                        if not value_27:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = local_t2p_l9160_96eb405dc3_17.get()
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    value_30 = local_t2p_l9161_787a29d988_18
                                    value_31 = value_30
                                    if math.isnan(value_31):
                                        value_31 = 0
                                    elif math.isinf(value_31):
                                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                    else:
                                        value_31 = int(value_31)
                                    value_32 = int(value_31) & ((1 << 64) - 1)
                                    if value_32 < 0 or value_32 >= len(value_29.cells):
                                        raise PortableFault(1, None)
                                    value_33 = value_29.cells[value_32].get()
                                    local_t2p_l9162_cb997b9e13_33 = _roots.bind(_Cell(value_33))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_35 = local_t2p_l9162_cb997b9e13_33.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                                    value_38 = _Cell(value_37)
                                    _roots.operands[-1].append(value_38)
                                    value_39 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_jsEventNativeKey__015022e180(state, value_38)
                                    _roots.operands[-1].append(value_39)
                                    local_t2p_l9163_ce97d360e1_39 = _roots.bind(_Cell(value_39))
                                with _roots.heap.statement_context:
                                    value_41 = local_t2p_l9162_cb997b9e13_33.get()
                                    _roots.operands[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _roots.operands[-1].append(value_42)
                                    value_43 = (value_42._fields[6].get() if value_42._addressed & (1 << 6) else value_42._fields[6])
                                    value_44 = _roots.keep(not (value_43))
                                    if value_44:
                                        def value_45():
                                            nonlocal local_t2p_l9161_787a29d988_18
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_46 = local_t2p_l9158_5472d421f7_0.get()
                                                    _roots.operands[-1].append(value_46)
                                                    if value_46.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_47 = value_46._read(0)
                                                    _roots.operands[-1].append(value_47)
                                                    value_48 = _Cell(value_47)
                                                    _roots.operands[-1].append(value_48)
                                                    value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_48)
                                                    _roots.operands[-1].append(value_49)
                                                    local_t2p_l9164_624d10dd62_49 = _roots.bind(_Cell(value_49))
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_51 = local_t2p_l9164_624d10dd62_49.get()
                                                            value_52 = _storage._read_tag_37f69ecb266d05(value_51, None)
                                                            value_53 = value_52 == 6
                                                            value_54 = value_53
                                                        finally:
                                                            _roots.heap.poll()
                                                        if not value_54:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                try:
                                                                    local_t2p_l9165_861c2a3722_54 = 0.0
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_56 = local_t2p_l9165_861c2a3722_54
                                                                            value_57 = local_t2p_l9164_624d10dd62_49.get()
                                                                            if value_57.tag != 6:
                                                                                raise PortableFault(1, None)
                                                                            value_58 = value_57._read(0)
                                                                            if value_58 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_59 = value_58.get()
                                                                            value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
                                                                            if value_60 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_61 = value_60.get()
                                                                            value_62 = len(value_61.cells)
                                                                            value_63 = int(value_62) & ((1 << 64) - 1)
                                                                            value_64 = float(value_63)
                                                                            value_65 = value_56 < value_64
                                                                            value_66 = value_65
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        if not value_66:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_67 = local_t2p_l9164_624d10dd62_49.get()
                                                                                _roots.operands[-1].append(value_67)
                                                                                if value_67.tag != 6:
                                                                                    raise PortableFault(1, None)
                                                                                value_68 = value_67._read(0)
                                                                                _roots.operands[-1].append(value_68)
                                                                                if value_68 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_69 = value_68.get()
                                                                                _roots.operands[-1].append(value_69)
                                                                                value_70 = (value_69._fields[3].get() if value_69._addressed & (1 << 3) else value_69._fields[3])
                                                                                _roots.operands[-1].append(value_70)
                                                                                if value_70 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_71 = value_70.get()
                                                                                _roots.operands[-1].append(value_71)
                                                                                value_72 = local_t2p_l9165_861c2a3722_54
                                                                                value_73 = _roots.keep(value_72)
                                                                                if math.isnan(value_73):
                                                                                    value_73 = 0
                                                                                elif math.isinf(value_73):
                                                                                    value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                                                else:
                                                                                    value_73 = int(value_73)
                                                                                value_74 = int(value_73) & ((1 << 64) - 1)
                                                                                if value_74 < 0 or value_74 >= len(value_71.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_75 = value_71.cells[value_74].get()
                                                                                _roots.operands[-1].append(value_75)
                                                                                if value_75 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_76 = value_75.get()
                                                                                _roots.operands[-1].append(value_76)
                                                                                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                                                                _roots.operands[-1].append(value_77)
                                                                                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                                                                _roots.operands[-1].append(value_78)
                                                                                value_79 = _Cell(value_78)
                                                                                _roots.operands[-1].append(value_79)
                                                                                value_80 = local_t2p_l9163_ce97d360e1_39.get()
                                                                                _roots.operands[-1].append(value_80)
                                                                                value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                                                                _roots.operands[-1].append(value_81)
                                                                                value_82 = _Cell(value_81)
                                                                                _roots.operands[-1].append(value_82)
                                                                                value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_79, value_82)
                                                                                if value_83:
                                                                                    def value_84():
                                                                                        nonlocal local_t2p_l9161_787a29d988_18, local_t2p_l9165_861c2a3722_54
                                                                                        with _roots.heap.statement_context:
                                                                                            value_85 = _Cell("t2p: EventTarget native Map initialization needs its inherited slot protocol")
                                                                                            _roots.operands[-1].append(value_85)
                                                                                            value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_85)
                                                                                            _roots.operands[-1].append(value_86)
                                                                                            raise _Return(value_86)
                                                                                    value_84()
                                                                                else:
                                                                                    pass
                                                                        except _Continue:
                                                                            pass
                                                                        except _Break:
                                                                            break
                                                                        try:
                                                                            try:
                                                                                value_87 = local_t2p_l9165_861c2a3722_54
                                                                                value_88 = value_87 + 1.0
                                                                                local_t2p_l9165_861c2a3722_54 = value_88
                                                                            finally:
                                                                                _roots.heap.poll()
                                                                        except _Continue:
                                                                            continue
                                                                        except _Break:
                                                                            break
                                                            with _roots.heap.statement_context:
                                                                value_89 = local_t2p_l9164_624d10dd62_49.get()
                                                                _roots.operands[-1].append(value_89)
                                                                if value_89.tag != 6:
                                                                    raise PortableFault(1, None)
                                                                value_90 = value_89._read(0)
                                                                _roots.operands[-1].append(value_90)
                                                                value_91 = _Cell(value_90)
                                                                _roots.operands[-1].append(value_91)
                                                                value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_91)
                                                                _roots.operands[-1].append(value_92)
                                                                local_t2p_l9164_624d10dd62_49.value = _storage._store_37f69ecb266d05(local_t2p_l9164_624d10dd62_49.value, value_92)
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
                                        value_45()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_93 = local_t2p_l9158_5472d421f7_0.get()
                                    _roots.operands[-1].append(value_93)
                                    value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                                    _roots.operands[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _roots.operands[-1].append(value_95)
                                    value_96 = local_t2p_l9163_ce97d360e1_39.get()
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = local_t2p_l9162_cb997b9e13_33.get()
                                    _roots.operands[-1].append(value_99)
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    _roots.operands[-1].append(value_100)
                                    value_101 = (value_100._fields[7].get() if value_100._addressed & (1 << 7) else value_100._fields[7])
                                    _roots.operands[-1].append(value_101)
                                    value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                    _roots.operands[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_95, value_98, value_103)
                                with _roots.heap.statement_context:
                                    value_105 = local_t2p_l9162_cb997b9e13_33.get()
                                    _roots.operands[-1].append(value_105)
                                    if value_105 is None:
                                        raise PortableFault(1, None)
                                    value_106 = value_105.get()
                                    _roots.operands[-1].append(value_106)
                                    value_107 = (value_106._fields[6].get() if value_106._addressed & (1 << 6) else value_106._fields[6])
                                    value_108 = _roots.keep(not (value_107))
                                    if value_108:
                                        def value_109():
                                            nonlocal local_t2p_l9161_787a29d988_18
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l9166_20c952cb08_109 = 0.0
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_111 = local_t2p_l9166_20c952cb08_109
                                                            value_112 = local_t2p_l9158_5472d421f7_0.get()
                                                            if value_112.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_113 = value_112._read(0)
                                                            if value_113 is None:
                                                                raise PortableFault(1, None)
                                                            value_114 = value_113.get()
                                                            value_115 = (value_114._fields[3].get() if value_114._addressed & (1 << 3) else value_114._fields[3])
                                                            if value_115 is None:
                                                                raise PortableFault(1, None)
                                                            value_116 = value_115.get()
                                                            value_117 = len(value_116.cells)
                                                            value_118 = int(value_117) & ((1 << 64) - 1)
                                                            value_119 = float(value_118)
                                                            value_120 = value_111 < value_119
                                                            value_121 = value_120
                                                        finally:
                                                            _roots.heap.poll()
                                                        if not value_121:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_122 = local_t2p_l9158_5472d421f7_0.get()
                                                                _roots.operands[-1].append(value_122)
                                                                if value_122.tag != 6:
                                                                    raise PortableFault(1, None)
                                                                value_123 = value_122._read(0)
                                                                _roots.operands[-1].append(value_123)
                                                                if value_123 is None:
                                                                    raise PortableFault(1, None)
                                                                value_124 = value_123.get()
                                                                _roots.operands[-1].append(value_124)
                                                                value_125 = (value_124._fields[3].get() if value_124._addressed & (1 << 3) else value_124._fields[3])
                                                                _roots.operands[-1].append(value_125)
                                                                if value_125 is None:
                                                                    raise PortableFault(1, None)
                                                                value_126 = value_125.get()
                                                                _roots.operands[-1].append(value_126)
                                                                value_127 = local_t2p_l9166_20c952cb08_109
                                                                value_128 = _roots.keep(value_127)
                                                                if math.isnan(value_128):
                                                                    value_128 = 0
                                                                elif math.isinf(value_128):
                                                                    value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                                                else:
                                                                    value_128 = int(value_128)
                                                                value_129 = int(value_128) & ((1 << 64) - 1)
                                                                if value_129 < 0 or value_129 >= len(value_126.cells):
                                                                    raise PortableFault(1, None)
                                                                value_130 = value_126.cells[value_129].get()
                                                                _roots.operands[-1].append(value_130)
                                                                if value_130 is None:
                                                                    raise PortableFault(1, None)
                                                                value_131 = value_130.get()
                                                                _roots.operands[-1].append(value_131)
                                                                value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
                                                                _roots.operands[-1].append(value_132)
                                                                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                                                _roots.operands[-1].append(value_133)
                                                                value_134 = _Cell(value_133)
                                                                _roots.operands[-1].append(value_134)
                                                                value_135 = local_t2p_l9163_ce97d360e1_39.get()
                                                                _roots.operands[-1].append(value_135)
                                                                value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                                                _roots.operands[-1].append(value_136)
                                                                value_137 = _Cell(value_136)
                                                                _roots.operands[-1].append(value_137)
                                                                value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_134, value_137)
                                                                if value_138:
                                                                    with _roots.heap.statement_context:
                                                                        value_139 = _roots.keep(None)
                                                                        try:
                                                                            value_141 = local_t2p_l9158_5472d421f7_0.get()
                                                                            _roots.operands[-1].append(value_141)
                                                                            if value_141.tag != 6:
                                                                                raise PortableFault(1, None)
                                                                            value_142 = value_141._read(0)
                                                                            _roots.operands[-1].append(value_142)
                                                                            if value_142 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_143 = value_142.get()
                                                                            _roots.operands[-1].append(value_143)
                                                                            value_144 = (value_143._fields[3].get() if value_143._addressed & (1 << 3) else value_143._fields[3])
                                                                            _roots.operands[-1].append(value_144)
                                                                            if value_144 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_145 = value_144.get()
                                                                            _roots.operands[-1].append(value_145)
                                                                            value_146 = local_t2p_l9166_20c952cb08_109
                                                                            value_147 = _roots.keep(value_146)
                                                                            if math.isnan(value_147):
                                                                                value_147 = 0
                                                                            elif math.isinf(value_147):
                                                                                value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                                                                            else:
                                                                                value_147 = int(value_147)
                                                                            value_148 = int(value_147) & ((1 << 64) - 1)
                                                                            if value_148 < 0 or value_148 >= len(value_145.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_149 = value_145.cells[value_148].get()
                                                                            _roots.operands[-1].append(value_149)
                                                                            if value_149 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_150 = value_149.get()
                                                                            _roots.operands[-1].append(value_150)
                                                                            value_140 = value_150
                                                                        except PortableFault as value_151:
                                                                            value_139 = value_151
                                                                            value_140 = None
                                                                        value_152 = local_t2p_l9163_ce97d360e1_39.get()
                                                                        _roots.operands[-1].append(value_152)
                                                                        value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                                                        _roots.operands[-1].append(value_153)
                                                                        value_154 = _Cell(value_153)
                                                                        _roots.operands[-1].append(value_154)
                                                                        value_155 = _Cell("events")
                                                                        _roots.operands[-1].append(value_155)
                                                                        value_156 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_155)
                                                                        _roots.operands[-1].append(value_156)
                                                                        value_157 = _Cell(value_156)
                                                                        _roots.operands[-1].append(value_157)
                                                                        value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_154, value_157)
                                                                        if value_158:
                                                                            value_159 = "EventTarget native listener Map"
                                                                        else:
                                                                            value_159 = "EventTarget native handler Map"
                                                                        if value_139 is not None:
                                                                            raise value_139
                                                                        value_140._cell(8).value = value_159
                                                                else:
                                                                    pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_160 = local_t2p_l9166_20c952cb08_109
                                                                value_161 = value_160 + 1.0
                                                                local_t2p_l9166_20c952cb08_109 = value_161
                                                            finally:
                                                                _roots.heap.poll()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_109()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_162 = local_t2p_l9161_787a29d988_18
                                value_163 = value_162 + 1.0
                                local_t2p_l9161_787a29d988_18 = value_163
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_164 = _roots.keep(None)
                try:
                    value_166 = local_t2p_l9159_be17f81614_10.get()
                    _roots.operands[-1].append(value_166)
                    if value_166 is None:
                        raise PortableFault(1, None)
                    value_167 = value_166.get()
                    _roots.operands[-1].append(value_167)
                    value_165 = value_167
                except PortableFault as value_168:
                    value_164 = value_168
                    value_165 = None
                value_169 = local_t2p_l9158_5472d421f7_0.get()
                _roots.operands[-1].append(value_169)
                value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                _roots.operands[-1].append(value_170)
                value_171 = _Cell(value_170)
                _roots.operands[-1].append(value_171)
                def value_172(capture0):
                    def invoke(argument1, argument2, argument3, argument4, argument5, argument6, argument7):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_173 = capture0.get()
                        value_174 = _storage._copy_37f69ecb266d05(value_173, True)
                        value_175 = _Cell(value_174)
                        return value_172(value_175)
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511), (state, capture0,))
                value_176 = _roots.keep(value_172(value_171))
                if value_164 is not None:
                    raise value_164
                value_165._cell(6).value = value_176
            with _roots.heap.statement_context:
                value_177 = _roots.keep(None)
                try:
                    value_179 = local_t2p_l9159_be17f81614_10.get()
                    _roots.operands[-1].append(value_179)
                    if value_179 is None:
                        raise PortableFault(1, None)
                    value_180 = value_179.get()
                    _roots.operands[-1].append(value_180)
                    value_178 = value_180
                except PortableFault as value_181:
                    value_177 = value_181
                    value_178 = None
                value_182 = local_t2p_l9158_5472d421f7_0.get()
                _roots.operands[-1].append(value_182)
                value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                _roots.operands[-1].append(value_183)
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                def value_185(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_186 = capture0.get()
                        value_187 = _storage._copy_37f69ecb266d05(value_186, True)
                        value_188 = _Cell(value_187)
                        return value_185(value_188)
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81), (state, capture0,))
                value_189 = _roots.keep(value_185(value_184))
                if value_177 is not None:
                    raise value_177
                value_178._cell(7).value = value_189
            with _roots.heap.statement_context:
                value_190 = _roots.keep(None)
                try:
                    value_192 = local_t2p_l9159_be17f81614_10.get()
                    _roots.operands[-1].append(value_192)
                    if value_192 is None:
                        raise PortableFault(1, None)
                    value_193 = value_192.get()
                    _roots.operands[-1].append(value_193)
                    value_191 = value_193
                except PortableFault as value_194:
                    value_190 = value_194
                    value_191 = None
                value_195 = local_t2p_l9158_5472d421f7_0.get()
                _roots.operands[-1].append(value_195)
                value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                _roots.operands[-1].append(value_196)
                value_197 = _Cell(value_196)
                _roots.operands[-1].append(value_197)
                def value_198(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_199 = capture0.get()
                        value_200 = _storage._copy_37f69ecb266d05(value_199, True)
                        value_201 = _Cell(value_200)
                        return value_198(value_201)
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1), (state, capture0,))
                value_202 = _roots.keep(value_198(value_197))
                if value_190 is not None:
                    raise value_190
                value_191._cell(5).value = value_202
            try:
                value_203 = local_t2p_l9158_5472d421f7_0.get()
                value_204 = _storage._copy_37f69ecb266d05(value_203, False)
                _roots.operands[0].append(value_204)
                return value_204
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7 = False
def fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7(state, local_t2p_l9167_99a3a9db11_0, local_t2p_l9168_e6e9b75ae8_1) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7"
    global _linked_fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7, unit_0c013d66158f, unit_6cb9d543971e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7 = True
    with state._heap.frame(state, (local_t2p_l9167_99a3a9db11_0, local_t2p_l9168_e6e9b75ae8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("EventTarget.prototype")
                _roots.operands[-1].append(value_3)
                value_4 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l9169_207db8dc79_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9167_99a3a9db11_0.get()
                value_7 = "target_" + value_6
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeSlot_8a742e7b3a(state, value_8)
                local_t2p_l9170_a2156f9dcc_9 = value_9
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9171_34df25cc0a_10 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l9171_34df25cc0a_10
                            value_13 = local_t2p_l9169_207db8dc79_4.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            _roots.heap.poll()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l9169_207db8dc79_4.get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l9171_34df25cc0a_10
                                value_23 = _roots.keep(value_22)
                                if math.isnan(value_23):
                                    value_23 = 0
                                elif math.isinf(value_23):
                                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                else:
                                    value_23 = int(value_23)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                if value_24 < 0 or value_24 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_25 = value_21.cells[value_24].get()
                                _roots.operands[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                                value_28 = local_t2p_l9170_a2156f9dcc_9
                                value_29 = value_27 == value_28
                                if value_29:
                                    with _roots.heap.statement_context:
                                        value_30 = state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110.get()
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = local_t2p_l9167_99a3a9db11_0.get()
                                        value_33 = _Cell(value_32)
                                        _roots.operands[-1].append(value_33)
                                        value_34 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_33)
                                        _roots.operands[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _roots.operands[-1].append(value_35)
                                        value_36 = local_t2p_l9169_207db8dc79_4.get()
                                        _roots.operands[-1].append(value_36)
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        _roots.operands[-1].append(value_37)
                                        value_38 = local_t2p_l9171_34df25cc0a_10
                                        value_39 = _roots.keep(value_38)
                                        if math.isnan(value_39):
                                            value_39 = 0
                                        elif math.isinf(value_39):
                                            value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                        else:
                                            value_39 = int(value_39)
                                        value_40 = int(value_39) & ((1 << 64) - 1)
                                        if value_40 < 0 or value_40 >= len(value_37.cells):
                                            raise PortableFault(1, None)
                                        value_41 = value_37.cells[value_40].get()
                                        _roots.operands[-1].append(value_41)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _roots.operands[-1].append(value_42)
                                        value_43 = (value_42._fields[8].get() if value_42._addressed & (1 << 8) else value_42._fields[8])
                                        value_44 = _Cell(value_43)
                                        _roots.operands[-1].append(value_44)
                                        value_45 = local_t2p_l9168_e6e9b75ae8_1.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _roots.operands[-1].append(value_46)
                                        value_47 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_44, value_46)
                                        _roots.operands[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _roots.operands[-1].append(value_48)
                                        value_49 = local_t2p_l9169_207db8dc79_4.get()
                                        _roots.operands[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = local_t2p_l9171_34df25cc0a_10
                                        value_52 = _roots.keep(value_51)
                                        if math.isnan(value_52):
                                            value_52 = 0
                                        elif math.isinf(value_52):
                                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                        else:
                                            value_52 = int(value_52)
                                        value_53 = int(value_52) & ((1 << 64) - 1)
                                        if value_53 < 0 or value_53 >= len(value_50.cells):
                                            raise PortableFault(1, None)
                                        value_54 = value_50.cells[value_53].get()
                                        _roots.operands[-1].append(value_54)
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        _roots.operands[-1].append(value_55)
                                        value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                                        value_57 = _Cell(value_56)
                                        _roots.operands[-1].append(value_57)
                                        value_58 = local_t2p_l9169_207db8dc79_4.get()
                                        _roots.operands[-1].append(value_58)
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        _roots.operands[-1].append(value_59)
                                        value_60 = local_t2p_l9171_34df25cc0a_10
                                        value_61 = _roots.keep(value_60)
                                        if math.isnan(value_61):
                                            value_61 = 0
                                        elif math.isinf(value_61):
                                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                        else:
                                            value_61 = int(value_61)
                                        value_62 = int(value_61) & ((1 << 64) - 1)
                                        if value_62 < 0 or value_62 >= len(value_59.cells):
                                            raise PortableFault(1, None)
                                        value_63 = value_59.cells[value_62].get()
                                        _roots.operands[-1].append(value_63)
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        _roots.operands[-1].append(value_64)
                                        value_65 = (value_64._fields[4].get() if value_64._addressed & (1 << 4) else value_64._fields[4])
                                        value_66 = _Cell(value_65)
                                        _roots.operands[-1].append(value_66)
                                        value_67 = local_t2p_l9169_207db8dc79_4.get()
                                        _roots.operands[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _roots.operands[-1].append(value_68)
                                        value_69 = local_t2p_l9171_34df25cc0a_10
                                        value_70 = _roots.keep(value_69)
                                        if math.isnan(value_70):
                                            value_70 = 0
                                        elif math.isinf(value_70):
                                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                        else:
                                            value_70 = int(value_70)
                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                        if value_71 < 0 or value_71 >= len(value_68.cells):
                                            raise PortableFault(1, None)
                                        value_72 = value_68.cells[value_71].get()
                                        _roots.operands[-1].append(value_72)
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _roots.operands[-1].append(value_73)
                                        value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
                                        value_75 = _Cell(value_74)
                                        _roots.operands[-1].append(value_75)
                                        value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_31, value_35, value_48, value_57, value_66, value_75)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_77 = local_t2p_l9171_34df25cc0a_10
                                value_78 = value_77 + 1.0
                                local_t2p_l9171_34df25cc0a_10 = value_78
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede = False
def fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, local_t2p_l9172_ee85a8db4e_0, local_t2p_l9173_74ced12a2b_1) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede"
    global _linked_fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede, unit_6cb9d543971e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede = True
    with state._heap.frame(state, (local_t2p_l9172_ee85a8db4e_0, local_t2p_l9173_74ced12a2b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = state.global_t2p_rt_event_target_ts_nodePrototype_189_b6f24438f9.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l9172_ee85a8db4e_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9172_ee85a8db4e_0.get()
                value_8 = "NodeEventTarget.prototype." + value_7
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l9173_74ced12a2b_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_9, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(True)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(True)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(True)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_4, value_6, value_13, value_14, value_15, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0 = False
def fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0(state, local_t2p_l9174_10fac6f855_0, local_t2p_l9175_9532f25f03_1, local_t2p_l9176_3731b9050e_2):
    "Generated function: fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0"
    global _linked_fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0 = True
    with state._heap.frame(state, (local_t2p_l9174_10fac6f855_0, local_t2p_l9175_9532f25f03_1, local_t2p_l9176_3731b9050e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9174_10fac6f855_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_12, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l9177_1aee9ccc52_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l9177_1aee9ccc52_17.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                value_21 = value_20 != 6
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = _Cell("t2p: missing Node listener options")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l9176_3731b9050e_2.get()
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l9177_1aee9ccc52_17.get()
                        _roots.operands[-1].append(value_25)
                        if value_25.tag != 6:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("once")
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(True)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(True)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(True)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(True)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_27, value_28, value_31, value_32, value_33, value_34)
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l9177_1aee9ccc52_17.get()
                _roots.operands[-1].append(value_36)
                if value_36.tag != 6:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell("node_style")
                _roots.operands[-1].append(value_39)
                value_40 = fn_t2p_rt_event_target_ts_key_2094____864ce32a31(state, value_39)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(True)
                _roots.operands[-1].append(value_42)
                value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(True)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(True)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(True)
                _roots.operands[-1].append(value_47)
                value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_38, value_41, value_44, value_45, value_46, value_47)
            with _roots.heap.statement_context:
                value_49 = local_t2p_l9174_10fac6f855_0.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell("addEventListener")
                _roots.operands[-1].append(value_52)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_53 = local_t2p_l9175_9532f25f03_1.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(0.0)
                        _roots.operands[-1].append(value_55)
                        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_54, value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = local_t2p_l9175_9532f25f03_1.get()
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(1.0)
                        _roots.operands[-1].append(value_60)
                        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_59, value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l9177_1aee9ccc52_17.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = _roots.keep(_Vector([value_57, value_62, value_65], 3))
                        local_t2p_l9178_258d5d6fcc_66 = _roots.bind(_Cell(value_66))
                    value_68 = _roots.keep(local_t2p_l9178_258d5d6fcc_66)
                    value_69 = _roots.keep(value_68)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e(state, value_51, value_52, value_70)
                _roots.operands[-1].append(value_71)
            try:
                value_72 = local_t2p_l9174_10fac6f855_0.get()
                value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                _roots.operands[0].append(value_73)
                return value_73
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_nodeString_12999__95fd52c5aa = False
def fn_t2p_rt_event_target_ts_nodeString_12999__95fd52c5aa(state, local_t2p_l9179_c95f08c213_0) -> str:
    "Generated function: fn_t2p_rt_event_target_ts_nodeString_12999__95fd52c5aa"
    global _linked_fn_t2p_rt_event_target_ts_nodeString_12999__95fd52c5aa, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_target_ts_nodeString_12999__95fd52c5aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_target_ts_nodeString_12999__95fd52c5aa = True
    with state._heap.frame(state, (local_t2p_l9179_c95f08c213_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStringGlobal_136703____75d2f86fd7(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l9179_c95f08c213_0.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l9180_603ee8bddd_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l9180_603ee8bddd_9)
                    value_12 = _roots.keep(value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_3, value_5, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_15)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6 = False
def fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6(state) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6"
    global _linked_fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6, unit_6a3c49a34b26, unit_6cb9d543971e, unit_706d868a4c67, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_a as unit_706d868a4c67
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_event_target_ts_installed_2066____0c42e6ff7a.get()
                if value_1:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                state.global_t2p_rt_event_target_ts_installed_2066____0c42e6ff7a.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_2 = _Cell("EventTarget")
                _roots.operands[-1].append(value_2)
                value_3 = state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_132_35453bd0c0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_132_35453bd0c0, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_132_35453bd0c0), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_706d868a4c67.fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7(state, value_2, value_4, value_6, value_9)
                _roots.operands[-1].append(value_10)
                state.global_t2p_rt_event_target_ts_targetConstructor_6dbf6bcbc0.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_event_target_ts_targetConstructor_6dbf6bcbc0.value, value_10)
            with _roots.heap.statement_context:
                value_11 = _Cell("NodeEventTarget")
                _roots.operands[-1].append(value_11)
                value_12 = state.global_t2p_rt_event_target_ts_nodePrototype_189_b6f24438f9.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = state.global_t2p_rt_event_target_ts_targetConstructor_6dbf6bcbc0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_134_44be7559ab(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_17()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_134_44be7559ab, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_134_44be7559ab), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_706d868a4c67.fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7(state, value_11, value_13, value_16, value_19)
                _roots.operands[-1].append(value_20)
                state.global_t2p_rt_event_target_ts_nodeConstructor_2_f476aa9656.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_event_target_ts_nodeConstructor_2_f476aa9656.value, value_20)
            with _roots.heap.statement_context:
                value_21 = state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("addEventListener")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("EventTarget.prototype.addEventListener")
                _roots.operands[-1].append(value_24)
                def value_25():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_add_6174____5d6d8119df(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_25()
                    return _Function(fn_t2p_rt_event_target_ts_add_6174____5d6d8119df, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_add_6174____5d6d8119df), (state, ))
                value_26 = _roots.keep(value_25())
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_24, value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(True)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(True)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(True)
                _roots.operands[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_22, value_23, value_29, value_30, value_31, value_32)
            with _roots.heap.statement_context:
                value_34 = state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell("removeEventListener")
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("EventTarget.prototype.removeEventListener")
                _roots.operands[-1].append(value_37)
                def value_38():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_38()
                    return _Function(fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_remove_8828____bd12ffc1fc), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_37, value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(True)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(True)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(True)
                _roots.operands[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_35, value_36, value_42, value_43, value_44, value_45)
            with _roots.heap.statement_context:
                value_47 = state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell("dispatchEvent")
                _roots.operands[-1].append(value_49)
                value_50 = _Cell("EventTarget.prototype.dispatchEvent")
                _roots.operands[-1].append(value_50)
                def value_51():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_dispatch_9304____f8cf7ccc58), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_50, value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(True)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(True)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(True)
                _roots.operands[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_48, value_49, value_55, value_56, value_57, value_58)
            with _roots.heap.statement_context:
                value_60 = _Cell("new")
                _roots.operands[-1].append(value_60)
                def value_61():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_61()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3), (state, ))
                value_62 = _roots.keep(value_61())
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7(state, value_60, value_63)
            with _roots.heap.statement_context:
                value_65 = _Cell("remove")
                _roots.operands[-1].append(value_65)
                def value_66():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_66()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7(state, value_65, value_68)
            with _roots.heap.statement_context:
                value_70 = _Cell("create")
                _roots.operands[-1].append(value_70)
                def value_71():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_71()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e), (state, ))
                value_72 = _roots.keep(value_71())
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7(state, value_70, value_73)
            with _roots.heap.statement_context:
                value_75 = _Cell("hybrid")
                _roots.operands[-1].append(value_75)
                def value_76():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_76()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c), (state, ))
                value_77 = _roots.keep(value_76())
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = fn_t2p_rt_event_target_ts_slotMethod_11976__6992c4e0b7(state, value_75, value_78)
            with _roots.heap.statement_context:
                value_80 = _Cell("on")
                _roots.operands[-1].append(value_80)
                def value_81():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_150_ff64074910(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_81()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_150_ff64074910, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_150_ff64074910), (state, ))
                value_82 = _roots.keep(value_81())
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_80, value_83)
            with _roots.heap.statement_context:
                value_85 = _Cell("addListener")
                _roots.operands[-1].append(value_85)
                def value_86():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_151_4fba098c1b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_86()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_151_4fba098c1b, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_151_4fba098c1b), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_85, value_88)
            with _roots.heap.statement_context:
                value_90 = _Cell("once")
                _roots.operands[-1].append(value_90)
                def value_91():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_152_40e7713efb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_91()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_152_40e7713efb, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_152_40e7713efb), (state, ))
                value_92 = _roots.keep(value_91())
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_90, value_93)
            with _roots.heap.statement_context:
                value_95 = _Cell("off")
                _roots.operands[-1].append(value_95)
                def value_96():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_96()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d), (state, ))
                value_97 = _roots.keep(value_96())
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_95, value_98)
            with _roots.heap.statement_context:
                value_100 = _Cell("removeListener")
                _roots.operands[-1].append(value_100)
                def value_101():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_101()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e), (state, ))
                value_102 = _roots.keep(value_101())
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_100, value_103)
            with _roots.heap.statement_context:
                value_105 = _Cell("eventNames")
                _roots.operands[-1].append(value_105)
                def value_106():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_106()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b), (state, ))
                value_107 = _roots.keep(value_106())
                value_108 = _Cell(value_107)
                _roots.operands[-1].append(value_108)
                value_109 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_105, value_108)
            with _roots.heap.statement_context:
                value_110 = _Cell("listenerCount")
                _roots.operands[-1].append(value_110)
                def value_111():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_111()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496), (state, ))
                value_112 = _roots.keep(value_111())
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_110, value_113)
            with _roots.heap.statement_context:
                value_115 = _Cell("removeAllListeners")
                _roots.operands[-1].append(value_115)
                def value_116():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_116()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659), (state, ))
                value_117 = _roots.keep(value_116())
                value_118 = _Cell(value_117)
                _roots.operands[-1].append(value_118)
                value_119 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_115, value_118)
            with _roots.heap.statement_context:
                value_120 = _Cell("emit")
                _roots.operands[-1].append(value_120)
                def value_121():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_121()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94), (state, ))
                value_122 = _roots.keep(value_121())
                value_123 = _Cell(value_122)
                _roots.operands[-1].append(value_123)
                value_124 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_120, value_123)
            with _roots.heap.statement_context:
                value_125 = _Cell("getMaxListeners")
                _roots.operands[-1].append(value_125)
                def value_126():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_166_2461de549c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_126()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_166_2461de549c, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_166_2461de549c), (state, ))
                value_127 = _roots.keep(value_126())
                value_128 = _Cell(value_127)
                _roots.operands[-1].append(value_128)
                value_129 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_125, value_128)
            with _roots.heap.statement_context:
                value_130 = _Cell("setMaxListeners")
                _roots.operands[-1].append(value_130)
                def value_131():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_131()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70), (state, ))
                value_132 = _roots.keep(value_131())
                value_133 = _Cell(value_132)
                _roots.operands[-1].append(value_133)
                value_134 = fn_t2p_rt_event_target_ts_nodeMethod_12338__a0c0b26ede(state, value_130, value_133)
            with _roots.heap.statement_context:
                value_135 = state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110.get()
                _roots.operands[-1].append(value_135)
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                value_137 = _Cell("EventTarget.prototype")
                _roots.operands[-1].append(value_137)
                value_138 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_136, value_137)
            with _roots.heap.statement_context:
                value_139 = state.global_t2p_rt_event_target_ts_nodePrototype_189_b6f24438f9.get()
                _roots.operands[-1].append(value_139)
                value_140 = _Cell(value_139)
                _roots.operands[-1].append(value_140)
                value_141 = _Cell("NodeEventTarget.prototype")
                _roots.operands[-1].append(value_141)
                value_142 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_140, value_141)
            with _roots.heap.statement_context:
                def value_143():
                    def invoke(argument0):
                        return fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943(state, _Cell(argument0))
                    def clone():
                        return value_143()
                    return _Function(fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943, invoke, clone, state._function_code(fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943), (state, ))
                value_144 = _roots.keep(value_143())
                value_145 = _Cell(value_144)
                _roots.operands[-1].append(value_145)
                value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c(state, value_145)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_jsEventTargetClas_686e83b25f(state):
    "Generated function: fn_t2p_rt_event_target_ts_jsEventTargetClas_686e83b25f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6(state)
            try:
                value_2 = state.global_t2p_rt_event_target_ts_targetConstructor_6dbf6bcbc0.get()
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_jsNodeEventTarget_98fe74360f(state):
    "Generated function: fn_t2p_rt_event_target_ts_jsNodeEventTarget_98fe74360f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6(state)
            try:
                value_2 = state.global_t2p_rt_event_target_ts_nodeConstructor_2_f476aa9656.get()
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_jsEventTargetStat_e2e1d0944f(state, local_t2p_l9181_b306dc2b9e_0):
    "Generated function: fn_t2p_rt_event_target_ts_jsEventTargetStat_e2e1d0944f"
    with state._heap.frame(state, (local_t2p_l9181_b306dc2b9e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9181_b306dc2b9e_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_jsEventTargetInit_1fe0670abc(state, local_t2p_l9182_6ac18b5e81_0):
    "Generated function: fn_t2p_rt_event_target_ts_jsEventTargetInit_1fe0670abc"
    with state._heap.frame(state, (local_t2p_l9182_6ac18b5e81_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_event_target_ts_install_13111____ea1facf6d6(state)
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9182_6ac18b5e81_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_jsEventTargetRegi_f673827218 = False
def fn_t2p_rt_event_target_ts_jsEventTargetRegi_f673827218(state, local_t2p_l9183_034b56cb10_0):
    "Generated function: fn_t2p_rt_event_target_ts_jsEventTargetRegi_f673827218"
    global _linked_fn_t2p_rt_event_target_ts_jsEventTargetRegi_f673827218, unit_73e301235121
    if not _linked_fn_t2p_rt_event_target_ts_jsEventTargetRegi_f673827218:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_event_target_ts_jsEventTargetRegi_f673827218 = True
    with state._heap.frame(state, (local_t2p_l9183_034b56cb10_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9183_034b56cb10_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = state.global_t2p_rt_event_target_ts_targets_1623____58b6f1771f.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = local_t2p_l9183_034b56cb10_0.get()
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
                    with _roots.heap.statement_context:
                        value_10 = state.global_t2p_rt_event_target_ts_targets_1623____58b6f1771f.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l9183_034b56cb10_0.get()
                        _roots.operands[-1].append(value_11)
                        if value_11.tag != 6:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _roots.operands[-1].append(value_12)
                        value_13 = state.global_t2p_rt_event_target_ts_emptyTarget_1685__33e6aea2a9.get()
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
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = _Cell("t2p: EventTarget private state needs a registered source identity")
                _roots.operands[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_17)
                _roots.operands[-1].append(value_18)
            try:
                value_19 = state.global_t2p_rt_event_target_ts_emptyTarget_1685__33e6aea2a9.get()
                _roots.operands[0].append(value_19)
                return value_19
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_static_fn_871_ede40b504f(state, local_t2p_l9184_f8535c583c_0, local_t2p_l9185_f5cfd502d5_1, local_t2p_l9186_bd497721e4_2, local_t2p_l9187_2e80a738d8_3, local_t2p_l9188_1d1f635cc5_4, local_t2p_l9189_1005c18876_5):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_871_ede40b504f"
    with state._heap.frame(state, (local_t2p_l9184_f8535c583c_0, local_t2p_l9185_f5cfd502d5_1, local_t2p_l9186_bd497721e4_2, local_t2p_l9187_2e80a738d8_3, local_t2p_l9188_1d1f635cc5_4, local_t2p_l9189_1005c18876_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9184_f8535c583c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("removeEventListener")
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l9185_f5cfd502d5_1.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        value_13 = _Cell(value_12)
                        value_14 = local_t2p_l9186_bd497721e4_2.get()
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        value_16 = _Cell(value_15)
                        value_17 = local_t2p_l9187_2e80a738d8_3.get()
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_13, value_16, value_19], 3)
                        local_t2p_l9190_a8baf958f8_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l9190_a8baf958f8_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e(state, value_9, value_10, value_24)
                _roots.operands[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511(state, local_t2p_l9191_7aa0eb56ba_0, local_t2p_l9192_5592ff62eb_1, local_t2p_l9193_338653da41_2, local_t2p_l9194_a1d8237233_3, local_t2p_l9195_6eee73c39e_4, local_t2p_l9196_823b990e43_5, local_t2p_l9197_3b2d3811ec_6, local_t2p_l9198_8b44da5866_7) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511, unit_232313f05355, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_114_5c78af9511 = True
    with state._heap.frame(state, (local_t2p_l9191_7aa0eb56ba_0, local_t2p_l9192_5592ff62eb_1, local_t2p_l9193_338653da41_2, local_t2p_l9194_a1d8237233_3, local_t2p_l9195_6eee73c39e_4, local_t2p_l9196_823b990e43_5, local_t2p_l9197_3b2d3811ec_6, local_t2p_l9198_8b44da5866_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l9191_7aa0eb56ba_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("new")
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l9192_5592ff62eb_1.get()
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l9193_338653da41_2.get()
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l9194_a1d8237233_3.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l9195_6eee73c39e_4.get()
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l9196_823b990e43_5.get()
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l9197_3b2d3811ec_6.get()
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = local_t2p_l9198_8b44da5866_7.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _roots.keep(_Vector([value_16, value_20, value_23, value_27, value_31, value_35, value_38], 7))
                        local_t2p_l9199_758a1a35df_39 = _roots.bind(_Cell(value_39))
                    value_41 = _roots.keep(local_t2p_l9199_758a1a35df_39)
                    value_42 = _roots.keep(value_41)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b(state, value_11, value_12, value_43)
                _roots.operands[-1].append(value_44)
            with _roots.heap.statement_context:
                value_45 = local_t2p_l9191_7aa0eb56ba_0.get()
                _roots.operands[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_47)
                _roots.operands[-1].append(value_48)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81(state, local_t2p_l9200_b5b741cffa_0, local_t2p_l9201_9191cd3c51_1, local_t2p_l9202_e4241bcdf9_2, local_t2p_l9203_4d4bd5fe7e_3, local_t2p_l9204_396033fbe9_4) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81, unit_232313f05355, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_116_534b1f8b81 = True
    with state._heap.frame(state, (local_t2p_l9200_b5b741cffa_0, local_t2p_l9201_9191cd3c51_1, local_t2p_l9202_e4241bcdf9_2, local_t2p_l9203_4d4bd5fe7e_3, local_t2p_l9204_396033fbe9_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9200_b5b741cffa_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("remove")
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l9201_9191cd3c51_1.get()
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l9202_e4241bcdf9_2.get()
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l9203_4d4bd5fe7e_3.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l9204_396033fbe9_4.get()
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_13, value_17, value_20, value_24], 4))
                        local_t2p_l9205_dd642022c7_25 = _roots.bind(_Cell(value_25))
                    value_27 = _roots.keep(local_t2p_l9205_dd642022c7_25)
                    value_28 = _roots.keep(value_27)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b(state, value_8, value_9, value_29)
                _roots.operands[-1].append(value_30)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1(state, local_t2p_l9206_e58c0e8821_0, local_t2p_l9207_9220ef5ca9_1, local_t2p_l9208_bb8347f911_2):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1, unit_a3f5c78ce292, unit_ea26b4595e7f
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_4 as unit_ea26b4595e7f
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_118_ef9e4821c1 = True
    with state._heap.frame(state, (local_t2p_l9206_e58c0e8821_0, local_t2p_l9207_9220ef5ca9_1, local_t2p_l9208_bb8347f911_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9206_e58c0e8821_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("create")
                _roots.operands[-1].append(value_7)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l9207_9220ef5ca9_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l9208_bb8347f911_2.get()
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_10, value_14], 2))
                        local_t2p_l9209_513bce0959_15 = _roots.bind(_Cell(value_15))
                    value_17 = _roots.keep(local_t2p_l9209_513bce0959_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b(state, value_6, value_7, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_jsEventDispatchSt_eca679b9e3(state, value_21)
                _roots.operands[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_static_fn_132_35453bd0c0(state, local_t2p_l9210_d2aefce047_0, local_t2p_l9211_728e3372b1_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_132_35453bd0c0"
    with state._heap.frame(state, (local_t2p_l9210_d2aefce047_0, local_t2p_l9211_728e3372b1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9210_d2aefce047_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_static_fn_134_44be7559ab(state, local_t2p_l9212_7c605aa9b3_0, local_t2p_l9213_9ce6fabd6a_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_134_44be7559ab"
    with state._heap.frame(state, (local_t2p_l9212_7c605aa9b3_0, local_t2p_l9213_9ce6fabd6a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9212_7c605aa9b3_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1(state, value_5)
                _roots.operands[-1].append(value_6)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9212_7c605aa9b3_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_event_target_ts_initialize_10397__192d55f8f1(state, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3(state, local_t2p_l9214_434e83b2c8_0, local_t2p_l9215_558c680b41_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_139_aabc7843e3 = True
    with state._heap.frame(state, (local_t2p_l9214_434e83b2c8_0, local_t2p_l9215_558c680b41_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9214_434e83b2c8_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("max")
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_8)
                value_10 = value_9 > 0.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l9215_558c680b41_1.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(0.0)
                    _roots.operands[-1].append(value_14)
                    value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_16)
                    value_18 = local_t2p_l9214_434e83b2c8_0.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell("max")
                    _roots.operands[-1].append(value_21)
                    value_22 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_20, value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_23)
                    value_25 = value_17 > value_24
                    value_11 = value_25
                value_26 = value_11
                if value_11:
                    value_27 = local_t2p_l9214_434e83b2c8_0.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell("warned")
                    _roots.operands[-1].append(value_30)
                    value_31 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_29, value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_32)
                    value_34 = _roots.keep(not (value_33))
                    value_26 = value_34
                if value_26:
                    with _roots.heap.statement_context:
                        value_35 = local_t2p_l9214_434e83b2c8_0.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("warned")
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(True)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = fn_t2p_rt_event_target_ts_put_2272____66b3be9d73(state, value_37, value_38, value_41)
                    with _roots.heap.statement_context:
                        value_43 = local_t2p_l9214_434e83b2c8_0.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_45)
                        _roots.operands[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = (value_47._fields[9].get() if value_47._addressed & (1 << 9) else value_47._fields[9])
                        _roots.operands[-1].append(value_48)
                        value_49 = local_t2p_l9215_558c680b41_1.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(1.0)
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_50, value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_53)
                        value_55 = local_t2p_l9215_558c680b41_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(0.0)
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_56, value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_59)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_61 = value_48.invoke(value_54, value_60)
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba(state, local_t2p_l9216_9ccb021fbf_0, local_t2p_l9217_16caf90fe6_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_142_e2eaa55bba = True
    with state._heap.frame(state, (local_t2p_l9216_9ccb021fbf_0, local_t2p_l9217_16caf90fe6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e(state, local_t2p_l9218_89beddb69b_0, local_t2p_l9219_030521e77e_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e, unit_232313f05355, unit_706d868a4c67, unit_73e301235121, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_a as unit_706d868a4c67
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_143_586877893e = True
    with state._heap.frame(state, (local_t2p_l9218_89beddb69b_0, local_t2p_l9219_030521e77e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l9220_635e064023_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9220_635e064023_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 != 6
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("t2p: missing event detail storage")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l9220_635e064023_11.get()
                _roots.operands[-1].append(value_18)
                if value_18.tag != 6:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell("detail")
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l9219_030521e77e_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(0.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_20, value_21, value_26, value_27, value_28, value_29)
            with _roots.heap.statement_context:
                value_31 = unit_706d868a4c67.fn_t2p_rt_event_values_ts_jsCustomEventClas_49fae9fdb8(state)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l9219_030521e77e_1.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(1.0)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_34, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = local_t2p_l9220_635e064023_11.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_37, value_40], 2))
                        local_t2p_l9221_0fc4bb2dcc_41 = _roots.bind(_Cell(value_41))
                    value_43 = _roots.keep(local_t2p_l9221_0fc4bb2dcc_41)
                    value_44 = _roots.keep(value_43)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_32, value_45)
                _roots.operands[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c(state, local_t2p_l9222_6164ecb3ef_0, local_t2p_l9223_add4e3c8c9_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c, unit_7daeed7bac6d, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_cd8d29bd7b3f, unit_ea26b4595e7f
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_4 as unit_7daeed7bac6d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_f as unit_cd8d29bd7b3f
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_4 as unit_ea26b4595e7f
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_146_433bb6178c = True
    with state._heap.frame(state, (local_t2p_l9222_6164ecb3ef_0, local_t2p_l9223_add4e3c8c9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9223_add4e3c8c9_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(2.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l9224_d414c61294_6 = _roots.bind(_Cell(value_6))
            try:
                value_8 = local_t2p_l9224_d414c61294_6.get()
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, None)
                value_10 = value_9 != 0
                local_t2p_l9225_37ca09db07_10 = value_10
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_12 = local_t2p_l9222_6164ecb3ef_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l9226_552d994331_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9226_552d994331_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l9223_add4e3c8c9_1.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(1.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l9223_add4e3c8c9_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(0.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l9225_37ca09db07_10
                if value_29:
                    value_31 = local_t2p_l9224_d414c61294_6.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_jsEventDispatchSt_eca679b9e3(state, value_33)
                    _roots.operands[-1].append(value_34)
                    value_30 = value_34
                else:
                    value_35 = unit_7daeed7bac6d.fn_t2p_rt_node_events_ts_jsNodeEmptyEvent_2_7cc39c4415(state)
                    _roots.operands[-1].append(value_35)
                    value_30 = value_35
                value_36 = _Cell(value_30)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l9225_37ca09db07_10
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_cd8d29bd7b3f.fn_t2p_rt_node_events_ts_jsNodeHybridDispat_5ad85ac70d(state, value_18, value_23, value_28, value_36, value_38)
                local_t2p_l9227_a8dac0cd49_39 = value_39
            with _roots.heap.statement_context:
                value_41 = local_t2p_l9227_a8dac0cd49_39
                if value_41:
                    value_43 = _Cell(True)
                    _roots.operands[-1].append(value_43)
                    value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_43)
                    _roots.operands[-1].append(value_44)
                    value_42 = value_44
                else:
                    value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_45)
                    value_42 = value_45
                _roots.operands[0].append(value_42)
                return value_42
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_static_fn_150_ff64074910(state, local_t2p_l9228_149bbefd0a_0, local_t2p_l9229_de2a61dc92_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_150_ff64074910"
    with state._heap.frame(state, (local_t2p_l9228_149bbefd0a_0, local_t2p_l9229_de2a61dc92_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9228_149bbefd0a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9229_de2a61dc92_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0(state, value_5, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_static_fn_151_4fba098c1b(state, local_t2p_l9230_27eb8822a8_0, local_t2p_l9231_81517b706f_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_151_4fba098c1b"
    with state._heap.frame(state, (local_t2p_l9230_27eb8822a8_0, local_t2p_l9231_81517b706f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9230_27eb8822a8_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9231_81517b706f_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0(state, value_5, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_static_fn_152_40e7713efb(state, local_t2p_l9232_6562acc677_0, local_t2p_l9233_8b3f6a0b9a_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_152_40e7713efb"
    with state._heap.frame(state, (local_t2p_l9232_6562acc677_0, local_t2p_l9233_8b3f6a0b9a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9232_6562acc677_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9233_8b3f6a0b9a_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_event_target_ts_nodeAdd_12498____a82e7693d0(state, value_5, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d(state, local_t2p_l9234_e4a12f1257_0, local_t2p_l9235_36e0e83286_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_153_166732ec9d = True
    with state._heap.frame(state, (local_t2p_l9234_e4a12f1257_0, local_t2p_l9235_36e0e83286_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9234_e4a12f1257_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9234_e4a12f1257_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("removeEventListener")
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l9235_36e0e83286_1.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(0.0)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l9235_36e0e83286_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(1.0)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l9235_36e0e83286_1.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(2.0)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_16, value_21, value_26], 3))
                        local_t2p_l9236_ba7b8f3c57_27 = _roots.bind(_Cell(value_27))
                    value_29 = _roots.keep(local_t2p_l9236_ba7b8f3c57_27)
                    value_30 = _roots.keep(value_29)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e(state, value_10, value_11, value_31)
                _roots.operands[-1].append(value_32)
            try:
                value_33 = local_t2p_l9234_e4a12f1257_0.get()
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e(state, local_t2p_l9237_de426cfa2a_0, local_t2p_l9238_c84f76c681_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_154_caf988759e = True
    with state._heap.frame(state, (local_t2p_l9237_de426cfa2a_0, local_t2p_l9238_c84f76c681_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9237_de426cfa2a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9237_de426cfa2a_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("removeEventListener")
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l9238_c84f76c681_1.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(0.0)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l9238_c84f76c681_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(1.0)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l9238_c84f76c681_1.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(2.0)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_16, value_21, value_26], 3))
                        local_t2p_l9239_0d8b30be85_27 = _roots.bind(_Cell(value_27))
                    value_29 = _roots.keep(local_t2p_l9239_0d8b30be85_27)
                    value_30 = _roots.keep(value_29)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e(state, value_10, value_11, value_31)
                _roots.operands[-1].append(value_32)
            try:
                value_33 = local_t2p_l9237_de426cfa2a_0.get()
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b(state, local_t2p_l9240_c475f27ae3_0, local_t2p_l9241_8c8ea00829_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b, unit_54533631612d, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_156_1e5abc9d9b = True
    with state._heap.frame(state, (local_t2p_l9240_c475f27ae3_0, local_t2p_l9241_8c8ea00829_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9240_c475f27ae3_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9240_c475f27ae3_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_54533631612d.fn_t2p_rt_node_events_ts_jsNodeEventNames_9_c87bb30406(state, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l9242_00d4986395_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l9243_f998fa8cb6_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l9243_f998fa8cb6_15)
                    value_18 = _roots.keep(value_17)
                local_t2p_l9244_15571a8d21_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9245_4820503085_19 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l9245_4820503085_19
                            value_22 = local_t2p_l9242_00d4986395_13.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            _roots.heap.poll()
                        if not value_28:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l9244_15571a8d21_18.get()
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = local_t2p_l9242_00d4986395_13.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l9245_4820503085_19
                                value_34 = _roots.keep(value_33)
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_37)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_41 = local_t2p_l9245_4820503085_19
                                value_42 = value_41 + 1.0
                                local_t2p_l9245_4820503085_19 = value_42
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_43 = local_t2p_l9244_15571a8d21_18.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_44)
                _roots.operands[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496(state, local_t2p_l9246_c490624ae1_0, local_t2p_l9247_62688ede0f_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496, unit_232313f05355, unit_978244ecfe9e, unit_98e4eb1ed938
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_159_4e60a13496 = True
    with state._heap.frame(state, (local_t2p_l9246_c490624ae1_0, local_t2p_l9247_62688ede0f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9246_c490624ae1_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9247_62688ede0f_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_event_target_ts_nodeString_12999__95fd52c5aa(state, value_12)
                local_t2p_l9248_69edc1768f_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l9246_c490624ae1_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l9248_69edc1768f_13
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_jsNodeListenerCoun_94582a8a1b(state, value_19, value_21)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659(state, local_t2p_l9249_2e4b543177_0, local_t2p_l9250_21b8173bb1_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659, unit_07e12fdfb670, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_0 as unit_07e12fdfb670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_160_5670513659 = True
    with state._heap.frame(state, (local_t2p_l9249_2e4b543177_0, local_t2p_l9250_21b8173bb1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9249_2e4b543177_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9250_21b8173bb1_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l9251_8ab93f8b6b_11 = _roots.bind(_Cell(value_11))
            try:
                value_13 = local_t2p_l9251_8ab93f8b6b_11.get()
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, None)
                value_15 = value_14 == 0
                local_t2p_l9252_a4bec8a81a_15 = value_15
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9252_a4bec8a81a_15
                if value_17:
                    value_18 = ""
                else:
                    value_19 = local_t2p_l9251_8ab93f8b6b_11.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = fn_t2p_rt_event_target_ts_nodeString_12999__95fd52c5aa(state, value_21)
                    value_18 = value_22
                local_t2p_l9253_53ea4adc9d_22 = value_18
            with _roots.heap.statement_context:
                value_24 = local_t2p_l9249_2e4b543177_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = fn_t2p_rt_event_target_ts_state_3425____80029bbcf3(state, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l9253_53ea4adc9d_22
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l9252_a4bec8a81a_15
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_07e12fdfb670.fn_t2p_rt_node_events_ts_jsNodeRemoveAll_13_fcc1cdb539(state, value_28, value_30, value_32)
            try:
                value_34 = local_t2p_l9249_2e4b543177_0.get()
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94(state, local_t2p_l9254_db552aa86e_0, local_t2p_l9255_d19cb32dcb_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_163_5c6774ef94 = True
    with state._heap.frame(state, (local_t2p_l9254_db552aa86e_0, local_t2p_l9255_d19cb32dcb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9254_db552aa86e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9255_d19cb32dcb_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l9256_0ddecab6c3_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9256_0ddecab6c3_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 != 4
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("type")
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("of type string")
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l9256_0ddecab6c3_11.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f(state, value_16, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l9254_db552aa86e_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("listenerCount")
                _roots.operands[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = local_t2p_l9256_0ddecab6c3_11.get()
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        value_28 = _Cell(value_27)
                        value_29 = _Vector([value_28], 1)
                        local_t2p_l9257_c25cbeb774_29 = _roots.bind(_Cell(value_29))
                    finally:
                        _roots.heap.poll()
                    value_31 = _roots.keep(local_t2p_l9257_c25cbeb774_29)
                    value_32 = _roots.keep(value_31)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = fn_t2p_rt_event_target_ts_invoke_4099____8529148a7e(state, value_24, value_25, value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_35)
                value_37 = value_36 > 0.0
                local_t2p_l9258_07f97926cd_37 = value_37
            with _roots.heap.statement_context:
                value_39 = local_t2p_l9254_db552aa86e_0.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell("hybrid")
                _roots.operands[-1].append(value_42)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_43 = local_t2p_l9255_d19cb32dcb_1.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(1.0)
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_44, value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = local_t2p_l9256_0ddecab6c3_11.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _roots.keep(_Vector([value_47, value_50], 2))
                        local_t2p_l9259_cdd9668ec1_51 = _roots.bind(_Cell(value_51))
                    value_53 = _roots.keep(local_t2p_l9259_cdd9668ec1_51)
                    value_54 = _roots.keep(value_53)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = fn_t2p_rt_event_target_ts_invokeSlot_4328___fb71a7686b(state, value_41, value_42, value_55)
                _roots.operands[-1].append(value_56)
            with _roots.heap.statement_context:
                value_57 = local_t2p_l9258_07f97926cd_37
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_58)
                _roots.operands[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_static_fn_166_2461de549c(state, local_t2p_l9260_b74d482064_0, local_t2p_l9261_8dbaca5ac0_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_166_2461de549c"
    with state._heap.frame(state, (local_t2p_l9260_b74d482064_0, local_t2p_l9261_8dbaca5ac0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9260_b74d482064_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9260_b74d482064_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("max")
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_event_target_ts_field_2177____1002ed9774(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70(state, local_t2p_l9262_2cdfd52cb4_0, local_t2p_l9263_280e652946_1):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_167_ef29607d70 = True
    with state._heap.frame(state, (local_t2p_l9262_2cdfd52cb4_0, local_t2p_l9263_280e652946_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9262_2cdfd52cb4_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_event_target_ts_brand_2610____ac8e3b14c5(state, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9263_280e652946_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l9264_63a9babdc8_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9264_63a9babdc8_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 == 0
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell(10.0)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_16)
                        _roots.operands[-1].append(value_17)
                        local_t2p_l9264_63a9babdc8_11.value = _storage._store_37f69ecb266d05(local_t2p_l9264_63a9babdc8_11.value, value_17)
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l9264_63a9babdc8_11.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 != 3
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("setMaxListeners")
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell("of type number")
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l9264_63a9babdc8_11.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = fn_t2p_rt_event_target_ts_invalid_2385____ceb612662f(state, value_21, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l9264_63a9babdc8_11.get()
                _roots.operands[-1].append(value_27)
                if value_27.tag != 3:
                    raise PortableFault(1, None)
                value_28 = value_27._read(0)
                value_29 = value_28 < 0.0
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l9264_63a9babdc8_11.get()
                    _roots.operands[-1].append(value_31)
                    if value_31.tag != 3:
                        raise PortableFault(1, None)
                    value_32 = value_31._read(0)
                    value_33 = local_t2p_l9264_63a9babdc8_11.get()
                    _roots.operands[-1].append(value_33)
                    if value_33.tag != 3:
                        raise PortableFault(1, None)
                    value_34 = value_33._read(0)
                    value_35 = value_32 != value_34
                    value_30 = value_35
                if value_30:
                    with _roots.heap.statement_context:
                        value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_38)
                        value_39 = local_t2p_l9264_63a9babdc8_11.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_41)
                        value_43 = "The value of \"setMaxListeners\" is out of range. It must be >= 0 && <= Infinity. Received " + value_42
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_37, value_38, value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_46)
                        _roots.operands[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = local_t2p_l9262_2cdfd52cb4_0.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell("max")
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l9264_63a9babdc8_11.get()
                _roots.operands[-1].append(value_52)
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = fn_t2p_rt_event_target_ts_put_2272____66b3be9d73(state, value_50, value_51, value_54)
            with _roots.heap.statement_context:
                value_56 = local_t2p_l9262_2cdfd52cb4_0.get()
                _roots.operands[-1].append(value_56)
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("warned")
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(False)
                _roots.operands[-1].append(value_60)
                value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = fn_t2p_rt_event_target_ts_put_2272____66b3be9d73(state, value_58, value_59, value_62)
            with _roots.heap.statement_context:
                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943 = False
def fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943(state, local_t2p_l9265_c30c44e72f_0) -> None:
    "Generated function: fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943"
    global _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943, unit_73e301235121, unit_e17f2f9c3af6
    if not _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        _linked_fn_t2p_rt_event_target_ts_t2p_static_fn_173_aa466a9943 = True
    with state._heap.frame(state, (local_t2p_l9265_c30c44e72f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeTicksPending__10d6d9acdd(state)
                if value_2:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("t2p: EventTarget pending nextTick work needs the Node session owner")
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                        _roots.operands[-1].append(value_4)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_targets_1623___in_bfa1f01574(state):
    "Generated function: fn_t2p_rt_event_target_ts_targets_1623___in_bfa1f01574"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _roots.keep(_WeakMap(state._heap))
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_emptyTarget_1685__3df38adfd5 = False
def fn_t2p_rt_event_target_ts_emptyTarget_1685__3df38adfd5(state):
    "Generated function: fn_t2p_rt_event_target_ts_emptyTarget_1685__3df38adfd5"
    global _linked_fn_t2p_rt_event_target_ts_emptyTarget_1685__3df38adfd5, unit_5b21311afb88, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_event_target_ts_emptyTarget_1685__3df38adfd5:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_event_target_ts_emptyTarget_1685__3df38adfd5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_jsNodeTarget_8722__77f6847b2e(state, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_emptyOptions_1733_bd0a4106c2 = False
def fn_t2p_rt_event_target_ts_emptyOptions_1733_bd0a4106c2(state):
    "Generated function: fn_t2p_rt_event_target_ts_emptyOptions_1733_bd0a4106c2"
    global _linked_fn_t2p_rt_event_target_ts_emptyOptions_1733_bd0a4106c2, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_emptyOptions_1733_bd0a4106c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_emptyOptions_1733_bd0a4106c2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_2, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_targetPrototype_1_2cf899ada3 = False
def fn_t2p_rt_event_target_ts_targetPrototype_1_2cf899ada3(state):
    "Generated function: fn_t2p_rt_event_target_ts_targetPrototype_1_2cf899ada3"
    global _linked_fn_t2p_rt_event_target_ts_targetPrototype_1_2cf899ada3, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_targetPrototype_1_2cf899ada3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_targetPrototype_1_2cf899ada3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_nodePrototype_189_2427fa2e76 = False
def fn_t2p_rt_event_target_ts_nodePrototype_189_2427fa2e76(state):
    "Generated function: fn_t2p_rt_event_target_ts_nodePrototype_189_2427fa2e76"
    global _linked_fn_t2p_rt_event_target_ts_nodePrototype_189_2427fa2e76, unit_232313f05355, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_target_ts_nodePrototype_189_2427fa2e76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_target_ts_nodePrototype_189_2427fa2e76 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_targetConstructor_327342cd20 = False
def fn_t2p_rt_event_target_ts_targetConstructor_327342cd20(state):
    "Generated function: fn_t2p_rt_event_target_ts_targetConstructor_327342cd20"
    global _linked_fn_t2p_rt_event_target_ts_targetConstructor_327342cd20, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_event_target_ts_targetConstructor_327342cd20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_event_target_ts_targetConstructor_327342cd20 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_target_ts_nodeConstructor_2_094dc8b620 = False
def fn_t2p_rt_event_target_ts_nodeConstructor_2_094dc8b620(state):
    "Generated function: fn_t2p_rt_event_target_ts_nodeConstructor_2_094dc8b620"
    global _linked_fn_t2p_rt_event_target_ts_nodeConstructor_2_094dc8b620, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_event_target_ts_nodeConstructor_2_094dc8b620:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_event_target_ts_nodeConstructor_2_094dc8b620 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_installed_2066____68776216a5(state) -> bool:
    "Generated function: fn_t2p_rt_event_target_ts_installed_2066____68776216a5"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_event_target_ts_t2p_u7432705f7274_2d05b54b8f(state):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_u7432705f7274_2d05b54b8f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_targets_1623___in_bfa1f01574(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_u7432705f7274_00f568c6df(state):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_u7432705f7274_00f568c6df"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_emptyTarget_1685__3df38adfd5(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_u7432705f7274_929c646166(state):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_u7432705f7274_929c646166"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_emptyOptions_1733_bd0a4106c2(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_u7432705f7274_78d8d89f7f(state):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_u7432705f7274_78d8d89f7f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_targetPrototype_1_2cf899ada3(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_u7432705f7274_45b1f682fc(state):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_u7432705f7274_45b1f682fc"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_nodePrototype_189_2427fa2e76(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_u7432705f7274_48479d5bc2(state):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_u7432705f7274_48479d5bc2"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_targetConstructor_327342cd20(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_u7432705f7274_aca1205ceb(state):
    "Generated function: fn_t2p_rt_event_target_ts_t2p_u7432705f7274_aca1205ceb"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_nodeConstructor_2_094dc8b620(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_target_ts_t2p_u7432705f7274_ee1f6aca10(state) -> bool:
    "Generated function: fn_t2p_rt_event_target_ts_t2p_u7432705f7274_ee1f6aca10"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_target_ts_installed_2066____68776216a5(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
