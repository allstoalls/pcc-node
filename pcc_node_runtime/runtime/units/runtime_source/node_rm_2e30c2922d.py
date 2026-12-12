# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_rm_ts_RmOptions_1240____b643030668(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566373236643566373437335f7335323664346637303734363936663665373335663331333233343330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_recursive_21ce078705(self):
        return self._cell(0)

    @property
    def _slot_force_32500d7500(self):
        return self._cell(1)

    @property
    def _slot_retryDelay_2e4c10b243(self):
        return self._cell(2)

    @property
    def _slot_maxRetries_659d6cdf83(self):
        return self._cell(3)

class Type_t2p_rt_node_rm_ts_RmState_1448____70a818b5bd(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566373236643566373437335f73353236643533373436313734363535663331333433343338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(0)

    @property
    def _slot_options_a793ab8fcc(self):
        return self._cell(1)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(2)

_linked_fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71 = False
def fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71(state, local_t2p_l14874_a337f85bda_0, local_t2p_l14875_f172a36d7e_1) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71"
    global _linked_fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71 = True
    with state._heap.frame(state, (local_t2p_l14874_a337f85bda_0, local_t2p_l14875_f172a36d7e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14874_a337f85bda_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l14875_f172a36d7e_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l14876_66f6de88ac_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l14876_66f6de88ac_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe = False
def fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe(state, local_t2p_l14877_ebfcbbf35f_0, local_t2p_l14878_5caa05dc32_1) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe"
    global _linked_fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe = True
    with state._heap.frame(state, (local_t2p_l14877_ebfcbbf35f_0, local_t2p_l14878_5caa05dc32_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14877_ebfcbbf35f_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l14878_5caa05dc32_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l14879_4cfe819a6a_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l14879_4cfe819a6a_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_callback_1751____a2c455fc22 = False
def fn_t2p_rt_node_rm_ts_callback_1751____a2c455fc22(state, local_t2p_l14880_d8ccc01fe2_0):
    "Generated function: fn_t2p_rt_node_rm_ts_callback_1751____a2c455fc22"
    global _linked_fn_t2p_rt_node_rm_ts_callback_1751____a2c455fc22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_rm_ts_callback_1751____a2c455fc22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_rm_ts_callback_1751____a2c455fc22 = True
    with state._heap.frame(state, (local_t2p_l14880_d8ccc01fe2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l14880_d8ccc01fe2_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_7 = capture0.get()
                        value_8 = value_7.clone() if value_7 is not None else None
                        value_9 = _Cell(value_8)
                        return value_6(value_9)
                    return _Function(fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056), (state, capture0,))
                value_10 = _roots.keep(value_6(value_5))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_2, value_3, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rm_ts_defaults_1902____95b53314b4(state):
    "Generated function: fn_t2p_rt_node_rm_ts_defaults_1902____95b53314b4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_node_rm_ts_RmOptions_1240____b643030668(False, False, 100.0, 0.0)
                        local_t2p_l14881_1fd89966ec_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l14881_1fd89966ec_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_propertyType_1999____50ba984131 = False
def fn_t2p_rt_node_rm_ts_propertyType_1999____50ba984131(state, local_t2p_l14882_e6b9d1369f_0, local_t2p_l14883_2e11a1f434_1, local_t2p_l14884_fe55c5e126_2) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_propertyType_1999____50ba984131"
    global _linked_fn_t2p_rt_node_rm_ts_propertyType_1999____50ba984131, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_rm_ts_propertyType_1999____50ba984131:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_rm_ts_propertyType_1999____50ba984131 = True
    with state._heap.frame(state, (local_t2p_l14882_e6b9d1369f_0, local_t2p_l14883_2e11a1f434_1, local_t2p_l14884_fe55c5e126_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("ERR_INVALID_ARG_TYPE")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14882_e6b9d1369f_0.get()
                value_8 = "The \"" + value_7
                value_9 = value_8 + "\" property must be of type "
                value_10 = local_t2p_l14883_2e11a1f434_1.get()
                value_11 = value_9 + value_10
                value_12 = value_11 + ". Received "
                value_13 = local_t2p_l14884_fe55c5e126_2.get()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rm_ts_booleanOption_2226____586c15255f(state, local_t2p_l14885_d08678c90e_0, local_t2p_l14886_1716bfce97_1) -> bool:
    "Generated function: fn_t2p_rt_node_rm_ts_booleanOption_2226____586c15255f"
    with state._heap.frame(state, (local_t2p_l14885_d08678c90e_0, local_t2p_l14886_1716bfce97_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14885_d08678c90e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 2
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l14886_1716bfce97_1.get()
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("boolean")
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l14885_d08678c90e_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = fn_t2p_rt_node_rm_ts_propertyType_1999____50ba984131(state, value_7, value_8, value_11)
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_13 = local_t2p_l14885_d08678c90e_0.get()
                if value_13.tag != 2:
                    raise PortableFault(1, None)
                value_14 = value_13._read(0)
                return value_14
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_integerOption_2534____ac3068c1c3 = False
def fn_t2p_rt_node_rm_ts_integerOption_2534____ac3068c1c3(state, local_t2p_l14887_dbc58be9ac_0, local_t2p_l14888_f13884b421_1, local_t2p_l14889_89bc04fbc8_2) -> float:
    "Generated function: fn_t2p_rt_node_rm_ts_integerOption_2534____ac3068c1c3"
    global _linked_fn_t2p_rt_node_rm_ts_integerOption_2534____ac3068c1c3, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_b469c5e5fcf3
    if not _linked_fn_t2p_rt_node_rm_ts_integerOption_2534____ac3068c1c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        _linked_fn_t2p_rt_node_rm_ts_integerOption_2534____ac3068c1c3 = True
    with state._heap.frame(state, (local_t2p_l14887_dbc58be9ac_0, local_t2p_l14888_f13884b421_1, local_t2p_l14889_89bc04fbc8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14887_dbc58be9ac_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 3
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l14888_f13884b421_1.get()
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("number")
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l14887_dbc58be9ac_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = fn_t2p_rt_node_rm_ts_propertyType_1999____50ba984131(state, value_8, value_9, value_12)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_14 = local_t2p_l14887_dbc58be9ac_0.get()
                if value_14.tag != 3:
                    raise PortableFault(1, None)
                value_15 = value_14._read(0)
                local_t2p_l14890_87ca1b1075_15 = value_15
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_17 = local_t2p_l14890_87ca1b1075_15
                value_18 = local_t2p_l14890_87ca1b1075_15
                value_19 = value_17 != value_18
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l14890_87ca1b1075_15
                    if 0.0 == 0.0:
                        value_22 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_22 = 1.0 / 0.0
                    value_23 = value_21 == value_22
                    value_20 = value_23
                value_24 = value_20
                if not value_20:
                    value_25 = local_t2p_l14890_87ca1b1075_15
                    value_26 = _roots.keep(-(1.0))
                    if 0.0 == 0.0:
                        value_27 = float('nan') if value_26 == 0.0 or math.isnan(value_26) else math.copysign(float('inf'), value_26 * math.copysign(1.0, 0.0))
                    else:
                        value_27 = value_26 / 0.0
                    value_28 = value_25 == value_27
                    value_24 = value_28
                value_29 = value_24
                if not value_24:
                    value_30 = local_t2p_l14890_87ca1b1075_15
                    if 1.0 == 0.0:
                        value_31 = float('nan')
                    else:
                        try:
                            value_31 = math.fmod(value_30, 1.0)
                        except ValueError:
                            value_31 = float('nan')
                    value_32 = value_31 != 0.0
                    value_29 = value_32
                if value_29:
                    with _roots.heap.statement_context:
                        value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_35)
                        value_36 = local_t2p_l14888_f13884b421_1.get()
                        value_37 = "The value of \"" + value_36
                        value_38 = value_37 + "\" is out of range. It must be an integer. Received "
                        value_39 = local_t2p_l14890_87ca1b1075_15
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_40)
                        value_42 = value_38 + value_41
                        value_43 = value_42 + ""
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_34, value_35, value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_46)
                        _roots.operands[-1].append(value_47)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = local_t2p_l14890_87ca1b1075_15
                value_49 = value_48 < 0.0
                value_50 = value_49
                if not value_49:
                    value_51 = local_t2p_l14890_87ca1b1075_15
                    value_52 = local_t2p_l14889_89bc04fbc8_2.get()
                    value_53 = value_51 > value_52
                    value_50 = value_53
                if value_50:
                    with _roots.heap.statement_context:
                        value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l14888_f13884b421_1.get()
                        value_58 = "The value of \"" + value_57
                        value_59 = value_58 + "\" is out of range. It must be >= 0 && <= "
                        with _roots.heap.scope_context:
                            try:
                                value_60 = local_t2p_l14889_89bc04fbc8_2.get()
                                local_t2p_l14891_b049d85b7f_60 = value_60
                            finally:
                                _roots.heap.poll()
                            value_62 = local_t2p_l14891_b049d85b7f_60
                            value_63 = value_62 == 0.0
                            if value_63:
                                value_64 = "0"
                            else:
                                value_65 = local_t2p_l14891_b049d85b7f_60
                                value_66 = _roots.keep(_t2p_float_text(value_65, 64, "Decimal"))
                                value_64 = value_66
                            value_67 = _roots.keep(value_64)
                        value_68 = value_59 + value_67
                        value_69 = value_68 + ". Received "
                        value_70 = local_t2p_l14890_87ca1b1075_15
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_71)
                        value_73 = value_69 + value_72
                        value_74 = value_73 + ""
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_55, value_56, value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_77)
                        _roots.operands[-1].append(value_78)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_79 = local_t2p_l14890_87ca1b1075_15
                return value_79
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb = False
def fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb(state, local_t2p_l14892_fd36f38d39_0):
    "Generated function: fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb"
    global _linked_fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb = True
    with state._heap.frame(state, (local_t2p_l14892_fd36f38d39_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14892_fd36f38d39_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = fn_t2p_rt_node_rm_ts_defaults_1902____95b53314b4(state)
                        _roots.operands[-1].append(value_5)
                        _roots.operands[0].append(value_5)
                        return value_5
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l14892_fd36f38d39_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 != 6
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l14892_fd36f38d39_0.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_12)
                    value_9 = value_13
                value_14 = value_9
                if not value_9:
                    value_15 = local_t2p_l14892_fd36f38d39_0.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_17)
                    value_14 = value_18
                if value_14:
                    with _roots.heap.statement_context:
                        value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l14892_fd36f38d39_0.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_24)
                        value_26 = "The \"options\" argument must be of type object. Received " + value_25
                        value_27 = value_26 + ""
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_20, value_21, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_30)
                        _roots.operands[-1].append(value_31)
                    with _roots.heap.statement_context:
                        value_32 = fn_t2p_rt_node_rm_ts_defaults_1902____95b53314b4(state)
                        _roots.operands[-1].append(value_32)
                        _roots.operands[0].append(value_32)
                        return value_32
                else:
                    pass
            with _roots.heap.statement_context:
                value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_33)
                local_t2p_l14893_3b21077ca8_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                value_35 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_35)
                value_36 = _storage._read_tag_37f69ecb266d05(value_35, _roots.operands[-1])
                value_37 = value_36 != 6
                if value_37:
                    with _roots.heap.statement_context:
                        value_38 = _Cell("t2p: rm option storage unavailable")
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                        _roots.operands[-1].append(value_39)
                    with _roots.heap.statement_context:
                        value_40 = fn_t2p_rt_node_rm_ts_defaults_1902____95b53314b4(state)
                        _roots.operands[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_41)
                if value_41.tag != 6:
                    raise PortableFault(1, None)
                value_42 = value_41._read(0)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("recursive")
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(False)
                _roots.operands[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(True)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(True)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(True)
                _roots.operands[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_43, value_44, value_47, value_48, value_49, value_50)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_52)
                if value_52.tag != 6:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell("force")
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(False)
                _roots.operands[-1].append(value_56)
                value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(True)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(True)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(True)
                _roots.operands[-1].append(value_61)
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_54, value_55, value_58, value_59, value_60, value_61)
            with _roots.heap.statement_context:
                value_63 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_63)
                if value_63.tag != 6:
                    raise PortableFault(1, None)
                value_64 = value_63._read(0)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = _Cell("retryDelay")
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(100.0)
                _roots.operands[-1].append(value_67)
                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_67)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(True)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(True)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(True)
                _roots.operands[-1].append(value_72)
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_65, value_66, value_69, value_70, value_71, value_72)
            with _roots.heap.statement_context:
                value_74 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_74)
                if value_74.tag != 6:
                    raise PortableFault(1, None)
                value_75 = value_74._read(0)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell("maxRetries")
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(0.0)
                _roots.operands[-1].append(value_78)
                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(True)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(True)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(True)
                _roots.operands[-1].append(value_83)
                value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_76, value_77, value_80, value_81, value_82, value_83)
            with _roots.heap.statement_context:
                value_85 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_85)
                value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = local_t2p_l14892_fd36f38d39_0.get()
                _roots.operands[-1].append(value_88)
                value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_87, value_90)
            with _roots.heap.statement_context:
                value_92 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_92)
                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell("recursive")
                _roots.operands[-1].append(value_95)
                value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_94, value_95)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell("options.recursive")
                _roots.operands[-1].append(value_98)
                value_99 = fn_t2p_rt_node_rm_ts_booleanOption_2226____586c15255f(state, value_97, value_98)
                local_t2p_l14894_c52344d5f4_99 = value_99
            with _roots.heap.statement_context:
                value_101 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_101)
                value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell("retryDelay")
                _roots.operands[-1].append(value_104)
                value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_103, value_104)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell("options.retryDelay")
                _roots.operands[-1].append(value_107)
                value_108 = _Cell(2147483647.0)
                _roots.operands[-1].append(value_108)
                value_109 = fn_t2p_rt_node_rm_ts_integerOption_2534____ac3068c1c3(state, value_106, value_107, value_108)
                local_t2p_l14895_7a48db730a_109 = value_109
            with _roots.heap.statement_context:
                value_111 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_111)
                value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = _Cell("maxRetries")
                _roots.operands[-1].append(value_114)
                value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_113, value_114)
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell("options.maxRetries")
                _roots.operands[-1].append(value_117)
                value_118 = _Cell(4294967295.0)
                _roots.operands[-1].append(value_118)
                value_119 = fn_t2p_rt_node_rm_ts_integerOption_2534____ac3068c1c3(state, value_116, value_117, value_118)
                local_t2p_l14896_e46672a55c_119 = value_119
            with _roots.heap.statement_context:
                value_121 = local_t2p_l14893_3b21077ca8_33.get()
                _roots.operands[-1].append(value_121)
                value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                _roots.operands[-1].append(value_122)
                value_123 = _Cell(value_122)
                _roots.operands[-1].append(value_123)
                value_124 = _Cell("force")
                _roots.operands[-1].append(value_124)
                value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_123, value_124)
                _roots.operands[-1].append(value_125)
                value_126 = _Cell(value_125)
                _roots.operands[-1].append(value_126)
                value_127 = _Cell("options.force")
                _roots.operands[-1].append(value_127)
                value_128 = fn_t2p_rt_node_rm_ts_booleanOption_2226____586c15255f(state, value_126, value_127)
                local_t2p_l14897_5e7c1762a1_128 = value_128
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_130 = local_t2p_l14894_c52344d5f4_99
                        value_131 = local_t2p_l14897_5e7c1762a1_128
                        value_132 = local_t2p_l14895_7a48db730a_109
                        value_133 = local_t2p_l14896_e46672a55c_119
                        value_134 = Type_t2p_rt_node_rm_ts_RmOptions_1240____b643030668(value_130, value_131, value_132, value_133)
                        local_t2p_l14898_09b0710cb7_134 = _roots.bind(_Cell(value_134))
                    finally:
                        _roots.heap.poll()
                    value_136 = _roots.keep(local_t2p_l14898_09b0710cb7_134)
                    value_137 = _roots.keep(value_136)
                _roots.operands[0].append(value_137)
                return value_137
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_hostError_4431____d27bc1c5f7 = False
def fn_t2p_rt_node_rm_ts_hostError_4431____d27bc1c5f7(state, local_t2p_l14899_56fd17a5a1_0, local_t2p_l14900_36e2e8a704_1, local_t2p_l14901_7a399ded53_2):
    "Generated function: fn_t2p_rt_node_rm_ts_hostError_4431____d27bc1c5f7"
    global _linked_fn_t2p_rt_node_rm_ts_hostError_4431____d27bc1c5f7, unit_17d8b380b5d6, unit_4140921543a1
    if not _linked_fn_t2p_rt_node_rm_ts_hostError_4431____d27bc1c5f7:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        _linked_fn_t2p_rt_node_rm_ts_hostError_4431____d27bc1c5f7 = True
    with state._heap.frame(state, (local_t2p_l14899_56fd17a5a1_0, local_t2p_l14900_36e2e8a704_1, local_t2p_l14901_7a399ded53_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l14899_56fd17a5a1_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14901_7a399ded53_2.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l14900_36e2e8a704_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, value_5, value_7, value_9, value_11, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rm_ts_retryable_4572____a258416c52(state, local_t2p_l14902_0d27ae1993_0) -> bool:
    "Generated function: fn_t2p_rt_node_rm_ts_retryable_4572____a258416c52"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14902_0d27ae1993_0.get()
            value_3 = value_2 == "EBUSY"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l14902_0d27ae1993_0.get()
                value_6 = value_5 == "EMFILE"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14902_0d27ae1993_0.get()
                value_9 = value_8 == "ENFILE"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l14902_0d27ae1993_0.get()
                value_12 = value_11 == "ENOTEMPTY"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l14902_0d27ae1993_0.get()
                value_15 = value_14 == "EPERM"
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14902_0d27ae1993_0, _leaf_result))

