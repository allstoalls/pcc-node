# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0 = False
def fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0(state, local_t2p_l9646_3f7dac2785_0, local_t2p_l9647_48a619953a_1):
    "Generated function: fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0"
    global _linked_fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0, unit_72718de1863b, unit_8927ce87390f, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0 = True
    with state._heap.frame(state, (local_t2p_l9646_3f7dac2785_0, local_t2p_l9647_48a619953a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortFirst_2668__1aeb08dfeb(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l9648_b614a2914e_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9648_b614a2914e_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_allocate_11048____9a6308da13(state, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l9649_d43b5dfdae_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortFirst_2668__1aeb08dfeb(state)
                _roots.operands[-1].append(value_9)
                local_t2p_l9650_342551c6af_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_11)
                local_t2p_l9651_ba6df1aa07_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_15 = local_t2p_l9650_342551c6af_9.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_allocate_11048____9a6308da13(state, value_16)
                            _roots.operands[-1].append(value_17)
                            local_t2p_l9651_ba6df1aa07_11.value = _storage._store_37f69ecb266d05(local_t2p_l9651_ba6df1aa07_11.value, value_17)
                        with _roots.heap.statement_context:
                            value_18 = local_t2p_l9648_b614a2914e_3.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = local_t2p_l9650_342551c6af_9.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortEntangle_28_44fe011958(state, value_19, value_21)
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l9646_3f7dac2785_0.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell("port1")
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = local_t2p_l9649_d43b5dfdae_7.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(False)
                            _roots.operands[-1].append(value_32)
                            value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_25, value_28, value_31, value_32)
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l9646_3f7dac2785_0.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell("port2")
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = local_t2p_l9651_ba6df1aa07_11.get()
                            _roots.operands[-1].append(value_40)
                            value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(False)
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_36, value_39, value_42, value_43)
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l9652_7792daa1cf_44 = _roots.bind(_Cell(value_14.value))
                                with _roots.heap.statement_context:
                                    value_46 = local_t2p_l9648_b614a2914e_3.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424(state, value_47)
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l9650_342551c6af_9.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424(state, value_50)
                                with _roots.heap.statement_context:
                                    value_52 = local_t2p_l9652_7792daa1cf_44.get()
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                    _roots.operands[-1].append(value_53)
                                    raise _Thrown("_exception_37f69ecb266d05", value_53, True)
                        else:
                            raise
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
            with _roots.heap.statement_context:
                value_54 = local_t2p_l9646_3f7dac2785_0.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                raise _Return(value_55)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37(state, local_t2p_l9723_4d0cbfbeab_0, local_t2p_l9724_f2eb4bfcc8_1, local_t2p_l9725_ef2ce5b6b1_2):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37, unit_8927ce87390f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37 = True
    with state._heap.frame(state, (local_t2p_l9723_4d0cbfbeab_0, local_t2p_l9724_f2eb4bfcc8_1, local_t2p_l9725_ef2ce5b6b1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9724_f2eb4bfcc8_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9723_4d0cbfbeab_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9725_ef2ce5b6b1_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_setHandler_6885___b704474a64(state, value_6, value_8, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value
