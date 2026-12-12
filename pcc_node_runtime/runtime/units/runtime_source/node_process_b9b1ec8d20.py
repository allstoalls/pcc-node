# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_process_ts_Listener_973____e89d408a53(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356637303732366636333635373337333566373437335f73346336393733373436353665363537323566333933373333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_event_b8e1f80bd7(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

    @property
    def _slot_wrapped_adbf45b08a(self):
        return self._cell(2)

    @property
    def _slot_fired_84448fd205(self):
        return self._cell(3)

class Type_t2p_rt_node_process_ts_ProcessState_1068_9714f99899(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356637303732366636333635373337333566373437335f7335303732366636333635373337333533373436313734363535663331333033363338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_exitCode_bba321ba74(self):
        return self._cell(1)

    @property
    def _slot_exiting_c653532f17(self):
        return self._cell(2)

    @property
    def _slot_listeners_0353e1fbeb(self):
        return self._cell(3)

_linked_fn_t2p_rt_node_process_ts_codedTypeError_13_67d48e635f = False
def fn_t2p_rt_node_process_ts_codedTypeError_13_67d48e635f(state, local_t2p_l8097_c4575fa6f0_0, local_t2p_l8098_68aabac2c5_1, local_t2p_l8099_2b9bded47b_2):
    "Generated function: fn_t2p_rt_node_process_ts_codedTypeError_13_67d48e635f"
    global _linked_fn_t2p_rt_node_process_ts_codedTypeError_13_67d48e635f, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_process_ts_codedTypeError_13_67d48e635f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_process_ts_codedTypeError_13_67d48e635f = True
    with state._heap.frame(state, (local_t2p_l8097_c4575fa6f0_0, local_t2p_l8098_68aabac2c5_1, local_t2p_l8099_2b9bded47b_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("ERR_INVALID_ARG_TYPE")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8097_c4575fa6f0_0.get()
                value_8 = "The \"" + value_7
                value_9 = value_8 + "\" argument must be of type "
                value_10 = local_t2p_l8098_68aabac2c5_1.get()
                value_11 = value_9 + value_10
                value_12 = value_11 + ". Received "
                value_13 = local_t2p_l8099_2b9bded47b_2.get()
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

_linked_fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea = False
def fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea(state, local_t2p_l8100_d91bc0c403_0, local_t2p_l8101_ec8d4b30dd_1):
    "Generated function: fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea"
    global _linked_fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea = True
    with state._heap.frame(state, (local_t2p_l8100_d91bc0c403_0, local_t2p_l8101_ec8d4b30dd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8101_ec8d4b30dd_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l8102_84edcfc95d_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8102_84edcfc95d_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 1
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l8102_84edcfc95d_6.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                    value_14 = value_13 == 0
                    value_11 = value_14
                if value_11:
                    with _roots.heap.statement_context:
                        value_15 = _roots.keep(None)
                        try:
                            value_17 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                            _roots.operands[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _roots.operands[-1].append(value_18)
                            value_16 = value_18
                        except PortableFault as value_19:
                            value_15 = value_19
                            value_16 = None
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_20)
                        if value_15 is not None:
                            raise value_15
                        value_16._cell(1).value = _storage._store_37f69ecb266d05(value_16._cell(1).value, value_20)
                    with _roots.heap.statement_context:
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8102_84edcfc95d_6.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 == 4
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l8102_84edcfc95d_6.get()
                    _roots.operands[-1].append(value_26)
                    if value_26.tag != 4:
                        raise PortableFault(1, None)
                    value_27 = value_26._read(0)
                    value_28 = value_27 != ""
                    value_25 = value_28
                if value_25:
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l8102_84edcfc95d_6.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_31)
                        local_t2p_l8103_aaef642f1c_32 = value_32
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l8103_aaef642f1c_32
                        value_35 = local_t2p_l8103_aaef642f1c_32
                        value_36 = value_34 == value_35
                        if value_36:
                            with _roots.heap.statement_context:
                                value_37 = local_t2p_l8103_aaef642f1c_32
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_38)
                                _roots.operands[-1].append(value_39)
                                local_t2p_l8102_84edcfc95d_6.value = _storage._store_37f69ecb266d05(local_t2p_l8102_84edcfc95d_6.value, value_39)
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l8102_84edcfc95d_6.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                value_42 = value_41 != 3
                if value_42:
                    with _roots.heap.statement_context:
                        value_43 = _Cell("code")
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell("number")
                        _roots.operands[-1].append(value_44)
                        value_45 = local_t2p_l8102_84edcfc95d_6.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = fn_t2p_rt_node_process_ts_codedTypeError_13_67d48e635f(state, value_43, value_44, value_47)
                        _roots.operands[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
                else:
                    pass
            try:
                value_49 = local_t2p_l8102_84edcfc95d_6.get()
                if value_49.tag != 3:
                    raise PortableFault(1, None)
                value_50 = value_49._read(0)
                local_t2p_l8104_fe5c5e87eb_50 = value_50
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_52 = local_t2p_l8104_fe5c5e87eb_50
                value_53 = local_t2p_l8104_fe5c5e87eb_50
                value_54 = value_52 != value_53
                value_55 = value_54
                if not value_54:
                    value_56 = local_t2p_l8104_fe5c5e87eb_50
                    if 0.0 == 0.0:
                        value_57 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_57 = 1.0 / 0.0
                    value_58 = value_56 == value_57
                    value_55 = value_58
                value_59 = value_55
                if not value_55:
                    value_60 = local_t2p_l8104_fe5c5e87eb_50
                    value_61 = _roots.keep(-(1.0))
                    if 0.0 == 0.0:
                        value_62 = float('nan') if value_61 == 0.0 or math.isnan(value_61) else math.copysign(float('inf'), value_61 * math.copysign(1.0, 0.0))
                    else:
                        value_62 = value_61 / 0.0
                    value_63 = value_60 == value_62
                    value_59 = value_63
                value_64 = value_59
                if not value_59:
                    value_65 = local_t2p_l8104_fe5c5e87eb_50
                    if 1.0 == 0.0:
                        value_66 = float('nan')
                    else:
                        try:
                            value_66 = math.fmod(value_65, 1.0)
                        except ValueError:
                            value_66 = float('nan')
                    value_67 = value_66 != 0.0
                    value_64 = value_67
                if value_64:
                    with _roots.heap.statement_context:
                        value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l8104_fe5c5e87eb_50
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_72)
                        value_74 = "The value of \"code\" is out of range. It must be an integer. Received " + value_73
                        value_75 = value_74 + ""
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_69, value_70, value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_78)
                        _roots.operands[-1].append(value_79)
                        _roots.operands[0].append(value_79)
                        return value_79
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l8104_fe5c5e87eb_50
                value_81 = _roots.keep(-(9007199254740991.0))
                value_82 = value_80 < value_81
                value_83 = value_82
                if not value_82:
                    value_84 = local_t2p_l8104_fe5c5e87eb_50
                    value_85 = value_84 > 9007199254740991.0
                    value_83 = value_85
                if value_83:
                    with _roots.heap.statement_context:
                        value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_88)
                        value_89 = local_t2p_l8104_fe5c5e87eb_50
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_90)
                        value_92 = "The value of \"code\" is out of range. It must be >= -9007199254740991 && <= 9007199254740991. Received " + value_91
                        value_93 = value_92 + ""
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_87, value_88, value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _roots.operands[-1].append(value_96)
                        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_96)
                        _roots.operands[-1].append(value_97)
                        _roots.operands[0].append(value_97)
                        return value_97
                else:
                    pass
            with _roots.heap.statement_context:
                value_98 = _roots.keep(None)
                try:
                    value_100 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                    _roots.operands[-1].append(value_100)
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    _roots.operands[-1].append(value_101)
                    value_99 = value_101
                except PortableFault as value_102:
                    value_98 = value_102
                    value_99 = None
                value_103 = local_t2p_l8102_84edcfc95d_6.get()
                _roots.operands[-1].append(value_103)
                value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa(state, value_105)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_107)
                _roots.operands[-1].append(value_108)
                if value_98 is not None:
                    raise value_98
                value_99._cell(1).value = _storage._store_37f69ecb266d05(value_99._cell(1).value, value_108)
            with _roots.heap.statement_context:
                value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_109)
                _roots.operands[0].append(value_109)
                return value_109
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_getCode_2616____e50a898d75(state, local_t2p_l8105_e794fc8ffb_0, local_t2p_l8106_2e00f4ab51_1):
    "Generated function: fn_t2p_rt_node_process_ts_getCode_2616____e50a898d75"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
            value_6 = _storage._copy_37f69ecb266d05(value_5, False)
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8105_e794fc8ffb_0, local_t2p_l8106_2e00f4ab51_1, _leaf_result))

