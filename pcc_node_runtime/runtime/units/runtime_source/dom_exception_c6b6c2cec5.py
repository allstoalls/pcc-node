# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_dom_exception_ts_DomState_666____cbf51e42e8(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636343666366435663635373836333635373037343639366636653566373437335f73343436663664353337343631373436353566333633363336"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(1)

_linked_fn_t2p_rt_dom_exception_ts_invalidThis_1272_e8cb0999cf = False
def fn_t2p_rt_dom_exception_ts_invalidThis_1272_e8cb0999cf(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_invalidThis_1272_e8cb0999cf"
    global _linked_fn_t2p_rt_dom_exception_ts_invalidThis_1272_e8cb0999cf, unit_6cb9d543971e, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_dom_exception_ts_invalidThis_1272_e8cb0999cf:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_dom_exception_ts_invalidThis_1272_e8cb0999cf = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l8925_74c0b66180_3 = _roots.bind(_Cell(value_3))
                    finally:
                        _roots.heap.poll()
                    value_5 = _roots.keep(local_t2p_l8925_74c0b66180_3)
                    value_6 = _roots.keep(value_5)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_2, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l8926_78c1af619a_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8926_78c1af619a_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 != 6
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: missing DOMException error storage")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                    try:
                        value_15 = state.global_t2p_rt_dom_exception_ts_empty_1113____eea4fdc38b.get()
                        _roots.operands[0].append(value_15)
                        return value_15
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8926_78c1af619a_8.get()
                _roots.operands[-1].append(value_16)
                if value_16.tag != 6:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("message")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("Value of \"this\" must be of DOMException")
                _roots.operands[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_18, value_19, value_22, value_23, value_24, value_25)
            with _roots.heap.statement_context:
                value_27 = local_t2p_l8926_78c1af619a_8.get()
                _roots.operands[-1].append(value_27)
                if value_27.tag != 6:
                    raise PortableFault(1, None)
                value_28 = value_27._read(0)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("toString")
                _roots.operands[-1].append(value_30)
                value_31 = _Cell("DOMException.invalidThis.toString")
                _roots.operands[-1].append(value_31)
                def value_32():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_32()
                    return _Function(fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0, invoke, clone, state._function_code(fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_31, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(False)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(True)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(True)
                _roots.operands[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_29, value_30, value_36, value_37, value_38, value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l8926_78c1af619a_8.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("code")
                _roots.operands[-1].append(value_44)
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell("ERR_INVALID_THIS")
                _roots.operands[-1].append(value_47)
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(True)
                _roots.operands[-1].append(value_50)
                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_43, value_46, value_49, value_50)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l8926_78c1af619a_8.get()
                _roots.operands[-1].append(value_52)
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_54)
                _roots.operands[-1].append(value_55)
            try:
                value_56 = state.global_t2p_rt_dom_exception_ts_empty_1113____eea4fdc38b.get()
                _roots.operands[0].append(value_56)
                return value_56
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_exception_ts_state_1910____8d5fd6c6df(state, local_t2p_l8927_e51144f187_0):
    "Generated function: fn_t2p_rt_dom_exception_ts_state_1910____8d5fd6c6df"
    with state._heap.frame(state, (local_t2p_l8927_e51144f187_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8927_e51144f187_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = state.global_t2p_rt_dom_exception_ts_states_1059____846c2a5a9e.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = local_t2p_l8927_e51144f187_0.get()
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
                        value_10 = state.global_t2p_rt_dom_exception_ts_states_1059____846c2a5a9e.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l8927_e51144f187_0.get()
                        _roots.operands[-1].append(value_11)
                        if value_11.tag != 6:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _roots.operands[-1].append(value_12)
                        value_13 = state.global_t2p_rt_dom_exception_ts_empty_1113____eea4fdc38b.get()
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
                value_17 = fn_t2p_rt_dom_exception_ts_invalidThis_1272_e8cb0999cf(state)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_construct_2097___8c205498fd = False
def fn_t2p_rt_dom_exception_ts_construct_2097___8c205498fd(state, local_t2p_l8928_d7a5cbbf29_0, local_t2p_l8929_367ca70519_1):
    "Generated function: fn_t2p_rt_dom_exception_ts_construct_2097___8c205498fd"
    global _linked_fn_t2p_rt_dom_exception_ts_construct_2097___8c205498fd, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_dom_exception_ts_construct_2097___8c205498fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_dom_exception_ts_construct_2097___8c205498fd = True
    with state._heap.frame(state, (local_t2p_l8928_d7a5cbbf29_0, local_t2p_l8929_367ca70519_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l8930_a5f039ebb3_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l8930_a5f039ebb3_5)
                    value_8 = _roots.keep(value_7)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_4, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l8931_f6523da090_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8928_d7a5cbbf29_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("prototype")
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l8932_f812c07552_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8932_f812c07552_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 != 6
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l8932_f812c07552_16.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                    value_24 = value_23 != 1
                    value_21 = value_24
                if value_21:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l8932_f812c07552_16.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                        value_27 = value_26 == 5
                        if value_27:
                            value_29 = local_t2p_l8932_f812c07552_16.get()
                            _roots.operands[-1].append(value_29)
                            if value_29.tag != 5:
                                raise PortableFault(1, None)
                            value_30 = value_29._read(0)
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_31)
                            value_28 = value_32
                        else:
                            value_33 = local_t2p_l8932_f812c07552_16.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_35)
                            value_28 = value_36
                        value_37 = "Object prototype may only be an Object or null: " + value_28
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_38)
                        _roots.operands[-1].append(value_39)
                        _roots.operands[0].append(value_39)
                        return value_39
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l8931_f6523da090_10.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                value_42 = value_41 != 6
                if value_42:
                    with _roots.heap.statement_context:
                        value_43 = _Cell("t2p: missing DOMException Error storage")
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_43)
                        _roots.operands[-1].append(value_44)
                        _roots.operands[0].append(value_44)
                        return value_44
                else:
                    pass
            try:
                value_45 = None
                try:
                    value_47 = local_t2p_l8931_f6523da090_10.get()
                    if value_47.tag != 6:
                        raise PortableFault(1, None)
                    value_48 = value_47._read(0)
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    value_46 = value_49
                except PortableFault as value_50:
                    value_45 = value_50
                    value_46 = None
                value_51 = local_t2p_l8932_f812c07552_16.get()
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                if value_45 is not None:
                    raise value_45
                value_46._cell(0).value = _storage._store_37f69ecb266d05(value_46._cell(0).value, value_52)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_53 = local_t2p_l8929_367ca70519_1.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(0.0)
                _roots.operands[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_54, value_55)
                _roots.operands[-1].append(value_56)
                local_t2p_l8933_bb3eca512f_56 = _roots.bind(_Cell(value_56))
            with _roots.heap.statement_context:
                value_58 = local_t2p_l8933_bb3eca512f_56.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._read_tag_37f69ecb266d05(value_58, _roots.operands[-1])
                value_60 = value_59 == 0
                if value_60:
                    value_62 = _Cell("")
                    _roots.operands[-1].append(value_62)
                    value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_62)
                    _roots.operands[-1].append(value_63)
                    value_61 = value_63
                else:
                    value_64 = local_t2p_l8933_bb3eca512f_56.get()
                    _roots.operands[-1].append(value_64)
                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                    _roots.operands[-1].append(value_65)
                    value_61 = value_65
                local_t2p_l8934_91b5444b68_65 = _roots.bind(_Cell(value_61))
            with _roots.heap.statement_context:
                value_67 = local_t2p_l8929_367ca70519_1.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(1.0)
                _roots.operands[-1].append(value_69)
                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_68, value_69)
                _roots.operands[-1].append(value_70)
                local_t2p_l8935_9d5276783a_70 = _roots.bind(_Cell(value_70))
            with _roots.heap.statement_context:
                value_72 = local_t2p_l8935_9d5276783a_70.get()
                _roots.operands[-1].append(value_72)
                value_73 = _storage._read_tag_37f69ecb266d05(value_72, _roots.operands[-1])
                value_74 = value_73 == 0
                if value_74:
                    value_76 = _Cell("Error")
                    _roots.operands[-1].append(value_76)
                    value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_76)
                    _roots.operands[-1].append(value_77)
                    value_75 = value_77
                else:
                    value_78 = local_t2p_l8935_9d5276783a_70.get()
                    _roots.operands[-1].append(value_78)
                    value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                    _roots.operands[-1].append(value_79)
                    value_75 = value_79
                local_t2p_l8936_8f807380cb_79 = _roots.bind(_Cell(value_75))
            with _roots.heap.statement_context:
                value_81 = local_t2p_l8936_8f807380cb_79.get()
                _roots.operands[-1].append(value_81)
                value_82 = _storage._read_tag_37f69ecb266d05(value_81, _roots.operands[-1])
                value_83 = value_82 == 6
                value_84 = value_83
                if value_83:
                    value_85 = local_t2p_l8936_8f807380cb_79.get()
                    _roots.operands[-1].append(value_85)
                    value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                    _roots.operands[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _roots.operands[-1].append(value_87)
                    value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_87)
                    value_89 = _roots.keep(not (value_88))
                    value_84 = value_89
                if value_84:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_90 = local_t2p_l8936_8f807380cb_79.get()
                            _roots.operands[-1].append(value_90)
                            value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            value_93 = _Cell("name")
                            _roots.operands[-1].append(value_93)
                            value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_92, value_93)
                            _roots.operands[-1].append(value_94)
                            local_t2p_l8937_130860f6b1_94 = _roots.bind(_Cell(value_94))
                        with _roots.heap.statement_context:
                            value_96 = local_t2p_l8934_91b5444b68_65.get()
                            _roots.operands[-1].append(value_96)
                            value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                            _roots.operands[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_98)
                            local_t2p_l8938_67d3990bc4_99 = value_99
                        with _roots.heap.statement_context:
                            value_101 = local_t2p_l8937_130860f6b1_94.get()
                            _roots.operands[-1].append(value_101)
                            value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                            _roots.operands[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _roots.operands[-1].append(value_103)
                            value_104 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_103)
                            local_t2p_l8939_c84f4e3231_104 = value_104
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_106 = local_t2p_l8939_c84f4e3231_104
                                    value_107 = local_t2p_l8938_67d3990bc4_99
                                    value_108 = Type_t2p_rt_dom_exception_ts_DomState_666____cbf51e42e8(value_106, value_107)
                                    local_t2p_l8940_29e0e75bcc_108 = _roots.bind(_Cell(value_108))
                                finally:
                                    _roots.heap.poll()
                                value_110 = _roots.keep(local_t2p_l8940_29e0e75bcc_108)
                                value_111 = _roots.keep(value_110)
                            local_t2p_l8941_417f528acf_111 = _roots.bind(_Cell(value_111))
                        with _roots.heap.statement_context:
                            value_113 = state.global_t2p_rt_dom_exception_ts_states_1059____846c2a5a9e.get()
                            _roots.operands[-1].append(value_113)
                            value_114 = local_t2p_l8931_f6523da090_10.get()
                            _roots.operands[-1].append(value_114)
                            if value_114.tag != 6:
                                raise PortableFault(1, None)
                            value_115 = value_114._read(0)
                            _roots.operands[-1].append(value_115)
                            value_116 = local_t2p_l8941_417f528acf_111.get()
                            _roots.operands[-1].append(value_116)
                            if not isinstance(value_113, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_113.check(state._heap, value_115, 1, "t2p: invalid weak-table handle")
                            value_113.set_entry(value_115, value_116)
                        with _roots.heap.statement_context:
                            value_117 = local_t2p_l8936_8f807380cb_79.get()
                            _roots.operands[-1].append(value_117)
                            value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                            _roots.operands[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _roots.operands[-1].append(value_119)
                            value_120 = _Cell("cause")
                            _roots.operands[-1].append(value_120)
                            value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_120)
                            _roots.operands[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _roots.operands[-1].append(value_122)
                            value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_119, value_122)
                            if value_123:
                                with _roots.heap.statement_context:
                                    value_124 = local_t2p_l8931_f6523da090_10.get()
                                    _roots.operands[-1].append(value_124)
                                    if value_124.tag != 6:
                                        raise PortableFault(1, None)
                                    value_125 = value_124._read(0)
                                    _roots.operands[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _roots.operands[-1].append(value_126)
                                    value_127 = _Cell("cause")
                                    _roots.operands[-1].append(value_127)
                                    value_128 = local_t2p_l8936_8f807380cb_79.get()
                                    _roots.operands[-1].append(value_128)
                                    value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                                    _roots.operands[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _roots.operands[-1].append(value_130)
                                    value_131 = _Cell("cause")
                                    _roots.operands[-1].append(value_131)
                                    value_132 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_130, value_131)
                                    _roots.operands[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _roots.operands[-1].append(value_133)
                                    value_134 = _Cell(False)
                                    _roots.operands[-1].append(value_134)
                                    value_135 = _Cell(True)
                                    _roots.operands[-1].append(value_135)
                                    value_136 = _Cell(True)
                                    _roots.operands[-1].append(value_136)
                                    value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_126, value_127, value_133, value_134, value_135, value_136)
                            else:
                                pass
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_138 = local_t2p_l8934_91b5444b68_65.get()
                            _roots.operands[-1].append(value_138)
                            value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                            _roots.operands[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _roots.operands[-1].append(value_140)
                            value_141 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_140)
                            local_t2p_l8942_b697470162_141 = value_141
                        with _roots.heap.statement_context:
                            value_143 = local_t2p_l8936_8f807380cb_79.get()
                            _roots.operands[-1].append(value_143)
                            value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                            _roots.operands[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _roots.operands[-1].append(value_145)
                            value_146 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_145)
                            local_t2p_l8943_4ab5f43c68_146 = value_146
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_148 = local_t2p_l8943_4ab5f43c68_146
                                    value_149 = local_t2p_l8942_b697470162_141
                                    value_150 = Type_t2p_rt_dom_exception_ts_DomState_666____cbf51e42e8(value_148, value_149)
                                    local_t2p_l8944_8170c3cea9_150 = _roots.bind(_Cell(value_150))
                                finally:
                                    _roots.heap.poll()
                                value_152 = _roots.keep(local_t2p_l8944_8170c3cea9_150)
                                value_153 = _roots.keep(value_152)
                            local_t2p_l8945_01e6c15649_153 = _roots.bind(_Cell(value_153))
                        with _roots.heap.statement_context:
                            value_155 = state.global_t2p_rt_dom_exception_ts_states_1059____846c2a5a9e.get()
                            _roots.operands[-1].append(value_155)
                            value_156 = local_t2p_l8931_f6523da090_10.get()
                            _roots.operands[-1].append(value_156)
                            if value_156.tag != 6:
                                raise PortableFault(1, None)
                            value_157 = value_156._read(0)
                            _roots.operands[-1].append(value_157)
                            value_158 = local_t2p_l8945_01e6c15649_153.get()
                            _roots.operands[-1].append(value_158)
                            if not isinstance(value_155, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_155.check(state._heap, value_157, 1, "t2p: invalid weak-table handle")
                            value_155.set_entry(value_157, value_158)
            try:
                value_159 = local_t2p_l8931_f6523da090_10.get()
                value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                _roots.operands[0].append(value_160)
                return value_160
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_jsDomExceptionCl_8f6607b836 = False
def fn_t2p_rt_dom_exception_ts_jsDomExceptionCl_8f6607b836(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_jsDomExceptionCl_8f6607b836"
    global _linked_fn_t2p_rt_dom_exception_ts_jsDomExceptionCl_8f6607b836, unit_0c013d66158f, unit_232313f05355, unit_6a3c49a34b26, unit_6cb9d543971e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_dom_exception_ts_jsDomExceptionCl_8f6607b836:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_dom_exception_ts_jsDomExceptionCl_8f6607b836 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("DOMException")
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("DOMException")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_bb6bf533cf(state, value_5)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("DOMException")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_c351b4b6ee(state, value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(True)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(True)
                        _roots.operands[-1].append(value_12)
                        def value_13():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_13()
                            return _Function(fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa, invoke, clone, state._function_code(fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_4, value_7, value_10, value_11, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.value, value_16)
                    with _roots.heap.statement_context:
                        value_17 = state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                        value_19 = value_18 != 6
                        if value_19:
                            with _roots.heap.statement_context:
                                value_20 = _Cell("t2p: missing DOMException constructor")
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                                _roots.operands[-1].append(value_21)
                                _roots.operands[0].append(value_21)
                                return value_21
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_22 = state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.get()
                        _roots.operands[-1].append(value_22)
                        if value_22.tag != 6:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(0)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("prototype")
                        _roots.operands[-1].append(value_25)
                        value_26 = state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(False)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(False)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_24, value_25, value_29, value_30, value_31, value_32)
                    with _roots.heap.statement_context:
                        value_34 = state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell("constructor")
                        _roots.operands[-1].append(value_36)
                        value_37 = state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(True)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(True)
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_35, value_36, value_39, value_40, value_41, value_42)
                    with _roots.heap.statement_context:
                        value_44 = state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell("name")
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell("DOMException.prototype.name:get")
                        _roots.operands[-1].append(value_47)
                        def value_48():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_48()
                            return _Function(fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a, invoke, clone, state._function_code(fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a), (state, ))
                        value_49 = _roots.keep(value_48())
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_47, value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(True)
                        _roots.operands[-1].append(value_55)
                        value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_45, value_46, value_52, value_54, value_55)
                    with _roots.heap.statement_context:
                        value_57 = state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell("message")
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell("DOMException.prototype.message:get")
                        _roots.operands[-1].append(value_60)
                        def value_61():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_61()
                            return _Function(fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890, invoke, clone, state._function_code(fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890), (state, ))
                        value_62 = _roots.keep(value_61())
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_60, value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(True)
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_58, value_59, value_65, value_67, value_68)
                    with _roots.heap.statement_context:
                        value_70 = state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell("code")
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell("DOMException.prototype.code:get")
                        _roots.operands[-1].append(value_73)
                        def value_74():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_74()
                            return _Function(fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886, invoke, clone, state._function_code(fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886), (state, ))
                        value_75 = _roots.keep(value_74())
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_jsEventNativeMeth_1cb0458ace(state, value_73, value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(True)
                        _roots.operands[-1].append(value_81)
                        value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_71, value_72, value_78, value_80, value_81)
                    with _roots.heap.statement_context:
                        value_83 = state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.get()
                        _roots.operands[-1].append(value_83)
                        if value_83.tag != 6:
                            raise PortableFault(1, None)
                        value_84 = value_83._read(0)
                        _roots.operands[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell("DOMException")
                        _roots.operands[-1].append(value_86)
                        value_87 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_85, value_86)
                    with _roots.heap.statement_context:
                        value_88 = state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a.get()
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell("DOMException.prototype")
                        _roots.operands[-1].append(value_90)
                        value_91 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_89, value_90)
                else:
                    pass
            try:
                value_92 = state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.get()
                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_jsDataCloneError_2fba8e0e84 = False
def fn_t2p_rt_dom_exception_ts_jsDataCloneError_2fba8e0e84(state, local_t2p_l8946_a6466ffc96_0):
    "Generated function: fn_t2p_rt_dom_exception_ts_jsDataCloneError_2fba8e0e84"
    global _linked_fn_t2p_rt_dom_exception_ts_jsDataCloneError_2fba8e0e84, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_dom_exception_ts_jsDataCloneError_2fba8e0e84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_dom_exception_ts_jsDataCloneError_2fba8e0e84 = True
    with state._heap.frame(state, (local_t2p_l8946_a6466ffc96_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_dom_exception_ts_jsDomExceptionCl_8f6607b836(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l8946_a6466ffc96_0.get()
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("DataCloneError")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_7, value_10], 2))
                        local_t2p_l8947_7ee59fbd4b_11 = _roots.bind(_Cell(value_11))
                    value_13 = _roots.keep(local_t2p_l8947_7ee59fbd4b_11)
                    value_14 = _roots.keep(value_13)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_3, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0 = False
def fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0(state, local_t2p_l8948_a8dcb6f6e1_0, local_t2p_l8949_b6d6d37dfc_1):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0"
    global _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0, unit_8bbb157562b1, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_16_f2772d4fd0 = True
    with state._heap.frame(state, (local_t2p_l8948_a8dcb6f6e1_0, local_t2p_l8949_b6d6d37dfc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8948_a8dcb6f6e1_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("name")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_8)
                value_10 = value_9 + " [ERR_INVALID_THIS]: "
                value_11 = local_t2p_l8948_a8dcb6f6e1_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("message")
                _roots.operands[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_16)
                value_18 = value_10 + value_17
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa = False
def fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa(state, local_t2p_l8950_9ede8c398f_0, local_t2p_l8951_d4384e1f25_1, local_t2p_l8952_0bc234529d_2, local_t2p_l8953_d2e4e7a7f8_3):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa"
    global _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_36_917fb310aa = True
    with state._heap.frame(state, (local_t2p_l8950_9ede8c398f_0, local_t2p_l8951_d4384e1f25_1, local_t2p_l8952_0bc234529d_2, local_t2p_l8953_d2e4e7a7f8_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8951_d4384e1f25_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("Class constructor DOMException cannot be invoked without 'new'")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8951_d4384e1f25_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l8953_d2e4e7a7f8_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_dom_exception_ts_construct_2097___8c205498fd(state, value_12, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a = False
def fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a(state, local_t2p_l8954_de620b6b02_0, local_t2p_l8955_c3b42fc9d4_1):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a"
    global _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_42_6d92fd3a3a = True
    with state._heap.frame(state, (local_t2p_l8954_de620b6b02_0, local_t2p_l8955_c3b42fc9d4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8954_de620b6b02_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_dom_exception_ts_state_1910____8d5fd6c6df(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890 = False
def fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890(state, local_t2p_l8956_2f81a00b64_0, local_t2p_l8957_2fcbd9fe01_1):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890"
    global _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_43_c6f54a2890 = True
    with state._heap.frame(state, (local_t2p_l8956_2f81a00b64_0, local_t2p_l8957_2fcbd9fe01_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8956_2f81a00b64_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_dom_exception_ts_state_1910____8d5fd6c6df(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886 = False
def fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886(state, local_t2p_l8958_d2897ceef6_0, local_t2p_l8959_d167faa220_1):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886"
    global _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886, unit_0c013d66158f, unit_232313f05355
    if not _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_dom_exception_ts_t2p_static_fn_45_1e248f7886 = True
    with state._heap.frame(state, (local_t2p_l8958_d2897ceef6_0, local_t2p_l8959_d167faa220_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8958_d2897ceef6_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_dom_exception_ts_state_1910____8d5fd6c6df(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeDomC_307b6c2cc7(state, value_9)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_exception_ts_states_1059___in_f92b50b98b(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_states_1059___in_f92b50b98b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _roots.keep(_WeakMap(state._heap))
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_exception_ts_empty_1113___ini_50c56c92e8(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_empty_1113___ini_50c56c92e8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_dom_exception_ts_DomState_666____cbf51e42e8("", "")
                        local_t2p_l45831_6ffaf13be1_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45831_6ffaf13be1_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_exception_ts_prototype_1155___ac5900a126 = False
def fn_t2p_rt_dom_exception_ts_prototype_1155___ac5900a126(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_prototype_1155___ac5900a126"
    global _linked_fn_t2p_rt_dom_exception_ts_prototype_1155___ac5900a126, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_dom_exception_ts_prototype_1155___ac5900a126:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_dom_exception_ts_prototype_1155___ac5900a126 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_83688____02a45085bd.get()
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

_linked_fn_t2p_rt_dom_exception_ts_constructor_1228_a01fd6cd84 = False
def fn_t2p_rt_dom_exception_ts_constructor_1228_a01fd6cd84(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_constructor_1228_a01fd6cd84"
    global _linked_fn_t2p_rt_dom_exception_ts_constructor_1228_a01fd6cd84, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_dom_exception_ts_constructor_1228_a01fd6cd84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_dom_exception_ts_constructor_1228_a01fd6cd84 = True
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

def fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_bf11a9ad04(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_bf11a9ad04"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_dom_exception_ts_states_1059___in_f92b50b98b(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_fb7d6b0905(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_fb7d6b0905"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_dom_exception_ts_empty_1113___ini_50c56c92e8(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_417c6739e4(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_417c6739e4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_dom_exception_ts_prototype_1155___ac5900a126(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_e5f607e4ae(state):
    "Generated function: fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_e5f607e4ae"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_dom_exception_ts_constructor_1228_a01fd6cd84(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
