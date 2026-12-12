# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEmptyEvent_2_7cc39c4415 = False
def fn_t2p_rt_node_events_ts_jsNodeEmptyEvent_2_7cc39c4415(state):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEmptyEvent_2_7cc39c4415"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEmptyEvent_2_7cc39c4415, unit_54533631612d
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEmptyEvent_2_7cc39c4415:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        _linked_fn_t2p_rt_node_events_ts_jsNodeEmptyEvent_2_7cc39c4415 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_54533631612d.fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4 = False
def fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4(state, local_t2p_l8295_b8e287cf68_0) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4"
    global _linked_fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4, unit_73e301235121
    if not _linked_fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_events_ts_uninstalledError_8_0a876beaf4 = True
    with state._heap.frame(state, (local_t2p_l8295_b8e287cf68_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("t2p: Node EventTarget needs its uncaught-error owner")
                _roots.operands[-1].append(value_2)
                value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeRemove_12559_a92121d193 = False
def fn_t2p_rt_node_events_ts_jsNodeRemove_12559_a92121d193(state, local_t2p_l8366_0ce941b295_0, local_t2p_l8367_68281571a0_1, local_t2p_l8368_b2f078def2_2, local_t2p_l8369_04ec14fcd2_3) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeRemove_12559_a92121d193"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeRemove_12559_a92121d193, unit_232313f05355, unit_5b21311afb88, unit_98e4eb1ed938
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeRemove_12559_a92121d193:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        _linked_fn_t2p_rt_node_events_ts_jsNodeRemove_12559_a92121d193 = True
    with state._heap.frame(state, (local_t2p_l8366_0ce941b295_0, local_t2p_l8367_68281571a0_1, local_t2p_l8368_b2f078def2_2, local_t2p_l8369_04ec14fcd2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8366_0ce941b295_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8367_68281571a0_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, value_6, value_8)
                local_t2p_l8370_3fc7f25d05_9 = value_9
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8370_3fc7f25d05_9
                value_12 = value_11 < 0.0
                if value_12:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_13 = local_t2p_l8366_0ce941b295_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = local_t2p_l8370_3fc7f25d05_9
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_20 = value_16.cells[value_19].get()
                local_t2p_l8371_382fda0d31_20 = _roots.bind(_Cell(value_20))
            finally:
                _roots.heap.poll()
            try:
                value_22 = local_t2p_l8371_382fda0d31_20.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                value_27 = _storage._copy_9539da2b88e4f3(value_26, False)
                local_t2p_l8372_64d15a5a20_27 = _roots.bind(_Cell(value_27))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_29 = local_t2p_l8372_64d15a5a20_27.get()
                        value_30 = _storage._read_tag_9539da2b88e4f3(value_29, None)
                        value_31 = value_30 == 1
                        value_32 = value_31
                    finally:
                        _roots.heap.poll()
                    if not value_32:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_33 = local_t2p_l8372_64d15a5a20_27.get()
                                if value_33.tag != 1:
                                    raise PortableFault(1, None)
                                value_34 = value_33._read(0)
                                local_t2p_l8373_da0c51b241_34 = _roots.bind(_Cell(value_34))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_36 = local_t2p_l8373_da0c51b241_34.get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                                _roots.operands[-1].append(value_38)
                                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = local_t2p_l8368_b2f078def2_2.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_40, value_43)
                                value_45 = value_44
                                if value_44:
                                    value_46 = local_t2p_l8373_da0c51b241_34.get()
                                    _roots.operands[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
                                    value_49 = local_t2p_l8369_04ec14fcd2_3.get()
                                    value_50 = value_48 == value_49
                                    value_45 = value_50
                                if value_45:
                                    with _roots.heap.statement_context:
                                        value_51 = local_t2p_l8373_da0c51b241_34.get()
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _roots.operands[-1].append(value_52)
                                        value_53 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_unlink_12004____f4828478e9(state, value_52)
                                    try:
                                        value_54 = None
                                        try:
                                            value_56 = local_t2p_l8371_382fda0d31_20.get()
                                            if value_56 is None:
                                                raise PortableFault(1, None)
                                            value_57 = value_56.get()
                                            value_55 = value_57
                                        except PortableFault as value_58:
                                            value_54 = value_58
                                            value_55 = None
                                        value_59 = local_t2p_l8371_382fda0d31_20.get()
                                        if value_59 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.get()
                                        value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                                        value_62 = value_61 - 1.0
                                        if value_54 is not None:
                                            raise value_54
                                        value_55._cell(1).value = value_62
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_63 = local_t2p_l8371_382fda0d31_20.get()
                                        _roots.operands[-1].append(value_63)
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        _roots.operands[-1].append(value_64)
                                        value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                                        value_66 = value_65 == 0.0
                                        if value_66:
                                            def value_67():
                                                nonlocal local_t2p_l8370_3fc7f25d05_9
                                                with _roots.heap.statement_context:
                                                    value_68 = local_t2p_l8366_0ce941b295_0.get()
                                                    _roots.operands[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _roots.operands[-1].append(value_69)
                                                    value_70 = local_t2p_l8371_382fda0d31_20.get()
                                                    _roots.operands[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _roots.operands[-1].append(value_71)
                                                    value_72 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_removeRoot_12319___f62b2bee8b(state, value_69, value_71)
                                            value_67()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_73 = local_t2p_l8366_0ce941b295_0.get()
                                        _roots.operands[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _roots.operands[-1].append(value_74)
                                        value_75 = (value_74._fields[7].get() if value_74._addressed & (1 << 7) else value_74._fields[7])
                                        _roots.operands[-1].append(value_75)
                                        value_76 = local_t2p_l8371_382fda0d31_20.get()
                                        _roots.operands[-1].append(value_76)
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        _roots.operands[-1].append(value_77)
                                        value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                                        value_79 = local_t2p_l8367_68281571a0_1.get()
                                        value_80 = local_t2p_l8368_b2f078def2_2.get()
                                        _roots.operands[-1].append(value_80)
                                        value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                        _roots.operands[-1].append(value_81)
                                        value_82 = local_t2p_l8369_04ec14fcd2_3.get()
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_83 = value_75.invoke(value_78, value_79, value_81, value_82)
                                    try:
                                        return None
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            try:
                                value_84 = local_t2p_l8373_da0c51b241_34.get()
                                if value_84 is None:
                                    raise PortableFault(1, None)
                                value_85 = value_84.get()
                                value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                                value_87 = _storage._copy_9539da2b88e4f3(value_86, False)
                                local_t2p_l8372_64d15a5a20_27.value = _storage._store_9539da2b88e4f3(local_t2p_l8372_64d15a5a20_27.value, value_87)
                            finally:
                                _roots.heap.poll()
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
            return None
        except _Return as returned:
            return returned.value
