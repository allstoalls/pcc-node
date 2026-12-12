# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_message_port_ts_JsPortPacket_548__c638ad79a4(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664363537333733363136373635356637303666373237343566373437335f733461373335303666373237343530363136333662363537343566333533343338"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_control_0fcd568a5c(self):
        return self._cell(0)

    @property
    def _slot_snapshot_16a0eeb079(self):
        return self._cell(1)

class Type_t2p_rt_message_port_ts_JsPortGroup_726___b6b528fe68(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664363537333733363136373635356637303666373237343566373437335f73346137333530366637323734343737323666373537303566333733323336"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_sides_e84f85ada0(self):
        return self._cell(0)

class Type_t2p_rt_message_port_ts_JsPortEndpoint_77_03b98366eb(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664363537333733363136373635356637303666373237343566373437335f73346137333530366637323734343536653634373036663639366537343566333733373339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_group_ad936fcbed(self):
        return self._cell(1)

    @property
    def _slot_side_ea7bf4bb72(self):
        return self._cell(2)

    @property
    def _slot_entangled_839e5df434(self):
        return self._cell(3)

    @property
    def _slot_closing_6f9a48800d(self):
        return self._cell(4)

    @property
    def _slot_detached_88e34e4cdb(self):
        return self._cell(5)

    @property
    def _slot_queue_00b109cf11(self):
        return self._cell(6)

    @property
    def _slot_cursor_46a4eebd20(self):
        return self._cell(7)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(8)

    @property
    def _slot_messageError_188f29ad74(self):
        return self._cell(9)

    @property
    def _slot_closeEvent_54bb92cbc7(self):
        return self._cell(10)

    @property
    def _slot_release_a4d451ec23(self):
        return self._cell(11)

class Type_t2p_rt_message_port_ts_JsPortPair_1093___6640f76623(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664363537333733363136373635356637303666373237343566373437335f73346137333530366637323734353036313639373235663331333033393333"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_first_a7937b64b8(self):
        return self._cell(0)

    @property
    def _slot_second_16367aacb6(self):
        return self._cell(1)

class Type_t2p_rt_message_port_ts_JsPortPostReply_1_7cf6e7471e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664363537333733363136373635356637303666373237343566373437335f7334613733353036663732373435303666373337343532363537303663373935663331333233343339"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ok_2689367b20(self):
        return self._cell(0)

    @property
    def _slot_result_f6a214f7a5(self):
        return self._cell(1)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(2)

class Type_t2p_rt_message_port_ts_JsPortReadReply_1_2379db4b74(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664363537333733363136373635356637303666373237343566373437335f7334613733353036663732373435323635363136343532363537303663373935663331333333333330"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_present_4d4c7eee2e(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664363537333733363136373635356637303666373237343566373437335f7334613733353036663732373435333639363436353566333633313336"
    __slots__ = ()
Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3._empty_0 = Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3(0, ())

def fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30(state, local_t2p_l9019_6fa3e5b75e_0) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30"
    with state._heap.frame(state, (local_t2p_l9019_6fa3e5b75e_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131(state) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_emptySnapshot_147_b1dcdac439 = False
def fn_t2p_rt_message_port_ts_emptySnapshot_147_b1dcdac439(state):
    "Generated function: fn_t2p_rt_message_port_ts_emptySnapshot_147_b1dcdac439"
    global _linked_fn_t2p_rt_message_port_ts_emptySnapshot_147_b1dcdac439, unit_15889def3e77
    if not _linked_fn_t2p_rt_message_port_ts_emptySnapshot_147_b1dcdac439:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        _linked_fn_t2p_rt_message_port_ts_emptySnapshot_147_b1dcdac439 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                        _roots.operands[-1].append(value_1)
                        with _roots.heap.scope_context:
                            try:
                                value_2 = _Vector([], 0)
                                local_t2p_l9020_990cbe98af_2 = _roots.bind(_Cell(value_2))
                            finally:
                                _roots.heap.poll()
                            value_4 = _roots.keep(local_t2p_l9020_990cbe98af_2)
                            value_5 = _roots.keep(value_4)
                        value_6 = _roots.keep(unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_55fd489e47(value_1, value_5))
                        local_t2p_l9021_bd8ac52c88_6 = _roots.bind(_Cell(value_6))
                    value_8 = _roots.keep(local_t2p_l9021_bd8ac52c88_6)
                    value_9 = _roots.keep(value_8)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_endpoint_1570____536220e2bd = False
def fn_t2p_rt_message_port_ts_endpoint_1570____536220e2bd(state, local_t2p_l9022_d2c83f3f6b_0, local_t2p_l9023_9f74f34ac7_1):
    "Generated function: fn_t2p_rt_message_port_ts_endpoint_1570____536220e2bd"
    global _linked_fn_t2p_rt_message_port_ts_endpoint_1570____536220e2bd, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_message_port_ts_endpoint_1570____536220e2bd:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_message_port_ts_endpoint_1570____536220e2bd = True
    with state._heap.frame(state, (local_t2p_l9022_d2c83f3f6b_0, local_t2p_l9023_9f74f34ac7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskSource_15_05c9a045ee(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l9024_1aabace377_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l9024_1aabace377_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l9022_d2c83f3f6b_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = local_t2p_l9023_9f74f34ac7_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l9025_0f7400e381_8 = _roots.bind(_Cell(value_8))
                            finally:
                                _roots.heap.poll()
                            value_10 = _roots.keep(local_t2p_l9025_0f7400e381_8)
                            value_11 = _roots.keep(value_10)
                        def value_12():
                            def invoke(argument0):
                                return fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30(state, _Cell(argument0))
                            def clone():
                                return value_12()
                            return _Function(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30), (state, ))
                        value_13 = _roots.keep(value_12())
                        def value_14():
                            def invoke(argument0):
                                return fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30(state, _Cell(argument0))
                            def clone():
                                return value_14()
                            return _Function(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30), (state, ))
                        value_15 = _roots.keep(value_14())
                        def value_16():
                            def invoke():
                                return fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131(state)
                            def clone():
                                return value_16()
                            return _Function(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131), (state, ))
                        value_17 = _roots.keep(value_16())
                        def value_18():
                            def invoke():
                                return fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131(state)
                            def clone():
                                return value_18()
                            return _Function(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131), (state, ))
                        value_19 = _roots.keep(value_18())
                        value_20 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortEndpoint_77_03b98366eb(value_5, value_6, value_7, False, False, False, value_11, 0.0, value_13, value_15, value_17, value_19))
                        local_t2p_l9026_62afdfe202_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l9026_62afdfe202_20)
                    value_23 = _roots.keep(value_22)
                local_t2p_l9027_cd431866de_23 = _roots.bind(_Cell(value_23))
            with _roots.heap.statement_context:
                value_25 = _roots.keep(None)
                try:
                    value_27 = local_t2p_l9024_1aabace377_3.get()
                    _roots.operands[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _roots.operands[-1].append(value_28)
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l9027_cd431866de_23.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0):
                    def invoke():
                        return fn_t2p_rt_message_port_ts_t2p_static_fn_191_c95c0df593(state, capture0)
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        return value_32(value_34)
                    return _Function(fn_t2p_rt_message_port_ts_t2p_static_fn_191_c95c0df593, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_t2p_static_fn_191_c95c0df593), (state, capture0,))
                value_35 = _roots.keep(value_32(value_31))
                if value_25 is not None:
                    raise value_25
                value_26._cell(7).value = value_35
            with _roots.heap.statement_context:
                value_36 = _roots.keep(None)
                try:
                    value_38 = local_t2p_l9024_1aabace377_3.get()
                    _roots.operands[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _roots.operands[-1].append(value_39)
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                value_41 = local_t2p_l9027_cd431866de_23.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0):
                    def invoke():
                        return fn_t2p_rt_message_port_ts_t2p_static_fn_198_38729ade91(state, capture0)
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _Cell(value_44)
                        return value_43(value_45)
                    return _Function(fn_t2p_rt_message_port_ts_t2p_static_fn_198_38729ade91, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_t2p_static_fn_198_38729ade91), (state, capture0,))
                value_46 = _roots.keep(value_43(value_42))
                value_47 = value_46
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l9027_cd431866de_23.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50(capture0):
                    def invoke():
                        return fn_t2p_rt_message_port_ts_t2p_static_fn_203_c9aedf4276(state, capture0)
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        return value_50(value_52)
                    return _Function(fn_t2p_rt_message_port_ts_t2p_static_fn_203_c9aedf4276, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_t2p_static_fn_203_c9aedf4276), (state, capture0,))
                value_53 = _roots.keep(value_50(value_49))
                value_54 = value_53
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l9027_cd431866de_23.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                def value_57(capture0):
                    def invoke():
                        return fn_t2p_rt_message_port_ts_t2p_static_fn_214_dbdc04b733(state, capture0)
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _Cell(value_58)
                        return value_57(value_59)
                    return _Function(fn_t2p_rt_message_port_ts_t2p_static_fn_214_dbdc04b733, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_t2p_static_fn_214_dbdc04b733), (state, capture0,))
                value_60 = _roots.keep(value_57(value_56))
                value_61 = value_60
                _roots.operands[-1].append(value_61)
                value_62 = unit_40e26e1aaafd.Type_t2p_rt_node_tasks_ts_JsNodeTaskProvider__55c89161c3(1, (value_47, value_54, value_61,))
                _roots.operands[-1].append(value_62)
                if value_36 is not None:
                    raise value_36
                value_37._cell(8).value = _storage._store_b8f956f15fbe51(value_37._cell(8).value, value_62)
            try:
                value_63 = local_t2p_l9027_cd431866de_23.get()
                _roots.operands[0].append(value_63)
                return value_63
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_release_2198____363e31bf4d(state, local_t2p_l9028_63e32767ae_0) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_release_2198____363e31bf4d"
    with state._heap.frame(state, (local_t2p_l9028_63e32767ae_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l9028_63e32767ae_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                local_t2p_l9029_0e6f0a143e_4 = _roots.bind(_Cell(value_4))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_6 = _roots.keep(None)
                try:
                    value_8 = local_t2p_l9028_63e32767ae_0.get()
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                def value_11():
                    def invoke():
                        return fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131(state)
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131), (state, ))
                value_12 = _roots.keep(value_11())
                if value_6 is not None:
                    raise value_6
                value_7._cell(11).value = value_12
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9029_0e6f0a143e_4.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.invoke()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_retire_2321____6c922d9d97(state, local_t2p_l9030_41c396b4cc_0) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_retire_2321____6c922d9d97"
    with state._heap.frame(state, (local_t2p_l9030_41c396b4cc_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9030_41c396b4cc_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    try:
                        value_6 = None
                        try:
                            value_8 = local_t2p_l9030_41c396b4cc_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_7 = value_13
                        except PortableFault as value_14:
                            value_6 = value_14
                            value_7 = None
                        value_15 = local_t2p_l9030_41c396b4cc_0.get()
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                        value_18 = value_17
                        if math.isnan(value_18):
                            value_18 = 0
                        elif math.isinf(value_18):
                            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                        else:
                            value_18 = int(value_18)
                        value_19 = int(value_18) & ((1 << 64) - 1)
                        value_20 = Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3._empty_0
                        if value_6 is not None:
                            raise value_6
                        if value_19 < 0 or value_19 >= len(value_7.cells):
                            raise PortableFault(1, None)
                        value_7.cells[value_19].value = _storage._store_6a8d46fc45c4bb(value_7.cells[value_19].value, value_20)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l9030_41c396b4cc_0.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                if value_21 is not None:
                    raise value_21
                value_22._cell(4).value = True
            finally:
                _roots.heap.poll()
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l9030_41c396b4cc_0.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                if value_26 is not None:
                    raise value_26
                value_27._cell(5).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_31 = _roots.keep(None)
                try:
                    value_33 = local_t2p_l9030_41c396b4cc_0.get()
                    _roots.operands[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _roots.operands[-1].append(value_34)
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_36 = _Vector([], 0)
                                local_t2p_l9031_fc32c20ead_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l9031_fc32c20ead_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortGroup_726___b6b528fe68(value_39))
                        local_t2p_l9032_eb3a4a6f0c_40 = _roots.bind(_Cell(value_40))
                    value_42 = _roots.keep(local_t2p_l9032_eb3a4a6f0c_40)
                    value_43 = _roots.keep(value_42)
                if value_31 is not None:
                    raise value_31
                value_32._cell(1).value = value_43
            with _roots.heap.statement_context:
                value_44 = _roots.keep(None)
                try:
                    value_46 = local_t2p_l9030_41c396b4cc_0.get()
                    _roots.operands[-1].append(value_46)
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _roots.operands[-1].append(value_47)
                    value_45 = value_47
                except PortableFault as value_48:
                    value_44 = value_48
                    value_45 = None
                with _roots.heap.scope_context:
                    try:
                        value_49 = _Vector([], 0)
                        local_t2p_l9033_b3fd7c0040_49 = _roots.bind(_Cell(value_49))
                    finally:
                        _roots.heap.poll()
                    value_51 = _roots.keep(local_t2p_l9033_b3fd7c0040_49)
                    value_52 = _roots.keep(value_51)
                if value_44 is not None:
                    raise value_44
                value_45._cell(6).value = value_52
            try:
                value_53 = None
                try:
                    value_55 = local_t2p_l9030_41c396b4cc_0.get()
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                if value_53 is not None:
                    raise value_53
                value_54._cell(7).value = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_58 = _roots.keep(None)
                try:
                    value_60 = local_t2p_l9030_41c396b4cc_0.get()
                    _roots.operands[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _roots.operands[-1].append(value_61)
                    value_59 = value_61
                except PortableFault as value_62:
                    value_58 = value_62
                    value_59 = None
                def value_63():
                    def invoke(argument0):
                        return fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30(state, _Cell(argument0))
                    def clone():
                        return value_63()
                    return _Function(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30), (state, ))
                value_64 = _roots.keep(value_63())
                if value_58 is not None:
                    raise value_58
                value_59._cell(8).value = value_64
            with _roots.heap.statement_context:
                value_65 = _roots.keep(None)
                try:
                    value_67 = local_t2p_l9030_41c396b4cc_0.get()
                    _roots.operands[-1].append(value_67)
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67.get()
                    _roots.operands[-1].append(value_68)
                    value_66 = value_68
                except PortableFault as value_69:
                    value_65 = value_69
                    value_66 = None
                def value_70():
                    def invoke(argument0):
                        return fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30(state, _Cell(argument0))
                    def clone():
                        return value_70()
                    return _Function(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30), (state, ))
                value_71 = _roots.keep(value_70())
                if value_65 is not None:
                    raise value_65
                value_66._cell(9).value = value_71
            with _roots.heap.statement_context:
                value_72 = _roots.keep(None)
                try:
                    value_74 = local_t2p_l9030_41c396b4cc_0.get()
                    _roots.operands[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    _roots.operands[-1].append(value_75)
                    value_73 = value_75
                except PortableFault as value_76:
                    value_72 = value_76
                    value_73 = None
                def value_77():
                    def invoke():
                        return fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131(state)
                    def clone():
                        return value_77()
                    return _Function(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131), (state, ))
                value_78 = _roots.keep(value_77())
                if value_72 is not None:
                    raise value_72
                value_73._cell(10).value = value_78
            with _roots.heap.statement_context:
                value_79 = local_t2p_l9030_41c396b4cc_0.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = fn_t2p_rt_message_port_ts_release_2198____363e31bf4d(state, value_80)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_jsPortFirst_2668__1aeb08dfeb(state):
    "Generated function: fn_t2p_rt_message_port_ts_jsPortFirst_2668__1aeb08dfeb"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3._empty_0
                                value_2 = _Cell(value_1)
                                value_3 = Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3._empty_0
                                value_4 = _Cell(value_3)
                                value_5 = _Vector([value_2, value_4], 2)
                                local_t2p_l9034_c1cb6547d6_5 = _roots.bind(_Cell(value_5))
                            finally:
                                _roots.heap.poll()
                            value_7 = _roots.keep(local_t2p_l9034_c1cb6547d6_5)
                            value_8 = _roots.keep(value_7)
                        value_9 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortGroup_726___b6b528fe68(value_8))
                        local_t2p_l9035_503c4f6ac8_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l9035_503c4f6ac8_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l9036_f8a7d97056_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l9036_f8a7d97056_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(0.0)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_message_port_ts_endpoint_1570____536220e2bd(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l9037_253bacbe55_17 = _roots.bind(_Cell(value_17))
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l9036_f8a7d97056_12.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_20 = value_24
                except PortableFault as value_25:
                    value_19 = value_25
                    value_20 = None
                value_26 = 0.0
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = local_t2p_l9037_253bacbe55_17.get()
                value_29 = value_28
                value_30 = Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3(1, (value_29,))
                if value_19 is not None:
                    raise value_19
                if value_27 < 0 or value_27 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_20.cells[value_27].value = _storage._store_6a8d46fc45c4bb(value_20.cells[value_27].value, value_30)
            finally:
                _roots.heap.poll()
            try:
                value_31 = local_t2p_l9037_253bacbe55_17.get()
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_jsPortEntangle_28_44fe011958 = False
def fn_t2p_rt_message_port_ts_jsPortEntangle_28_44fe011958(state, local_t2p_l9038_bec48ae89d_0, local_t2p_l9039_6c7365a353_1) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_jsPortEntangle_28_44fe011958"
    global _linked_fn_t2p_rt_message_port_ts_jsPortEntangle_28_44fe011958, unit_73e301235121
    if not _linked_fn_t2p_rt_message_port_ts_jsPortEntangle_28_44fe011958:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_message_port_ts_jsPortEntangle_28_44fe011958 = True
    with state._heap.frame(state, (local_t2p_l9038_bec48ae89d_0, local_t2p_l9039_6c7365a353_1,)) as _roots:
        try:
            try:
                value_3 = local_t2p_l9038_bec48ae89d_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                local_t2p_l9040_c7199e80a2_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9038_bec48ae89d_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l9039_6c7365a353_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _reference_identity(value_7) == _reference_identity(value_8)
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l9038_bec48ae89d_0.get()
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                    value_14 = value_13 != 0.0
                    value_10 = value_14
                value_15 = value_10
                if not value_10:
                    value_16 = local_t2p_l9039_6c7365a353_1.get()
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                    value_19 = value_18 != 0.0
                    value_15 = value_19
                value_20 = value_15
                if not value_15:
                    value_21 = local_t2p_l9038_bec48ae89d_0.get()
                    _roots.operands[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                    value_20 = value_23
                value_24 = value_20
                if not value_20:
                    value_25 = local_t2p_l9039_6c7365a353_1.get()
                    _roots.operands[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                    value_24 = value_27
                value_28 = value_24
                if not value_24:
                    value_29 = local_t2p_l9040_c7199e80a2_5.get()
                    _roots.operands[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                    _roots.operands[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _roots.keep(1.0)
                    if math.isnan(value_33):
                        value_33 = 0
                    elif math.isinf(value_33):
                        value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                    else:
                        value_33 = int(value_33)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    if value_34 < 0 or value_34 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_35 = value_32.cells[value_34].get()
                    _roots.operands[-1].append(value_35)
                    value_36 = _storage._read_tag_6a8d46fc45c4bb(value_35, _roots.operands[-1])
                    value_37 = value_36 != 0
                    value_28 = value_37
                value_38 = value_28
                if not value_28:
                    value_39 = local_t2p_l9039_6c7365a353_1.get()
                    _roots.operands[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _roots.operands[-1].append(value_40)
                    value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                    _roots.operands[-1].append(value_41)
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _roots.operands[-1].append(value_42)
                    value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                    _roots.operands[-1].append(value_43)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.get()
                    _roots.operands[-1].append(value_44)
                    value_45 = _roots.keep(1.0)
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_44.cells):
                        raise PortableFault(1, None)
                    value_47 = value_44.cells[value_46].get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _storage._read_tag_6a8d46fc45c4bb(value_47, _roots.operands[-1])
                    value_49 = value_48 != 0
                    value_38 = value_49
                if value_38:
                    with _roots.heap.statement_context:
                        value_50 = _Cell("t2p: invalid private port pairing")
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_50)
                        _roots.operands[-1].append(value_51)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_52 = None
                try:
                    value_54 = local_t2p_l9039_6c7365a353_1.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                value_57 = local_t2p_l9040_c7199e80a2_5.get()
                if value_52 is not None:
                    raise value_52
                value_53._cell(1).value = value_57
            finally:
                _roots.heap.poll()
            try:
                value_58 = None
                try:
                    value_60 = local_t2p_l9039_6c7365a353_1.get()
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    value_59 = value_61
                except PortableFault as value_62:
                    value_58 = value_62
                    value_59 = None
                if value_58 is not None:
                    raise value_58
                value_59._cell(2).value = 1.0
            finally:
                _roots.heap.poll()
            try:
                value_63 = None
                try:
                    value_65 = local_t2p_l9038_bec48ae89d_0.get()
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                if value_63 is not None:
                    raise value_63
                value_64._cell(3).value = True
            finally:
                _roots.heap.poll()
            try:
                value_68 = None
                try:
                    value_70 = local_t2p_l9039_6c7365a353_1.get()
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    value_69 = value_71
                except PortableFault as value_72:
                    value_68 = value_72
                    value_69 = None
                if value_68 is not None:
                    raise value_68
                value_69._cell(3).value = True
            finally:
                _roots.heap.poll()
            try:
                value_73 = None
                try:
                    value_75 = local_t2p_l9040_c7199e80a2_5.get()
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77.get()
                    value_74 = value_78
                except PortableFault as value_79:
                    value_73 = value_79
                    value_74 = None
                value_80 = 1.0
                if math.isnan(value_80):
                    value_80 = 0
                elif math.isinf(value_80):
                    value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                else:
                    value_80 = int(value_80)
                value_81 = int(value_80) & ((1 << 64) - 1)
                value_82 = local_t2p_l9039_6c7365a353_1.get()
                value_83 = value_82
                value_84 = Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3(1, (value_83,))
                if value_73 is not None:
                    raise value_73
                if value_81 < 0 or value_81 >= len(value_74.cells):
                    raise PortableFault(1, None)
                value_74.cells[value_81].value = _storage._store_6a8d46fc45c4bb(value_74.cells[value_81].value, value_84)
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_jsPortPair_3351___bc8512987c(state):
    "Generated function: fn_t2p_rt_message_port_ts_jsPortPair_3351___bc8512987c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_message_port_ts_jsPortFirst_2668__1aeb08dfeb(state)
                _roots.operands[-1].append(value_1)
                local_t2p_l9041_b27a310cd1_1 = _roots.bind(_Cell(value_1))
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_message_port_ts_jsPortFirst_2668__1aeb08dfeb(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l9042_b683850467_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9041_b27a310cd1_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9042_b683850467_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_message_port_ts_jsPortEntangle_28_44fe011958(state, value_6, value_8)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l9041_b27a310cd1_1.get()
                        value_11 = local_t2p_l9042_b683850467_3.get()
                        value_12 = Type_t2p_rt_message_port_ts_JsPortPair_1093___6640f76623(value_10, value_11)
                        local_t2p_l9043_db55ee10f3_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l9043_db55ee10f3_12)
                    value_15 = _roots.keep(value_14)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710 = False
def fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710(state, local_t2p_l9044_62f3d81af8_0) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710"
    global _linked_fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_message_port_ts_jsPortStart_3511__fabfd04710 = True
    with state._heap.frame(state, (local_t2p_l9044_62f3d81af8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9044_62f3d81af8_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskStart_240_b580f8fb4e(state, value_5)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_jsPortStop_3600___b3818ef6d8 = False
def fn_t2p_rt_message_port_ts_jsPortStop_3600___b3818ef6d8(state, local_t2p_l9045_8fc1160d90_0) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_jsPortStop_3600___b3818ef6d8"
    global _linked_fn_t2p_rt_message_port_ts_jsPortStop_3600___b3818ef6d8, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_message_port_ts_jsPortStop_3600___b3818ef6d8:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_message_port_ts_jsPortStop_3600___b3818ef6d8 = True
    with state._heap.frame(state, (local_t2p_l9045_8fc1160d90_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9045_8fc1160d90_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskStop_2578_a701560818(state, value_5)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42 = False
def fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42(state, local_t2p_l9046_565eb055c8_0, local_t2p_l9047_c61f7c00e5_1) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42"
    global _linked_fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_message_port_ts_jsPortRef_3687____8ca8850b42 = True
    with state._heap.frame(state, (local_t2p_l9046_565eb055c8_0, local_t2p_l9047_c61f7c00e5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9046_565eb055c8_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9047_c61f7c00e5_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskRef_2672__12d31cb3e5(state, value_6, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_jsPortHasRef_3805_208288b776 = False
def fn_t2p_rt_message_port_ts_jsPortHasRef_3805_208288b776(state, local_t2p_l9048_8891230c84_0) -> bool:
    "Generated function: fn_t2p_rt_message_port_ts_jsPortHasRef_3805_208288b776"
    global _linked_fn_t2p_rt_message_port_ts_jsPortHasRef_3805_208288b776, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_message_port_ts_jsPortHasRef_3805_208288b776:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_message_port_ts_jsPortHasRef_3805_208288b776 = True
    with state._heap.frame(state, (local_t2p_l9048_8891230c84_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9048_8891230c84_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskHasRef_28_ea27da1169(state, value_5)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_enqueue_3900____0b7aa61942 = False
def fn_t2p_rt_message_port_ts_enqueue_3900____0b7aa61942(state, local_t2p_l9049_f2a219c5fc_0, local_t2p_l9050_d7c553e483_1) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_enqueue_3900____0b7aa61942"
    global _linked_fn_t2p_rt_message_port_ts_enqueue_3900____0b7aa61942, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_message_port_ts_enqueue_3900____0b7aa61942:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_message_port_ts_enqueue_3900____0b7aa61942 = True
    with state._heap.frame(state, (local_t2p_l9049_f2a219c5fc_0, local_t2p_l9050_d7c553e483_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9049_f2a219c5fc_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9049_f2a219c5fc_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l9050_d7c553e483_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _roots.keep(value_9.capacity)
                try:
                    value_9.cells.append(_Cell(value_10))
                    value_12 = _roots.keep(len(value_9.cells))
                    value_9.capacity = value_11 if value_12 <= value_11 else max(value_12, max(1, value_11 * 2))
                    if value_9.capacity != value_11:
                        value_9.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9049_f2a219c5fc_0.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskSignal_20_34e3c5f709(state, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_jsPortPost_4378___b09fa149fc = False
def fn_t2p_rt_message_port_ts_jsPortPost_4378___b09fa149fc(state, local_t2p_l9051_dc1704d816_0, local_t2p_l9052_8e85ad6dfd_1):
    "Generated function: fn_t2p_rt_message_port_ts_jsPortPost_4378___b09fa149fc"
    global _linked_fn_t2p_rt_message_port_ts_jsPortPost_4378___b09fa149fc, unit_15889def3e77, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_message_port_ts_jsPortPost_4378___b09fa149fc:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_message_port_ts_jsPortPost_4378___b09fa149fc = True
    with state._heap.frame(state, (local_t2p_l9051_dc1704d816_0, local_t2p_l9052_8e85ad6dfd_1,)) as _roots:
        try:
            try:
                value_3 = local_t2p_l9051_dc1704d816_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l9051_dc1704d816_0.get()
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                    value_10 = not (value_9)
                    value_6 = value_10
                value_11 = value_6
                if value_6:
                    value_12 = local_t2p_l9051_dc1704d816_0.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                    value_15 = not (value_14)
                    value_11 = value_15
                local_t2p_l9053_3c0f336b4b_15 = value_11
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9052_8e85ad6dfd_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_f62f0deb74(state, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l9054_a9c6b82efc_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l9054_a9c6b82efc_20.get()
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = _roots.keep(not (value_24))
                if value_25:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_26)
                                value_27 = local_t2p_l9054_a9c6b82efc_20.get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                value_30 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortPostReply_1_7cf6e7471e(False, value_26, value_29))
                                local_t2p_l9055_d15b89880b_30 = _roots.bind(_Cell(value_30))
                            value_32 = _roots.keep(local_t2p_l9055_d15b89880b_30)
                            value_33 = _roots.keep(value_32)
                        _roots.operands[0].append(value_33)
                        return value_33
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l9053_3c0f336b4b_15
                value_35 = _roots.keep(not (value_34))
                if value_35:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_36)
                                value_37 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortPostReply_1_7cf6e7471e(True, value_36, ""))
                                local_t2p_l9056_e44390b91c_37 = _roots.bind(_Cell(value_37))
                            value_39 = _roots.keep(local_t2p_l9056_e44390b91c_37)
                            value_40 = _roots.keep(value_39)
                        _roots.operands[0].append(value_40)
                        return value_40
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l9051_dc1704d816_0.get()
                _roots.operands[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _roots.operands[-1].append(value_42)
                value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                if value_43:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_44 = _Cell(True)
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortPostReply_1_7cf6e7471e(True, value_45, ""))
                                local_t2p_l9057_e91360953a_46 = _roots.bind(_Cell(value_46))
                            value_48 = _roots.keep(local_t2p_l9057_e91360953a_46)
                            value_49 = _roots.keep(value_48)
                        _roots.operands[0].append(value_49)
                        return value_49
                else:
                    pass
            try:
                value_50 = local_t2p_l9051_dc1704d816_0.get()
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                value_56 = local_t2p_l9051_dc1704d816_0.get()
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                value_59 = 1.0 - value_58
                value_60 = value_59
                if math.isnan(value_60):
                    value_60 = 0
                elif math.isinf(value_60):
                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                else:
                    value_60 = int(value_60)
                value_61 = int(value_60) & ((1 << 64) - 1)
                if value_61 < 0 or value_61 >= len(value_55.cells):
                    raise PortableFault(1, None)
                value_62 = value_55.cells[value_61].get()
                value_63 = _storage._copy_6a8d46fc45c4bb(value_62, False)
                local_t2p_l9058_282e7e23f7_63 = _roots.bind(_Cell(value_63))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_65 = local_t2p_l9058_282e7e23f7_63.get()
                _roots.operands[-1].append(value_65)
                value_66 = _storage._read_tag_6a8d46fc45c4bb(value_65, _roots.operands[-1])
                value_67 = value_66 == 0
                if value_67:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_68 = _Cell(False)
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortPostReply_1_7cf6e7471e(True, value_69, ""))
                                local_t2p_l9059_302aeb80a9_70 = _roots.bind(_Cell(value_70))
                            value_72 = _roots.keep(local_t2p_l9059_302aeb80a9_70)
                            value_73 = _roots.keep(value_72)
                        _roots.operands[0].append(value_73)
                        return value_73
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l9058_282e7e23f7_63.get()
                _roots.operands[-1].append(value_74)
                if value_74.tag != 1:
                    raise PortableFault(1, None)
                value_75 = value_74._read(0)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                with _roots.heap.scope_context:
                    try:
                        value_77 = local_t2p_l9054_a9c6b82efc_20.get()
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                        value_80 = Type_t2p_rt_message_port_ts_JsPortPacket_548__c638ad79a4(False, value_79)
                        local_t2p_l9060_957488c0dd_80 = _roots.bind(_Cell(value_80))
                    finally:
                        _roots.heap.poll()
                    value_82 = _roots.keep(local_t2p_l9060_957488c0dd_80)
                    value_83 = _roots.keep(value_82)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = fn_t2p_rt_message_port_ts_enqueue_3900____0b7aa61942(state, value_76, value_84)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_86 = _Cell(True)
                        _roots.operands[-1].append(value_86)
                        value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_86)
                        _roots.operands[-1].append(value_87)
                        value_88 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortPostReply_1_7cf6e7471e(True, value_87, ""))
                        local_t2p_l9061_f05a56f576_88 = _roots.bind(_Cell(value_88))
                    value_90 = _roots.keep(local_t2p_l9061_f05a56f576_88)
                    value_91 = _roots.keep(value_90)
                _roots.operands[0].append(value_91)
                return value_91
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_take_5057____abcf10a53f(state, local_t2p_l9062_28a803d13d_0):
    "Generated function: fn_t2p_rt_message_port_ts_take_5057____abcf10a53f"
    with state._heap.frame(state, (local_t2p_l9062_28a803d13d_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l9062_28a803d13d_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l9062_28a803d13d_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
                value_9 = value_8
                if math.isnan(value_9):
                    value_9 = 0
                elif math.isinf(value_9):
                    value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                else:
                    value_9 = int(value_9)
                value_10 = int(value_9) & ((1 << 64) - 1)
                if value_10 < 0 or value_10 >= len(value_5.cells):
                    raise PortableFault(1, None)
                value_11 = value_5.cells[value_10].get()
                local_t2p_l9063_9b54320165_11 = _roots.bind(_Cell(value_11))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    value_15 = local_t2p_l9062_28a803d13d_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_14 = value_18
                except PortableFault as value_19:
                    value_13 = value_19
                    value_14 = None
                value_20 = local_t2p_l9062_28a803d13d_0.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[7].get() if value_21._addressed & (1 << 7) else value_21._fields[7])
                value_23 = _roots.keep(value_22)
                if math.isnan(value_23):
                    value_23 = 0
                elif math.isinf(value_23):
                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                else:
                    value_23 = int(value_23)
                value_24 = int(value_23) & ((1 << 64) - 1)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_25 = fn_t2p_rt_message_port_ts_emptySnapshot_147_b1dcdac439(state)
                        _roots.operands[-1].append(value_25)
                        value_26 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortPacket_548__c638ad79a4(False, value_25))
                        local_t2p_l9064_8259c523a7_26 = _roots.bind(_Cell(value_26))
                    value_28 = _roots.keep(local_t2p_l9064_8259c523a7_26)
                    value_29 = _roots.keep(value_28)
                if value_13 is not None:
                    raise value_13
                if value_24 < 0 or value_24 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_14.cells[value_24].value = value_29
            try:
                value_30 = None
                try:
                    value_32 = local_t2p_l9062_28a803d13d_0.get()
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_31 = value_33
                except PortableFault as value_34:
                    value_30 = value_34
                    value_31 = None
                value_35 = local_t2p_l9062_28a803d13d_0.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = (value_36._fields[7].get() if value_36._addressed & (1 << 7) else value_36._fields[7])
                value_38 = value_37 + 1.0
                if value_30 is not None:
                    raise value_30
                value_31._cell(7).value = value_38
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_39 = local_t2p_l9062_28a803d13d_0.get()
                _roots.operands[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _roots.operands[-1].append(value_40)
                value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                value_42 = local_t2p_l9062_28a803d13d_0.get()
                _roots.operands[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _roots.operands[-1].append(value_43)
                value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                _roots.operands[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _roots.operands[-1].append(value_45)
                value_46 = _roots.keep(len(value_45.cells))
                value_47 = int(value_46) & ((1 << 64) - 1)
                value_48 = float(value_47)
                value_49 = value_41 == value_48
                if value_49:
                    with _roots.heap.statement_context:
                        value_50 = _roots.keep(None)
                        try:
                            value_52 = local_t2p_l9062_28a803d13d_0.get()
                            _roots.operands[-1].append(value_52)
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _roots.operands[-1].append(value_53)
                            value_51 = value_53
                        except PortableFault as value_54:
                            value_50 = value_54
                            value_51 = None
                        with _roots.heap.scope_context:
                            try:
                                value_55 = _Vector([], 0)
                                local_t2p_l9065_d5e1153a0b_55 = _roots.bind(_Cell(value_55))
                            finally:
                                _roots.heap.poll()
                            value_57 = _roots.keep(local_t2p_l9065_d5e1153a0b_55)
                            value_58 = _roots.keep(value_57)
                        if value_50 is not None:
                            raise value_50
                        value_51._cell(6).value = value_58
                    try:
                        value_59 = None
                        try:
                            value_61 = local_t2p_l9062_28a803d13d_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_60 = value_62
                        except PortableFault as value_63:
                            value_59 = value_63
                            value_60 = None
                        if value_59 is not None:
                            raise value_59
                        value_60._cell(7).value = 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l9062_28a803d13d_0.get()
                        _roots.operands[-1].append(value_64)
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = (value_65._fields[7].get() if value_65._addressed & (1 << 7) else value_65._fields[7])
                        value_67 = value_66 >= 1024.0
                        value_68 = value_67
                        if value_67:
                            value_69 = local_t2p_l9062_28a803d13d_0.get()
                            _roots.operands[-1].append(value_69)
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            _roots.operands[-1].append(value_70)
                            value_71 = (value_70._fields[7].get() if value_70._addressed & (1 << 7) else value_70._fields[7])
                            value_72 = value_71 * 2.0
                            value_73 = local_t2p_l9062_28a803d13d_0.get()
                            _roots.operands[-1].append(value_73)
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            _roots.operands[-1].append(value_74)
                            value_75 = (value_74._fields[6].get() if value_74._addressed & (1 << 6) else value_74._fields[6])
                            _roots.operands[-1].append(value_75)
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            _roots.operands[-1].append(value_76)
                            value_77 = _roots.keep(len(value_76.cells))
                            value_78 = int(value_77) & ((1 << 64) - 1)
                            value_79 = float(value_78)
                            value_80 = value_72 >= value_79
                            value_68 = value_80
                        if value_68:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_81 = _Vector([], 0)
                                            local_t2p_l9066_d0f6d7a002_81 = _roots.bind(_Cell(value_81))
                                        finally:
                                            _roots.heap.poll()
                                        value_83 = _roots.keep(local_t2p_l9066_d0f6d7a002_81)
                                        value_84 = _roots.keep(value_83)
                                    local_t2p_l9067_d20829e19e_84 = _roots.bind(_Cell(value_84))
                                with _roots.heap.statement_context:
                                    try:
                                        value_86 = local_t2p_l9062_28a803d13d_0.get()
                                        if value_86 is None:
                                            raise PortableFault(1, None)
                                        value_87 = value_86.get()
                                        value_88 = (value_87._fields[7].get() if value_87._addressed & (1 << 7) else value_87._fields[7])
                                        local_t2p_l9068_295ba48ba5_88 = value_88
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_90 = local_t2p_l9068_295ba48ba5_88
                                                value_91 = local_t2p_l9062_28a803d13d_0.get()
                                                if value_91 is None:
                                                    raise PortableFault(1, None)
                                                value_92 = value_91.get()
                                                value_93 = (value_92._fields[6].get() if value_92._addressed & (1 << 6) else value_92._fields[6])
                                                if value_93 is None:
                                                    raise PortableFault(1, None)
                                                value_94 = value_93.get()
                                                value_95 = len(value_94.cells)
                                                value_96 = int(value_95) & ((1 << 64) - 1)
                                                value_97 = float(value_96)
                                                value_98 = value_90 < value_97
                                                value_99 = value_98
                                            finally:
                                                _roots.heap.poll()
                                            if not value_99:
                                                break
                                            try:
                                                def value_100():
                                                    nonlocal local_t2p_l9068_295ba48ba5_88
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l9067_d20829e19e_84.get()
                                                        _roots.operands[-1].append(value_101)
                                                        if value_101 is None:
                                                            raise PortableFault(1, None)
                                                        value_102 = value_101.get()
                                                        _roots.operands[-1].append(value_102)
                                                        value_103 = local_t2p_l9062_28a803d13d_0.get()
                                                        _roots.operands[-1].append(value_103)
                                                        if value_103 is None:
                                                            raise PortableFault(1, None)
                                                        value_104 = value_103.get()
                                                        _roots.operands[-1].append(value_104)
                                                        value_105 = (value_104._fields[6].get() if value_104._addressed & (1 << 6) else value_104._fields[6])
                                                        _roots.operands[-1].append(value_105)
                                                        if value_105 is None:
                                                            raise PortableFault(1, None)
                                                        value_106 = value_105.get()
                                                        _roots.operands[-1].append(value_106)
                                                        value_107 = local_t2p_l9068_295ba48ba5_88
                                                        value_108 = _roots.keep(value_107)
                                                        if math.isnan(value_108):
                                                            value_108 = 0
                                                        elif math.isinf(value_108):
                                                            value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                                                        else:
                                                            value_108 = int(value_108)
                                                        value_109 = int(value_108) & ((1 << 64) - 1)
                                                        if value_109 < 0 or value_109 >= len(value_106.cells):
                                                            raise PortableFault(1, None)
                                                        value_110 = value_106.cells[value_109].get()
                                                        _roots.operands[-1].append(value_110)
                                                        value_111 = _roots.keep(value_102.capacity)
                                                        try:
                                                            value_102.cells.append(_Cell(value_110))
                                                            value_112 = _roots.keep(len(value_102.cells))
                                                            value_102.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                                                            if value_102.capacity != value_111:
                                                                value_102.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_100()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_113():
                                                    nonlocal local_t2p_l9068_295ba48ba5_88
                                                    try:
                                                        value_114 = local_t2p_l9068_295ba48ba5_88
                                                        value_115 = value_114 + 1.0
                                                        local_t2p_l9068_295ba48ba5_88 = value_115
                                                    finally:
                                                        _roots.heap.poll()
                                                value_113()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_116 = None
                                    try:
                                        value_118 = local_t2p_l9062_28a803d13d_0.get()
                                        if value_118 is None:
                                            raise PortableFault(1, None)
                                        value_119 = value_118.get()
                                        value_117 = value_119
                                    except PortableFault as value_120:
                                        value_116 = value_120
                                        value_117 = None
                                    value_121 = local_t2p_l9067_d20829e19e_84.get()
                                    if value_116 is not None:
                                        raise value_116
                                    value_117._cell(6).value = value_121
                                finally:
                                    _roots.heap.poll()
                                try:
                                    value_122 = None
                                    try:
                                        value_124 = local_t2p_l9062_28a803d13d_0.get()
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        value_123 = value_125
                                    except PortableFault as value_126:
                                        value_122 = value_126
                                        value_123 = None
                                    if value_122 is not None:
                                        raise value_122
                                    value_123._cell(7).value = 0.0
                                finally:
                                    _roots.heap.poll()
                        else:
                            pass
            try:
                value_127 = local_t2p_l9063_9b54320165_11.get()
                _roots.operands[0].append(value_127)
                return value_127
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_jsPortReceive_575_c7e4cb2127 = False
def fn_t2p_rt_message_port_ts_jsPortReceive_575_c7e4cb2127(state, local_t2p_l9069_27d955f12a_0):
    "Generated function: fn_t2p_rt_message_port_ts_jsPortReceive_575_c7e4cb2127"
    global _linked_fn_t2p_rt_message_port_ts_jsPortReceive_575_c7e4cb2127, unit_15889def3e77, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_message_port_ts_jsPortReceive_575_c7e4cb2127:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_message_port_ts_jsPortReceive_575_c7e4cb2127 = True
    with state._heap.frame(state, (local_t2p_l9069_27d955f12a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9069_27d955f12a_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l9069_27d955f12a_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
                    value_9 = local_t2p_l9069_27d955f12a_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _roots.keep(len(value_12.cells))
                    value_14 = int(value_13) & ((1 << 64) - 1)
                    value_15 = float(value_14)
                    value_16 = value_8 >= value_15
                    value_5 = value_16
                if value_5:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_17)
                                value_18 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortReadReply_1_2379db4b74(False, value_17))
                                local_t2p_l9070_1c17382520_18 = _roots.bind(_Cell(value_18))
                            value_20 = _roots.keep(local_t2p_l9070_1c17382520_18)
                            value_21 = _roots.keep(value_20)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l9069_27d955f12a_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = fn_t2p_rt_message_port_ts_take_5057____abcf10a53f(state, value_23)
                _roots.operands[-1].append(value_24)
                local_t2p_l9071_dc32d1b317_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l9071_dc32d1b317_24.get()
                _roots.operands[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _roots.operands[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                if value_28:
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l9069_27d955f12a_0.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424(state, value_30)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_32)
                                value_33 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortReadReply_1_2379db4b74(False, value_32))
                                local_t2p_l9072_7f7b0d515e_33 = _roots.bind(_Cell(value_33))
                            value_35 = _roots.keep(local_t2p_l9072_7f7b0d515e_33)
                            value_36 = _roots.keep(value_35)
                        _roots.operands[0].append(value_36)
                        return value_36
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l9071_dc32d1b317_24.get()
                        _roots.operands[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217(state, value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortReadReply_1_2379db4b74(True, value_41))
                        local_t2p_l9073_e6d4971755_42 = _roots.bind(_Cell(value_42))
                    value_44 = _roots.keep(local_t2p_l9073_e6d4971755_42)
                    value_45 = _roots.keep(value_44)
                _roots.operands[0].append(value_45)
                return value_45
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_deliver_6115____b7cb19ab27 = False
def fn_t2p_rt_message_port_ts_deliver_6115____b7cb19ab27(state, local_t2p_l9074_a53ba80f8b_0) -> bool:
    "Generated function: fn_t2p_rt_message_port_ts_deliver_6115____b7cb19ab27"
    global _linked_fn_t2p_rt_message_port_ts_deliver_6115____b7cb19ab27, unit_15889def3e77, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_message_port_ts_deliver_6115____b7cb19ab27:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_message_port_ts_deliver_6115____b7cb19ab27 = True
    with state._heap.frame(state, (local_t2p_l9074_a53ba80f8b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9074_a53ba80f8b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_message_port_ts_take_5057____abcf10a53f(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l9075_9743500874_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9075_9743500874_4.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l9074_a53ba80f8b_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424(state, value_10)
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_12)
                local_t2p_l9076_147f56c60e_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l9075_9743500874_4.get()
                            _roots.operands[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217(state, value_19)
                            _roots.operands[-1].append(value_20)
                            local_t2p_l9076_147f56c60e_12.value = _storage._store_37f69ecb266d05(local_t2p_l9076_147f56c60e_12.value, value_20)
                    except _Thrown as value_15:
                        if value_15.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l9077_e00567b932_20 = _roots.bind(_Cell(value_15.value))
                                with _roots.heap.statement_context:
                                    value_22 = local_t2p_l9074_a53ba80f8b_0.get()
                                    _roots.operands[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _roots.operands[-1].append(value_23)
                                    value_24 = (value_23._fields[9].get() if value_23._addressed & (1 << 9) else value_23._fields[9])
                                    _roots.operands[-1].append(value_24)
                                    value_25 = local_t2p_l9077_e00567b932_20.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                    _roots.operands[-1].append(value_26)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_24.invoke(value_26)
                                with _roots.heap.statement_context:
                                    raise _Return(True)
                        else:
                            raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            pass
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
            with _roots.heap.statement_context:
                value_28 = local_t2p_l9074_a53ba80f8b_0.get()
                _roots.operands[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _roots.operands[-1].append(value_29)
                value_30 = (value_29._fields[8].get() if value_29._addressed & (1 << 8) else value_29._fields[8])
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l9076_147f56c60e_12.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_33 = value_30.invoke(value_32)
            with _roots.heap.statement_context:
                raise _Return(True)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424 = False
def fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424(state, local_t2p_l9078_18cc5c75bb_0) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424"
    global _linked_fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424, unit_40e26e1aaafd
    if not _linked_fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424:
        from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
        _linked_fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424 = True
    with state._heap.frame(state, (local_t2p_l9078_18cc5c75bb_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9078_18cc5c75bb_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l9078_18cc5c75bb_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                    value_5 = value_8
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l9078_18cc5c75bb_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                if value_9 is not None:
                    raise value_9
                value_10._cell(4).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = local_t2p_l9078_18cc5c75bb_0.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l9078_18cc5c75bb_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                def value_20(capture0):
                    def invoke():
                        return fn_t2p_rt_message_port_ts_t2p_static_fn_675_33fa5f3b1b(state, capture0)
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        return value_20(value_22)
                    return _Function(fn_t2p_rt_message_port_ts_t2p_static_fn_675_33fa5f3b1b, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_t2p_static_fn_675_33fa5f3b1b), (state, capture0,))
                value_23 = _roots.keep(value_20(value_19))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_jsNodeTaskClose_337_f9cef76730(state, value_17, value_24)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_t2p_static_fn_191_c95c0df593(state, local_t2p_l9079_343c4957ba_0) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_t2p_static_fn_191_c95c0df593"
    with state._heap.frame(state, (local_t2p_l9079_343c4957ba_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9079_343c4957ba_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_message_port_ts_retire_2321____6c922d9d97(state, value_3)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_t2p_static_fn_198_38729ade91(state, local_t2p_l9080_b426c75cef_0) -> float:
    "Generated function: fn_t2p_rt_message_port_ts_t2p_static_fn_198_38729ade91"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l9080_b426c75cef_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = len(value_5.cells)
            value_7 = int(value_6) & ((1 << 64) - 1)
            value_8 = float(value_7)
            value_9 = local_t2p_l9080_b426c75cef_0.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9.get()
            value_11 = (value_10._fields[7].get() if value_10._addressed & (1 << 7) else value_10._fields[7])
            value_12 = value_8 - value_11
            _leaf_result = value_12
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l9080_b426c75cef_0, _leaf_result))

def fn_t2p_rt_message_port_ts_t2p_static_fn_203_c9aedf4276(state, local_t2p_l9081_983033503e_0) -> float:
    "Generated function: fn_t2p_rt_message_port_ts_t2p_static_fn_203_c9aedf4276"
    with state._heap.frame(state, (local_t2p_l9081_983033503e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9081_983033503e_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = local_t2p_l9081_983033503e_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = _roots.keep(len(value_8.cells))
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_4 >= value_11
                if value_12:
                    value_13 = 0.0
                else:
                    value_14 = local_t2p_l9081_983033503e_0.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l9081_983033503e_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                    value_21 = _roots.keep(value_20)
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_22 < 0 or value_22 >= len(value_17.cells):
                        raise PortableFault(1, None)
                    value_23 = value_17.cells[value_22].get()
                    _roots.operands[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                    if value_25:
                        value_26 = 2.0
                    else:
                        value_26 = 1.0
                    value_13 = value_26
                return value_13
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_t2p_static_fn_214_dbdc04b733(state, local_t2p_l9082_1f93d1631b_0) -> bool:
    "Generated function: fn_t2p_rt_message_port_ts_t2p_static_fn_214_dbdc04b733"
    with state._heap.frame(state, (local_t2p_l9082_1f93d1631b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9082_1f93d1631b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_message_port_ts_deliver_6115____b7cb19ab27(state, value_3)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_message_port_ts_t2p_static_fn_675_33fa5f3b1b(state, local_t2p_l9083_80d9439bbf_0) -> None:
    "Generated function: fn_t2p_rt_message_port_ts_t2p_static_fn_675_33fa5f3b1b"
    with state._heap.frame(state, (local_t2p_l9083_80d9439bbf_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l9083_80d9439bbf_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                local_t2p_l9084_8c3eee89af_4 = _roots.bind(_Cell(value_4))
            finally:
                _roots.heap.poll()
            try:
                value_6 = local_t2p_l9084_8c3eee89af_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = local_t2p_l9083_80d9439bbf_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                value_13 = 1.0 - value_12
                value_14 = value_13
                if math.isnan(value_14):
                    value_14 = 0
                elif math.isinf(value_14):
                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                else:
                    value_14 = int(value_14)
                value_15 = int(value_14) & ((1 << 64) - 1)
                if value_15 < 0 or value_15 >= len(value_9.cells):
                    raise PortableFault(1, None)
                value_16 = value_9.cells[value_15].get()
                value_17 = _storage._copy_6a8d46fc45c4bb(value_16, False)
                local_t2p_l9085_7bf373272d_17 = _roots.bind(_Cell(value_17))
            finally:
                _roots.heap.poll()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l9084_8c3eee89af_4.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_20 = value_24
                except PortableFault as value_25:
                    value_19 = value_25
                    value_20 = None
                value_26 = local_t2p_l9083_80d9439bbf_0.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = Type_t2p_rt_message_port_ts_JsPortSide_616____fc234332e3._empty_0
                if value_19 is not None:
                    raise value_19
                if value_30 < 0 or value_30 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_20.cells[value_30].value = _storage._store_6a8d46fc45c4bb(value_20.cells[value_30].value, value_31)
            finally:
                _roots.heap.poll()
            try:
                value_32 = None
                try:
                    value_34 = local_t2p_l9083_80d9439bbf_0.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                if value_32 is not None:
                    raise value_32
                value_33._cell(5).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_37 = _roots.keep(None)
                try:
                    value_39 = local_t2p_l9083_80d9439bbf_0.get()
                    _roots.operands[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _roots.operands[-1].append(value_40)
                    value_38 = value_40
                except PortableFault as value_41:
                    value_37 = value_41
                    value_38 = None
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_42 = _Vector([], 0)
                                local_t2p_l9086_6f5596cc24_42 = _roots.bind(_Cell(value_42))
                            finally:
                                _roots.heap.poll()
                            value_44 = _roots.keep(local_t2p_l9086_6f5596cc24_42)
                            value_45 = _roots.keep(value_44)
                        value_46 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortGroup_726___b6b528fe68(value_45))
                        local_t2p_l9087_ec677f0f77_46 = _roots.bind(_Cell(value_46))
                    value_48 = _roots.keep(local_t2p_l9087_ec677f0f77_46)
                    value_49 = _roots.keep(value_48)
                if value_37 is not None:
                    raise value_37
                value_38._cell(1).value = value_49
            with _roots.heap.statement_context:
                value_50 = _roots.keep(None)
                try:
                    value_52 = local_t2p_l9083_80d9439bbf_0.get()
                    _roots.operands[-1].append(value_52)
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    _roots.operands[-1].append(value_53)
                    value_51 = value_53
                except PortableFault as value_54:
                    value_50 = value_54
                    value_51 = None
                with _roots.heap.scope_context:
                    try:
                        value_55 = _Vector([], 0)
                        local_t2p_l9088_419e889a83_55 = _roots.bind(_Cell(value_55))
                    finally:
                        _roots.heap.poll()
                    value_57 = _roots.keep(local_t2p_l9088_419e889a83_55)
                    value_58 = _roots.keep(value_57)
                if value_50 is not None:
                    raise value_50
                value_51._cell(6).value = value_58
            try:
                value_59 = None
                try:
                    value_61 = local_t2p_l9083_80d9439bbf_0.get()
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                if value_59 is not None:
                    raise value_59
                value_60._cell(7).value = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_64 = local_t2p_l9085_7bf373272d_17.get()
                _roots.operands[-1].append(value_64)
                value_65 = _storage._read_tag_6a8d46fc45c4bb(value_64, _roots.operands[-1])
                value_66 = value_65 == 1
                if value_66:
                    with _roots.heap.statement_context:
                        value_67 = local_t2p_l9085_7bf373272d_17.get()
                        _roots.operands[-1].append(value_67)
                        if value_67.tag != 1:
                            raise PortableFault(1, None)
                        value_68 = value_67._read(0)
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_70 = fn_t2p_rt_message_port_ts_emptySnapshot_147_b1dcdac439(state)
                                _roots.operands[-1].append(value_70)
                                value_71 = _roots.keep(Type_t2p_rt_message_port_ts_JsPortPacket_548__c638ad79a4(True, value_70))
                                local_t2p_l9089_b71b7424f3_71 = _roots.bind(_Cell(value_71))
                            value_73 = _roots.keep(local_t2p_l9089_b71b7424f3_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = fn_t2p_rt_message_port_ts_enqueue_3900____0b7aa61942(state, value_69, value_75)
                else:
                    pass
            with _roots.heap.statement_context:
                value_77 = local_t2p_l9083_80d9439bbf_0.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = fn_t2p_rt_message_port_ts_release_2198____363e31bf4d(state, value_78)
            with _roots.heap.statement_context:
                value_80 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_82 = local_t2p_l9083_80d9439bbf_0.get()
                            _roots.operands[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _roots.operands[-1].append(value_83)
                            value_84 = (value_83._fields[10].get() if value_83._addressed & (1 << 10) else value_83._fields[10])
                            _roots.operands[-1].append(value_84)
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.invoke()
                    except _Thrown as value_81:
                        raise
                except BaseException as value_81:
                    value_80 = value_81
                if not isinstance(value_80, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_80):
                            with _roots.heap.statement_context:
                                value_86 = _roots.keep(None)
                                try:
                                    value_88 = local_t2p_l9083_80d9439bbf_0.get()
                                    _roots.operands[-1].append(value_88)
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _roots.operands[-1].append(value_89)
                                    value_87 = value_89
                                except PortableFault as value_90:
                                    value_86 = value_90
                                    value_87 = None
                                def value_91():
                                    def invoke(argument0):
                                        return fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30(state, _Cell(argument0))
                                    def clone():
                                        return value_91()
                                    return _Function(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30), (state, ))
                                value_92 = _roots.keep(value_91())
                                if value_86 is not None:
                                    raise value_86
                                value_87._cell(8).value = value_92
                            with _roots.heap.statement_context:
                                value_93 = _roots.keep(None)
                                try:
                                    value_95 = local_t2p_l9083_80d9439bbf_0.get()
                                    _roots.operands[-1].append(value_95)
                                    if value_95 is None:
                                        raise PortableFault(1, None)
                                    value_96 = value_95.get()
                                    _roots.operands[-1].append(value_96)
                                    value_94 = value_96
                                except PortableFault as value_97:
                                    value_93 = value_97
                                    value_94 = None
                                def value_98():
                                    def invoke(argument0):
                                        return fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30(state, _Cell(argument0))
                                    def clone():
                                        return value_98()
                                    return _Function(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreValue_1393__d3cb719d30), (state, ))
                                value_99 = _roots.keep(value_98())
                                if value_93 is not None:
                                    raise value_93
                                value_94._cell(9).value = value_99
                            with _roots.heap.statement_context:
                                value_100 = _roots.keep(None)
                                try:
                                    value_102 = local_t2p_l9083_80d9439bbf_0.get()
                                    _roots.operands[-1].append(value_102)
                                    if value_102 is None:
                                        raise PortableFault(1, None)
                                    value_103 = value_102.get()
                                    _roots.operands[-1].append(value_103)
                                    value_101 = value_103
                                except PortableFault as value_104:
                                    value_100 = value_104
                                    value_101 = None
                                def value_105():
                                    def invoke():
                                        return fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131(state)
                                    def clone():
                                        return value_105()
                                    return _Function(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131, invoke, clone, state._function_code(fn_t2p_rt_message_port_ts_ignoreClose_1439__c972637131), (state, ))
                                value_106 = _roots.keep(value_105())
                                if value_100 is not None:
                                    raise value_100
                                value_101._cell(10).value = value_106
                    except BaseException as value_81:
                        value_80 = value_81
                if value_80 is not None:
                    raise value_80
            return None
        except _Return as returned:
            return returned.value
