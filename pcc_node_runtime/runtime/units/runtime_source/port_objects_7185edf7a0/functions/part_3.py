# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_transferList_4638_75131be0dd = False
def fn_t2p_rt_port_objects_ts_transferList_4638_75131be0dd(state, local_t2p_l9585_0deba4ae0f_0):
    "Generated function: fn_t2p_rt_port_objects_ts_transferList_4638_75131be0dd"
    global _linked_fn_t2p_rt_port_objects_ts_transferList_4638_75131be0dd, unit_425c72173048, unit_8bbb157562b1, unit_a0fc78906119
    if not _linked_fn_t2p_rt_port_objects_ts_transferList_4638_75131be0dd:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_c as unit_a0fc78906119
        _linked_fn_t2p_rt_port_objects_ts_transferList_4638_75131be0dd = True
    with state._heap.frame(state, (local_t2p_l9585_0deba4ae0f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9585_0deba4ae0f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l9585_0deba4ae0f_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l9586_abce169b59_9 = _roots.bind(_Cell(value_9))
                            finally:
                                _roots.heap.poll()
                            value_11 = _roots.keep(local_t2p_l9586_abce169b59_9)
                            value_12 = _roots.keep(value_11)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9585_0deba4ae0f_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 != 6
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("Optional transferList argument must be an iterable")
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_425c72173048.fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a(state, value_16, value_17)
                        _roots.operands[-1].append(value_18)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = _Vector([], 0)
                                local_t2p_l9587_690827d62d_19 = _roots.bind(_Cell(value_19))
                            finally:
                                _roots.heap.poll()
                            value_21 = _roots.keep(local_t2p_l9587_690827d62d_19)
                            value_22 = _roots.keep(value_21)
                        _roots.operands[0].append(value_22)
                        return value_22
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l9585_0deba4ae0f_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_readTransfer_3711_65b09d62d3(state, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l9588_5c32bda406_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                value_28 = local_t2p_l9588_5c32bda406_26.get()
                _roots.operands[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _roots.operands[-1].append(value_29)
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                if value_30:
                    try:
                        value_31 = local_t2p_l9588_5c32bda406_26.get()
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                        _roots.operands[0].append(value_33)
                        return value_33
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l9585_0deba4ae0f_0.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("transfer")
                _roots.operands[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_36, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l9589_05cfda48af_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                value_40 = local_t2p_l9589_05cfda48af_38.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                value_42 = value_41 == 0
                if value_42:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_43 = _Vector([], 0)
                                local_t2p_l9590_845990521c_43 = _roots.bind(_Cell(value_43))
                            finally:
                                _roots.heap.poll()
                            value_45 = _roots.keep(local_t2p_l9590_845990521c_43)
                            value_46 = _roots.keep(value_45)
                        _roots.operands[0].append(value_46)
                        return value_46
                else:
                    pass
            with _roots.heap.statement_context:
                value_47 = local_t2p_l9589_05cfda48af_38.get()
                _roots.operands[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_readTransfer_3711_65b09d62d3(state, value_49)
                _roots.operands[-1].append(value_50)
                local_t2p_l9591_9fe2e3b17e_50 = _roots.bind(_Cell(value_50))
            with _roots.heap.statement_context:
                value_52 = local_t2p_l9591_9fe2e3b17e_50.get()
                _roots.operands[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _roots.operands[-1].append(value_53)
                value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                value_55 = _roots.keep(not (value_54))
                if value_55:
                    with _roots.heap.statement_context:
                        value_56 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell("Optional options.transfer argument must be an iterable")
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_425c72173048.fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a(state, value_56, value_57)
                        _roots.operands[-1].append(value_58)
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_59 = _Vector([], 0)
                                local_t2p_l9592_dcf6f2a538_59 = _roots.bind(_Cell(value_59))
                            finally:
                                _roots.heap.poll()
                            value_61 = _roots.keep(local_t2p_l9592_dcf6f2a538_59)
                            value_62 = _roots.keep(value_61)
                        _roots.operands[0].append(value_62)
                        return value_62
                else:
                    pass
            try:
                value_63 = local_t2p_l9591_9fe2e3b17e_50.get()
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                _roots.operands[0].append(value_65)
                return value_65
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_install_12838____efefa76e4d = False
def fn_t2p_rt_port_objects_ts_install_12838____efefa76e4d(state) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_install_12838____efefa76e4d"
    global _linked_fn_t2p_rt_port_objects_ts_install_12838____efefa76e4d, unit_0c013d66158f, unit_185e9c8d77cf, unit_232313f05355, unit_3a9701d466b8, unit_425c72173048, unit_438850e2eab2, unit_444c7d4cf45a, unit_4594cbb4be20, unit_6a3c49a34b26, unit_706d868a4c67, unit_73e301235121, unit_8927ce87390f, unit_8b49204a12b0, unit_978244ecfe9e, unit_9abd7ee544ec, unit_a0fc78906119, unit_a298ed1acb5f, unit_a812dd484344, unit_c5fed1039dd5, unit_d5333ca14ca6, unit_d967e2834616, unit_e68cf73bed47, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_install_12838____efefa76e4d:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_a as unit_185e9c8d77cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_5 as unit_438850e2eab2
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_4 as unit_444c7d4cf45a
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_8 as unit_4594cbb4be20
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_a as unit_706d868a4c67
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_e as unit_8b49204a12b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_b as unit_9abd7ee544ec
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_c as unit_a0fc78906119
        from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_d as unit_d5333ca14ca6
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_0 as unit_e68cf73bed47
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_install_12838____efefa76e4d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_port_objects_ts_installed_2568____1cee24c2a8.get()
                if value_1:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                state.global_t2p_rt_port_objects_ts_installed_2568____1cee24c2a8.value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_2 = _Cell("MessagePort")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("MessagePort")
                _roots.operands[-1].append(value_3)
                value_4 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_bb6bf533cf(state, value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_a0fc78906119.fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_a0fc78906119.fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068, invoke, clone, state._function_code(unit_a0fc78906119.fn_t2p_rt_port_objects_ts_t2p_static_fn_129_6352365068), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1):
                        return unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_9()
                    return _Function(unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5, invoke, clone, state._function_code(unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_t2p_static_fn_130_b826307fd5), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_2, value_5, value_8, value_11)
                _roots.operands[-1].append(value_12)
                state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.value, value_12)
            with _roots.heap.statement_context:
                value_13 = _Cell("MessageChannel")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("MessageChannel")
                _roots.operands[-1].append(value_14)
                value_15 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeFunc_bb6bf533cf(state, value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17():
                    def invoke(argument0, argument1):
                        return unit_a0fc78906119.fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_17()
                    return _Function(unit_a0fc78906119.fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1, invoke, clone, state._function_code(unit_a0fc78906119.fn_t2p_rt_port_objects_ts_t2p_static_fn_133_dc76ac17e1), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1):
                        return unit_438850e2eab2.fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_20()
                    return _Function(unit_438850e2eab2.fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0, invoke, clone, state._function_code(unit_438850e2eab2.fn_t2p_rt_port_objects_ts_channel_11867____d46c4a3fc0), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_13, value_16, value_19, value_22)
                _roots.operands[-1].append(value_23)
                state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e.value, value_23)
            with _roots.heap.statement_context:
                value_24 = state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                value_26 = value_25 != 6
                value_27 = value_26
                if not value_26:
                    value_28 = state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                    value_30 = value_29 != 6
                    value_27 = value_30
                if value_27:
                    with _roots.heap.statement_context:
                        value_31 = _Cell("t2p: missing port constructors")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_31)
                        _roots.operands[-1].append(value_32)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_33 = _roots.keep(None)
                try:
                    value_35 = state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.get()
                    _roots.operands[-1].append(value_35)
                    if value_35.tag != 6:
                        raise PortableFault(1, None)
                    value_36 = value_35._read(0)
                    _roots.operands[-1].append(value_36)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _roots.operands[-1].append(value_37)
                    value_34 = value_37
                except PortableFault as value_38:
                    value_33 = value_38
                    value_34 = None
                value_39 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsNodeEventTarget_98fe74360f(state)
                _roots.operands[-1].append(value_39)
                if value_33 is not None:
                    raise value_33
                value_34._cell(0).value = _storage._store_37f69ecb266d05(value_34._cell(0).value, value_39)
            with _roots.heap.statement_context:
                value_40 = state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.get()
                _roots.operands[-1].append(value_40)
                if value_40.tag != 6:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("prototype")
                _roots.operands[-1].append(value_43)
                value_44 = state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(False)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(False)
                _roots.operands[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_42, value_43, value_47, value_48, value_49, value_50)
            with _roots.heap.statement_context:
                value_52 = state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell("constructor")
                _roots.operands[-1].append(value_54)
                value_55 = state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(True)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(True)
                _roots.operands[-1].append(value_60)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_53, value_54, value_57, value_58, value_59, value_60)
            with _roots.heap.statement_context:
                value_62 = state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e.get()
                _roots.operands[-1].append(value_62)
                if value_62.tag != 6:
                    raise PortableFault(1, None)
                value_63 = value_62._read(0)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell("prototype")
                _roots.operands[-1].append(value_65)
                value_66 = state.global_t2p_rt_port_objects_ts_channelPrototype__d9338020b6.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_67)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(False)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(False)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(False)
                _roots.operands[-1].append(value_72)
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_64, value_65, value_69, value_70, value_71, value_72)
            with _roots.heap.statement_context:
                value_74 = state.global_t2p_rt_port_objects_ts_channelPrototype__d9338020b6.get()
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell("constructor")
                _roots.operands[-1].append(value_76)
                value_77 = state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e.get()
                _roots.operands[-1].append(value_77)
                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(False)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(True)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(True)
                _roots.operands[-1].append(value_82)
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_75, value_76, value_79, value_80, value_81, value_82)
            with _roots.heap.statement_context:
                value_84 = _Cell("MessagePortCloseEvent")
                _roots.operands[-1].append(value_84)
                value_85 = state.global_t2p_rt_port_objects_ts_closePrototype_23_ed8516c8f4.get()
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa(state)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                def value_89():
                    def invoke(argument0, argument1):
                        return unit_8927ce87390f.fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_89()
                    return _Function(unit_8927ce87390f.fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9, invoke, clone, state._function_code(unit_8927ce87390f.fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9), (state, ))
                value_90 = _roots.keep(value_89())
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = unit_706d868a4c67.fn_t2p_rt_event_values_ts_jsEventNativeCons_124319c4d7(state, value_84, value_86, value_88, value_91)
                _roots.operands[-1].append(value_92)
                state.global_t2p_rt_port_objects_ts_closeConstructor__e532cf447b.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_port_objects_ts_closeConstructor__e532cf447b.value, value_92)
            with _roots.heap.statement_context:
                value_93 = state.global_t2p_rt_port_objects_ts_closePrototype_23_ed8516c8f4.get()
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell("MessagePortCloseEvent.prototype")
                _roots.operands[-1].append(value_95)
                value_96 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_94, value_95)
            with _roots.heap.statement_context:
                value_97 = _Cell("postMessage")
                _roots.operands[-1].append(value_97)
                def value_98():
                    def invoke(argument0, argument1):
                        return unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_98()
                    return _Function(unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821, invoke, clone, state._function_code(unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821), (state, ))
                value_99 = _roots.keep(value_98())
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1(state, value_97, value_100)
            with _roots.heap.statement_context:
                value_102 = _Cell("start")
                _roots.operands[-1].append(value_102)
                def value_103():
                    def invoke(argument0, argument1):
                        return unit_185e9c8d77cf.fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_103()
                    return _Function(unit_185e9c8d77cf.fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270, invoke, clone, state._function_code(unit_185e9c8d77cf.fn_t2p_rt_port_objects_ts_t2p_static_fn_142_7f86916270), (state, ))
                value_104 = _roots.keep(value_103())
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1(state, value_102, value_105)
            with _roots.heap.statement_context:
                value_107 = _Cell("ref")
                _roots.operands[-1].append(value_107)
                def value_108():
                    def invoke(argument0, argument1):
                        return unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_108()
                    return _Function(unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36, invoke, clone, state._function_code(unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_t2p_static_fn_143_c0a9070c36), (state, ))
                value_109 = _roots.keep(value_108())
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1(state, value_107, value_110)
            with _roots.heap.statement_context:
                value_112 = _Cell("unref")
                _roots.operands[-1].append(value_112)
                def value_113():
                    def invoke(argument0, argument1):
                        return unit_425c72173048.fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_113()
                    return _Function(unit_425c72173048.fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b, invoke, clone, state._function_code(unit_425c72173048.fn_t2p_rt_port_objects_ts_t2p_static_fn_145_5e6194e73b), (state, ))
                value_114 = _roots.keep(value_113())
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1(state, value_112, value_115)
            with _roots.heap.statement_context:
                value_117 = _Cell("hasRef")
                _roots.operands[-1].append(value_117)
                def value_118():
                    def invoke(argument0, argument1):
                        return unit_9abd7ee544ec.fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_118()
                    return _Function(unit_9abd7ee544ec.fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583, invoke, clone, state._function_code(unit_9abd7ee544ec.fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583), (state, ))
                value_119 = _roots.keep(value_118())
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1(state, value_117, value_120)
            with _roots.heap.statement_context:
                value_122 = _Cell("close")
                _roots.operands[-1].append(value_122)
                def value_123():
                    def invoke(argument0, argument1):
                        return unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_123()
                    return _Function(unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895, invoke, clone, state._function_code(unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895), (state, ))
                value_124 = _roots.keep(value_123())
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                value_126 = unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_method_12686____975aec8ec1(state, value_122, value_125)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9660_582abd1e8a_126 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_128 = local_t2p_l9660_582abd1e8a_126
                            value_129 = value_128 < 2.0
                            value_130 = value_129
                        finally:
                            _roots.heap.poll()
                        if not value_130:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_131 = local_t2p_l9660_582abd1e8a_126
                                value_132 = value_131 == 0.0
                                if value_132:
                                    value_133 = "message"
                                else:
                                    value_133 = "messageerror"
                                local_t2p_l9661_84948dc3ea_133 = value_133
                            try:
                                value_135 = local_t2p_l9661_84948dc3ea_133
                                value_136 = "on" + value_135
                                local_t2p_l9662_79f93c8201_136 = value_136
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_138 = state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17.get()
                                _roots.operands[-1].append(value_138)
                                value_139 = _Cell(value_138)
                                _roots.operands[-1].append(value_139)
                                value_140 = local_t2p_l9662_79f93c8201_136
                                value_141 = _Cell(value_140)
                                _roots.operands[-1].append(value_141)
                                value_142 = local_t2p_l9662_79f93c8201_136
                                value_143 = "MessagePort.prototype." + value_142
                                value_144 = value_143 + ":get"
                                value_145 = _Cell(value_144)
                                _roots.operands[-1].append(value_145)
                                value_146 = local_t2p_l9661_84948dc3ea_133
                                value_147 = _Cell(value_146)
                                _roots.operands[-1].append(value_147)
                                def value_148(capture0):
                                    def invoke(argument1, argument2):
                                        return unit_e68cf73bed47.fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_149 = capture0.get()
                                        value_150 = _Cell(value_149)
                                        return value_148(value_150)
                                    return _Function(unit_e68cf73bed47.fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714, invoke, clone, state._function_code(unit_e68cf73bed47.fn_t2p_rt_port_objects_ts_t2p_static_fn_150_a26d542714), (state, capture0,))
                                value_151 = _roots.keep(value_148(value_147))
                                value_152 = _Cell(value_151)
                                _roots.operands[-1].append(value_152)
                                value_153 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_145, value_152)
                                _roots.operands[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _roots.operands[-1].append(value_154)
                                value_155 = local_t2p_l9662_79f93c8201_136
                                value_156 = "MessagePort.prototype." + value_155
                                value_157 = value_156 + ":set"
                                value_158 = _Cell(value_157)
                                _roots.operands[-1].append(value_158)
                                value_159 = local_t2p_l9661_84948dc3ea_133
                                value_160 = _Cell(value_159)
                                _roots.operands[-1].append(value_160)
                                def value_161(capture0):
                                    def invoke(argument1, argument2):
                                        return unit_438850e2eab2.fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_162 = capture0.get()
                                        value_163 = _Cell(value_162)
                                        return value_161(value_163)
                                    return _Function(unit_438850e2eab2.fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37, invoke, clone, state._function_code(unit_438850e2eab2.fn_t2p_rt_port_objects_ts_t2p_static_fn_152_8151122c37), (state, capture0,))
                                value_164 = _roots.keep(value_161(value_160))
                                value_165 = _Cell(value_164)
                                _roots.operands[-1].append(value_165)
                                value_166 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_158, value_165)
                                _roots.operands[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _roots.operands[-1].append(value_167)
                                value_168 = _Cell(True)
                                _roots.operands[-1].append(value_168)
                                value_169 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_139, value_141, value_154, value_167, value_168)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_170 = local_t2p_l9660_582abd1e8a_126
                                value_171 = value_170 + 1.0
                                local_t2p_l9660_582abd1e8a_126 = value_171
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_172 = _Cell("port_init")
                _roots.operands[-1].append(value_172)
                def value_173():
                    def invoke(argument0, argument1):
                        return unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_init_8384____111e3accf6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_173()
                    return _Function(unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_init_8384____111e3accf6, invoke, clone, state._function_code(unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_init_8384____111e3accf6), (state, ))
                value_174 = _roots.keep(value_173())
                value_175 = _Cell(value_174)
                _roots.operands[-1].append(value_175)
                value_176 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b(state, value_172, value_175)
            with _roots.heap.statement_context:
                value_177 = _Cell("port_close")
                _roots.operands[-1].append(value_177)
                def value_178():
                    def invoke(argument0, argument1):
                        return unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_178()
                    return _Function(unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242, invoke, clone, state._function_code(unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_t2p_static_fn_153_4f8bb98242), (state, ))
                value_179 = _roots.keep(value_178())
                value_180 = _Cell(value_179)
                _roots.operands[-1].append(value_180)
                value_181 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b(state, value_177, value_180)
            with _roots.heap.statement_context:
                value_182 = _Cell("target_create")
                _roots.operands[-1].append(value_182)
                def value_183():
                    def invoke(argument0, argument1):
                        return unit_9abd7ee544ec.fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_183()
                    return _Function(unit_9abd7ee544ec.fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b, invoke, clone, state._function_code(unit_9abd7ee544ec.fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b), (state, ))
                value_184 = _roots.keep(value_183())
                value_185 = _Cell(value_184)
                _roots.operands[-1].append(value_185)
                value_186 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b(state, value_182, value_185)
            with _roots.heap.statement_context:
                value_187 = state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.get()
                _roots.operands[-1].append(value_187)
                if value_187.tag != 6:
                    raise PortableFault(1, None)
                value_188 = value_187._read(0)
                _roots.operands[-1].append(value_188)
                value_189 = _Cell(value_188)
                _roots.operands[-1].append(value_189)
                value_190 = _Cell("MessagePort")
                _roots.operands[-1].append(value_190)
                value_191 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_189, value_190)
            with _roots.heap.statement_context:
                value_192 = state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e.get()
                _roots.operands[-1].append(value_192)
                if value_192.tag != 6:
                    raise PortableFault(1, None)
                value_193 = value_192._read(0)
                _roots.operands[-1].append(value_193)
                value_194 = _Cell(value_193)
                _roots.operands[-1].append(value_194)
                value_195 = _Cell("MessageChannel")
                _roots.operands[-1].append(value_195)
                value_196 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_194, value_195)
            with _roots.heap.statement_context:
                value_197 = state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17.get()
                _roots.operands[-1].append(value_197)
                value_198 = _Cell(value_197)
                _roots.operands[-1].append(value_198)
                value_199 = _Cell("MessagePort.prototype")
                _roots.operands[-1].append(value_199)
                value_200 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_198, value_199)
            with _roots.heap.statement_context:
                value_201 = state.global_t2p_rt_port_objects_ts_channelPrototype__d9338020b6.get()
                _roots.operands[-1].append(value_201)
                value_202 = _Cell(value_201)
                _roots.operands[-1].append(value_202)
                value_203 = _Cell("MessageChannel.prototype")
                _roots.operands[-1].append(value_203)
                value_204 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_jsEventInstallInv_3e44db1779(state, value_202, value_203)
            with _roots.heap.statement_context:
                def value_205():
                    def invoke(argument0):
                        return unit_425c72173048.fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4(state, _Cell(argument0))
                    def clone():
                        return value_205()
                    return _Function(unit_425c72173048.fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4, invoke, clone, state._function_code(unit_425c72173048.fn_t2p_rt_port_objects_ts_t2p_static_fn_162_b6076ba9a4), (state, ))
                value_206 = _roots.keep(value_205())
                value_207 = _Cell(value_206)
                _roots.operands[-1].append(value_207)
                value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c(state, value_207)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_a82995d885 = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_a82995d885(state) -> bool:
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_a82995d885"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_a82995d885, unit_d967e2834616
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_a82995d885:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_a82995d885 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_installed_2568____e41999c142(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
