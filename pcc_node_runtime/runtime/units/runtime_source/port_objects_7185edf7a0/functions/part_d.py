# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_startForListener__4ffb96253f = False
def fn_t2p_rt_port_objects_ts_startForListener__4ffb96253f(state, local_t2p_l9618_48aeb9fa21_0, local_t2p_l9619_2d3ca77753_1) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_startForListener__4ffb96253f"
    global _linked_fn_t2p_rt_port_objects_ts_startForListener__4ffb96253f, unit_72718de1863b, unit_8927ce87390f, unit_d967e2834616
    if not _linked_fn_t2p_rt_port_objects_ts_startForListener__4ffb96253f:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        _linked_fn_t2p_rt_port_objects_ts_startForListener__4ffb96253f = True
    with state._heap.frame(state, (local_t2p_l9618_48aeb9fa21_0, local_t2p_l9619_2d3ca77753_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9619_2d3ca77753_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l9619_2d3ca77753_1.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 3:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    value_9 = value_8 == 0.0
                    value_6 = value_9
                if value_6:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l9618_48aeb9fa21_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("ref")
                        _roots.operands[-1].append(value_13)
                        with _roots.heap.scope_context:
                            try:
                                value_14 = _Vector([], 0)
                                local_t2p_l9620_f73597e8b6_14 = _roots.bind(_Cell(value_14))
                            finally:
                                _roots.heap.poll()
                            value_16 = _roots.keep(local_t2p_l9620_f73597e8b6_14)
                            value_17 = _roots.keep(value_16)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("port")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_12, value_13, value_18, value_19)
                        _roots.operands[-1].append(value_20)
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l9618_48aeb9fa21_0.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_23)
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _roots.keep(0.0)
                        if math.isnan(value_26):
                            value_26 = 0
                        elif math.isinf(value_26):
                            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                        else:
                            value_26 = int(value_26)
                        value_27 = int(value_26) & ((1 << 64) - 1)
                        if value_27 < 0 or value_27 >= len(value_25.cells):
                            raise PortableFault(1, None)
                        value_28 = value_25.cells[value_27].get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710(state, value_29)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_jsMessagePortClas_f54e97e127 = False
def fn_t2p_rt_port_objects_ts_jsMessagePortClas_f54e97e127(state):
    "Generated function: fn_t2p_rt_port_objects_ts_jsMessagePortClas_f54e97e127"
    global _linked_fn_t2p_rt_port_objects_ts_jsMessagePortClas_f54e97e127, unit_2c36b8fe5c96, unit_a812dd484344
    if not _linked_fn_t2p_rt_port_objects_ts_jsMessagePortClas_f54e97e127:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_3 as unit_2c36b8fe5c96
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        _linked_fn_t2p_rt_port_objects_ts_jsMessagePortClas_f54e97e127 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_2c36b8fe5c96.fn_t2p_rt_port_objects_ts_install_12838____efefa76e4d(state)
            try:
                value_2 = state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.get()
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

