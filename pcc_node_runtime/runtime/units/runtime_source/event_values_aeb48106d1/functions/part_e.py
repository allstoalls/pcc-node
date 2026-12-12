# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_constructor_13310_027b82122b = False
def fn_t2p_rt_event_values_ts_constructor_13310_027b82122b(state, local_t2p_l8822_08008b37f9_0, local_t2p_l8823_f0cfc2da65_1, local_t2p_l8824_bb9588b6ae_2, local_t2p_l8825_561c89f153_3):
    "Generated function: fn_t2p_rt_event_values_ts_constructor_13310_027b82122b"
    global _linked_fn_t2p_rt_event_values_ts_constructor_13310_027b82122b, unit_0c013d66158f, unit_232313f05355, unit_3d0c4d3b503e, unit_8fb664fd1361, unit_978244ecfe9e, unit_e755a5ba5b90
    if not _linked_fn_t2p_rt_event_values_ts_constructor_13310_027b82122b:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_7 as unit_e755a5ba5b90
        _linked_fn_t2p_rt_event_values_ts_constructor_13310_027b82122b = True
    with state._heap.frame(state, (local_t2p_l8822_08008b37f9_0, local_t2p_l8823_f0cfc2da65_1, local_t2p_l8824_bb9588b6ae_2, local_t2p_l8825_561c89f153_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8822_08008b37f9_0.get()
                value_6 = value_5 == "MessageEvent"
                if value_6:
                    value_7 = "_MessageEvent"
                else:
                    value_8 = local_t2p_l8822_08008b37f9_0.get()
                    value_7 = value_8
                local_t2p_l8826_3536381490_8 = value_7
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8822_08008b37f9_0.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l8822_08008b37f9_0.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_bb6bf533cf(state, value_13)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l8826_3536381490_8
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1, argument2):
                        return unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac, invoke, clone, state._function_code(unit_e755a5ba5b90.fn_t2p_rt_event_values_ts_t2p_static_fn_135_78c67babac), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l8825_561c89f153_3.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l8822_08008b37f9_0.get()
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_c351b4b6ee(state, value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_11, value_15, value_22, value_24, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l8827_93fc84e4a9_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l8827_93fc84e4a9_29.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                value_33 = value_32 == 6
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l8824_bb9588b6ae_2.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._read_tag_37f69ecb266d05(value_34, _roots.operands[-1])
                        value_36 = value_35 == 6
                        if value_36:
                            try:
                                value_37 = None
                                try:
                                    value_39 = local_t2p_l8827_93fc84e4a9_29.get()
                                    if value_39.tag != 6:
                                        raise PortableFault(1, None)
                                    value_40 = value_39._read(0)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    value_38 = value_41
                                except PortableFault as value_42:
                                    value_37 = value_42
                                    value_38 = None
                                value_43 = local_t2p_l8824_bb9588b6ae_2.get()
                                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                if value_37 is not None:
                                    raise value_37
                                value_38._cell(0).value = _storage._store_37f69ecb266d05(value_38._cell(0).value, value_44)
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_45 = local_t2p_l8827_93fc84e4a9_29.get()
                        _roots.operands[-1].append(value_45)
                        if value_45.tag != 6:
                            raise PortableFault(1, None)
                        value_46 = value_45._read(0)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("prototype")
                        _roots.operands[-1].append(value_48)
                        value_49 = local_t2p_l8823_f0cfc2da65_1.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(False)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(False)
                        _roots.operands[-1].append(value_55)
                        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_47, value_48, value_52, value_53, value_54, value_55)
                    with _roots.heap.statement_context:
                        value_57 = local_t2p_l8823_f0cfc2da65_1.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell("constructor")
                        _roots.operands[-1].append(value_59)
                        value_60 = local_t2p_l8827_93fc84e4a9_29.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(True)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(True)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_58, value_59, value_62, value_63, value_64, value_65)
                    with _roots.heap.statement_context:
                        value_67 = local_t2p_l8827_93fc84e4a9_29.get()
                        _roots.operands[-1].append(value_67)
                        if value_67.tag != 6:
                            raise PortableFault(1, None)
                        value_68 = value_67._read(0)
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l8822_08008b37f9_0.get()
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_installInventory__6165930c3d(state, value_69, value_71)
                else:
                    pass
            try:
                value_73 = local_t2p_l8827_93fc84e4a9_29.get()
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

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f(state, local_t2p_l8859_69db63dd95_0, local_t2p_l8860_3ace6910ef_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f, unit_2850828febfe, unit_8fb664fd1361, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_0 as unit_8fb664fd1361
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_151_a096a5aa4f = True
    with state._heap.frame(state, (local_t2p_l8859_69db63dd95_0, local_t2p_l8860_3ace6910ef_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8859_69db63dd95_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8fb664fd1361.fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8859_69db63dd95_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("type")
                _roots.operands[-1].append(value_10)
                value_11 = unit_2850828febfe.fn_t2p_rt_event_values_ts_jsEventPrivateKey_5e27e7dbe9(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_ffcc6b7def = False
def fn_t2p_rt_event_values_ts_t2p_u7432705f7274_ffcc6b7def(state) -> bool:
    "Generated function: fn_t2p_rt_event_values_ts_t2p_u7432705f7274_ffcc6b7def"
    global _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_ffcc6b7def, unit_6a3c49a34b26
    if not _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_ffcc6b7def:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
        _linked_fn_t2p_rt_event_values_ts_t2p_u7432705f7274_ffcc6b7def = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_installed_3468____b71558631d(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