_linked_fn_t2p_rt_node_process_ts_getExiting_2700___867600b570 = False
def fn_t2p_rt_node_process_ts_getExiting_2700___867600b570(state, local_t2p_l8107_3c2f4f19d0_0, local_t2p_l8108_696df4668b_1):
    "Generated function: fn_t2p_rt_node_process_ts_getExiting_2700___867600b570"
    global _linked_fn_t2p_rt_node_process_ts_getExiting_2700___867600b570, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_process_ts_getExiting_2700___867600b570:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_process_ts_getExiting_2700___867600b570 = True
    with state._heap.frame(state, (local_t2p_l8107_3c2f4f19d0_0, local_t2p_l8108_696df4668b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b = False
def fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b(state, local_t2p_l8109_bd923cf01f_0, local_t2p_l8110_6a08bcba4a_1):
    "Generated function: fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b"
    global _linked_fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b = True
    with state._heap.frame(state, (local_t2p_l8109_bd923cf01f_0, local_t2p_l8110_6a08bcba4a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _roots.keep(None)
                try:
                    value_5 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                    _roots.operands[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _roots.operands[-1].append(value_6)
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l8110_6a08bcba4a_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_12)
                if value_3 is not None:
                    raise value_3
                value_4._cell(2).value = value_13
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

_linked_fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad = False
def fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad(state):
    "Generated function: fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad"
    global _linked_fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = (value_2._fields[0].get() if value_2._addressed & (1 << 0) else value_2._fields[0])
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("exitCode")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l8111_573d3b88f9_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l8111_573d3b88f9_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_11)
                if value_12:
                    value_14 = local_t2p_l8111_573d3b88f9_7.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_13 = value_15
                else:
                    value_16 = _Cell(0.0)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_16)
                    _roots.operands[-1].append(value_17)
                    value_13 = value_17
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311 = False
def fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311(state, local_t2p_l8112_faa877ff70_0, local_t2p_l8113_cbf84c01b8_1):
    "Generated function: fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311"
    global _linked_fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311, unit_978244ecfe9e, unit_a3f5c78ce292, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311 = True
    with state._heap.frame(state, (local_t2p_l8112_faa877ff70_0, local_t2p_l8113_cbf84c01b8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8113_cbf84c01b8_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa(state, value_7)
                local_t2p_l8114_ac99f83a7e_8 = value_8
            with _roots.heap.statement_context:
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16(state)
            with _roots.heap.statement_context:
                value_11 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessFinish_25611a6807(state)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8114_ac99f83a7e_8
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessExit_5_fac4363a23(state, value_13)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9 = False
def fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9(state, local_t2p_l8115_73c5487922_0, local_t2p_l8116_1907a526c8_1):
    "Generated function: fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9"
    global _linked_fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9 = True
    with state._heap.frame(state, (local_t2p_l8115_73c5487922_0, local_t2p_l8116_1907a526c8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8116_1907a526c8_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = _roots.keep(len(value_4.cells))
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 != 0.0
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                        _roots.operands[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("exitCode")
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l8116_1907a526c8_1.get()
                        _roots.operands[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _roots.keep(0.0)
                        if math.isnan(value_17):
                            value_17 = 0
                        elif math.isinf(value_17):
                            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                        else:
                            value_17 = int(value_17)
                        value_18 = int(value_17) & ((1 << 64) - 1)
                        if value_18 < 0 or value_18 >= len(value_16.cells):
                            raise PortableFault(1, None)
                        value_19 = value_16.cells[value_18].get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_13, value_14, value_21)
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("_exiting")
                _roots.operands[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_27, value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_30)
                value_32 = _roots.keep(not (value_31))
                if value_32:
                    with _roots.heap.statement_context:
                        value_33 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                        _roots.operands[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("_exiting")
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(True)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_37, value_38, value_41)
                    with _roots.heap.statement_context:
                        value_43 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                        _roots.operands[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        _roots.operands[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("emit")
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_47, value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                        _roots.operands[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                        _roots.operands[-1].append(value_53)
                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell("emit")
                        _roots.operands[-1].append(value_56)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_57 = _Cell("exit")
                                _roots.operands[-1].append(value_57)
                                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_57)
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad(state)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = _roots.keep(_Vector([value_59, value_61], 2))
                                local_t2p_l8117_ea3db3438e_62 = _roots.bind(_Cell(value_62))
                            value_64 = _roots.keep(local_t2p_l8117_ea3db3438e_62)
                            value_65 = _roots.keep(value_64)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_50, value_55, value_56, value_66)
                        _roots.operands[-1].append(value_67)
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _roots.operands[-1].append(value_69)
                value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                _roots.operands[-1].append(value_70)
                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell("reallyExit")
                _roots.operands[-1].append(value_73)
                value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_72, value_73)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _roots.operands[-1].append(value_77)
                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                _roots.operands[-1].append(value_78)
                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell("reallyExit")
                _roots.operands[-1].append(value_81)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_82 = fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad(state)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = _roots.keep(_Vector([value_83], 1))
                        local_t2p_l8118_823c42ac13_84 = _roots.bind(_Cell(value_84))
                    value_86 = _roots.keep(local_t2p_l8118_823c42ac13_84)
                    value_87 = _roots.keep(value_86)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_75, value_80, value_81, value_88)
                _roots.operands[-1].append(value_89)
            with _roots.heap.statement_context:
                value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_90)
                _roots.operands[0].append(value_90)
                return value_90
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b = False
def fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b(state, local_t2p_l8119_fdd1db5f8e_0, local_t2p_l8120_0c88adeadf_1):
    "Generated function: fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b"
    global _linked_fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b, unit_a3f5c78ce292, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b = True
    with state._heap.frame(state, (local_t2p_l8119_fdd1db5f8e_0, local_t2p_l8120_0c88adeadf_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessWorkin_3018eeaac2(state)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960 = False
def fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, local_t2p_l8121_546dbe27fe_0, local_t2p_l8122_c939e2bdda_1, local_t2p_l8123_85346cd653_2):
    "Generated function: fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960"
    global _linked_fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960, unit_73e301235121, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960 = True
    with state._heap.frame(state, (local_t2p_l8121_546dbe27fe_0, local_t2p_l8122_c939e2bdda_1, local_t2p_l8123_85346cd653_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8121_546dbe27fe_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8122_c939e2bdda_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l8123_85346cd653_2.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l8123_85346cd653_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_5, value_7, value_9, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l8124_db4b096e9b_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_14)
                local_t2p_l8125_fc8e1ef949_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8124_db4b096e9b_12.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 != 6
                value_19 = value_18
                if not value_18:
                    value_20 = local_t2p_l8125_fc8e1ef949_14.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                    value_22 = value_21 != 6
                    value_19 = value_22
                if value_19:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("t2p: missing Node wrapper function")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l8124_db4b096e9b_12.get()
                _roots.operands[-1].append(value_25)
                if value_25.tag != 6:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("prototype")
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l8125_fc8e1ef949_14.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(True)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(False)
                _roots.operands[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_27, value_28, value_31, value_32, value_33, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l8125_fc8e1ef949_14.get()
                _roots.operands[-1].append(value_36)
                if value_36.tag != 6:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell("constructor")
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l8124_db4b096e9b_12.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(True)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(True)
                _roots.operands[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_38, value_39, value_42, value_43, value_44, value_45)
            try:
                value_47 = local_t2p_l8124_db4b096e9b_12.get()
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff = False
def fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff(state, local_t2p_l8126_43ce076d81_0) -> None:
    "Generated function: fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff"
    global _linked_fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff, unit_73e301235121
    if not _linked_fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff = True
    with state._heap.frame(state, (local_t2p_l8126_43ce076d81_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8126_43ce076d81_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = not _storage._equal_37f69ecb266d05(value_3, value_7)
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("t2p: Node process event methods on another receiver are not translated yet")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _roots.operands[-1].append(value_10)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d = False
def fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d(state, local_t2p_l8127_59fe824234_0) -> str:
    "Generated function: fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d"
    global _linked_fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d, unit_73e301235121
    if not _linked_fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d = True
    with state._heap.frame(state, (local_t2p_l8127_59fe824234_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8127_59fe824234_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l8127_59fe824234_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6.tag != 4:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    value_8 = value_7 == "exit"
                    value_9 = value_8
                    if not value_8:
                        value_10 = local_t2p_l8127_59fe824234_0.get()
                        _roots.operands[-1].append(value_10)
                        if value_10.tag != 4:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = value_11 == "beforeExit"
                        value_9 = value_12
                    value_5 = value_9
                if value_5:
                    try:
                        value_13 = local_t2p_l8127_59fe824234_0.get()
                        if value_13.tag != 4:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        return value_14
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = _Cell("t2p: Node process events outside exit/beforeExit need the native signal/host event protocol")
                _roots.operands[-1].append(value_15)
                value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                _roots.operands[-1].append(value_16)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_validateListener__c68c3736f4 = False
def fn_t2p_rt_node_process_ts_validateListener__c68c3736f4(state, local_t2p_l8128_3ea9d9f215_0) -> None:
    "Generated function: fn_t2p_rt_node_process_ts_validateListener__c68c3736f4"
    global _linked_fn_t2p_rt_node_process_ts_validateListener__c68c3736f4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_process_ts_validateListener__c68c3736f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_process_ts_validateListener__c68c3736f4 = True
    with state._heap.frame(state, (local_t2p_l8128_3ea9d9f215_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8128_3ea9d9f215_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_4)
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("listener")
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("function")
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l8128_3ea9d9f215_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = fn_t2p_rt_node_process_ts_codedTypeError_13_67d48e635f(state, value_7, value_8, value_11)
                        _roots.operands[-1].append(value_12)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_listenerProperty__0c56872647 = False
def fn_t2p_rt_node_process_ts_listenerProperty__0c56872647(state, local_t2p_l8129_9b748db26f_0):
    "Generated function: fn_t2p_rt_node_process_ts_listenerProperty__0c56872647"
    global _linked_fn_t2p_rt_node_process_ts_listenerProperty__0c56872647, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_process_ts_listenerProperty__0c56872647:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_process_ts_listenerProperty__0c56872647 = True
    with state._heap.frame(state, (local_t2p_l8129_9b748db26f_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l8129_9b748db26f_0.get()
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                local_t2p_l8130_c7e7499988_3 = _roots.bind(_Cell(value_3))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_5 = local_t2p_l8130_c7e7499988_3.get()
                        value_6 = _storage._read_tag_37f69ecb266d05(value_5, None)
                        value_7 = value_6 == 6
                        value_8 = value_7
                    finally:
                        _roots.heap.poll()
                    if not value_8:
                        break
                    try:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l8131_c192094978_8 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_10 = local_t2p_l8131_c192094978_8
                                        value_11 = local_t2p_l8130_c7e7499988_3.get()
                                        if value_11.tag != 6:
                                            raise PortableFault(1, None)
                                        value_12 = value_11._read(0)
                                        if value_12 is None:
                                            raise PortableFault(1, None)
                                        value_13 = value_12.get()
                                        value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                                        if value_14 is None:
                                            raise PortableFault(1, None)
                                        value_15 = value_14.get()
                                        value_16 = len(value_15.cells)
                                        value_17 = int(value_16) & ((1 << 64) - 1)
                                        value_18 = float(value_17)
                                        value_19 = value_10 < value_18
                                        value_20 = value_19
                                    finally:
                                        _roots.heap.poll()
                                    if not value_20:
                                        break
                                    try:
                                        def value_21():
                                            nonlocal local_t2p_l8131_c192094978_8
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_22 = local_t2p_l8130_c7e7499988_3.get()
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
                                                    value_27 = local_t2p_l8131_c192094978_8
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
                                                    local_t2p_l8132_135451a2d7_30 = _roots.bind(_Cell(value_30))
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_32 = local_t2p_l8132_135451a2d7_30.get()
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
                                                    value_37 = _Cell("listener")
                                                    _roots.operands[-1].append(value_37)
                                                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_36, value_37)
                                                    if value_38:
                                                        with _roots.heap.statement_context:
                                                            value_39 = local_t2p_l8132_135451a2d7_30.get()
                                                            _roots.operands[-1].append(value_39)
                                                            if value_39 is None:
                                                                raise PortableFault(1, None)
                                                            value_40 = value_39.get()
                                                            _roots.operands[-1].append(value_40)
                                                            value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                                                            if value_41:
                                                                with _roots.heap.statement_context:
                                                                    value_42 = _Cell("t2p: Node process listener metadata accessors are not translated yet")
                                                                    _roots.operands[-1].append(value_42)
                                                                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_42)
                                                                    _roots.operands[-1].append(value_43)
                                                                    raise _Return(value_43)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_44 = local_t2p_l8129_9b748db26f_0.get()
                                                            _roots.operands[-1].append(value_44)
                                                            value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                                            _roots.operands[-1].append(value_45)
                                                            value_46 = _Cell(value_45)
                                                            _roots.operands[-1].append(value_46)
                                                            value_47 = _Cell("listener")
                                                            _roots.operands[-1].append(value_47)
                                                            value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_47)
                                                            _roots.operands[-1].append(value_48)
                                                            raise _Return(value_48)
                                                    else:
                                                        pass
                                        value_21()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_49():
                                            nonlocal local_t2p_l8131_c192094978_8
                                            try:
                                                value_50 = local_t2p_l8131_c192094978_8
                                                value_51 = value_50 + 1.0
                                                local_t2p_l8131_c192094978_8 = value_51
                                            finally:
                                                _roots.heap.poll()
                                        value_49()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_52 = local_t2p_l8130_c7e7499988_3.get()
                            _roots.operands[-1].append(value_52)
                            if value_52.tag != 6:
                                raise PortableFault(1, None)
                            value_53 = value_52._read(0)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_54)
                            _roots.operands[-1].append(value_55)
                            local_t2p_l8130_c7e7499988_3.value = _storage._store_37f69ecb266d05(local_t2p_l8130_c7e7499988_3.value, value_55)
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
            with _roots.heap.statement_context:
                value_56 = local_t2p_l8129_9b748db26f_0.get()
                _roots.operands[-1].append(value_56)
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("listener")
                _roots.operands[-1].append(value_59)
                value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_58, value_59)
                _roots.operands[-1].append(value_60)
                _roots.operands[0].append(value_60)
                return value_60
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_removeAt_5609____08d9c3727f(state, local_t2p_l8133_16df63ad27_0) -> None:
    "Generated function: fn_t2p_rt_node_process_ts_removeAt_5609____08d9c3727f"
    with state._heap.frame(state, (local_t2p_l8133_16df63ad27_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l8134_f64d5ef133_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l8134_f64d5ef133_2)
                    value_5 = _roots.keep(value_4)
                local_t2p_l8135_dc4d42cd31_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8136_4ce396432e_6 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l8136_4ce396432e_6
                            value_9 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_8 < value_15
                            value_17 = value_16
                        finally:
                            _roots.heap.poll()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_18 = local_t2p_l8136_4ce396432e_6
                                value_19 = local_t2p_l8133_16df63ad27_0.get()
                                value_20 = value_18 != value_19
                                if value_20:
                                    with _roots.heap.statement_context:
                                        value_21 = local_t2p_l8135_dc4d42cd31_5.get()
                                        _roots.operands[-1].append(value_21)
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        _roots.operands[-1].append(value_22)
                                        value_23 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                        _roots.operands[-1].append(value_23)
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        _roots.operands[-1].append(value_24)
                                        value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                                        _roots.operands[-1].append(value_25)
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        _roots.operands[-1].append(value_26)
                                        value_27 = local_t2p_l8136_4ce396432e_6
                                        value_28 = _roots.keep(value_27)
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
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _roots.keep(value_22.capacity)
                                        try:
                                            value_22.cells.append(_Cell(value_30))
                                            value_32 = _roots.keep(len(value_22.cells))
                                            value_22.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                                            if value_22.capacity != value_31:
                                                value_22.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l8136_4ce396432e_6
                                value_34 = value_33 + 1.0
                                local_t2p_l8136_4ce396432e_6 = value_34
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_35 = None
                try:
                    value_37 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                value_40 = local_t2p_l8135_dc4d42cd31_5.get()
                if value_35 is not None:
                    raise value_35
                value_36._cell(3).value = value_40
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16 = False
def fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16(state, local_t2p_l8137_d119f785cd_0, local_t2p_l8138_b3b4548175_1, local_t2p_l8139_93ede0801c_2, local_t2p_l8140_9c520951ad_3):
    "Generated function: fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16"
    global _linked_fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16 = True
    with state._heap.frame(state, (local_t2p_l8137_d119f785cd_0, local_t2p_l8138_b3b4548175_1, local_t2p_l8139_93ede0801c_2, local_t2p_l8140_9c520951ad_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8137_d119f785cd_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff(state, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l8138_b3b4548175_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(1.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l8141_213027aaa1_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8141_213027aaa1_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_node_process_ts_validateListener__c68c3736f4(state, value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8138_b3b4548175_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(0.0)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d(state, value_22)
                local_t2p_l8142_6ccb26027d_23 = value_23
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l8142_6ccb26027d_23
                        value_26 = local_t2p_l8141_213027aaa1_12.get()
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        value_28 = local_t2p_l8141_213027aaa1_12.get()
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        value_30 = Type_t2p_rt_node_process_ts_Listener_973____e89d408a53(value_25, value_27, value_29, False)
                        local_t2p_l8143_2821458188_30 = _roots.bind(_Cell(value_30))
                    finally:
                        _roots.heap.poll()
                    value_32 = _roots.keep(local_t2p_l8143_2821458188_30)
                    value_33 = _roots.keep(value_32)
                local_t2p_l8144_1010d18da4_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                value_35 = local_t2p_l8139_93ede0801c_2.get()
                if value_35:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_36 = _Cell("bound onceWrapper")
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(0.0)
                            _roots.operands[-1].append(value_37)
                            value_38 = local_t2p_l8142_6ccb26027d_23
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = local_t2p_l8144_1010d18da4_33.get()
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            def value_42(capture0, capture1):
                                def invoke(argument2, argument3):
                                    return fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_43 = capture0.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = capture1.get()
                                    value_46 = _Cell(value_45)
                                    return value_42(value_44, value_46)
                                return _Function(fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b), (state, capture0, capture1,))
                            value_47 = _roots.keep(value_42(value_39, value_41))
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            def value_49():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_49()
                                return _Function(fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c), (state, ))
                            value_50 = _roots.keep(value_49())
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_36, value_37, value_48, value_51)
                            _roots.operands[-1].append(value_52)
                            local_t2p_l8145_bfff2d675b_52 = _roots.bind(_Cell(value_52))
                        with _roots.heap.statement_context:
                            value_54 = local_t2p_l8145_bfff2d675b_52.get()
                            _roots.operands[-1].append(value_54)
                            value_55 = _storage._read_tag_37f69ecb266d05(value_54, _roots.operands[-1])
                            value_56 = value_55 == 6
                            if value_56:
                                with _roots.heap.statement_context:
                                    value_57 = local_t2p_l8145_bfff2d675b_52.get()
                                    _roots.operands[-1].append(value_57)
                                    if value_57.tag != 6:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell("listener")
                                    _roots.operands[-1].append(value_60)
                                    value_61 = local_t2p_l8141_213027aaa1_12.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(True)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(True)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _Cell(True)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_59, value_60, value_63, value_64, value_65, value_66)
                            else:
                                pass
                        try:
                            value_68 = None
                            try:
                                value_70 = local_t2p_l8144_1010d18da4_33.get()
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                value_69 = value_71
                            except PortableFault as value_72:
                                value_68 = value_72
                                value_69 = None
                            value_73 = local_t2p_l8145_bfff2d675b_52.get()
                            value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                            if value_68 is not None:
                                raise value_68
                            value_69._cell(2).value = _storage._store_37f69ecb266d05(value_69._cell(2).value, value_74)
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_75 = local_t2p_l8140_9c520951ad_3.get()
                            if value_75:
                                value_76 = "prependListener"
                            else:
                                value_76 = "on"
                            local_t2p_l8146_7a504ecc3d_76 = value_76
                        with _roots.heap.statement_context:
                            value_78 = local_t2p_l8137_d119f785cd_0.get()
                            _roots.operands[-1].append(value_78)
                            value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = local_t2p_l8146_7a504ecc3d_76
                            value_82 = _Cell(value_81)
                            _roots.operands[-1].append(value_82)
                            value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_80, value_82)
                            _roots.operands[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _roots.operands[-1].append(value_84)
                            value_85 = local_t2p_l8137_d119f785cd_0.get()
                            _roots.operands[-1].append(value_85)
                            value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                            _roots.operands[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = local_t2p_l8146_7a504ecc3d_76
                            value_89 = "this." + value_88
                            value_90 = _Cell(value_89)
                            _roots.operands[-1].append(value_90)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_91 = local_t2p_l8138_b3b4548175_1.get()
                                    _roots.operands[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _roots.operands[-1].append(value_92)
                                    value_93 = _Cell(0.0)
                                    _roots.operands[-1].append(value_93)
                                    value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_92, value_93)
                                    _roots.operands[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _roots.operands[-1].append(value_95)
                                    value_96 = local_t2p_l8145_bfff2d675b_52.get()
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _roots.keep(_Vector([value_95, value_98], 2))
                                    local_t2p_l8147_4acfb7e6cc_99 = _roots.bind(_Cell(value_99))
                                value_101 = _roots.keep(local_t2p_l8147_4acfb7e6cc_99)
                                value_102 = _roots.keep(value_101)
                            value_103 = _Cell(value_102)
                            _roots.operands[-1].append(value_103)
                            value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_84, value_87, value_90, value_103)
                            _roots.operands[-1].append(value_104)
                        try:
                            value_105 = local_t2p_l8137_d119f785cd_0.get()
                            value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                            _roots.operands[0].append(value_106)
                            return value_106
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            try:
                local_t2p_l8148_5c627db171_106 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8149_010409d767_107 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_109 = local_t2p_l8149_010409d767_107
                            value_110 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110.get()
                            value_112 = (value_111._fields[3].get() if value_111._addressed & (1 << 3) else value_111._fields[3])
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            value_114 = len(value_113.cells)
                            value_115 = int(value_114) & ((1 << 64) - 1)
                            value_116 = float(value_115)
                            value_117 = value_109 < value_116
                            value_118 = value_117
                        finally:
                            _roots.heap.poll()
                        if not value_118:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_119 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                _roots.operands[-1].append(value_119)
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119.get()
                                _roots.operands[-1].append(value_120)
                                value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                                _roots.operands[-1].append(value_121)
                                if value_121 is None:
                                    raise PortableFault(1, None)
                                value_122 = value_121.get()
                                _roots.operands[-1].append(value_122)
                                value_123 = local_t2p_l8149_010409d767_107
                                value_124 = _roots.keep(value_123)
                                if math.isnan(value_124):
                                    value_124 = 0
                                elif math.isinf(value_124):
                                    value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                                else:
                                    value_124 = int(value_124)
                                value_125 = int(value_124) & ((1 << 64) - 1)
                                if value_125 < 0 or value_125 >= len(value_122.cells):
                                    raise PortableFault(1, None)
                                value_126 = value_122.cells[value_125].get()
                                _roots.operands[-1].append(value_126)
                                if value_126 is None:
                                    raise PortableFault(1, None)
                                value_127 = value_126.get()
                                _roots.operands[-1].append(value_127)
                                value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                                value_129 = local_t2p_l8142_6ccb26027d_23
                                value_130 = value_128 == value_129
                                if value_130:
                                    try:
                                        value_131 = local_t2p_l8148_5c627db171_106
                                        value_132 = value_131 + 1.0
                                        local_t2p_l8148_5c627db171_106 = value_132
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
                                value_133 = local_t2p_l8149_010409d767_107
                                value_134 = value_133 + 1.0
                                local_t2p_l8149_010409d767_107 = value_134
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_135 = local_t2p_l8148_5c627db171_106
                value_136 = value_135 >= 10.0
                if value_136:
                    with _roots.heap.statement_context:
                        value_137 = _Cell("t2p: Node process listener-limit warnings are not translated yet")
                        _roots.operands[-1].append(value_137)
                        value_138 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_137)
                        _roots.operands[-1].append(value_138)
                        _roots.operands[0].append(value_138)
                        return value_138
                else:
                    pass
            with _roots.heap.statement_context:
                value_139 = local_t2p_l8140_9c520951ad_3.get()
                if value_139:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_140 = local_t2p_l8144_1010d18da4_33.get()
                                    value_141 = _Cell(value_140)
                                    value_142 = _Vector([value_141], 1)
                                    local_t2p_l8150_2c4a9c6955_142 = _roots.bind(_Cell(value_142))
                                finally:
                                    _roots.heap.poll()
                                value_144 = _roots.keep(local_t2p_l8150_2c4a9c6955_142)
                                value_145 = _roots.keep(value_144)
                            local_t2p_l8151_bd63e1409b_145 = _roots.bind(_Cell(value_145))
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l8152_893a3d0b0d_146 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_148 = local_t2p_l8152_893a3d0b0d_146
                                        value_149 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                        if value_149 is None:
                                            raise PortableFault(1, None)
                                        value_150 = value_149.get()
                                        value_151 = (value_150._fields[3].get() if value_150._addressed & (1 << 3) else value_150._fields[3])
                                        if value_151 is None:
                                            raise PortableFault(1, None)
                                        value_152 = value_151.get()
                                        value_153 = len(value_152.cells)
                                        value_154 = int(value_153) & ((1 << 64) - 1)
                                        value_155 = float(value_154)
                                        value_156 = value_148 < value_155
                                        value_157 = value_156
                                    finally:
                                        _roots.heap.poll()
                                    if not value_157:
                                        break
                                    try:
                                        def value_158():
                                            nonlocal local_t2p_l8142_6ccb26027d_23, local_t2p_l8148_5c627db171_106, local_t2p_l8152_893a3d0b0d_146
                                            with _roots.heap.statement_context:
                                                value_159 = local_t2p_l8151_bd63e1409b_145.get()
                                                _roots.operands[-1].append(value_159)
                                                if value_159 is None:
                                                    raise PortableFault(1, None)
                                                value_160 = value_159.get()
                                                _roots.operands[-1].append(value_160)
                                                value_161 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                                _roots.operands[-1].append(value_161)
                                                if value_161 is None:
                                                    raise PortableFault(1, None)
                                                value_162 = value_161.get()
                                                _roots.operands[-1].append(value_162)
                                                value_163 = (value_162._fields[3].get() if value_162._addressed & (1 << 3) else value_162._fields[3])
                                                _roots.operands[-1].append(value_163)
                                                if value_163 is None:
                                                    raise PortableFault(1, None)
                                                value_164 = value_163.get()
                                                _roots.operands[-1].append(value_164)
                                                value_165 = local_t2p_l8152_893a3d0b0d_146
                                                value_166 = _roots.keep(value_165)
                                                if math.isnan(value_166):
                                                    value_166 = 0
                                                elif math.isinf(value_166):
                                                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                                else:
                                                    value_166 = int(value_166)
                                                value_167 = int(value_166) & ((1 << 64) - 1)
                                                if value_167 < 0 or value_167 >= len(value_164.cells):
                                                    raise PortableFault(1, None)
                                                value_168 = value_164.cells[value_167].get()
                                                _roots.operands[-1].append(value_168)
                                                value_169 = _roots.keep(value_160.capacity)
                                                try:
                                                    value_160.cells.append(_Cell(value_168))
                                                    value_170 = _roots.keep(len(value_160.cells))
                                                    value_160.capacity = value_169 if value_170 <= value_169 else max(value_170, max(1, value_169 * 2))
                                                    if value_160.capacity != value_169:
                                                        value_160.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_158()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_171():
                                            nonlocal local_t2p_l8142_6ccb26027d_23, local_t2p_l8148_5c627db171_106, local_t2p_l8152_893a3d0b0d_146
                                            try:
                                                value_172 = local_t2p_l8152_893a3d0b0d_146
                                                value_173 = value_172 + 1.0
                                                local_t2p_l8152_893a3d0b0d_146 = value_173
                                            finally:
                                                _roots.heap.poll()
                                        value_171()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_174 = None
                            try:
                                value_176 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                if value_176 is None:
                                    raise PortableFault(1, None)
                                value_177 = value_176.get()
                                value_175 = value_177
                            except PortableFault as value_178:
                                value_174 = value_178
                                value_175 = None
                            value_179 = local_t2p_l8151_bd63e1409b_145.get()
                            if value_174 is not None:
                                raise value_174
                            value_175._cell(3).value = value_179
                        finally:
                            _roots.heap.poll()
                else:
                    with _roots.heap.statement_context:
                        value_180 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                        _roots.operands[-1].append(value_180)
                        if value_180 is None:
                            raise PortableFault(1, None)
                        value_181 = value_180.get()
                        _roots.operands[-1].append(value_181)
                        value_182 = (value_181._fields[3].get() if value_181._addressed & (1 << 3) else value_181._fields[3])
                        _roots.operands[-1].append(value_182)
                        if value_182 is None:
                            raise PortableFault(1, None)
                        value_183 = value_182.get()
                        _roots.operands[-1].append(value_183)
                        value_184 = local_t2p_l8144_1010d18da4_33.get()
                        _roots.operands[-1].append(value_184)
                        value_185 = _roots.keep(value_183.capacity)
                        try:
                            value_183.cells.append(_Cell(value_184))
                            value_186 = _roots.keep(len(value_183.cells))
                            value_183.capacity = value_185 if value_186 <= value_185 else max(value_186, max(1, value_185 * 2))
                            if value_183.capacity != value_185:
                                value_183.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
            try:
                value_187 = local_t2p_l8137_d119f785cd_0.get()
                value_188 = _storage._copy_37f69ecb266d05(value_187, False)
                _roots.operands[0].append(value_188)
                return value_188
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_on_7516____0310f43f09(state, local_t2p_l8153_014d97c1bb_0, local_t2p_l8154_239e9d8a2b_1):
    "Generated function: fn_t2p_rt_node_process_ts_on_7516____0310f43f09"
    with state._heap.frame(state, (local_t2p_l8153_014d97c1bb_0, local_t2p_l8154_239e9d8a2b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8153_014d97c1bb_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8154_239e9d8a2b_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16(state, value_5, value_7, value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_once_7610____941824c77d(state, local_t2p_l8155_fd43152087_0, local_t2p_l8156_4b41808f8c_1):
    "Generated function: fn_t2p_rt_node_process_ts_once_7610____941824c77d"
    with state._heap.frame(state, (local_t2p_l8155_fd43152087_0, local_t2p_l8156_4b41808f8c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8155_fd43152087_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8156_4b41808f8c_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16(state, value_5, value_7, value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_prepend_7705____7f9627cc39(state, local_t2p_l8157_aec20828a7_0, local_t2p_l8158_b75b7c2a9c_1):
    "Generated function: fn_t2p_rt_node_process_ts_prepend_7705____7f9627cc39"
    with state._heap.frame(state, (local_t2p_l8157_aec20828a7_0, local_t2p_l8158_b75b7c2a9c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8157_aec20828a7_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8158_b75b7c2a9c_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16(state, value_5, value_7, value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_prependOnce_7803__bbe7070a71(state, local_t2p_l8159_4c9e37d2da_0, local_t2p_l8160_fe6da1646d_1):
    "Generated function: fn_t2p_rt_node_process_ts_prependOnce_7803__bbe7070a71"
    with state._heap.frame(state, (local_t2p_l8159_4c9e37d2da_0, local_t2p_l8160_fe6da1646d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8159_4c9e37d2da_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8160_fe6da1646d_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_process_ts_add_5805____a0c09b4f16(state, value_5, value_7, value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670 = False
def fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670(state, local_t2p_l8161_e50a86ef0a_0, local_t2p_l8162_14ea660a1e_1):
    "Generated function: fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670"
    global _linked_fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670 = True
    with state._heap.frame(state, (local_t2p_l8161_e50a86ef0a_0, local_t2p_l8162_14ea660a1e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8161_e50a86ef0a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8162_14ea660a1e_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(1.0)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l8163_feb70e7cd7_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8163_feb70e7cd7_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_node_process_ts_validateListener__c68c3736f4(state, value_14)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8162_14ea660a1e_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(0.0)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d(state, value_20)
                local_t2p_l8164_6d1a8b9a1a_21 = value_21
            with _roots.heap.statement_context:
                try:
                    value_23 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_27 = len(value_26.cells)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_30 = value_29 - 1.0
                    local_t2p_l8165_eb4362d9ac_30 = value_30
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_32 = local_t2p_l8165_eb4362d9ac_30
                            value_33 = value_32 >= 0.0
                            value_34 = value_33
                        finally:
                            _roots.heap.poll()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    value_39 = local_t2p_l8165_eb4362d9ac_30
                                    value_40 = value_39
                                    if math.isnan(value_40):
                                        value_40 = 0
                                    elif math.isinf(value_40):
                                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                    else:
                                        value_40 = int(value_40)
                                    value_41 = int(value_40) & ((1 << 64) - 1)
                                    if value_41 < 0 or value_41 >= len(value_38.cells):
                                        raise PortableFault(1, None)
                                    value_42 = value_38.cells[value_41].get()
                                    local_t2p_l8166_b4a675747c_42 = _roots.bind(_Cell(value_42))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l8166_b4a675747c_42.get()
                                    _roots.operands[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _roots.operands[-1].append(value_45)
                                    value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                    value_47 = local_t2p_l8164_6d1a8b9a1a_21
                                    value_48 = value_46 == value_47
                                    value_49 = value_48
                                    if value_48:
                                        value_50 = local_t2p_l8166_b4a675747c_42.get()
                                        _roots.operands[-1].append(value_50)
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _roots.operands[-1].append(value_51)
                                        value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                        _roots.operands[-1].append(value_53)
                                        value_54 = local_t2p_l8163_feb70e7cd7_10.get()
                                        _roots.operands[-1].append(value_54)
                                        value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                        _roots.operands[-1].append(value_55)
                                        value_56 = _storage._equal_37f69ecb266d05(value_53, value_55)
                                        value_57 = value_56
                                        if not value_56:
                                            value_58 = local_t2p_l8166_b4a675747c_42.get()
                                            _roots.operands[-1].append(value_58)
                                            if value_58 is None:
                                                raise PortableFault(1, None)
                                            value_59 = value_58.get()
                                            _roots.operands[-1].append(value_59)
                                            value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                                            _roots.operands[-1].append(value_60)
                                            value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                            _roots.operands[-1].append(value_61)
                                            value_62 = _Cell(value_61)
                                            _roots.operands[-1].append(value_62)
                                            value_63 = fn_t2p_rt_node_process_ts_listenerProperty__0c56872647(state, value_62)
                                            _roots.operands[-1].append(value_63)
                                            value_64 = local_t2p_l8163_feb70e7cd7_10.get()
                                            _roots.operands[-1].append(value_64)
                                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                            _roots.operands[-1].append(value_65)
                                            value_66 = _storage._equal_37f69ecb266d05(value_63, value_65)
                                            value_57 = value_66
                                        value_49 = value_57
                                    if value_49:
                                        def value_67():
                                            nonlocal local_t2p_l8164_6d1a8b9a1a_21, local_t2p_l8165_eb4362d9ac_30
                                            with _roots.heap.statement_context:
                                                value_68 = local_t2p_l8165_eb4362d9ac_30
                                                value_69 = _Cell(value_68)
                                                _roots.operands[-1].append(value_69)
                                                value_70 = fn_t2p_rt_node_process_ts_removeAt_5609____08d9c3727f(state, value_69)
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_67()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_71 = local_t2p_l8165_eb4362d9ac_30
                                value_72 = value_71 - 1.0
                                local_t2p_l8165_eb4362d9ac_30 = value_72
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_73 = local_t2p_l8161_e50a86ef0a_0.get()
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _roots.operands[0].append(value_74)
                return value_74
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_removeAll_8339____973f8a8e16(state, local_t2p_l8167_d5fe5dd530_0, local_t2p_l8168_3fcd1cf3f4_1):
    "Generated function: fn_t2p_rt_node_process_ts_removeAll_8339____973f8a8e16"
    with state._heap.frame(state, (local_t2p_l8167_d5fe5dd530_0, local_t2p_l8168_3fcd1cf3f4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8167_d5fe5dd530_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8168_3fcd1cf3f4_1.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = _roots.keep(len(value_8.cells))
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_11 == 0.0
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _roots.keep(None)
                        try:
                            value_15 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                            _roots.operands[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _roots.operands[-1].append(value_16)
                            value_14 = value_16
                        except PortableFault as value_17:
                            value_13 = value_17
                            value_14 = None
                        with _roots.heap.scope_context:
                            try:
                                value_18 = _Vector([], 0)
                                local_t2p_l8169_51aa225b64_18 = _roots.bind(_Cell(value_18))
                            finally:
                                _roots.heap.poll()
                            value_20 = _roots.keep(local_t2p_l8169_51aa225b64_18)
                            value_21 = _roots.keep(value_20)
                        if value_13 is not None:
                            raise value_13
                        value_14._cell(3).value = value_21
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l8168_3fcd1cf3f4_1.get()
                            _roots.operands[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _roots.keep(0.0)
                            if math.isnan(value_24):
                                value_24 = 0
                            elif math.isinf(value_24):
                                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                            else:
                                value_24 = int(value_24)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            if value_25 < 0 or value_25 >= len(value_23.cells):
                                raise PortableFault(1, None)
                            value_26 = value_23.cells[value_25].get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d(state, value_28)
                            local_t2p_l8170_c118b531de_29 = value_29
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_31 = _Vector([], 0)
                                    local_t2p_l8171_71fcab0047_31 = _roots.bind(_Cell(value_31))
                                finally:
                                    _roots.heap.poll()
                                value_33 = _roots.keep(local_t2p_l8171_71fcab0047_31)
                                value_34 = _roots.keep(value_33)
                            local_t2p_l8172_51413ed529_34 = _roots.bind(_Cell(value_34))
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l8173_06491d5f19_35 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_37 = local_t2p_l8173_06491d5f19_35
                                        value_38 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = len(value_41.cells)
                                        value_43 = int(value_42) & ((1 << 64) - 1)
                                        value_44 = float(value_43)
                                        value_45 = value_37 < value_44
                                        value_46 = value_45
                                    finally:
                                        _roots.heap.poll()
                                    if not value_46:
                                        break
                                    try:
                                        def value_47():
                                            nonlocal local_t2p_l8170_c118b531de_29, local_t2p_l8173_06491d5f19_35
                                            with _roots.heap.statement_context:
                                                value_48 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                                _roots.operands[-1].append(value_48)
                                                if value_48 is None:
                                                    raise PortableFault(1, None)
                                                value_49 = value_48.get()
                                                _roots.operands[-1].append(value_49)
                                                value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                                                _roots.operands[-1].append(value_50)
                                                if value_50 is None:
                                                    raise PortableFault(1, None)
                                                value_51 = value_50.get()
                                                _roots.operands[-1].append(value_51)
                                                value_52 = local_t2p_l8173_06491d5f19_35
                                                value_53 = _roots.keep(value_52)
                                                if math.isnan(value_53):
                                                    value_53 = 0
                                                elif math.isinf(value_53):
                                                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                                else:
                                                    value_53 = int(value_53)
                                                value_54 = int(value_53) & ((1 << 64) - 1)
                                                if value_54 < 0 or value_54 >= len(value_51.cells):
                                                    raise PortableFault(1, None)
                                                value_55 = value_51.cells[value_54].get()
                                                _roots.operands[-1].append(value_55)
                                                if value_55 is None:
                                                    raise PortableFault(1, None)
                                                value_56 = value_55.get()
                                                _roots.operands[-1].append(value_56)
                                                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                                value_58 = local_t2p_l8170_c118b531de_29
                                                value_59 = value_57 != value_58
                                                if value_59:
                                                    with _roots.heap.statement_context:
                                                        value_60 = local_t2p_l8172_51413ed529_34.get()
                                                        _roots.operands[-1].append(value_60)
                                                        if value_60 is None:
                                                            raise PortableFault(1, None)
                                                        value_61 = value_60.get()
                                                        _roots.operands[-1].append(value_61)
                                                        value_62 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                                        _roots.operands[-1].append(value_62)
                                                        if value_62 is None:
                                                            raise PortableFault(1, None)
                                                        value_63 = value_62.get()
                                                        _roots.operands[-1].append(value_63)
                                                        value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                                                        _roots.operands[-1].append(value_64)
                                                        if value_64 is None:
                                                            raise PortableFault(1, None)
                                                        value_65 = value_64.get()
                                                        _roots.operands[-1].append(value_65)
                                                        value_66 = local_t2p_l8173_06491d5f19_35
                                                        value_67 = _roots.keep(value_66)
                                                        if math.isnan(value_67):
                                                            value_67 = 0
                                                        elif math.isinf(value_67):
                                                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                                        else:
                                                            value_67 = int(value_67)
                                                        value_68 = int(value_67) & ((1 << 64) - 1)
                                                        if value_68 < 0 or value_68 >= len(value_65.cells):
                                                            raise PortableFault(1, None)
                                                        value_69 = value_65.cells[value_68].get()
                                                        _roots.operands[-1].append(value_69)
                                                        value_70 = _roots.keep(value_61.capacity)
                                                        try:
                                                            value_61.cells.append(_Cell(value_69))
                                                            value_71 = _roots.keep(len(value_61.cells))
                                                            value_61.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                                                            if value_61.capacity != value_70:
                                                                value_61.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_47()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_72():
                                            nonlocal local_t2p_l8170_c118b531de_29, local_t2p_l8173_06491d5f19_35
                                            try:
                                                value_73 = local_t2p_l8173_06491d5f19_35
                                                value_74 = value_73 + 1.0
                                                local_t2p_l8173_06491d5f19_35 = value_74
                                            finally:
                                                _roots.heap.poll()
                                        value_72()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_75 = None
                            try:
                                value_77 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                value_76 = value_78
                            except PortableFault as value_79:
                                value_75 = value_79
                                value_76 = None
                            value_80 = local_t2p_l8172_51413ed529_34.get()
                            if value_75 is not None:
                                raise value_75
                            value_76._cell(3).value = value_80
                        finally:
                            _roots.heap.poll()
            try:
                value_81 = local_t2p_l8167_d5fe5dd530_0.get()
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[0].append(value_82)
                return value_82
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d = False
def fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d(state, local_t2p_l8174_938fcfe8f0_0, local_t2p_l8175_7588f7623b_1):
    "Generated function: fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d"
    global _linked_fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d = True
    with state._heap.frame(state, (local_t2p_l8174_938fcfe8f0_0, local_t2p_l8175_7588f7623b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8174_938fcfe8f0_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8175_7588f7623b_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(0.0)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d(state, value_11)
                local_t2p_l8176_8ff7ece96d_12 = value_12
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l8177_9adf056f4b_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l8177_9adf056f4b_14)
                    value_17 = _roots.keep(value_16)
                local_t2p_l8178_5e815b8438_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l8179_2e339cbd8d_19 = _roots.bind(_Cell(value_19))
                    finally:
                        _roots.heap.poll()
                    value_21 = _roots.keep(local_t2p_l8179_2e339cbd8d_19)
                    value_22 = _roots.keep(value_21)
                local_t2p_l8180_88f9e7d240_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8181_ca775cce7e_23 = 1.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l8181_ca775cce7e_23
                            value_26 = local_t2p_l8175_7588f7623b_1.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            _roots.heap.poll()
                        if not value_32:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l8180_88f9e7d240_22.get()
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l8175_7588f7623b_1.get()
                                _roots.operands[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l8181_ca775cce7e_23
                                value_38 = _roots.keep(value_37)
                                if math.isnan(value_38):
                                    value_38 = 0
                                elif math.isinf(value_38):
                                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                else:
                                    value_38 = int(value_38)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                if value_39 < 0 or value_39 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_40 = value_36.cells[value_39].get()
                                _roots.operands[-1].append(value_40)
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                _roots.operands[-1].append(value_41)
                                value_42 = _roots.keep(value_34.capacity)
                                try:
                                    value_34.cells.append(_Cell(value_41))
                                    value_43 = _roots.keep(len(value_34.cells))
                                    value_34.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                                    if value_34.capacity != value_42:
                                        value_34.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_44 = local_t2p_l8181_ca775cce7e_23
                                value_45 = value_44 + 1.0
                                local_t2p_l8181_ca775cce7e_23 = value_45
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8182_7b0bbe03b3_45 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_47 = local_t2p_l8182_7b0bbe03b3_45
                            value_48 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = len(value_51.cells)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            value_54 = float(value_53)
                            value_55 = value_47 < value_54
                            value_56 = value_55
                        finally:
                            _roots.heap.poll()
                        if not value_56:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_57 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                _roots.operands[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _roots.operands[-1].append(value_58)
                                value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                                _roots.operands[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _roots.operands[-1].append(value_60)
                                value_61 = local_t2p_l8182_7b0bbe03b3_45
                                value_62 = _roots.keep(value_61)
                                if math.isnan(value_62):
                                    value_62 = 0
                                elif math.isinf(value_62):
                                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                else:
                                    value_62 = int(value_62)
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                if value_63 < 0 or value_63 >= len(value_60.cells):
                                    raise PortableFault(1, None)
                                value_64 = value_60.cells[value_63].get()
                                _roots.operands[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                value_67 = local_t2p_l8176_8ff7ece96d_12
                                value_68 = value_66 == value_67
                                if value_68:
                                    with _roots.heap.statement_context:
                                        value_69 = local_t2p_l8178_5e815b8438_17.get()
                                        _roots.operands[-1].append(value_69)
                                        if value_69 is None:
                                            raise PortableFault(1, None)
                                        value_70 = value_69.get()
                                        _roots.operands[-1].append(value_70)
                                        value_71 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                        _roots.operands[-1].append(value_71)
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        _roots.operands[-1].append(value_72)
                                        value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                                        _roots.operands[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _roots.operands[-1].append(value_74)
                                        value_75 = local_t2p_l8182_7b0bbe03b3_45
                                        value_76 = _roots.keep(value_75)
                                        if math.isnan(value_76):
                                            value_76 = 0
                                        elif math.isinf(value_76):
                                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                        else:
                                            value_76 = int(value_76)
                                        value_77 = int(value_76) & ((1 << 64) - 1)
                                        if value_77 < 0 or value_77 >= len(value_74.cells):
                                            raise PortableFault(1, None)
                                        value_78 = value_74.cells[value_77].get()
                                        _roots.operands[-1].append(value_78)
                                        if value_78 is None:
                                            raise PortableFault(1, None)
                                        value_79 = value_78.get()
                                        _roots.operands[-1].append(value_79)
                                        value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                                        _roots.operands[-1].append(value_80)
                                        value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                        _roots.operands[-1].append(value_81)
                                        value_82 = _roots.keep(value_70.capacity)
                                        try:
                                            value_70.cells.append(_Cell(value_81))
                                            value_83 = _roots.keep(len(value_70.cells))
                                            value_70.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                                            if value_70.capacity != value_82:
                                                value_70.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_84 = local_t2p_l8182_7b0bbe03b3_45
                                value_85 = value_84 + 1.0
                                local_t2p_l8182_7b0bbe03b3_45 = value_85
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8183_fe8afed57b_85 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_87 = local_t2p_l8183_fe8afed57b_85
                            value_88 = local_t2p_l8178_5e815b8438_17.get()
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.get()
                            value_90 = len(value_89.cells)
                            value_91 = int(value_90) & ((1 << 64) - 1)
                            value_92 = float(value_91)
                            value_93 = value_87 < value_92
                            value_94 = value_93
                        finally:
                            _roots.heap.poll()
                        if not value_94:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_95 = local_t2p_l8178_5e815b8438_17.get()
                                _roots.operands[-1].append(value_95)
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95.get()
                                _roots.operands[-1].append(value_96)
                                value_97 = local_t2p_l8183_fe8afed57b_85
                                value_98 = _roots.keep(value_97)
                                if math.isnan(value_98):
                                    value_98 = 0
                                elif math.isinf(value_98):
                                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                                else:
                                    value_98 = int(value_98)
                                value_99 = int(value_98) & ((1 << 64) - 1)
                                if value_99 < 0 or value_99 >= len(value_96.cells):
                                    raise PortableFault(1, None)
                                value_100 = value_96.cells[value_99].get()
                                _roots.operands[-1].append(value_100)
                                value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _roots.operands[-1].append(value_102)
                                value_103 = local_t2p_l8174_938fcfe8f0_0.get()
                                _roots.operands[-1].append(value_103)
                                value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                _roots.operands[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _roots.operands[-1].append(value_105)
                                value_106 = local_t2p_l8180_88f9e7d240_22.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _roots.operands[-1].append(value_107)
                                value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_102, value_105, value_107)
                                _roots.operands[-1].append(value_108)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_109 = local_t2p_l8183_fe8afed57b_85
                                value_110 = value_109 + 1.0
                                local_t2p_l8183_fe8afed57b_85 = value_110
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_111 = local_t2p_l8178_5e815b8438_17.get()
                _roots.operands[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _roots.operands[-1].append(value_112)
                value_113 = _roots.keep(len(value_112.cells))
                value_114 = int(value_113) & ((1 << 64) - 1)
                value_115 = float(value_114)
                value_116 = value_115 != 0.0
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_117)
                _roots.operands[-1].append(value_118)
                _roots.operands[0].append(value_118)
                return value_118
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_listeners_9223____858d2a93bc = False
def fn_t2p_rt_node_process_ts_listeners_9223____858d2a93bc(state, local_t2p_l8184_485f602eec_0, local_t2p_l8185_e5585c0f4e_1, local_t2p_l8186_70109fc231_2):
    "Generated function: fn_t2p_rt_node_process_ts_listeners_9223____858d2a93bc"
    global _linked_fn_t2p_rt_node_process_ts_listeners_9223____858d2a93bc, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_process_ts_listeners_9223____858d2a93bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_process_ts_listeners_9223____858d2a93bc = True
    with state._heap.frame(state, (local_t2p_l8184_485f602eec_0, local_t2p_l8185_e5585c0f4e_1, local_t2p_l8186_70109fc231_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8184_485f602eec_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff(state, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8185_e5585c0f4e_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d(state, value_12)
                local_t2p_l8187_625b06f8d2_13 = value_13
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l8188_d12727f7cc_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l8188_d12727f7cc_15)
                    value_18 = _roots.keep(value_17)
                local_t2p_l8189_ab41a7b3b7_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8190_8298c5001a_19 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l8190_8298c5001a_19
                            value_22 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_21 < value_28
                            value_30 = value_29
                        finally:
                            _roots.heap.poll()
                        if not value_30:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_31 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l8190_8298c5001a_19
                                value_36 = _roots.keep(value_35)
                                if math.isnan(value_36):
                                    value_36 = 0
                                elif math.isinf(value_36):
                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                else:
                                    value_36 = int(value_36)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                if value_37 < 0 or value_37 >= len(value_34.cells):
                                    raise PortableFault(1, None)
                                value_38 = value_34.cells[value_37].get()
                                _roots.operands[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                                value_41 = local_t2p_l8187_625b06f8d2_13
                                value_42 = value_40 == value_41
                                if value_42:
                                    with _roots.heap.statement_context:
                                        value_43 = local_t2p_l8189_ab41a7b3b7_18.get()
                                        _roots.operands[-1].append(value_43)
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _roots.operands[-1].append(value_44)
                                        value_45 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                        _roots.operands[-1].append(value_45)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _roots.operands[-1].append(value_46)
                                        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                                        _roots.operands[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _roots.operands[-1].append(value_48)
                                        value_49 = local_t2p_l8190_8298c5001a_19
                                        value_50 = _roots.keep(value_49)
                                        if math.isnan(value_50):
                                            value_50 = 0
                                        elif math.isinf(value_50):
                                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                        else:
                                            value_50 = int(value_50)
                                        value_51 = int(value_50) & ((1 << 64) - 1)
                                        if value_51 < 0 or value_51 >= len(value_48.cells):
                                            raise PortableFault(1, None)
                                        value_52 = value_48.cells[value_51].get()
                                        _roots.operands[-1].append(value_52)
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _roots.operands[-1].append(value_53)
                                        value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                                        _roots.operands[-1].append(value_54)
                                        value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                        _roots.operands[-1].append(value_55)
                                        value_56 = _roots.keep(value_44.capacity)
                                        try:
                                            value_44.cells.append(_Cell(value_55))
                                            value_57 = _roots.keep(len(value_44.cells))
                                            value_44.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                            if value_44.capacity != value_56:
                                                value_44.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_58 = local_t2p_l8190_8298c5001a_19
                                value_59 = value_58 + 1.0
                                local_t2p_l8190_8298c5001a_19 = value_59
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_60 = local_t2p_l8186_70109fc231_2.get()
                value_61 = _roots.keep(not (value_60))
                if value_61:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l8191_97dc9190e5_61 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_63 = local_t2p_l8191_97dc9190e5_61
                                    value_64 = local_t2p_l8189_ab41a7b3b7_18.get()
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    value_66 = len(value_65.cells)
                                    value_67 = int(value_66) & ((1 << 64) - 1)
                                    value_68 = float(value_67)
                                    value_69 = value_63 < value_68
                                    value_70 = value_69
                                finally:
                                    _roots.heap.poll()
                                if not value_70:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_71 = local_t2p_l8189_ab41a7b3b7_18.get()
                                            _roots.operands[-1].append(value_71)
                                            if value_71 is None:
                                                raise PortableFault(1, None)
                                            value_72 = value_71.get()
                                            _roots.operands[-1].append(value_72)
                                            value_73 = local_t2p_l8191_97dc9190e5_61
                                            value_74 = _roots.keep(value_73)
                                            if math.isnan(value_74):
                                                value_74 = 0
                                            elif math.isinf(value_74):
                                                value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                            else:
                                                value_74 = int(value_74)
                                            value_75 = int(value_74) & ((1 << 64) - 1)
                                            if value_75 < 0 or value_75 >= len(value_72.cells):
                                                raise PortableFault(1, None)
                                            value_76 = value_72.cells[value_75].get()
                                            _roots.operands[-1].append(value_76)
                                            value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                            _roots.operands[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _roots.operands[-1].append(value_78)
                                            value_79 = fn_t2p_rt_node_process_ts_listenerProperty__0c56872647(state, value_78)
                                            _roots.operands[-1].append(value_79)
                                            local_t2p_l8192_77a9ed2941_79 = _roots.bind(_Cell(value_79))
                                        with _roots.heap.statement_context:
                                            value_81 = local_t2p_l8189_ab41a7b3b7_18.get()
                                            _roots.operands[-1].append(value_81)
                                            if value_81 is None:
                                                raise PortableFault(1, None)
                                            value_82 = value_81.get()
                                            _roots.operands[-1].append(value_82)
                                            value_83 = _roots.keep(len(value_82.cells))
                                            value_84 = int(value_83) & ((1 << 64) - 1)
                                            value_85 = float(value_84)
                                            value_86 = value_85 == 1.0
                                            if value_86:
                                                value_88 = local_t2p_l8192_77a9ed2941_79.get()
                                                _roots.operands[-1].append(value_88)
                                                value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                                                _roots.operands[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _roots.operands[-1].append(value_90)
                                                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_90)
                                                value_87 = value_91
                                            else:
                                                value_92 = local_t2p_l8192_77a9ed2941_79.get()
                                                _roots.operands[-1].append(value_92)
                                                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                                _roots.operands[-1].append(value_93)
                                                value_94 = _Cell(value_93)
                                                _roots.operands[-1].append(value_94)
                                                value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_94)
                                                value_87 = value_95
                                            if value_87:
                                                def value_96():
                                                    nonlocal local_t2p_l8187_625b06f8d2_13, local_t2p_l8191_97dc9190e5_61
                                                    try:
                                                        value_97 = None
                                                        try:
                                                            value_99 = local_t2p_l8189_ab41a7b3b7_18.get()
                                                            if value_99 is None:
                                                                raise PortableFault(1, None)
                                                            value_100 = value_99.get()
                                                            value_98 = value_100
                                                        except PortableFault as value_101:
                                                            value_97 = value_101
                                                            value_98 = None
                                                        value_102 = local_t2p_l8191_97dc9190e5_61
                                                        value_103 = value_102
                                                        if math.isnan(value_103):
                                                            value_103 = 0
                                                        elif math.isinf(value_103):
                                                            value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                                                        else:
                                                            value_103 = int(value_103)
                                                        value_104 = int(value_103) & ((1 << 64) - 1)
                                                        value_105 = local_t2p_l8192_77a9ed2941_79.get()
                                                        value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                                        if value_97 is not None:
                                                            raise value_97
                                                        if value_104 < 0 or value_104 >= len(value_98.cells):
                                                            raise PortableFault(1, None)
                                                        value_98.cells[value_104].value = _storage._store_37f69ecb266d05(value_98.cells[value_104].value, value_106)
                                                    finally:
                                                        _roots.heap.poll()
                                                value_96()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_107 = local_t2p_l8191_97dc9190e5_61
                                        value_108 = value_107 + 1.0
                                        local_t2p_l8191_97dc9190e5_61 = value_108
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_109 = local_t2p_l8189_ab41a7b3b7_18.get()
                _roots.operands[-1].append(value_109)
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_110)
                _roots.operands[-1].append(value_111)
                _roots.operands[0].append(value_111)
                return value_111
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_plainListeners_98_a5fae27edd(state, local_t2p_l8193_53396318bb_0, local_t2p_l8194_60c22d6665_1):
    "Generated function: fn_t2p_rt_node_process_ts_plainListeners_98_a5fae27edd"
    with state._heap.frame(state, (local_t2p_l8193_53396318bb_0, local_t2p_l8194_60c22d6665_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8193_53396318bb_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8194_60c22d6665_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_node_process_ts_listeners_9223____858d2a93bc(state, value_5, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_rawListeners_9955_1c2fb04a92(state, local_t2p_l8195_3ff67a1477_0, local_t2p_l8196_99195b8373_1):
    "Generated function: fn_t2p_rt_node_process_ts_rawListeners_9955_1c2fb04a92"
    with state._heap.frame(state, (local_t2p_l8195_3ff67a1477_0, local_t2p_l8196_99195b8373_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8195_3ff67a1477_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8196_99195b8373_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_node_process_ts_listeners_9223____858d2a93bc(state, value_5, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b = False
def fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b(state, local_t2p_l8197_8a9e2738e9_0, local_t2p_l8198_4b6dc1237f_1):
    "Generated function: fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b"
    global _linked_fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b = True
    with state._heap.frame(state, (local_t2p_l8197_8a9e2738e9_0, local_t2p_l8198_4b6dc1237f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8197_8a9e2738e9_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_node_process_ts_requireReceiver_4_b2861253ff(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8198_4b6dc1237f_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(0.0)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_node_process_ts_eventName_4685____5f2e12cb3d(state, value_11)
                local_t2p_l8199_84ddb3aeb2_12 = value_12
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8198_4b6dc1237f_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(1.0)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l8200_044d4b77bf_17 = _roots.bind(_Cell(value_17))
            try:
                value_19 = local_t2p_l8200_044d4b77bf_17.get()
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, None)
                value_21 = value_20 == 0
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l8200_044d4b77bf_17.get()
                    value_24 = _storage._read_tag_37f69ecb266d05(value_23, None)
                    value_25 = value_24 == 1
                    value_22 = value_25
                local_t2p_l8201_9496e6aad4_25 = value_22
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l8202_11e35848a8_26 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8203_14ea8f9910_27 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_29 = local_t2p_l8203_14ea8f9910_27
                            value_30 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_29 < value_36
                            value_38 = value_37
                        finally:
                            _roots.heap.poll()
                        if not value_38:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_39 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = local_t2p_l8203_14ea8f9910_27
                                    value_44 = value_43
                                    if math.isnan(value_44):
                                        value_44 = 0
                                    elif math.isinf(value_44):
                                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                    else:
                                        value_44 = int(value_44)
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_45 < 0 or value_45 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_46 = value_42.cells[value_45].get()
                                    local_t2p_l8204_d8774e0c97_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_48 = local_t2p_l8204_d8774e0c97_46.get()
                                    _roots.operands[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                    value_51 = local_t2p_l8199_84ddb3aeb2_12
                                    value_52 = value_50 == value_51
                                    value_53 = value_52
                                    if value_52:
                                        value_54 = local_t2p_l8201_9496e6aad4_25
                                        value_55 = value_54
                                        if not value_54:
                                            value_56 = local_t2p_l8204_d8774e0c97_46.get()
                                            _roots.operands[-1].append(value_56)
                                            if value_56 is None:
                                                raise PortableFault(1, None)
                                            value_57 = value_56.get()
                                            _roots.operands[-1].append(value_57)
                                            value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                                            _roots.operands[-1].append(value_58)
                                            value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                            _roots.operands[-1].append(value_59)
                                            value_60 = local_t2p_l8200_044d4b77bf_17.get()
                                            _roots.operands[-1].append(value_60)
                                            value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                            _roots.operands[-1].append(value_61)
                                            value_62 = _storage._equal_37f69ecb266d05(value_59, value_61)
                                            value_55 = value_62
                                        value_63 = value_55
                                        if not value_55:
                                            value_64 = local_t2p_l8204_d8774e0c97_46.get()
                                            _roots.operands[-1].append(value_64)
                                            if value_64 is None:
                                                raise PortableFault(1, None)
                                            value_65 = value_64.get()
                                            _roots.operands[-1].append(value_65)
                                            value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                                            _roots.operands[-1].append(value_66)
                                            value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                            _roots.operands[-1].append(value_67)
                                            value_68 = _Cell(value_67)
                                            _roots.operands[-1].append(value_68)
                                            value_69 = fn_t2p_rt_node_process_ts_listenerProperty__0c56872647(state, value_68)
                                            _roots.operands[-1].append(value_69)
                                            value_70 = _Cell(value_69)
                                            _roots.operands[-1].append(value_70)
                                            value_71 = local_t2p_l8200_044d4b77bf_17.get()
                                            _roots.operands[-1].append(value_71)
                                            value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                            _roots.operands[-1].append(value_72)
                                            value_73 = _Cell(value_72)
                                            _roots.operands[-1].append(value_73)
                                            value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_70, value_73)
                                            value_63 = value_74
                                        value_53 = value_63
                                    if value_53:
                                        def value_75():
                                            nonlocal local_t2p_l8199_84ddb3aeb2_12, local_t2p_l8201_9496e6aad4_25, local_t2p_l8202_11e35848a8_26, local_t2p_l8203_14ea8f9910_27
                                            try:
                                                value_76 = local_t2p_l8202_11e35848a8_26
                                                value_77 = value_76 + 1.0
                                                local_t2p_l8202_11e35848a8_26 = value_77
                                            finally:
                                                _roots.heap.poll()
                                        value_75()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_78 = local_t2p_l8203_14ea8f9910_27
                                value_79 = value_78 + 1.0
                                local_t2p_l8203_14ea8f9910_27 = value_79
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_80 = local_t2p_l8202_11e35848a8_26
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_81)
                _roots.operands[-1].append(value_82)
                _roots.operands[0].append(value_82)
                return value_82
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25 = False
def fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25(state) -> None:
    "Generated function: fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25"
    global _linked_fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_afafec92a2a5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_1 = True
                        finally:
                            _roots.heap.poll()
                        if not value_1:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_2 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                _roots.operands[-1].append(value_2)
                                if value_2 is None:
                                    raise PortableFault(1, None)
                                value_3 = value_2.get()
                                _roots.operands[-1].append(value_3)
                                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                                _roots.operands[-1].append(value_4)
                                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                                _roots.operands[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _roots.operands[-1].append(value_6)
                                value_7 = _Cell("emit")
                                _roots.operands[-1].append(value_7)
                                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                                _roots.operands[-1].append(value_8)
                                value_9 = _Cell(value_8)
                                _roots.operands[-1].append(value_9)
                                value_10 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                                _roots.operands[-1].append(value_10)
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                _roots.operands[-1].append(value_11)
                                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                                _roots.operands[-1].append(value_12)
                                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell("emit")
                                _roots.operands[-1].append(value_15)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_16 = _Cell("beforeExit")
                                        _roots.operands[-1].append(value_16)
                                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_16)
                                        _roots.operands[-1].append(value_17)
                                        value_18 = _Cell(value_17)
                                        _roots.operands[-1].append(value_18)
                                        value_19 = fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad(state)
                                        _roots.operands[-1].append(value_19)
                                        value_20 = _Cell(value_19)
                                        _roots.operands[-1].append(value_20)
                                        value_21 = _roots.keep(_Vector([value_18, value_20], 2))
                                        local_t2p_l8205_00a5024978_21 = _roots.bind(_Cell(value_21))
                                    value_23 = _roots.keep(local_t2p_l8205_00a5024978_21)
                                    value_24 = _roots.keep(value_23)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_9, value_14, value_15, value_25)
                                _roots.operands[-1].append(value_26)
                            with _roots.heap.statement_context:
                                value_27 = _Cell(False)
                                _roots.operands[-1].append(value_27)
                                value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsRunHostSession_290528___ce8604ea35(state, value_27)
                                value_29 = _roots.keep(not (value_28))
                                if value_29:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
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
            with _roots.heap.statement_context:
                value_30 = _Cell(True)
                _roots.operands[-1].append(value_30)
                value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512(state, value_30)
            try:
                value_32 = None
                try:
                    value_34 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                if value_32 is not None:
                    raise value_32
                value_33._cell(2).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_37 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _roots.operands[-1].append(value_38)
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                _roots.operands[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell("emit")
                _roots.operands[-1].append(value_42)
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_41, value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _roots.operands[-1].append(value_46)
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                _roots.operands[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell("emit")
                _roots.operands[-1].append(value_50)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_51 = _Cell("exit")
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = fn_t2p_rt_node_process_ts_codeOrZero_2928___38834499ad(state)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = _roots.keep(_Vector([value_53, value_55], 2))
                        local_t2p_l8206_44668fb412_56 = _roots.bind(_Cell(value_56))
                    value_58 = _roots.keep(local_t2p_l8206_44668fb412_56)
                    value_59 = _roots.keep(value_58)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_44, value_49, value_50, value_60)
                _roots.operands[-1].append(value_61)
            with _roots.heap.statement_context:
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
            with _roots.heap.statement_context:
                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16(state)
            with _roots.heap.statement_context:
                value_64 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessFinish_25611a6807(state)
            with _roots.heap.statement_context:
                value_65 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _roots.operands[-1].append(value_66)
                value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                _roots.operands[-1].append(value_67)
                value_68 = _storage._read_tag_37f69ecb266d05(value_67, _roots.operands[-1])
                value_69 = value_68 == 3
                if value_69:
                    value_71 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                    _roots.operands[-1].append(value_71)
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71.get()
                    _roots.operands[-1].append(value_72)
                    value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                    _roots.operands[-1].append(value_73)
                    if value_73.tag != 3:
                        raise PortableFault(1, None)
                    value_74 = value_73._read(0)
                    value_70 = value_74
                else:
                    value_70 = 0.0
                local_t2p_l8207_56b9739dce_74 = value_70
            with _roots.heap.statement_context:
                value_76 = local_t2p_l8207_56b9739dce_74
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessExit_5_fac4363a23(state, value_77)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_jsNodePlatform_11_ffbdaf646d = False
def fn_t2p_rt_node_process_ts_jsNodePlatform_11_ffbdaf646d(state) -> str:
    "Generated function: fn_t2p_rt_node_process_ts_jsNodePlatform_11_ffbdaf646d"
    global _linked_fn_t2p_rt_node_process_ts_jsNodePlatform_11_ffbdaf646d, unit_73e301235121, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_process_ts_jsNodePlatform_11_ffbdaf646d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_process_ts_jsNodePlatform_11_ffbdaf646d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                local_t2p_l8208_08ba88286e_1 = value_1
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8208_08ba88286e_1
                value_4 = value_3 == "linux"
                if value_4:
                    try:
                        return "linux"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8208_08ba88286e_1
                value_6 = value_5 == "macos"
                if value_6:
                    try:
                        return "darwin"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8208_08ba88286e_1
                value_8 = value_7 == "windows"
                if value_8:
                    try:
                        return "win32"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = _Cell("t2p: executing-provider platform has no admitted Node binding")
                _roots.operands[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                _roots.operands[-1].append(value_10)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c = False
def fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c(state):
    "Generated function: fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c"
    global _linked_fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_8829d4be70b3, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_afafec92a2a5, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_environment_6e3c00263a as unit_8829d4be70b3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = (value_2._fields[0].get() if value_2._addressed & (1 << 0) else value_2._fields[0])
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                if value_5:
                    try:
                        value_6 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[0].append(value_9)
                        return value_9
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = fn_t2p_rt_node_process_ts_jsNodePlatform_11_ffbdaf646d(state)
                local_t2p_l8209_5235ea9694_10 = value_10
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_12 = [_Cell(item) for item in ("on", "addListener", "once", "prependListener", "prependOnceListener", "removeListener", "off", "removeAllListeners", "emit", "listeners", "rawListeners", "listenerCount", "toString", "valueOf", "hasOwnProperty", "propertyIsEnumerable",)]
                        value_13 = _Vector(value_12, 16)
                        local_t2p_l8210_fdf0854530_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l8210_fdf0854530_13)
                    value_16 = _roots.keep(value_15)
                local_t2p_l8211_f21cbd0833_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_18 = [_Cell(item) for item in ("exit", "reallyExit", "exitCode", "_exiting", "cwd", "pid", "env", "platform",)]
                        value_19 = _Vector(value_18, 8)
                        local_t2p_l8212_a84106ae79_19 = _roots.bind(_Cell(value_19))
                    finally:
                        _roots.heap.poll()
                    value_21 = _roots.keep(local_t2p_l8212_a84106ae79_19)
                    value_22 = _roots.keep(value_21)
                local_t2p_l8213_7c797134c0_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8214_bc872c151e_23 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l8214_bc872c151e_23
                            value_26 = local_t2p_l8211_f21cbd0833_16.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            _roots.heap.poll()
                        if not value_32:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l8213_7c797134c0_22.get()
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l8211_f21cbd0833_16.get()
                                _roots.operands[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l8214_bc872c151e_23
                                value_38 = _roots.keep(value_37)
                                if math.isnan(value_38):
                                    value_38 = 0
                                elif math.isinf(value_38):
                                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                else:
                                    value_38 = int(value_38)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                if value_39 < 0 or value_39 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_40 = value_36.cells[value_39].get()
                                value_41 = _roots.keep(value_34.capacity)
                                try:
                                    value_34.cells.append(_Cell(value_40))
                                    value_42 = _roots.keep(len(value_34.cells))
                                    value_34.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                    if value_34.capacity != value_41:
                                        value_34.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l8214_bc872c151e_23
                                value_44 = value_43 + 1.0
                                local_t2p_l8214_bc872c151e_23 = value_44
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_45 = _Cell("platform")
                        value_46 = _Vector([value_45], 1)
                        local_t2p_l8215_8f35a568b1_46 = _roots.bind(_Cell(value_46))
                    finally:
                        _roots.heap.poll()
                    value_48 = _roots.keep(local_t2p_l8215_8f35a568b1_46)
                    value_49 = _roots.keep(value_48)
                local_t2p_l8216_c308b55845_49 = _roots.bind(_Cell(value_49))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8217_0d6e487bc5_50 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_52 = local_t2p_l8217_0d6e487bc5_50
                            value_53 = local_t2p_l8211_f21cbd0833_16.get()
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            value_55 = len(value_54.cells)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            value_57 = float(value_56)
                            value_58 = value_52 < value_57
                            value_59 = value_58
                        finally:
                            _roots.heap.poll()
                        if not value_59:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_60 = local_t2p_l8216_c308b55845_49.get()
                                _roots.operands[-1].append(value_60)
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _roots.operands[-1].append(value_61)
                                value_62 = local_t2p_l8211_f21cbd0833_16.get()
                                _roots.operands[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = local_t2p_l8217_0d6e487bc5_50
                                value_65 = _roots.keep(value_64)
                                if math.isnan(value_65):
                                    value_65 = 0
                                elif math.isinf(value_65):
                                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                else:
                                    value_65 = int(value_65)
                                value_66 = int(value_65) & ((1 << 64) - 1)
                                if value_66 < 0 or value_66 >= len(value_63.cells):
                                    raise PortableFault(1, None)
                                value_67 = value_63.cells[value_66].get()
                                value_68 = _roots.keep(value_61.capacity)
                                try:
                                    value_61.cells.append(_Cell(value_67))
                                    value_69 = _roots.keep(len(value_61.cells))
                                    value_61.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                    if value_61.capacity != value_68:
                                        value_61.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_70 = local_t2p_l8217_0d6e487bc5_50
                                value_71 = value_70 + 1.0
                                local_t2p_l8217_0d6e487bc5_50 = value_71
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_72 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_72)
                value_73 = value_72
                _roots.operands[-1].append(value_73)
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_73,))
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell("Node EventEmitter.prototype")
                _roots.operands[-1].append(value_76)
                value_77 = local_t2p_l8216_c308b55845_49.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(False)
                _roots.operands[-1].append(value_79)
                value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_75, value_76, value_78, value_79)
                _roots.operands[-1].append(value_80)
                local_t2p_l8218_d7067410e4_80 = _roots.bind(_Cell(value_80))
            with _roots.heap.statement_context:
                value_82 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_82)
                value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell("Node process.prototype")
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l8216_c308b55845_49.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(False)
                _roots.operands[-1].append(value_88)
                value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_84, value_85, value_87, value_88)
                _roots.operands[-1].append(value_89)
                local_t2p_l8219_3824b3eebe_89 = _roots.bind(_Cell(value_89))
            with _roots.heap.statement_context:
                value_91 = local_t2p_l8219_3824b3eebe_89.get()
                _roots.operands[-1].append(value_91)
                value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell("Node process")
                _roots.operands[-1].append(value_94)
                value_95 = local_t2p_l8213_7c797134c0_22.get()
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(False)
                _roots.operands[-1].append(value_97)
                value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_93, value_94, value_96, value_97)
                _roots.operands[-1].append(value_98)
                local_t2p_l8220_4a2231925f_98 = _roots.bind(_Cell(value_98))
            with _roots.heap.statement_context:
                value_100 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_100)
                value_101 = _storage._read_tag_37f69ecb266d05(value_100, _roots.operands[-1])
                value_102 = value_101 != 6
                value_103 = value_102
                if not value_102:
                    value_104 = local_t2p_l8220_4a2231925f_98.get()
                    _roots.operands[-1].append(value_104)
                    value_105 = _storage._read_tag_37f69ecb266d05(value_104, _roots.operands[-1])
                    value_106 = value_105 != 6
                    value_103 = value_106
                if value_103:
                    with _roots.heap.statement_context:
                        value_107 = _Cell("t2p: missing Node process object")
                        _roots.operands[-1].append(value_107)
                        value_108 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_107)
                        _roots.operands[-1].append(value_108)
                        _roots.operands[0].append(value_108)
                        return value_108
                else:
                    pass
            with _roots.heap.statement_context:
                value_109 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_109)
                value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_112 = _Cell("toPrimitive")
                        _roots.operands[-1].append(value_112)
                        value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_112)
                        _roots.operands[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = _Cell("toStringTag")
                        _roots.operands[-1].append(value_115)
                        value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_115)
                        _roots.operands[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _roots.operands[-1].append(value_117)
                        value_118 = _roots.keep(_Vector([value_114, value_117], 2))
                        local_t2p_l8221_d6c2360524_118 = _roots.bind(_Cell(value_118))
                    value_120 = _roots.keep(local_t2p_l8221_d6c2360524_118)
                    value_121 = _roots.keep(value_120)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                value_123 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_111, value_122)
                _roots.operands[-1].append(value_123)
            with _roots.heap.statement_context:
                value_124 = local_t2p_l8219_3824b3eebe_89.get()
                _roots.operands[-1].append(value_124)
                value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                _roots.operands[-1].append(value_125)
                value_126 = _Cell(value_125)
                _roots.operands[-1].append(value_126)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_127 = _Cell("toPrimitive")
                        _roots.operands[-1].append(value_127)
                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_127)
                        _roots.operands[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell("toStringTag")
                        _roots.operands[-1].append(value_130)
                        value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_130)
                        _roots.operands[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _roots.operands[-1].append(value_132)
                        value_133 = _roots.keep(_Vector([value_129, value_132], 2))
                        local_t2p_l8222_5fb02a4a3e_133 = _roots.bind(_Cell(value_133))
                    value_135 = _roots.keep(local_t2p_l8222_5fb02a4a3e_133)
                    value_136 = _roots.keep(value_135)
                value_137 = _Cell(value_136)
                _roots.operands[-1].append(value_137)
                value_138 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_126, value_137)
                _roots.operands[-1].append(value_138)
            with _roots.heap.statement_context:
                value_139 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_139)
                value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                _roots.operands[-1].append(value_140)
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_142 = _Cell("toPrimitive")
                        _roots.operands[-1].append(value_142)
                        value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_142)
                        _roots.operands[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _roots.operands[-1].append(value_144)
                        value_145 = _Cell("toStringTag")
                        _roots.operands[-1].append(value_145)
                        value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_145)
                        _roots.operands[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _roots.operands[-1].append(value_147)
                        value_148 = _roots.keep(_Vector([value_144, value_147], 2))
                        local_t2p_l8223_245bdf4cf6_148 = _roots.bind(_Cell(value_148))
                    value_150 = _roots.keep(local_t2p_l8223_245bdf4cf6_148)
                    value_151 = _roots.keep(value_150)
                value_152 = _Cell(value_151)
                _roots.operands[-1].append(value_152)
                value_153 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_141, value_152)
                _roots.operands[-1].append(value_153)
            try:
                value_154 = None
                try:
                    value_156 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                    if value_156 is None:
                        raise PortableFault(1, None)
                    value_157 = value_156.get()
                    value_155 = value_157
                except PortableFault as value_158:
                    value_154 = value_158
                    value_155 = None
                value_159 = local_t2p_l8220_4a2231925f_98.get()
                value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                if value_154 is not None:
                    raise value_154
                value_155._cell(0).value = _storage._store_37f69ecb266d05(value_155._cell(0).value, value_160)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_161 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_161)
                if value_161.tag != 6:
                    raise PortableFault(1, None)
                value_162 = value_161._read(0)
                _roots.operands[-1].append(value_162)
                value_163 = _Cell(value_162)
                _roots.operands[-1].append(value_163)
                value_164 = _Cell("env")
                _roots.operands[-1].append(value_164)
                value_165 = unit_8829d4be70b3.fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36(state)
                _roots.operands[-1].append(value_165)
                value_166 = _Cell(value_165)
                _roots.operands[-1].append(value_166)
                value_167 = _Cell(True)
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(True)
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(True)
                _roots.operands[-1].append(value_169)
                value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_163, value_164, value_166, value_167, value_168, value_169)
            try:
                value_171 = None
                try:
                    value_173 = local_t2p_l8220_4a2231925f_98.get()
                    if value_173.tag != 6:
                        raise PortableFault(1, None)
                    value_174 = value_173._read(0)
                    if value_174 is None:
                        raise PortableFault(1, None)
                    value_175 = value_174.get()
                    value_172 = value_175
                except PortableFault as value_176:
                    value_171 = value_176
                    value_172 = None
                if value_171 is not None:
                    raise value_171
                value_172._cell(7).value = "process"
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_177 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_177)
                if value_177.tag != 6:
                    raise PortableFault(1, None)
                value_178 = value_177._read(0)
                _roots.operands[-1].append(value_178)
                value_179 = _Cell(value_178)
                _roots.operands[-1].append(value_179)
                value_180 = _Cell("toStringTag")
                _roots.operands[-1].append(value_180)
                value_181 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_180)
                _roots.operands[-1].append(value_181)
                value_182 = _Cell(value_181)
                _roots.operands[-1].append(value_182)
                value_183 = _Cell("process")
                _roots.operands[-1].append(value_183)
                value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_183)
                _roots.operands[-1].append(value_184)
                value_185 = _Cell(value_184)
                _roots.operands[-1].append(value_185)
                value_186 = _Cell(False)
                _roots.operands[-1].append(value_186)
                value_187 = _Cell(True)
                _roots.operands[-1].append(value_187)
                value_188 = _Cell(False)
                _roots.operands[-1].append(value_188)
                value_189 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_179, value_182, value_185, value_186, value_187, value_188)
            with _roots.heap.statement_context:
                value_190 = _Cell("addListener")
                _roots.operands[-1].append(value_190)
                value_191 = _Cell(2.0)
                _roots.operands[-1].append(value_191)
                def value_192():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_on_7516____0310f43f09(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_192()
                    return _Function(fn_t2p_rt_node_process_ts_on_7516____0310f43f09, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_on_7516____0310f43f09), (state, ))
                value_193 = _roots.keep(value_192())
                value_194 = _Cell(value_193)
                _roots.operands[-1].append(value_194)
                value_195 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_190, value_191, value_194)
                _roots.operands[-1].append(value_195)
                local_t2p_l8224_a4d59a729f_195 = _roots.bind(_Cell(value_195))
            with _roots.heap.statement_context:
                value_197 = _Cell("removeListener")
                _roots.operands[-1].append(value_197)
                value_198 = _Cell(2.0)
                _roots.operands[-1].append(value_198)
                def value_199():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_199()
                    return _Function(fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_remove_7904____2e2a5b2670), (state, ))
                value_200 = _roots.keep(value_199())
                value_201 = _Cell(value_200)
                _roots.operands[-1].append(value_201)
                value_202 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_197, value_198, value_201)
                _roots.operands[-1].append(value_202)
                local_t2p_l8225_7da633bb74_202 = _roots.bind(_Cell(value_202))
            with _roots.heap.statement_context:
                value_204 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_204)
                if value_204.tag != 6:
                    raise PortableFault(1, None)
                value_205 = value_204._read(0)
                _roots.operands[-1].append(value_205)
                value_206 = _Cell(value_205)
                _roots.operands[-1].append(value_206)
                value_207 = _Cell("on")
                _roots.operands[-1].append(value_207)
                value_208 = local_t2p_l8224_a4d59a729f_195.get()
                _roots.operands[-1].append(value_208)
                value_209 = _storage._copy_37f69ecb266d05(value_208, False)
                _roots.operands[-1].append(value_209)
                value_210 = _Cell(value_209)
                _roots.operands[-1].append(value_210)
                value_211 = _Cell(True)
                _roots.operands[-1].append(value_211)
                value_212 = _Cell(True)
                _roots.operands[-1].append(value_212)
                value_213 = _Cell(True)
                _roots.operands[-1].append(value_213)
                value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_206, value_207, value_210, value_211, value_212, value_213)
            with _roots.heap.statement_context:
                value_215 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_215)
                if value_215.tag != 6:
                    raise PortableFault(1, None)
                value_216 = value_215._read(0)
                _roots.operands[-1].append(value_216)
                value_217 = _Cell(value_216)
                _roots.operands[-1].append(value_217)
                value_218 = _Cell("addListener")
                _roots.operands[-1].append(value_218)
                value_219 = local_t2p_l8224_a4d59a729f_195.get()
                _roots.operands[-1].append(value_219)
                value_220 = _storage._copy_37f69ecb266d05(value_219, False)
                _roots.operands[-1].append(value_220)
                value_221 = _Cell(value_220)
                _roots.operands[-1].append(value_221)
                value_222 = _Cell(True)
                _roots.operands[-1].append(value_222)
                value_223 = _Cell(True)
                _roots.operands[-1].append(value_223)
                value_224 = _Cell(True)
                _roots.operands[-1].append(value_224)
                value_225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_217, value_218, value_221, value_222, value_223, value_224)
            with _roots.heap.statement_context:
                value_226 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_226)
                if value_226.tag != 6:
                    raise PortableFault(1, None)
                value_227 = value_226._read(0)
                _roots.operands[-1].append(value_227)
                value_228 = _Cell(value_227)
                _roots.operands[-1].append(value_228)
                value_229 = _Cell("once")
                _roots.operands[-1].append(value_229)
                value_230 = _Cell("once")
                _roots.operands[-1].append(value_230)
                value_231 = _Cell(2.0)
                _roots.operands[-1].append(value_231)
                def value_232():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_once_7610____941824c77d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_232()
                    return _Function(fn_t2p_rt_node_process_ts_once_7610____941824c77d, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_once_7610____941824c77d), (state, ))
                value_233 = _roots.keep(value_232())
                value_234 = _Cell(value_233)
                _roots.operands[-1].append(value_234)
                value_235 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_230, value_231, value_234)
                _roots.operands[-1].append(value_235)
                value_236 = _Cell(value_235)
                _roots.operands[-1].append(value_236)
                value_237 = _Cell(True)
                _roots.operands[-1].append(value_237)
                value_238 = _Cell(True)
                _roots.operands[-1].append(value_238)
                value_239 = _Cell(True)
                _roots.operands[-1].append(value_239)
                value_240 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_228, value_229, value_236, value_237, value_238, value_239)
            with _roots.heap.statement_context:
                value_241 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_241)
                if value_241.tag != 6:
                    raise PortableFault(1, None)
                value_242 = value_241._read(0)
                _roots.operands[-1].append(value_242)
                value_243 = _Cell(value_242)
                _roots.operands[-1].append(value_243)
                value_244 = _Cell("prependListener")
                _roots.operands[-1].append(value_244)
                value_245 = _Cell("prependListener")
                _roots.operands[-1].append(value_245)
                value_246 = _Cell(2.0)
                _roots.operands[-1].append(value_246)
                def value_247():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_prepend_7705____7f9627cc39(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_247()
                    return _Function(fn_t2p_rt_node_process_ts_prepend_7705____7f9627cc39, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_prepend_7705____7f9627cc39), (state, ))
                value_248 = _roots.keep(value_247())
                value_249 = _Cell(value_248)
                _roots.operands[-1].append(value_249)
                value_250 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_245, value_246, value_249)
                _roots.operands[-1].append(value_250)
                value_251 = _Cell(value_250)
                _roots.operands[-1].append(value_251)
                value_252 = _Cell(True)
                _roots.operands[-1].append(value_252)
                value_253 = _Cell(True)
                _roots.operands[-1].append(value_253)
                value_254 = _Cell(True)
                _roots.operands[-1].append(value_254)
                value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_243, value_244, value_251, value_252, value_253, value_254)
            with _roots.heap.statement_context:
                value_256 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_256)
                if value_256.tag != 6:
                    raise PortableFault(1, None)
                value_257 = value_256._read(0)
                _roots.operands[-1].append(value_257)
                value_258 = _Cell(value_257)
                _roots.operands[-1].append(value_258)
                value_259 = _Cell("prependOnceListener")
                _roots.operands[-1].append(value_259)
                value_260 = _Cell("prependOnceListener")
                _roots.operands[-1].append(value_260)
                value_261 = _Cell(2.0)
                _roots.operands[-1].append(value_261)
                def value_262():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_prependOnce_7803__bbe7070a71(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_262()
                    return _Function(fn_t2p_rt_node_process_ts_prependOnce_7803__bbe7070a71, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_prependOnce_7803__bbe7070a71), (state, ))
                value_263 = _roots.keep(value_262())
                value_264 = _Cell(value_263)
                _roots.operands[-1].append(value_264)
                value_265 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_260, value_261, value_264)
                _roots.operands[-1].append(value_265)
                value_266 = _Cell(value_265)
                _roots.operands[-1].append(value_266)
                value_267 = _Cell(True)
                _roots.operands[-1].append(value_267)
                value_268 = _Cell(True)
                _roots.operands[-1].append(value_268)
                value_269 = _Cell(True)
                _roots.operands[-1].append(value_269)
                value_270 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_258, value_259, value_266, value_267, value_268, value_269)
            with _roots.heap.statement_context:
                value_271 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_271)
                if value_271.tag != 6:
                    raise PortableFault(1, None)
                value_272 = value_271._read(0)
                _roots.operands[-1].append(value_272)
                value_273 = _Cell(value_272)
                _roots.operands[-1].append(value_273)
                value_274 = _Cell("removeListener")
                _roots.operands[-1].append(value_274)
                value_275 = local_t2p_l8225_7da633bb74_202.get()
                _roots.operands[-1].append(value_275)
                value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                _roots.operands[-1].append(value_276)
                value_277 = _Cell(value_276)
                _roots.operands[-1].append(value_277)
                value_278 = _Cell(True)
                _roots.operands[-1].append(value_278)
                value_279 = _Cell(True)
                _roots.operands[-1].append(value_279)
                value_280 = _Cell(True)
                _roots.operands[-1].append(value_280)
                value_281 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_273, value_274, value_277, value_278, value_279, value_280)
            with _roots.heap.statement_context:
                value_282 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_282)
                if value_282.tag != 6:
                    raise PortableFault(1, None)
                value_283 = value_282._read(0)
                _roots.operands[-1].append(value_283)
                value_284 = _Cell(value_283)
                _roots.operands[-1].append(value_284)
                value_285 = _Cell("off")
                _roots.operands[-1].append(value_285)
                value_286 = local_t2p_l8225_7da633bb74_202.get()
                _roots.operands[-1].append(value_286)
                value_287 = _storage._copy_37f69ecb266d05(value_286, False)
                _roots.operands[-1].append(value_287)
                value_288 = _Cell(value_287)
                _roots.operands[-1].append(value_288)
                value_289 = _Cell(True)
                _roots.operands[-1].append(value_289)
                value_290 = _Cell(True)
                _roots.operands[-1].append(value_290)
                value_291 = _Cell(True)
                _roots.operands[-1].append(value_291)
                value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_284, value_285, value_288, value_289, value_290, value_291)
            with _roots.heap.statement_context:
                value_293 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_293)
                if value_293.tag != 6:
                    raise PortableFault(1, None)
                value_294 = value_293._read(0)
                _roots.operands[-1].append(value_294)
                value_295 = _Cell(value_294)
                _roots.operands[-1].append(value_295)
                value_296 = _Cell("removeAllListeners")
                _roots.operands[-1].append(value_296)
                value_297 = _Cell("removeAllListeners")
                _roots.operands[-1].append(value_297)
                value_298 = _Cell(1.0)
                _roots.operands[-1].append(value_298)
                def value_299():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_removeAll_8339____973f8a8e16(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_299()
                    return _Function(fn_t2p_rt_node_process_ts_removeAll_8339____973f8a8e16, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_removeAll_8339____973f8a8e16), (state, ))
                value_300 = _roots.keep(value_299())
                value_301 = _Cell(value_300)
                _roots.operands[-1].append(value_301)
                value_302 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_297, value_298, value_301)
                _roots.operands[-1].append(value_302)
                value_303 = _Cell(value_302)
                _roots.operands[-1].append(value_303)
                value_304 = _Cell(True)
                _roots.operands[-1].append(value_304)
                value_305 = _Cell(True)
                _roots.operands[-1].append(value_305)
                value_306 = _Cell(True)
                _roots.operands[-1].append(value_306)
                value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_295, value_296, value_303, value_304, value_305, value_306)
            with _roots.heap.statement_context:
                value_308 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_308)
                if value_308.tag != 6:
                    raise PortableFault(1, None)
                value_309 = value_308._read(0)
                _roots.operands[-1].append(value_309)
                value_310 = _Cell(value_309)
                _roots.operands[-1].append(value_310)
                value_311 = _Cell("emit")
                _roots.operands[-1].append(value_311)
                value_312 = _Cell("emit")
                _roots.operands[-1].append(value_312)
                value_313 = _Cell(1.0)
                _roots.operands[-1].append(value_313)
                def value_314():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_314()
                    return _Function(fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_emit_8717____0090b8da8d), (state, ))
                value_315 = _roots.keep(value_314())
                value_316 = _Cell(value_315)
                _roots.operands[-1].append(value_316)
                value_317 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_312, value_313, value_316)
                _roots.operands[-1].append(value_317)
                value_318 = _Cell(value_317)
                _roots.operands[-1].append(value_318)
                value_319 = _Cell(True)
                _roots.operands[-1].append(value_319)
                value_320 = _Cell(True)
                _roots.operands[-1].append(value_320)
                value_321 = _Cell(True)
                _roots.operands[-1].append(value_321)
                value_322 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_310, value_311, value_318, value_319, value_320, value_321)
            with _roots.heap.statement_context:
                value_323 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_323)
                if value_323.tag != 6:
                    raise PortableFault(1, None)
                value_324 = value_323._read(0)
                _roots.operands[-1].append(value_324)
                value_325 = _Cell(value_324)
                _roots.operands[-1].append(value_325)
                value_326 = _Cell("listeners")
                _roots.operands[-1].append(value_326)
                value_327 = _Cell("listeners")
                _roots.operands[-1].append(value_327)
                value_328 = _Cell(1.0)
                _roots.operands[-1].append(value_328)
                def value_329():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_plainListeners_98_a5fae27edd(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_329()
                    return _Function(fn_t2p_rt_node_process_ts_plainListeners_98_a5fae27edd, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_plainListeners_98_a5fae27edd), (state, ))
                value_330 = _roots.keep(value_329())
                value_331 = _Cell(value_330)
                _roots.operands[-1].append(value_331)
                value_332 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_327, value_328, value_331)
                _roots.operands[-1].append(value_332)
                value_333 = _Cell(value_332)
                _roots.operands[-1].append(value_333)
                value_334 = _Cell(True)
                _roots.operands[-1].append(value_334)
                value_335 = _Cell(True)
                _roots.operands[-1].append(value_335)
                value_336 = _Cell(True)
                _roots.operands[-1].append(value_336)
                value_337 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_325, value_326, value_333, value_334, value_335, value_336)
            with _roots.heap.statement_context:
                value_338 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_338)
                if value_338.tag != 6:
                    raise PortableFault(1, None)
                value_339 = value_338._read(0)
                _roots.operands[-1].append(value_339)
                value_340 = _Cell(value_339)
                _roots.operands[-1].append(value_340)
                value_341 = _Cell("rawListeners")
                _roots.operands[-1].append(value_341)
                value_342 = _Cell("rawListeners")
                _roots.operands[-1].append(value_342)
                value_343 = _Cell(1.0)
                _roots.operands[-1].append(value_343)
                def value_344():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_rawListeners_9955_1c2fb04a92(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_344()
                    return _Function(fn_t2p_rt_node_process_ts_rawListeners_9955_1c2fb04a92, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_rawListeners_9955_1c2fb04a92), (state, ))
                value_345 = _roots.keep(value_344())
                value_346 = _Cell(value_345)
                _roots.operands[-1].append(value_346)
                value_347 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_342, value_343, value_346)
                _roots.operands[-1].append(value_347)
                value_348 = _Cell(value_347)
                _roots.operands[-1].append(value_348)
                value_349 = _Cell(True)
                _roots.operands[-1].append(value_349)
                value_350 = _Cell(True)
                _roots.operands[-1].append(value_350)
                value_351 = _Cell(True)
                _roots.operands[-1].append(value_351)
                value_352 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_340, value_341, value_348, value_349, value_350, value_351)
            with _roots.heap.statement_context:
                value_353 = local_t2p_l8218_d7067410e4_80.get()
                _roots.operands[-1].append(value_353)
                if value_353.tag != 6:
                    raise PortableFault(1, None)
                value_354 = value_353._read(0)
                _roots.operands[-1].append(value_354)
                value_355 = _Cell(value_354)
                _roots.operands[-1].append(value_355)
                value_356 = _Cell("listenerCount")
                _roots.operands[-1].append(value_356)
                value_357 = _Cell("listenerCount")
                _roots.operands[-1].append(value_357)
                value_358 = _Cell(2.0)
                _roots.operands[-1].append(value_358)
                def value_359():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_359()
                    return _Function(fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_listenerCount_100_68f4ae131b), (state, ))
                value_360 = _roots.keep(value_359())
                value_361 = _Cell(value_360)
                _roots.operands[-1].append(value_361)
                value_362 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_357, value_358, value_361)
                _roots.operands[-1].append(value_362)
                value_363 = _Cell(value_362)
                _roots.operands[-1].append(value_363)
                value_364 = _Cell(True)
                _roots.operands[-1].append(value_364)
                value_365 = _Cell(True)
                _roots.operands[-1].append(value_365)
                value_366 = _Cell(True)
                _roots.operands[-1].append(value_366)
                value_367 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_355, value_356, value_363, value_364, value_365, value_366)
            with _roots.heap.statement_context:
                value_368 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_368)
                if value_368.tag != 6:
                    raise PortableFault(1, None)
                value_369 = value_368._read(0)
                _roots.operands[-1].append(value_369)
                value_370 = _Cell(value_369)
                _roots.operands[-1].append(value_370)
                value_371 = _Cell("exit")
                _roots.operands[-1].append(value_371)
                value_372 = _Cell("exit")
                _roots.operands[-1].append(value_372)
                value_373 = _Cell(1.0)
                _roots.operands[-1].append(value_373)
                def value_374():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_374()
                    return _Function(fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_exit_3378____fa7476e1f9), (state, ))
                value_375 = _roots.keep(value_374())
                value_376 = _Cell(value_375)
                _roots.operands[-1].append(value_376)
                value_377 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_372, value_373, value_376)
                _roots.operands[-1].append(value_377)
                value_378 = _Cell(value_377)
                _roots.operands[-1].append(value_378)
                value_379 = _Cell(True)
                _roots.operands[-1].append(value_379)
                value_380 = _Cell(True)
                _roots.operands[-1].append(value_380)
                value_381 = _Cell(True)
                _roots.operands[-1].append(value_381)
                value_382 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_370, value_371, value_378, value_379, value_380, value_381)
            with _roots.heap.statement_context:
                value_383 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_383)
                if value_383.tag != 6:
                    raise PortableFault(1, None)
                value_384 = value_383._read(0)
                _roots.operands[-1].append(value_384)
                value_385 = _Cell(value_384)
                _roots.operands[-1].append(value_385)
                value_386 = _Cell("reallyExit")
                _roots.operands[-1].append(value_386)
                value_387 = _Cell("reallyExit")
                _roots.operands[-1].append(value_387)
                value_388 = _Cell(0.0)
                _roots.operands[-1].append(value_388)
                def value_389():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_389()
                    return _Function(fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_reallyExit_3055___7514a4c311), (state, ))
                value_390 = _roots.keep(value_389())
                value_391 = _Cell(value_390)
                _roots.operands[-1].append(value_391)
                value_392 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_387, value_388, value_391)
                _roots.operands[-1].append(value_392)
                value_393 = _Cell(value_392)
                _roots.operands[-1].append(value_393)
                value_394 = _Cell(True)
                _roots.operands[-1].append(value_394)
                value_395 = _Cell(True)
                _roots.operands[-1].append(value_395)
                value_396 = _Cell(True)
                _roots.operands[-1].append(value_396)
                value_397 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_385, value_386, value_393, value_394, value_395, value_396)
            with _roots.heap.statement_context:
                value_398 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_398)
                if value_398.tag != 6:
                    raise PortableFault(1, None)
                value_399 = value_398._read(0)
                _roots.operands[-1].append(value_399)
                value_400 = _Cell(value_399)
                _roots.operands[-1].append(value_400)
                value_401 = _Cell("cwd")
                _roots.operands[-1].append(value_401)
                value_402 = _Cell("wrappedCwd")
                _roots.operands[-1].append(value_402)
                value_403 = _Cell(0.0)
                _roots.operands[-1].append(value_403)
                def value_404():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_404()
                    return _Function(fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_cwd_3825____f7d359a76b), (state, ))
                value_405 = _roots.keep(value_404())
                value_406 = _Cell(value_405)
                _roots.operands[-1].append(value_406)
                value_407 = fn_t2p_rt_node_process_ts_ordinaryFunction__5230a29960(state, value_402, value_403, value_406)
                _roots.operands[-1].append(value_407)
                value_408 = _Cell(value_407)
                _roots.operands[-1].append(value_408)
                value_409 = _Cell(True)
                _roots.operands[-1].append(value_409)
                value_410 = _Cell(True)
                _roots.operands[-1].append(value_410)
                value_411 = _Cell(True)
                _roots.operands[-1].append(value_411)
                value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_400, value_401, value_408, value_409, value_410, value_411)
            with _roots.heap.statement_context:
                value_413 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_413)
                if value_413.tag != 6:
                    raise PortableFault(1, None)
                value_414 = value_413._read(0)
                _roots.operands[-1].append(value_414)
                value_415 = _Cell(value_414)
                _roots.operands[-1].append(value_415)
                value_416 = _Cell("pid")
                _roots.operands[-1].append(value_416)
                value_417 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessId_509_6cb2396171(state)
                value_418 = _Cell(value_417)
                _roots.operands[-1].append(value_418)
                value_419 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_418)
                _roots.operands[-1].append(value_419)
                value_420 = _Cell(value_419)
                _roots.operands[-1].append(value_420)
                value_421 = _Cell(True)
                _roots.operands[-1].append(value_421)
                value_422 = _Cell(False)
                _roots.operands[-1].append(value_422)
                value_423 = _Cell(True)
                _roots.operands[-1].append(value_423)
                value_424 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_415, value_416, value_420, value_421, value_422, value_423)
            with _roots.heap.statement_context:
                value_425 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_425)
                if value_425.tag != 6:
                    raise PortableFault(1, None)
                value_426 = value_425._read(0)
                _roots.operands[-1].append(value_426)
                value_427 = _Cell(value_426)
                _roots.operands[-1].append(value_427)
                value_428 = _Cell("platform")
                _roots.operands[-1].append(value_428)
                value_429 = local_t2p_l8209_5235ea9694_10
                value_430 = _Cell(value_429)
                _roots.operands[-1].append(value_430)
                value_431 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_430)
                _roots.operands[-1].append(value_431)
                value_432 = _Cell(value_431)
                _roots.operands[-1].append(value_432)
                value_433 = _Cell(True)
                _roots.operands[-1].append(value_433)
                value_434 = _Cell(False)
                _roots.operands[-1].append(value_434)
                value_435 = _Cell(True)
                _roots.operands[-1].append(value_435)
                value_436 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_427, value_428, value_432, value_433, value_434, value_435)
            with _roots.heap.statement_context:
                value_437 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_437)
                if value_437.tag != 6:
                    raise PortableFault(1, None)
                value_438 = value_437._read(0)
                _roots.operands[-1].append(value_438)
                value_439 = _Cell(value_438)
                _roots.operands[-1].append(value_439)
                value_440 = _Cell("exitCode")
                _roots.operands[-1].append(value_440)
                value_441 = _Cell("get")
                _roots.operands[-1].append(value_441)
                value_442 = _Cell(0.0)
                _roots.operands[-1].append(value_442)
                def value_443():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_getCode_2616____e50a898d75(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_443()
                    return _Function(fn_t2p_rt_node_process_ts_getCode_2616____e50a898d75, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_getCode_2616____e50a898d75), (state, ))
                value_444 = _roots.keep(value_443())
                value_445 = _Cell(value_444)
                _roots.operands[-1].append(value_445)
                value_446 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_441, value_442, value_445)
                _roots.operands[-1].append(value_446)
                value_447 = _Cell(value_446)
                _roots.operands[-1].append(value_447)
                value_448 = _Cell("set")
                _roots.operands[-1].append(value_448)
                value_449 = _Cell(1.0)
                _roots.operands[-1].append(value_449)
                def value_450():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_450()
                    return _Function(fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_setCode_1549____3bb9d47aea), (state, ))
                value_451 = _roots.keep(value_450())
                value_452 = _Cell(value_451)
                _roots.operands[-1].append(value_452)
                value_453 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_448, value_449, value_452)
                _roots.operands[-1].append(value_453)
                value_454 = _Cell(value_453)
                _roots.operands[-1].append(value_454)
                value_455 = _Cell(True)
                _roots.operands[-1].append(value_455)
                value_456 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_439, value_440, value_447, value_454, value_455)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8226_0d2bd2c82c_456 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_458 = local_t2p_l8226_0d2bd2c82c_456
                            value_459 = local_t2p_l8220_4a2231925f_98.get()
                            if value_459.tag != 6:
                                raise PortableFault(1, None)
                            value_460 = value_459._read(0)
                            if value_460 is None:
                                raise PortableFault(1, None)
                            value_461 = value_460.get()
                            value_462 = (value_461._fields[3].get() if value_461._addressed & (1 << 3) else value_461._fields[3])
                            if value_462 is None:
                                raise PortableFault(1, None)
                            value_463 = value_462.get()
                            value_464 = len(value_463.cells)
                            value_465 = int(value_464) & ((1 << 64) - 1)
                            value_466 = float(value_465)
                            value_467 = value_458 < value_466
                            value_468 = value_467
                        finally:
                            _roots.heap.poll()
                        if not value_468:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_469 = local_t2p_l8220_4a2231925f_98.get()
                                _roots.operands[-1].append(value_469)
                                if value_469.tag != 6:
                                    raise PortableFault(1, None)
                                value_470 = value_469._read(0)
                                _roots.operands[-1].append(value_470)
                                if value_470 is None:
                                    raise PortableFault(1, None)
                                value_471 = value_470.get()
                                _roots.operands[-1].append(value_471)
                                value_472 = (value_471._fields[3].get() if value_471._addressed & (1 << 3) else value_471._fields[3])
                                _roots.operands[-1].append(value_472)
                                if value_472 is None:
                                    raise PortableFault(1, None)
                                value_473 = value_472.get()
                                _roots.operands[-1].append(value_473)
                                value_474 = local_t2p_l8226_0d2bd2c82c_456
                                value_475 = _roots.keep(value_474)
                                if math.isnan(value_475):
                                    value_475 = 0
                                elif math.isinf(value_475):
                                    value_475 = ((1 << 64) - 1) if value_475 > 0 else 0
                                else:
                                    value_475 = int(value_475)
                                value_476 = int(value_475) & ((1 << 64) - 1)
                                if value_476 < 0 or value_476 >= len(value_473.cells):
                                    raise PortableFault(1, None)
                                value_477 = value_473.cells[value_476].get()
                                _roots.operands[-1].append(value_477)
                                if value_477 is None:
                                    raise PortableFault(1, None)
                                value_478 = value_477.get()
                                _roots.operands[-1].append(value_478)
                                value_479 = (value_478._fields[0].get() if value_478._addressed & (1 << 0) else value_478._fields[0])
                                _roots.operands[-1].append(value_479)
                                value_480 = _storage._copy_37f69ecb266d05(value_479, False)
                                _roots.operands[-1].append(value_480)
                                value_481 = _Cell(value_480)
                                _roots.operands[-1].append(value_481)
                                value_482 = _Cell("exitCode")
                                _roots.operands[-1].append(value_482)
                                value_483 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_481, value_482)
                                if value_483:
                                    try:
                                        value_484 = None
                                        try:
                                            value_486 = local_t2p_l8220_4a2231925f_98.get()
                                            if value_486.tag != 6:
                                                raise PortableFault(1, None)
                                            value_487 = value_486._read(0)
                                            if value_487 is None:
                                                raise PortableFault(1, None)
                                            value_488 = value_487.get()
                                            value_489 = (value_488._fields[3].get() if value_488._addressed & (1 << 3) else value_488._fields[3])
                                            if value_489 is None:
                                                raise PortableFault(1, None)
                                            value_490 = value_489.get()
                                            value_491 = local_t2p_l8226_0d2bd2c82c_456
                                            value_492 = value_491
                                            if math.isnan(value_492):
                                                value_492 = 0
                                            elif math.isinf(value_492):
                                                value_492 = ((1 << 64) - 1) if value_492 > 0 else 0
                                            else:
                                                value_492 = int(value_492)
                                            value_493 = int(value_492) & ((1 << 64) - 1)
                                            if value_493 < 0 or value_493 >= len(value_490.cells):
                                                raise PortableFault(1, None)
                                            value_494 = value_490.cells[value_493].get()
                                            if value_494 is None:
                                                raise PortableFault(1, None)
                                            value_495 = value_494.get()
                                            value_485 = value_495
                                        except PortableFault as value_496:
                                            value_484 = value_496
                                            value_485 = None
                                        if value_484 is not None:
                                            raise value_484
                                        value_485._cell(7).value = False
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
                                value_497 = local_t2p_l8226_0d2bd2c82c_456
                                value_498 = value_497 + 1.0
                                local_t2p_l8226_0d2bd2c82c_456 = value_498
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_499 = local_t2p_l8220_4a2231925f_98.get()
                _roots.operands[-1].append(value_499)
                if value_499.tag != 6:
                    raise PortableFault(1, None)
                value_500 = value_499._read(0)
                _roots.operands[-1].append(value_500)
                value_501 = _Cell(value_500)
                _roots.operands[-1].append(value_501)
                value_502 = _Cell("_exiting")
                _roots.operands[-1].append(value_502)
                value_503 = _Cell("get")
                _roots.operands[-1].append(value_503)
                value_504 = _Cell(0.0)
                _roots.operands[-1].append(value_504)
                def value_505():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_getExiting_2700___867600b570(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_505()
                    return _Function(fn_t2p_rt_node_process_ts_getExiting_2700___867600b570, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_getExiting_2700___867600b570), (state, ))
                value_506 = _roots.keep(value_505())
                value_507 = _Cell(value_506)
                _roots.operands[-1].append(value_507)
                value_508 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_503, value_504, value_507)
                _roots.operands[-1].append(value_508)
                value_509 = _Cell(value_508)
                _roots.operands[-1].append(value_509)
                value_510 = _Cell("set")
                _roots.operands[-1].append(value_510)
                value_511 = _Cell(1.0)
                _roots.operands[-1].append(value_511)
                def value_512():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_512()
                    return _Function(fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_setExiting_2797___cfe6abac1b), (state, ))
                value_513 = _roots.keep(value_512())
                value_514 = _Cell(value_513)
                _roots.operands[-1].append(value_514)
                value_515 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_510, value_511, value_514)
                _roots.operands[-1].append(value_515)
                value_516 = _Cell(value_515)
                _roots.operands[-1].append(value_516)
                value_517 = _Cell(True)
                _roots.operands[-1].append(value_517)
                value_518 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_501, value_502, value_509, value_516, value_517)
            with _roots.heap.statement_context:
                def value_519():
                    def invoke():
                        return fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25(state)
                    def clone():
                        return value_519()
                    return _Function(fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25, invoke, clone, state._function_code(fn_t2p_rt_node_process_ts_normalExit_10655__4ecf5c1d25), (state, ))
                value_520 = _roots.keep(value_519())
                value_521 = _Cell(value_520)
                _roots.operands[-1].append(value_521)
                value_522 = unit_73e301235121.fn_t2p_rt_core_ts_jsInstallRealmExit_289993_2b82bfc63d(state, value_521)
            try:
                value_523 = local_t2p_l8220_4a2231925f_98.get()
                value_524 = _storage._copy_37f69ecb266d05(value_523, False)
                _roots.operands[0].append(value_524)
                return value_524
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b = False
def fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b(state, local_t2p_l8227_fe6fb0eaec_0, local_t2p_l8228_4c9bf988ac_1, local_t2p_l8229_b4ec925d88_2, local_t2p_l8230_d895b2dd0f_3):
    "Generated function: fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b"
    global _linked_fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_process_ts_t2p_static_fn_618_321332827b = True
    with state._heap.frame(state, (local_t2p_l8227_fe6fb0eaec_0, local_t2p_l8228_4c9bf988ac_1, local_t2p_l8229_b4ec925d88_2, local_t2p_l8230_d895b2dd0f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8228_4c9bf988ac_1.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_8)
                        _roots.operands[0].append(value_8)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("removeListener")
                _roots.operands[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("removeListener")
                _roots.operands[-1].append(value_22)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l8227_fe6fb0eaec_0.get()
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l8228_4c9bf988ac_1.get()
                        _roots.operands[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_26, value_31], 2))
                        local_t2p_l8231_ae37117f1c_32 = _roots.bind(_Cell(value_32))
                    value_34 = _roots.keep(local_t2p_l8231_ae37117f1c_32)
                    value_35 = _roots.keep(value_34)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_16, value_21, value_22, value_36)
                _roots.operands[-1].append(value_37)
            try:
                value_38 = None
                try:
                    value_40 = local_t2p_l8228_4c9bf988ac_1.get()
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    value_39 = value_41
                except PortableFault as value_42:
                    value_38 = value_42
                    value_39 = None
                if value_38 is not None:
                    raise value_38
                value_39._cell(3).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_43 = local_t2p_l8228_4c9bf988ac_1.get()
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
                value_48 = state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.get()
                _roots.operands[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _roots.operands[-1].append(value_49)
                value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                _roots.operands[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l8230_d895b2dd0f_3.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_47, value_52, value_54)
                _roots.operands[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c = False
def fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c(state, local_t2p_l8232_4097c1f7a1_0, local_t2p_l8233_1e3b503cdd_1):
    "Generated function: fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c"
    global _linked_fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c, unit_73e301235121
    if not _linked_fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_process_ts_t2p_static_fn_649_8cd933e80c = True
    with state._heap.frame(state, (local_t2p_l8232_4097c1f7a1_0, local_t2p_l8233_1e3b503cdd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: constructing a Node once wrapper is not translated yet")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_process_ts_state_1171___init_0a67d65408 = False
def fn_t2p_rt_node_process_ts_state_1171___init_0a67d65408(state):
    "Generated function: fn_t2p_rt_node_process_ts_state_1171___init_0a67d65408"
    global _linked_fn_t2p_rt_node_process_ts_state_1171___init_0a67d65408, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_process_ts_state_1171___init_0a67d65408:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_process_ts_state_1171___init_0a67d65408 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l45827_8108d9f5a6_3 = _roots.bind(_Cell(value_3))
                            finally:
                                _roots.heap.poll()
                            value_5 = _roots.keep(local_t2p_l45827_8108d9f5a6_3)
                            value_6 = _roots.keep(value_5)
                        value_7 = _roots.keep(Type_t2p_rt_node_process_ts_ProcessState_1068_9714f99899(value_1, value_2, False, value_6))
                        local_t2p_l45828_4569988518_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l45828_4569988518_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_process_ts_t2p_u7432705f7274_b78d7e9001(state):
    "Generated function: fn_t2p_rt_node_process_ts_t2p_u7432705f7274_b78d7e9001"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_process_ts_state_1171___init_0a67d65408(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