_linked_fn_t2p_rt_port_objects_ts_jsPortObjectRecei_8b587d4bab = False
def fn_t2p_rt_port_objects_ts_jsPortObjectRecei_8b587d4bab(state, local_t2p_l9663_7548c6862e_0):
    "Generated function: fn_t2p_rt_port_objects_ts_jsPortObjectRecei_8b587d4bab"
    global _linked_fn_t2p_rt_port_objects_ts_jsPortObjectRecei_8b587d4bab, unit_425c72173048, unit_51fda80c043a, unit_72718de1863b, unit_73e301235121, unit_8927ce87390f, unit_8bbb157562b1, unit_a812dd484344, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_port_objects_ts_jsPortObjectRecei_8b587d4bab:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_port_objects_ts_jsPortObjectRecei_8b587d4bab = True
    with state._heap.frame(state, (local_t2p_l9663_7548c6862e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9663_7548c6862e_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                value_5 = value_4
                if not value_4:
                    value_6 = state.global_t2p_rt_port_objects_ts_ports_1951____19c1882aaf.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = local_t2p_l9663_7548c6862e_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _roots.operands[-1].append(value_8)
                    if not isinstance(value_6, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_6.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                    value_9 = id(value_8) in value_6.entries
                    value_10 = _roots.keep(not (value_9))
                    value_5 = value_10
                if value_5:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("The \"port\" argument must be a MessagePort instance")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_425c72173048.fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l9663_7548c6862e_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_16)
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(0.0)
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_21 = value_18.cells[value_20].get()
                _roots.operands[-1].append(value_21)
                local_t2p_l9664_e24008852c_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l9664_e24008852c_21.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = _Cell("t2p: fully closed MessagePort receive needs a supported native provider")
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l9664_e24008852c_21.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortReceive_575_c7e4cb2127(state, value_29)
                _roots.operands[-1].append(value_30)
                local_t2p_l9665_c6f5081782_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l9665_c6f5081782_30.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                value_35 = _roots.keep(not (value_34))
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_36)
                        _roots.operands[0].append(value_36)
                        return value_36
                else:
                    pass
            with _roots.heap.statement_context:
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_37)
                local_t2p_l9666_f0333fcb70_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                value_39 = local_t2p_l9666_f0333fcb70_37.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell("message")
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l9665_c6f5081782_30.get()
                _roots.operands[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _roots.operands[-1].append(value_44)
                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                _roots.operands[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_41, value_42, value_47)
            try:
                value_49 = local_t2p_l9666_f0333fcb70_37.get()
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5(state, local_t2p_l9701_7a8a13fd93_0, local_t2p_l9702_1da37b5e07_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5, unit_425c72173048
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5 = True
    with state._heap.frame(state, (local_t2p_l9701_7a8a13fd93_0, local_t2p_l9702_1da37b5e07_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("ERR_CONSTRUCT_CALL_INVALID")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Constructor cannot be called")
                _roots.operands[-1].append(value_4)
                value_5 = unit_425c72173048.fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242(state, local_t2p_l9726_08bf2b26a9_0, local_t2p_l9727_b953ab9487_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242, unit_486070e8a68f, unit_8bbb157562b1, unit_a812dd484344, unit_de618a50001c
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242 = True
    with state._heap.frame(state, (local_t2p_l9726_08bf2b26a9_0, local_t2p_l9727_b953ab9487_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9726_08bf2b26a9_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("dispatchEvent")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l9728_827aaf292b_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = state.global_t2p_rt_port_objects_ts_closeConstructor__e532cf447b.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l9729_acd3e2fc73_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l9729_acd3e2fc73_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_11, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l9730_23c1671c54_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l9728_827aaf292b_7.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l9726_08bf2b26a9_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l9730_23c1671c54_17.get()
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        value_27 = _Cell(value_26)
                        value_28 = _Vector([value_27], 1)
                        local_t2p_l9731_f5599e465b_28 = _roots.bind(_Cell(value_28))
                    finally:
                        _roots.heap.poll()
                    value_30 = _roots.keep(local_t2p_l9731_f5599e465b_28)
                    value_31 = _roots.keep(value_30)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("this.dispatchEvent is not a function")
                _roots.operands[-1].append(value_33)
                value_34 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe(state, value_21, value_24, value_32, value_33)
                _roots.operands[-1].append(value_34)
            with _roots.heap.statement_context:
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_portConstructor_2_9740ed63b4 = False
def fn_t2p_rt_port_objects_ts_portConstructor_2_9740ed63b4(state):
    "Generated function: fn_t2p_rt_port_objects_ts_portConstructor_2_9740ed63b4"
    global _linked_fn_t2p_rt_port_objects_ts_portConstructor_2_9740ed63b4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_port_objects_ts_portConstructor_2_9740ed63b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_port_objects_ts_portConstructor_2_9740ed63b4 = True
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
