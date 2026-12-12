# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a = False
def fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a(state, local_t2p_l9550_0de48d373d_0, local_t2p_l9551_8350928ae4_1):
    "Generated function: fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a"
    global _linked_fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a = True
    with state._heap.frame(state, (local_t2p_l9550_0de48d373d_0, local_t2p_l9551_8350928ae4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l9550_0de48d373d_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9551_8350928ae4_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, value_4, value_6, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854 = False
def fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854(state, local_t2p_l9598_5a532278e5_0):
    "Generated function: fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854"
    global _linked_fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854, unit_232313f05355, unit_486070e8a68f, unit_73e301235121, unit_a0fc78906119, unit_a298ed1acb5f, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_c as unit_a0fc78906119
        from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854 = True
    with state._heap.frame(state, (local_t2p_l9598_5a532278e5_0,)) as _roots:
        try:
            try:
                local_t2p_l9599_799eee246b_1 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l9600_1cfa07d651_2 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9598_5a532278e5_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 6
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l9598_5a532278e5_0.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                    _roots.operands[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _roots.operands[-1].append(value_10)
                    value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                    value_12 = _roots.keep(not (value_11))
                    value_7 = value_12
                if value_7:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l9601_b807146459_12 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_14 = local_t2p_l9601_b807146459_12
                                    value_15 = local_t2p_l9598_5a532278e5_0.get()
                                    if value_15.tag != 6:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(0)
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = len(value_19.cells)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    value_22 = float(value_21)
                                    value_23 = value_14 < value_22
                                    value_24 = value_23
                                finally:
                                    _roots.heap.poll()
                                if not value_24:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_25 = local_t2p_l9598_5a532278e5_0.get()
                                            if value_25.tag != 6:
                                                raise PortableFault(1, None)
                                            value_26 = value_25._read(0)
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                                            if value_28 is None:
                                                raise PortableFault(1, None)
                                            value_29 = value_28.get()
                                            value_30 = local_t2p_l9601_b807146459_12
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
                                            local_t2p_l9602_8135623cd4_33 = _roots.bind(_Cell(value_33))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_35 = local_t2p_l9602_8135623cd4_33.get()
                                            _roots.operands[-1].append(value_35)
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            _roots.operands[-1].append(value_36)
                                            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                            _roots.operands[-1].append(value_37)
                                            value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                            _roots.operands[-1].append(value_38)
                                            value_39 = _Cell(value_38)
                                            _roots.operands[-1].append(value_39)
                                            value_40 = _Cell("target_handlers")
                                            _roots.operands[-1].append(value_40)
                                            value_41 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_key_2594____c094259267(state, value_40)
                                            _roots.operands[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _roots.operands[-1].append(value_42)
                                            value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_39, value_42)
                                            if value_43:
                                                def value_44():
                                                    nonlocal local_t2p_l9599_799eee246b_1, local_t2p_l9600_1cfa07d651_2, local_t2p_l9601_b807146459_12
                                                    try:
                                                        local_t2p_l9599_799eee246b_1 = True
                                                    finally:
                                                        _roots.heap.poll()
                                                    try:
                                                        value_45 = local_t2p_l9602_8135623cd4_33.get()
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        value_47 = (value_46._fields[8].get() if value_46._addressed & (1 << 8) else value_46._fields[8])
                                                        value_48 = value_47 == "EventTarget native handler Map"
                                                        local_t2p_l9600_1cfa07d651_2 = value_48
                                                    finally:
                                                        _roots.heap.poll()
                                                value_44()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_49 = local_t2p_l9601_b807146459_12
                                        value_50 = value_49 + 1.0
                                        local_t2p_l9601_b807146459_12 = value_50
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_51 = local_t2p_l9599_799eee246b_1
                value_52 = _roots.keep(not (value_51))
                if value_52:
                    with _roots.heap.statement_context:
                        value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell("ERR_INVALID_THIS")
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell("Value of \"this\" must be of type EventTarget")
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_54, value_55, value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_58)
                        _roots.operands[-1].append(value_59)
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l9600_1cfa07d651_2
                value_61 = _roots.keep(not (value_60))
                if value_61:
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l9598_5a532278e5_0.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell("target_handlers")
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_64, value_65)
                        _roots.operands[-1].append(value_66)
                    with _roots.heap.statement_context:
                        value_67 = _Cell("t2p: MessagePort handler access needs its native Map protocol")
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_67)
                        _roots.operands[-1].append(value_68)
                else:
                    pass
            with _roots.heap.statement_context:
                value_69 = local_t2p_l9598_5a532278e5_0.get()
                _roots.operands[-1].append(value_69)
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsEventTargetRegi_f673827218(state, value_71)
                _roots.operands[-1].append(value_72)
                _roots.operands[0].append(value_72)
                return value_72
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b(state, local_t2p_l9712_fc14757a25_0, local_t2p_l9713_4c608c8910_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b, unit_72718de1863b, unit_8927ce87390f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b = True
    with state._heap.frame(state, (local_t2p_l9712_fc14757a25_0, local_t2p_l9713_4c608c8910_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9712_fc14757a25_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(0.0)
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_10 = value_7.cells[value_9].get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42(state, value_11, value_12)
            with _roots.heap.statement_context:
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4(state, local_t2p_l9736_95a212f01a_0) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4, unit_6f99ff2b8ed8, unit_73e301235121, unit_a812dd484344
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4:
        from pcc_node_runtime.runtime.units.runtime_source import node_session_f4c2cc06d6 as unit_6f99ff2b8ed8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4 = True
    with state._heap.frame(state, (local_t2p_l9736_95a212f01a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_port_objects_ts_outstanding_2550__9a43631abb.get()
                value_3 = value_2 != 0.0
                value_4 = value_3
                if value_3:
                    value_5 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_jsNodeSessionOwns_431837b369(state)
                    value_6 = _roots.keep(not (value_5))
                    value_4 = value_6
                if value_4:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: MessagePort objects need their native lease and session owner")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_port_objects_ts_outstanding_2550__4005c8abdd(state) -> float:
    "Generated function: fn_t2p_rt_port_objects_ts_outstanding_2550__4005c8abdd"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
