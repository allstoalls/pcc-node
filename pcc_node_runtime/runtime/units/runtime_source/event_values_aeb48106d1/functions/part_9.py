# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_jsPortMessageEven_430074456a = False
def fn_t2p_rt_event_values_ts_jsPortMessageEven_430074456a(state, local_t2p_l8837_84132b8ce2_0, local_t2p_l8838_bf5b528187_1, local_t2p_l8839_01bf41a9e1_2):
    "Generated function: fn_t2p_rt_event_values_ts_jsPortMessageEven_430074456a"
    global _linked_fn_t2p_rt_event_values_ts_jsPortMessageEven_430074456a, unit_232313f05355, unit_3a9701d466b8, unit_51fda80c043a, unit_6cb9d543971e, unit_d79bc5f7d0bd, unit_f16e77630568, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_values_ts_jsPortMessageEven_430074456a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_values_ts_jsPortMessageEven_430074456a = True
    with state._heap.frame(state, (local_t2p_l8837_84132b8ce2_0, local_t2p_l8838_bf5b528187_1, local_t2p_l8839_01bf41a9e1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_install_14615____044c96d7c4(state)
            with _roots.heap.statement_context:
                value_5 = state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_8, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l8840_162e2d16e6_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l8840_162e2d16e6_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l8838_bf5b528187_1.get()
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("MessageEvent")
                _roots.operands[-1].append(value_23)
                value_24 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_initialize_7738___d84c20bc94(state, value_17, value_19, value_20, value_21, value_22, value_23)
                _roots.operands[-1].append(value_24)
                local_t2p_l8841_d2b3b538ec_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l8840_162e2d16e6_13.get()
                _roots.operands[-1].append(value_26)
                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                value_28 = value_27 == 6
                if value_28:
                    try:
                        value_29 = None
                        try:
                            value_31 = local_t2p_l8840_162e2d16e6_13.get()
                            if value_31.tag != 6:
                                raise PortableFault(1, None)
                            value_32 = value_31._read(0)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_30 = value_33
                        except PortableFault as value_34:
                            value_29 = value_34
                            value_30 = None
                        if value_29 is not None:
                            raise value_29
                        value_30._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_35 = _roots.keep(None)
                try:
                    value_37 = local_t2p_l8841_d2b3b538ec_24.get()
                    _roots.operands[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _roots.operands[-1].append(value_38)
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                value_40 = local_t2p_l8837_84132b8ce2_0.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                value_42 = value_41 == 0
                value_43 = value_42
                if not value_42:
                    value_44 = local_t2p_l8837_84132b8ce2_0.get()
                    _roots.operands[-1].append(value_44)
                    value_45 = _storage._read_tag_37f69ecb266d05(value_44, _roots.operands[-1])
                    value_46 = value_45 == 1
                    value_43 = value_46
                if value_43:
                    value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_48)
                    value_47 = value_48
                else:
                    value_49 = local_t2p_l8837_84132b8ce2_0.get()
                    _roots.operands[-1].append(value_49)
                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                    _roots.operands[-1].append(value_50)
                    value_47 = value_50
                if value_35 is not None:
                    raise value_35
                value_36._cell(2).value = _storage._store_37f69ecb266d05(value_36._cell(2).value, value_47)
            try:
                value_51 = None
                try:
                    value_53 = local_t2p_l8841_d2b3b538ec_24.get()
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    value_52 = value_56
                except PortableFault as value_57:
                    value_51 = value_57
                    value_52 = None
                value_58 = local_t2p_l8841_d2b3b538ec_24.get()
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                if value_51 is not None:
                    raise value_51
                value_52._cell(3).value = _storage._store_37f69ecb266d05(value_52._cell(3).value, value_61)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_62 = local_t2p_l8839_01bf41a9e1_2.get()
                _roots.operands[-1].append(value_62)
                value_63 = _storage._read_tag_37f69ecb266d05(value_62, _roots.operands[-1])
                value_64 = value_63 != 0
                value_65 = value_64
                if value_64:
                    value_66 = local_t2p_l8839_01bf41a9e1_2.get()
                    _roots.operands[-1].append(value_66)
                    value_67 = _storage._read_tag_37f69ecb266d05(value_66, _roots.operands[-1])
                    value_68 = value_67 != 1
                    value_65 = value_68
                if value_65:
                    try:
                        value_69 = None
                        try:
                            value_71 = local_t2p_l8841_d2b3b538ec_24.get()
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_70 = value_72
                        except PortableFault as value_73:
                            value_69 = value_73
                            value_70 = None
                        value_74 = local_t2p_l8839_01bf41a9e1_2.get()
                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                        if value_69 is not None:
                            raise value_69
                        value_70._cell(6).value = _storage._store_37f69ecb266d05(value_70._cell(6).value, value_75)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_76 = local_t2p_l8841_d2b3b538ec_24.get()
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_messagePrototype__956fbb2bfc = False
def fn_t2p_rt_event_values_ts_messagePrototype__956fbb2bfc(state):
    "Generated function: fn_t2p_rt_event_values_ts_messagePrototype__956fbb2bfc"
    global _linked_fn_t2p_rt_event_values_ts_messagePrototype__956fbb2bfc, unit_232313f05355, unit_d79bc5f7d0bd, unit_f16e77630568, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_values_ts_messagePrototype__956fbb2bfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_values_ts_messagePrototype__956fbb2bfc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.get()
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

def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_feb15dd399(state):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_feb15dd399"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_event_values_ts_messagePrototype__956fbb2bfc(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