def fn_t2p_rt_node_rm_ts_notEmpty_4706____e6c1152eb1(state, local_t2p_l14903_62aee2bdb1_0) -> bool:
    "Generated function: fn_t2p_rt_node_rm_ts_notEmpty_4706____e6c1152eb1"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14903_62aee2bdb1_0.get()
            value_3 = value_2 == "ENOTEMPTY"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l14903_62aee2bdb1_0.get()
                value_6 = value_5 == "EEXIST"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14903_62aee2bdb1_0.get()
                value_9 = value_8 == "EPERM"
                value_7 = value_9
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14903_62aee2bdb1_0, _leaf_result))

_linked_fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f = False
def fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f(state, local_t2p_l14904_9415b47b63_0, local_t2p_l14905_59d7bd15ae_1, local_t2p_l14906_f8e168564e_2) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f"
    global _linked_fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f = True
    with state._heap.frame(state, (local_t2p_l14904_9415b47b63_0, local_t2p_l14905_59d7bd15ae_1, local_t2p_l14906_f8e168564e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14905_59d7bd15ae_1.get()
                value_5 = value_4 != ""
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l14905_59d7bd15ae_1.get()
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = fn_t2p_rt_node_rm_ts_retryable_4572____a258416c52(state, value_7)
                        value_9 = value_8
                        if value_8:
                            value_10 = local_t2p_l14904_9415b47b63_0.get()
                            _roots.operands[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _roots.operands[-1].append(value_11)
                            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                            _roots.operands[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                            value_15 = value_14 > 0.0
                            value_9 = value_15
                        if value_9:
                            with _roots.heap.statement_context:
                                value_16 = _Cell("t2p: rm retry scheduling requires the original Node timer protocol")
                                _roots.operands[-1].append(value_16)
                                value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_16)
                                _roots.operands[-1].append(value_17)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l14905_59d7bd15ae_1.get()
                        value_19 = value_18 != "ENOENT"
                        if value_19:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l14904_9415b47b63_0.get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                                _roots.operands[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = local_t2p_l14905_59d7bd15ae_1.get()
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l14906_f8e168564e_2.get()
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = local_t2p_l14904_9415b47b63_0.get()
                                _roots.operands[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = fn_t2p_rt_node_rm_ts_hostError_4431____d27bc1c5f7(state, value_25, value_27, value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe(state, value_23, value_33)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_35 = local_t2p_l14904_9415b47b63_0.get()
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71(state, value_38, value_40)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_removeDirectory_5302___8c75f1bdb6 = False
def fn_t2p_rt_node_rm_ts_removeDirectory_5302___8c75f1bdb6(state, local_t2p_l14907_a849a6ffc1_0, local_t2p_l14908_dab6690ce1_1, local_t2p_l14909_b53546d260_2) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_removeDirectory_5302___8c75f1bdb6"
    global _linked_fn_t2p_rt_node_rm_ts_removeDirectory_5302___8c75f1bdb6, unit_6b7758a62fb4, unit_767dd32693a4
    if not _linked_fn_t2p_rt_node_rm_ts_removeDirectory_5302___8c75f1bdb6:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_node_rm_ts_removeDirectory_5302___8c75f1bdb6 = True
    with state._heap.frame(state, (local_t2p_l14907_a849a6ffc1_0, local_t2p_l14908_dab6690ce1_1, local_t2p_l14909_b53546d260_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14907_a849a6ffc1_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_1fbd887a38(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l14907_a849a6ffc1_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l14908_dab6690ce1_1.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l14909_b53546d260_2.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                def value_16(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture2.get()
                        value_22 = _Cell(value_21)
                        return value_16(value_18, value_20, value_22)
                    return _Function(fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d), (state, capture0, capture1, capture2,))
                value_23 = _roots.keep(value_16(value_11, value_13, value_15))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, value_9, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_unlink_5757____fa73316726 = False
def fn_t2p_rt_node_rm_ts_unlink_5757____fa73316726(state, local_t2p_l14910_46ce6abc9b_0) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_unlink_5757____fa73316726"
    global _linked_fn_t2p_rt_node_rm_ts_unlink_5757____fa73316726, unit_6b7758a62fb4, unit_767dd32693a4
    if not _linked_fn_t2p_rt_node_rm_ts_unlink_5757____fa73316726:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_node_rm_ts_unlink_5757____fa73316726 = True
    with state._heap.frame(state, (local_t2p_l14910_46ce6abc9b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14910_46ce6abc9b_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_82e84ec43c(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14910_46ce6abc9b_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_rm_ts_t2p_static_fn_5843____85b10f9e0c(state, capture0, _Cell(argument1))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        return value_10(value_12)
                    return _Function(fn_t2p_rt_node_rm_ts_t2p_static_fn_5843____85b10f9e0c, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_t2p_static_fn_5843____85b10f9e0c), (state, capture0,))
                value_13 = _roots.keep(value_10(value_9))
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, value_7, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_rimraf_6098____032d3140a0 = False
def fn_t2p_rt_node_rm_ts_rimraf_6098____032d3140a0(state, local_t2p_l14911_93d04d40cf_0, local_t2p_l14912_b7c0123ad0_1):
    "Generated function: fn_t2p_rt_node_rm_ts_rimraf_6098____032d3140a0"
    global _linked_fn_t2p_rt_node_rm_ts_rimraf_6098____032d3140a0, unit_6b7758a62fb4, unit_767dd32693a4, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_rm_ts_rimraf_6098____032d3140a0:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_rm_ts_rimraf_6098____032d3140a0 = True
    with state._heap.frame(state, (local_t2p_l14911_93d04d40cf_0, local_t2p_l14912_b7c0123ad0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l14911_93d04d40cf_0.get()
                        value_4 = local_t2p_l14912_b7c0123ad0_1.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                        _roots.operands[-1].append(value_5)
                        value_6 = _roots.keep(Type_t2p_rt_node_rm_ts_RmState_1448____70a818b5bd(value_3, value_4, value_5))
                        local_t2p_l14913_a67102b760_6 = _roots.bind(_Cell(value_6))
                    value_8 = _roots.keep(local_t2p_l14913_a67102b760_6)
                    value_9 = _roots.keep(value_8)
                local_t2p_l14914_fb0d49277d_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l14911_93d04d40cf_0.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_022f512189(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l14914_fb0d49277d_9.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_rm_ts_t2p_static_fn_6262____f496da3dc6(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(fn_t2p_rt_node_rm_ts_t2p_static_fn_6262____f496da3dc6, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_t2p_static_fn_6262____f496da3dc6), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, value_14, value_21)
            try:
                value_23 = local_t2p_l14914_fb0d49277d_9.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[0].append(value_28)
                return value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_validate_6659____2adbe64fad = False
def fn_t2p_rt_node_rm_ts_validate_6659____2adbe64fad(state, local_t2p_l14915_96896c3477_0, local_t2p_l14916_405f8a9bee_1, local_t2p_l14917_bfa49162ac_2):
    "Generated function: fn_t2p_rt_node_rm_ts_validate_6659____2adbe64fad"
    global _linked_fn_t2p_rt_node_rm_ts_validate_6659____2adbe64fad, unit_17d8b380b5d6, unit_6b7758a62fb4, unit_767dd32693a4
    if not _linked_fn_t2p_rt_node_rm_ts_validate_6659____2adbe64fad:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_node_rm_ts_validate_6659____2adbe64fad = True
    with state._heap.frame(state, (local_t2p_l14915_96896c3477_0, local_t2p_l14916_405f8a9bee_1, local_t2p_l14917_bfa49162ac_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14916_405f8a9bee_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_node_rm_ts_nodeRmOptions_3292____cc33f80eeb(state, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l14918_1d1a9e1316_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3(state)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l14915_96896c3477_0.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_022f512189(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l14915_96896c3477_0.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l14917_bfa49162ac_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l14918_1d1a9e1316_7.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                def value_20(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_20(value_22, value_24, value_26)
                    return _Function(fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63), (state, capture0, capture1, capture2,))
                value_27 = _roots.keep(value_20(value_15, value_17, value_19))
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, value_13, value_28)
            try:
                value_30 = local_t2p_l14918_1d1a9e1316_7.get()
                _roots.operands[0].append(value_30)
                return value_30
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459 = False
def fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459(state, local_t2p_l14919_b2913f8849_0, local_t2p_l14920_6491b0e325_1):
    "Generated function: fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459"
    global _linked_fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459, unit_14232b3dff1b, unit_17d8b380b5d6, unit_978244ecfe9e, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459 = True
    with state._heap.frame(state, (local_t2p_l14919_b2913f8849_0, local_t2p_l14920_6491b0e325_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14921_4eb07589d1_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = local_t2p_l14920_6491b0e325_1.get()
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _roots.operands[-1].append(value_8)
                                value_9 = _Cell(0.0)
                                _roots.operands[-1].append(value_9)
                                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_11)
                                local_t2p_l14922_539a72a852_12 = value_12
                            with _roots.heap.statement_context:
                                value_14 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                                _roots.operands[-1].append(value_14)
                                local_t2p_l14923_a3484e72d5_14 = _roots.bind(_Cell(value_14))
                            with _roots.heap.statement_context:
                                value_16 = fn_t2p_rt_node_rm_ts_defaults_1902____95b53314b4(state)
                                _roots.operands[-1].append(value_16)
                                local_t2p_l14924_36b9c565fe_16 = _roots.bind(_Cell(value_16))
                            with _roots.heap.statement_context:
                                value_18 = _roots.keep(None)
                                try:
                                    try:
                                        def value_20():
                                            nonlocal local_t2p_l14922_539a72a852_12
                                            with _roots.heap.statement_context:
                                                value_21 = local_t2p_l14922_539a72a852_12
                                                value_22 = _Cell(value_21)
                                                _roots.operands[-1].append(value_22)
                                                value_23 = local_t2p_l14920_6491b0e325_1.get()
                                                _roots.operands[-1].append(value_23)
                                                value_24 = _Cell(value_23)
                                                _roots.operands[-1].append(value_24)
                                                value_25 = _Cell(1.0)
                                                _roots.operands[-1].append(value_25)
                                                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_24, value_25)
                                                _roots.operands[-1].append(value_26)
                                                value_27 = _Cell(value_26)
                                                _roots.operands[-1].append(value_27)
                                                value_28 = local_t2p_l14923_a3484e72d5_14.get()
                                                _roots.operands[-1].append(value_28)
                                                value_29 = _Cell(value_28)
                                                _roots.operands[-1].append(value_29)
                                                value_30 = fn_t2p_rt_node_rm_ts_validate_6659____2adbe64fad(state, value_22, value_27, value_29)
                                                _roots.operands[-1].append(value_30)
                                                local_t2p_l14924_36b9c565fe_16.value = value_30
                                        value_20()
                                    except _Thrown as value_19:
                                        if value_19.type_key == "_exception_37f69ecb266d05":
                                            with _roots.heap.scope_context:
                                                local_t2p_l14925_99b6d38871_30 = _roots.bind(_Cell(value_19.value))
                                                with _roots.heap.statement_context:
                                                    value_32 = local_t2p_l14923_a3484e72d5_14.get()
                                                    _roots.operands[-1].append(value_32)
                                                    value_33 = _Cell(value_32)
                                                    _roots.operands[-1].append(value_33)
                                                    value_34 = local_t2p_l14925_99b6d38871_30.get()
                                                    _roots.operands[-1].append(value_34)
                                                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                                    _roots.operands[-1].append(value_35)
                                                    value_36 = _Cell(value_35)
                                                    _roots.operands[-1].append(value_36)
                                                    value_37 = fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe(state, value_33, value_36)
                                        else:
                                            raise
                                except BaseException as value_19:
                                    value_18 = value_19
                                if not isinstance(value_18, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_18):
                                            pass
                                    except BaseException as value_19:
                                        value_18 = value_19
                                if value_18 is not None:
                                    raise value_18
                            try:
                                value_38 = local_t2p_l14924_36b9c565fe_16.get()
                                local_t2p_l14926_1e17d5c25c_38 = _roots.bind(_Cell(value_38))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_40 = local_t2p_l14923_a3484e72d5_14.get()
                                _roots.operands[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = local_t2p_l14921_4eb07589d1_3.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = local_t2p_l14922_539a72a852_12
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = local_t2p_l14926_1e17d5c25c_38.get()
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                def value_51(capture0, capture1, capture2):
                                    def invoke(argument3):
                                        return fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c(state, capture0, capture1, capture2, _Cell(argument3))
                                    def clone():
                                        value_52 = capture0.get()
                                        value_53 = _Cell(value_52)
                                        value_54 = capture1.get()
                                        value_55 = _Cell(value_54)
                                        value_56 = capture2.get()
                                        value_57 = _Cell(value_56)
                                        return value_51(value_53, value_55, value_57)
                                    return _Function(fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c), (state, capture0, capture1, capture2,))
                                value_58 = _roots.keep(value_51(value_46, value_48, value_50))
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = fn_t2p_rt_node_rm_ts_callback_1751____a2c455fc22(state, value_59)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = local_t2p_l14921_4eb07589d1_3.get()
                                _roots.operands[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                def value_64(capture0):
                                    def invoke(argument1):
                                        return fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d(state, capture0, _Cell(argument1))
                                    def clone():
                                        value_65 = capture0.get()
                                        value_66 = _Cell(value_65)
                                        return value_64(value_66)
                                    return _Function(fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d), (state, capture0,))
                                value_67 = _roots.keep(value_64(value_63))
                                value_68 = _Cell(value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = fn_t2p_rt_node_rm_ts_callback_1751____a2c455fc22(state, value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _roots.operands[-1].append(value_70)
                                value_71 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5(state, value_44, value_61, value_70)
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14927_69c285eef6_71 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_73 = local_t2p_l14921_4eb07589d1_3.get()
                                    _roots.operands[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = local_t2p_l14927_69c285eef6_71.get()
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _roots.operands[-1].append(value_77)
                                    value_78 = fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe(state, value_74, value_77)
                        else:
                            raise
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            pass
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            with _roots.heap.statement_context:
                value_79 = local_t2p_l14921_4eb07589d1_3.get()
                _roots.operands[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _roots.operands[-1].append(value_80)
                value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                _roots.operands[-1].append(value_81)
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[-1].append(value_82)
                raise _Return(value_82)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_jsNodeRmBinding_7988___dcdf76b1fc = False
def fn_t2p_rt_node_rm_ts_jsNodeRmBinding_7988___dcdf76b1fc(state):
    "Generated function: fn_t2p_rt_node_rm_ts_jsNodeRmBinding_7988___dcdf76b1fc"
    global _linked_fn_t2p_rt_node_rm_ts_jsNodeRmBinding_7988___dcdf76b1fc, unit_38d48aa66776, unit_4d89f1d7a209, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_rm_ts_jsNodeRmBinding_7988___dcdf76b1fc:
        from pcc_node_runtime.runtime.units.runtime_source import node_rm_metadata_d64216be16 as unit_38d48aa66776
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_rm_ts_jsNodeRmBinding_7988___dcdf76b1fc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_rm_ts_rmValue_7942____f91ae95901.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_4 = _Cell("rm")
                            _roots.operands[-1].append(value_4)
                            value_5 = _Cell(2.0)
                            _roots.operands[-1].append(value_5)
                            value_6 = state.global_t2p_rt_node_rm_metadata_ts_nodeRmText_99_159894111f.get()
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(False)
                            _roots.operands[-1].append(value_8)
                            value_9 = _Cell(True)
                            _roots.operands[-1].append(value_9)
                            def value_10():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_t2p_rt_node_rm_ts_t2p_static_fn_8109____a7918bc4f9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_10()
                                return _Function(fn_t2p_rt_node_rm_ts_t2p_static_fn_8109____a7918bc4f9, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_t2p_static_fn_8109____a7918bc4f9), (state, ))
                            value_11 = _roots.keep(value_10())
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_4, value_5, value_7, value_8, value_9, value_12)
                            _roots.operands[-1].append(value_13)
                            local_t2p_l14928_b564bb12c7_13 = _roots.bind(_Cell(value_13))
                        with _roots.heap.statement_context:
                            value_15 = _Cell("rm")
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(2.0)
                            _roots.operands[-1].append(value_16)
                            def value_17():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_17()
                                return _Function(fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459, invoke, clone, state._function_code(fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459), (state, ))
                            value_18 = _roots.keep(value_17())
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_15, value_16, value_19)
                            _roots.operands[-1].append(value_20)
                            local_t2p_l14929_712ded1f50_20 = _roots.bind(_Cell(value_20))
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l14928_b564bb12c7_13.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                            value_24 = value_23 == 6
                            value_25 = value_24
                            if value_24:
                                value_26 = local_t2p_l14929_712ded1f50_20.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                                value_28 = value_27 == 6
                                value_25 = value_28
                            if value_25:
                                with _roots.heap.statement_context:
                                    value_29 = _roots.keep(None)
                                    try:
                                        value_31 = local_t2p_l14928_b564bb12c7_13.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31.tag != 6:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        _roots.operands[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _roots.operands[-1].append(value_33)
                                        value_30 = value_33
                                    except PortableFault as value_34:
                                        value_29 = value_34
                                        value_30 = None
                                    value_35 = local_t2p_l14929_712ded1f50_20.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35.tag != 6:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(0)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_37)
                                    _roots.operands[-1].append(value_38)
                                    if value_29 is not None:
                                        raise value_29
                                    value_30._cell(0).value = _storage._store_37f69ecb266d05(value_30._cell(0).value, value_38)
                            else:
                                pass
                        try:
                            value_39 = local_t2p_l14928_b564bb12c7_13.get()
                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                            state.global_t2p_rt_node_rm_ts_rmValue_7942____f91ae95901.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_rm_ts_rmValue_7942____f91ae95901.value, value_40)
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            try:
                value_41 = state.global_t2p_rt_node_rm_ts_rmValue_7942____f91ae95901.get()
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

_linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056 = False
def fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056(state, local_t2p_l14930_e41639c863_0, local_t2p_l14931_8559055740_1, local_t2p_l14932_8fef769ee1_2):
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056"
    global _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_1832____3eb6023056 = True
    with state._heap.frame(state, (local_t2p_l14930_e41639c863_0, local_t2p_l14931_8559055740_1, local_t2p_l14932_8fef769ee1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14930_e41639c863_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14932_8fef769ee1_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d = False
def fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d(state, local_t2p_l14933_888db49b26_0, local_t2p_l14934_babe52ac5b_1, local_t2p_l14935_ed864379b2_2, local_t2p_l14936_829dae29c4_3) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d"
    global _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d, unit_73e301235121
    if not _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_5449____257a1f956d = True
    with state._heap.frame(state, (local_t2p_l14933_888db49b26_0, local_t2p_l14934_babe52ac5b_1, local_t2p_l14935_ed864379b2_2, local_t2p_l14936_829dae29c4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14936_829dae29c4_3.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 != ""
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l14936_829dae29c4_3.get()
                        _roots.operands[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = fn_t2p_rt_node_rm_ts_notEmpty_4706____e6c1152eb1(state, value_12)
                        if value_13:
                            with _roots.heap.statement_context:
                                value_14 = _Cell("t2p: rm directory traversal requires the original readdir protocol")
                                _roots.operands[-1].append(value_14)
                                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                                _roots.operands[-1].append(value_15)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l14936_829dae29c4_3.get()
                        _roots.operands[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                        value_19 = value_18 == "ENOTDIR"
                        if value_19:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l14933_888db49b26_0.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l14934_babe52ac5b_1.get()
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = local_t2p_l14935_ed864379b2_2.get()
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f(state, value_21, value_23, value_25)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l14933_888db49b26_0.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l14936_829dae29c4_3.get()
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("rmdir")
                _roots.operands[-1].append(value_33)
                value_34 = fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f(state, value_28, value_32, value_33)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rm_ts_t2p_static_fn_5843____85b10f9e0c(state, local_t2p_l14937_94e8b3fa3c_0, local_t2p_l14938_19fcf4a9ff_1) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_static_fn_5843____85b10f9e0c"
    with state._heap.frame(state, (local_t2p_l14937_94e8b3fa3c_0, local_t2p_l14938_19fcf4a9ff_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14938_19fcf4a9ff_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = value_5 == "EISDIR"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l14938_19fcf4a9ff_1.get()
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = value_10 == "EPERM"
                    value_7 = value_11
                if value_7:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l14937_94e8b3fa3c_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l14938_19fcf4a9ff_1.get()
                        _roots.operands[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell("unlink")
                        _roots.operands[-1].append(value_18)
                        value_19 = fn_t2p_rt_node_rm_ts_removeDirectory_5302___8c75f1bdb6(state, value_13, value_17, value_18)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l14937_94e8b3fa3c_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l14938_19fcf4a9ff_1.get()
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("unlink")
                _roots.operands[-1].append(value_26)
                value_27 = fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f(state, value_21, value_25, value_26)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rm_ts_t2p_static_fn_6262____f496da3dc6(state, local_t2p_l14939_cbec148aab_0, local_t2p_l14940_36d3e2813d_1) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_static_fn_6262____f496da3dc6"
    with state._heap.frame(state, (local_t2p_l14939_cbec148aab_0, local_t2p_l14940_36d3e2813d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14940_36d3e2813d_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = value_5 != ""
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l14940_36d3e2813d_1.get()
                        _roots.operands[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                        value_10 = value_9 == "ENOENT"
                        if value_10:
                            with _roots.heap.statement_context:
                                value_11 = local_t2p_l14939_cbec148aab_0.get()
                                _roots.operands[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _roots.operands[-1].append(value_12)
                                value_13 = _Cell("")
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell("")
                                _roots.operands[-1].append(value_14)
                                value_15 = fn_t2p_rt_node_rm_ts_finish_4885____e02852f50f(state, value_12, value_13, value_14)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l14939_cbec148aab_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = fn_t2p_rt_node_rm_ts_unlink_5757____fa73316726(state, value_17)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l14940_36d3e2813d_1.get()
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                value_22 = value_21 == 1.0
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l14939_cbec148aab_0.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("")
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell("")
                        _roots.operands[-1].append(value_26)
                        value_27 = fn_t2p_rt_node_rm_ts_removeDirectory_5302___8c75f1bdb6(state, value_24, value_25, value_26)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l14939_cbec148aab_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_node_rm_ts_unlink_5757____fa73316726(state, value_29)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63 = False
def fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63(state, local_t2p_l14941_6dbf1fffa5_0, local_t2p_l14942_e699d04e3b_1, local_t2p_l14943_1ac526cee7_2, local_t2p_l14944_2bc8c783ec_3) -> None:
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63"
    global _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63, unit_38d48aa66776, unit_8bbb157562b1, unit_b469c5e5fcf3
    if not _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63:
        from pcc_node_runtime.runtime.units.runtime_source import node_rm_metadata_d64216be16 as unit_38d48aa66776
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_6847____a610e05a63 = True
    with state._heap.frame(state, (local_t2p_l14941_6dbf1fffa5_0, local_t2p_l14942_e699d04e3b_1, local_t2p_l14943_1ac526cee7_2, local_t2p_l14944_2bc8c783ec_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14944_2bc8c783ec_3.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 != ""
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l14943_1ac526cee7_2.get()
                        _roots.operands[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l14944_2bc8c783ec_3.get()
                            _roots.operands[-1].append(value_13)
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                            value_16 = value_15 == "ENOENT"
                            value_12 = value_16
                        if value_12:
                            with _roots.heap.statement_context:
                                value_17 = local_t2p_l14942_e699d04e3b_1.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71(state, value_18, value_20)
                        else:
                            with _roots.heap.statement_context:
                                value_22 = local_t2p_l14942_e699d04e3b_1.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = local_t2p_l14944_2bc8c783ec_3.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell("lstat")
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l14941_6dbf1fffa5_0.get()
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = fn_t2p_rt_node_rm_ts_hostError_4431____d27bc1c5f7(state, value_27, value_28, value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe(state, value_23, value_32)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l14944_2bc8c783ec_3.get()
                _roots.operands[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _roots.operands[-1].append(value_35)
                value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                value_37 = value_36 == 1.0
                value_38 = value_37
                if value_37:
                    value_39 = local_t2p_l14943_1ac526cee7_2.get()
                    _roots.operands[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _roots.operands[-1].append(value_40)
                    value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                    value_42 = _roots.keep(not (value_41))
                    value_38 = value_42
                if value_38:
                    with _roots.heap.statement_context:
                        value_43 = local_t2p_l14942_e699d04e3b_1.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell("ERR_FS_EISDIR")
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell("Path is a directory")
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell("EISDIR")
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("is a directory")
                        _roots.operands[-1].append(value_48)
                        value_49 = local_t2p_l14941_6dbf1fffa5_0.get()
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell("rm")
                        _roots.operands[-1].append(value_51)
                        value_52 = state.global_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_4ee3faa869.get()
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeSystemError__3c42662ab6(state, value_45, value_46, value_47, value_48, value_50, value_51, value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe(state, value_44, value_55)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_57 = local_t2p_l14942_e699d04e3b_1.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71(state, value_58, value_60)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c = False
def fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c(state, local_t2p_l14945_217cdcef85_0, local_t2p_l14946_9f0c43d8f1_1, local_t2p_l14947_52baea413a_2, local_t2p_l14948_c074f964d9_3):
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c"
    global _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_7692____2b5dfadb7c = True
    with state._heap.frame(state, (local_t2p_l14945_217cdcef85_0, local_t2p_l14946_9f0c43d8f1_1, local_t2p_l14947_52baea413a_2, local_t2p_l14948_c074f964d9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14945_217cdcef85_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14946_9f0c43d8f1_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l14947_52baea413a_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_node_rm_ts_rimraf_6098____032d3140a0(state, value_8, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_node_rm_ts_resolve_1547____7e64576f71(state, value_6, value_12)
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

_linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d = False
def fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d(state, local_t2p_l14949_96781ede44_0, local_t2p_l14950_f14c76aa11_1):
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d"
    global _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_rm_ts_t2p_static_fn_7794____1cd44e304d = True
    with state._heap.frame(state, (local_t2p_l14949_96781ede44_0, local_t2p_l14950_f14c76aa11_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14949_96781ede44_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14950_f14c76aa11_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_rm_ts_reject_1650____79b5dcdbfe(state, value_4, value_7)
            with _roots.heap.statement_context:
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rm_ts_t2p_static_fn_8109____a7918bc4f9(state, local_t2p_l14951_21afdd0a56_0, local_t2p_l14952_6c244f35d6_1, local_t2p_l14953_93aff30551_2, local_t2p_l14954_f793cca34f_3):
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_static_fn_8109____a7918bc4f9"
    with state._heap.frame(state, (local_t2p_l14951_21afdd0a56_0, local_t2p_l14952_6c244f35d6_1, local_t2p_l14953_93aff30551_2, local_t2p_l14954_f793cca34f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14953_93aff30551_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14954_f793cca34f_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_rm_ts_rmCall_7312____79526c9459(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rm_ts_rmValue_7942___initial_3751854ff1 = False
def fn_t2p_rt_node_rm_ts_rmValue_7942___initial_3751854ff1(state):
    "Generated function: fn_t2p_rt_node_rm_ts_rmValue_7942___initial_3751854ff1"
    global _linked_fn_t2p_rt_node_rm_ts_rmValue_7942___initial_3751854ff1, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_rm_ts_rmValue_7942___initial_3751854ff1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_rm_ts_rmValue_7942___initial_3751854ff1 = True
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

def fn_t2p_rt_node_rm_ts_t2p_u7432705f72745f6e6_52876994c6(state):
    "Generated function: fn_t2p_rt_node_rm_ts_t2p_u7432705f72745f6e6_52876994c6"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_rm_ts_rmValue_7942___initial_3751854ff1(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
