# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_put_2753____f9986b190c = False
def fn_t2p_rt_port_objects_ts_put_2753____f9986b190c(state, local_t2p_l9547_a88180bef9_0, local_t2p_l9548_b30054f7b3_1, local_t2p_l9549_9a2f893d59_2) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_put_2753____f9986b190c"
    global _linked_fn_t2p_rt_port_objects_ts_put_2753____f9986b190c, unit_a0fc78906119, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_port_objects_ts_put_2753____f9986b190c:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_c as unit_a0fc78906119
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_port_objects_ts_put_2753____f9986b190c = True
    with state._heap.frame(state, (local_t2p_l9547_a88180bef9_0, local_t2p_l9548_b30054f7b3_1, local_t2p_l9549_9a2f893d59_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9547_a88180bef9_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9548_b30054f7b3_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_key_2594____c094259267(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9549_9a2f893d59_2.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(True)
                _roots.operands[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_6, value_10, value_13, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6 = False
def fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, local_t2p_l9553_d574305d58_0, local_t2p_l9554_90b25362a0_1, local_t2p_l9555_b7c6c7dac6_2, local_t2p_l9556_acc8b0c502_3):
    "Generated function: fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6"
    global _linked_fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6 = True
    with state._heap.frame(state, (local_t2p_l9553_d574305d58_0, local_t2p_l9554_90b25362a0_1, local_t2p_l9555_b7c6c7dac6_2, local_t2p_l9556_acc8b0c502_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9553_d574305d58_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l9554_90b25362a0_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l9557_95cf376922_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l9557_95cf376922_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_14)
                value_16 = _roots.keep(not (value_15))
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l9556_acc8b0c502_3.get()
                        value_18 = value_17 + "."
                        value_19 = local_t2p_l9554_90b25362a0_1.get()
                        value_20 = value_18 + value_19
                        value_21 = value_20 + " is not a function"
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_22)
                        _roots.operands[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l9557_95cf376922_10.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l9553_d574305d58_0.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l9555_b7c6c7dac6_2.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_26, value_29, value_31)
                _roots.operands[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b = False
def fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b(state, local_t2p_l9653_4d2264b6b5_0, local_t2p_l9654_1aebe3c742_1) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b"
    global _linked_fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b, unit_0c013d66158f, unit_3a9701d466b8, unit_4594cbb4be20, unit_a812dd484344, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_8 as unit_4594cbb4be20
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_port_objects_ts_symbolMethod_1231_10c39c571b = True
    with state._heap.frame(state, (local_t2p_l9653_4d2264b6b5_0, local_t2p_l9654_1aebe3c742_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9653_4d2264b6b5_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeSlot_8a742e7b3a(state, value_4)
                local_t2p_l9655_622f52aea5_5 = value_5
            with _roots.heap.statement_context:
                value_7 = _Cell("MessagePort.prototype")
                _roots.operands[-1].append(value_7)
                value_8 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919(state, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l9656_e915c8ff15_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9657_35ef3e114e_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l9657_35ef3e114e_9
                            value_12 = local_t2p_l9656_e915c8ff15_8.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            _roots.heap.poll()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l9656_e915c8ff15_8.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l9657_35ef3e114e_9
                                value_22 = _roots.keep(value_21)
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                                value_27 = local_t2p_l9655_622f52aea5_5
                                value_28 = value_26 == value_27
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_29 = state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17.get()
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = local_t2p_l9655_622f52aea5_5
                                        value_32 = _Cell(value_31)
                                        _roots.operands[-1].append(value_32)
                                        value_33 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_jsEventNativeKey__015022e180(state, value_32)
                                        _roots.operands[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _roots.operands[-1].append(value_34)
                                        value_35 = local_t2p_l9656_e915c8ff15_8.get()
                                        _roots.operands[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _roots.operands[-1].append(value_36)
                                        value_37 = local_t2p_l9657_35ef3e114e_9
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
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _roots.operands[-1].append(value_41)
                                        value_42 = (value_41._fields[8].get() if value_41._addressed & (1 << 8) else value_41._fields[8])
                                        value_43 = _Cell(value_42)
                                        _roots.operands[-1].append(value_43)
                                        value_44 = local_t2p_l9654_1aebe3c742_1.get()
                                        _roots.operands[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _roots.operands[-1].append(value_45)
                                        value_46 = unit_4594cbb4be20.fn_t2p_rt_event_values_ts_jsEventNativeCall_4de2e4e612(state, value_43, value_45)
                                        _roots.operands[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _roots.operands[-1].append(value_47)
                                        value_48 = local_t2p_l9656_e915c8ff15_8.get()
                                        _roots.operands[-1].append(value_48)
                                        if value_48 is None:
                                            raise PortableFault(1, None)
                                        value_49 = value_48.get()
                                        _roots.operands[-1].append(value_49)
                                        value_50 = local_t2p_l9657_35ef3e114e_9
                                        value_51 = _roots.keep(value_50)
                                        if math.isnan(value_51):
                                            value_51 = 0
                                        elif math.isinf(value_51):
                                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                        else:
                                            value_51 = int(value_51)
                                        value_52 = int(value_51) & ((1 << 64) - 1)
                                        if value_52 < 0 or value_52 >= len(value_49.cells):
                                            raise PortableFault(1, None)
                                        value_53 = value_49.cells[value_52].get()
                                        _roots.operands[-1].append(value_53)
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _roots.operands[-1].append(value_54)
                                        value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                        value_56 = _Cell(value_55)
                                        _roots.operands[-1].append(value_56)
                                        value_57 = local_t2p_l9656_e915c8ff15_8.get()
                                        _roots.operands[-1].append(value_57)
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        _roots.operands[-1].append(value_58)
                                        value_59 = local_t2p_l9657_35ef3e114e_9
                                        value_60 = _roots.keep(value_59)
                                        if math.isnan(value_60):
                                            value_60 = 0
                                        elif math.isinf(value_60):
                                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                        else:
                                            value_60 = int(value_60)
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        if value_61 < 0 or value_61 >= len(value_58.cells):
                                            raise PortableFault(1, None)
                                        value_62 = value_58.cells[value_61].get()
                                        _roots.operands[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _roots.operands[-1].append(value_63)
                                        value_64 = (value_63._fields[4].get() if value_63._addressed & (1 << 4) else value_63._fields[4])
                                        value_65 = _Cell(value_64)
                                        _roots.operands[-1].append(value_65)
                                        value_66 = local_t2p_l9656_e915c8ff15_8.get()
                                        _roots.operands[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _roots.operands[-1].append(value_67)
                                        value_68 = local_t2p_l9657_35ef3e114e_9
                                        value_69 = _roots.keep(value_68)
                                        if math.isnan(value_69):
                                            value_69 = 0
                                        elif math.isinf(value_69):
                                            value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                        else:
                                            value_69 = int(value_69)
                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                        if value_70 < 0 or value_70 >= len(value_67.cells):
                                            raise PortableFault(1, None)
                                        value_71 = value_67.cells[value_70].get()
                                        _roots.operands[-1].append(value_71)
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        _roots.operands[-1].append(value_72)
                                        value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                                        value_74 = _Cell(value_73)
                                        _roots.operands[-1].append(value_74)
                                        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_30, value_34, value_47, value_56, value_65, value_74)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_76 = local_t2p_l9657_35ef3e114e_9
                                value_77 = value_76 + 1.0
                                local_t2p_l9657_35ef3e114e_9 = value_77
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_jsMessageChannelC_148f3cefaa = False
def fn_t2p_rt_port_objects_ts_jsMessageChannelC_148f3cefaa(state):
    "Generated function: fn_t2p_rt_port_objects_ts_jsMessageChannelC_148f3cefaa"
    global _linked_fn_t2p_rt_port_objects_ts_jsMessageChannelC_148f3cefaa, unit_2c36b8fe5c96, unit_a812dd484344
    if not _linked_fn_t2p_rt_port_objects_ts_jsMessageChannelC_148f3cefaa:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_3 as unit_2c36b8fe5c96
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        _linked_fn_t2p_rt_port_objects_ts_jsMessageChannelC_148f3cefaa = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_2c36b8fe5c96.fn_t2p_rt_port_objects_ts_install_12838____efefa76e4d(state)
            try:
                value_2 = state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e.get()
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

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d(state, local_t2p_l9671_22b8c11383_0, local_t2p_l9672_51519d2703_1, local_t2p_l9673_a8c0cf46db_2):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d, unit_8bbb157562b1, unit_978244ecfe9e, unit_d5333ca14ca6
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_d as unit_d5333ca14ca6
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_856_d1ccb56d5d = True
    with state._heap.frame(state, (local_t2p_l9671_22b8c11383_0, local_t2p_l9672_51519d2703_1, local_t2p_l9673_a8c0cf46db_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9673_a8c0cf46db_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l9674_a6b74f4c25_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l9674_a6b74f4c25_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 4
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l9674_a6b74f4c25_7.get()
                    _roots.operands[-1].append(value_13)
                    if value_13.tag != 4:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    value_15 = value_14 == "message"
                    value_12 = value_15
                if value_12:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l9671_22b8c11383_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l9671_22b8c11383_0.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell("listenerCount")
                        _roots.operands[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l9674_a6b74f4c25_7.get()
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                value_25 = _Cell(value_24)
                                value_26 = _Vector([value_25], 1)
                                local_t2p_l9675_810da82a1d_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l9675_810da82a1d_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("eventEmitter")
                        _roots.operands[-1].append(value_31)
                        value_32 = fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_21, value_22, value_30, value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_startForListener__4ffb96253f(state, value_18, value_33)
                else:
                    pass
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

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022(state, local_t2p_l9681_a9c8bde7ce_0, local_t2p_l9682_078fa7f0bb_1, local_t2p_l9683_46b9e3415b_2, local_t2p_l9684_415a6ead42_3):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_d5333ca14ca6
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_d as unit_d5333ca14ca6
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_938_dede016022 = True
    with state._heap.frame(state, (local_t2p_l9681_a9c8bde7ce_0, local_t2p_l9682_078fa7f0bb_1, local_t2p_l9683_46b9e3415b_2, local_t2p_l9684_415a6ead42_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9684_415a6ead42_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(1.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l9685_8542712f49_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l9684_415a6ead42_3.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(0.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l9686_4d44f280d7_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l9685_8542712f49_8.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 4
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l9685_8542712f49_8.get()
                    _roots.operands[-1].append(value_19)
                    if value_19.tag != 4:
                        raise PortableFault(1, None)
                    value_20 = value_19._read(0)
                    value_21 = value_20 == "message"
                    value_18 = value_21
                if value_18:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l9686_4d44f280d7_13.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                        value_24 = value_23 != 3
                        if value_24:
                            with _roots.heap.statement_context:
                                value_25 = _Cell("t2p: MessagePort hook size conversion needs its native numeric protocol")
                                _roots.operands[-1].append(value_25)
                                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                                _roots.operands[-1].append(value_26)
                                _roots.operands[0].append(value_26)
                                return value_26
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l9681_a9c8bde7ce_0.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l9686_4d44f280d7_13.get()
                        _roots.operands[-1].append(value_30)
                        if value_30.tag != 3:
                            raise PortableFault(1, None)
                        value_31 = value_30._read(0)
                        value_32 = value_31 - 1.0
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_d5333ca14ca6.fn_t2p_rt_port_objects_ts_startForListener__4ffb96253f(state, value_29, value_35)
                else:
                    pass
            with _roots.heap.statement_context:
                value_37 = local_t2p_l9682_078fa7f0bb_1.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l9683_46b9e3415b_2.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l9684_415a6ead42_3.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_39, value_42, value_44)
                _roots.operands[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b(state) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b, unit_a812dd484344
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b:
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = state.global_t2p_rt_port_objects_ts_outstanding_2550__9a43631abb.get()
                value_2 = value_1 - 1.0
                state.global_t2p_rt_port_objects_ts_outstanding_2550__9a43631abb.value = value_2
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_port_objects_ts_noPorts_2012___in_3c275ece64(state):
    "Generated function: fn_t2p_rt_port_objects_ts_noPorts_2012___in_3c275ece64"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45838_89ee4fceeb_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45838_89ee4fceeb_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_port_objects_ts_installed_2568____e41999c142(state) -> bool:
    "Generated function: fn_t2p_rt_port_objects_ts_installed_2568____e41999c142"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
