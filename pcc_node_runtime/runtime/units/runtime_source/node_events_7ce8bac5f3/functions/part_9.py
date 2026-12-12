# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49 = False
def fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49(state, local_t2p_l8245_e5590af5c0_0, local_t2p_l8246_150fc0ca78_1, local_t2p_l8247_1858703cd9_2, local_t2p_l8248_26b5f34af6_3):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49, unit_54533631612d, unit_73e301235121, unit_d6ad5c721262
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_events_7ce8bac5f3 as unit_d6ad5c721262
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventFor_320_854df1bd49 = True
    with state._heap.frame(state, (local_t2p_l8245_e5590af5c0_0, local_t2p_l8246_150fc0ca78_1, local_t2p_l8247_1858703cd9_2, local_t2p_l8248_26b5f34af6_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = unit_54533631612d.fn_t2p_rt_node_events_ts_emptyEvent_2621____2c66d8ad0f(state)
                _roots.operands[-1].append(value_5)
                local_t2p_l8249_8d67781260_5 = _roots.bind(_Cell(value_5))
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l8249_8d67781260_5.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = local_t2p_l8246_150fc0ca78_1.get()
                if value_7 is not None:
                    raise value_7
                value_8._cell(2).value = value_12
            finally:
                _roots.heap.poll()
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l8249_8d67781260_5.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l8247_1858703cd9_2.get()
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                if value_13 is not None:
                    raise value_13
                value_14._cell(3).value = _storage._store_37f69ecb266d05(value_14._cell(3).value, value_19)
            finally:
                _roots.heap.poll()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l8249_8d67781260_5.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l8248_26b5f34af6_3.get()
                if value_20 is not None:
                    raise value_20
                value_21._cell(9).value = value_25
            finally:
                _roots.heap.poll()
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l8249_8d67781260_5.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                value_31 = local_t2p_l8245_e5590af5c0_0.get()
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                if value_26 is not None:
                    raise value_26
                value_27._cell(1).value = _storage._store_37f69ecb266d05(value_27._cell(1).value, value_32)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_33 = local_t2p_l8245_e5590af5c0_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                value_35 = value_34 == 6
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = state.global_t2p_rt_node_events_ts_events_2557____a4d3817152.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = local_t2p_l8245_e5590af5c0_0.get()
                        _roots.operands[-1].append(value_37)
                        if value_37.tag != 6:
                            raise PortableFault(1, None)
                        value_38 = value_37._read(0)
                        _roots.operands[-1].append(value_38)
                        value_39 = local_t2p_l8249_8d67781260_5.get()
                        _roots.operands[-1].append(value_39)
                        if not isinstance(value_36, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_36.check(state._heap, value_38, 1, "t2p: invalid weak-table handle")
                        value_36.set_entry(value_38, value_39)
                else:
                    with _roots.heap.statement_context:
                        value_40 = _Cell("t2p: Event identity must be an object")
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_40)
                        _roots.operands[-1].append(value_41)
            try:
                value_42 = local_t2p_l8249_8d67781260_5.get()
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764 = False
def fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, local_t2p_l8253_441d7e8d85_0, local_t2p_l8254_6efe99038a_1, local_t2p_l8255_a35be723f0_2) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764, unit_232313f05355, unit_73e301235121, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764 = True
    with state._heap.frame(state, (local_t2p_l8253_441d7e8d85_0, local_t2p_l8254_6efe99038a_1, local_t2p_l8255_a35be723f0_2,)) as _roots:
        try:
            try:
                value_4 = local_t2p_l8253_441d7e8d85_0.get()
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                local_t2p_l8256_f9c385c66b_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_7 = local_t2p_l8256_f9c385c66b_5.get()
                        value_8 = _storage._read_tag_37f69ecb266d05(value_7, None)
                        value_9 = value_8 == 6
                        value_10 = value_9
                    finally:
                        _roots.heap.poll()
                    if not value_10:
                        break
                    try:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l8257_c1ad064def_10 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_12 = local_t2p_l8257_c1ad064def_10
                                        value_13 = local_t2p_l8256_f9c385c66b_5.get()
                                        if value_13.tag != 6:
                                            raise PortableFault(1, None)
                                        value_14 = value_13._read(0)
                                        if value_14 is None:
                                            raise PortableFault(1, None)
                                        value_15 = value_14.get()
                                        value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                                        if value_16 is None:
                                            raise PortableFault(1, None)
                                        value_17 = value_16.get()
                                        value_18 = len(value_17.cells)
                                        value_19 = int(value_18) & ((1 << 64) - 1)
                                        value_20 = float(value_19)
                                        value_21 = value_12 < value_20
                                        value_22 = value_21
                                    finally:
                                        _roots.heap.poll()
                                    if not value_22:
                                        break
                                    try:
                                        def value_23():
                                            nonlocal local_t2p_l8257_c1ad064def_10
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_24 = local_t2p_l8256_f9c385c66b_5.get()
                                                    if value_24.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_25 = value_24._read(0)
                                                    if value_25 is None:
                                                        raise PortableFault(1, None)
                                                    value_26 = value_25.get()
                                                    value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                                                    if value_27 is None:
                                                        raise PortableFault(1, None)
                                                    value_28 = value_27.get()
                                                    value_29 = local_t2p_l8257_c1ad064def_10
                                                    value_30 = value_29
                                                    if math.isnan(value_30):
                                                        value_30 = 0
                                                    elif math.isinf(value_30):
                                                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                                    else:
                                                        value_30 = int(value_30)
                                                    value_31 = int(value_30) & ((1 << 64) - 1)
                                                    if value_31 < 0 or value_31 >= len(value_28.cells):
                                                        raise PortableFault(1, None)
                                                    value_32 = value_28.cells[value_31].get()
                                                    local_t2p_l8258_7a6fa46bec_32 = _roots.bind(_Cell(value_32))
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_34 = local_t2p_l8258_7a6fa46bec_32.get()
                                                    _roots.operands[-1].append(value_34)
                                                    if value_34 is None:
                                                        raise PortableFault(1, None)
                                                    value_35 = value_34.get()
                                                    _roots.operands[-1].append(value_35)
                                                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                                    _roots.operands[-1].append(value_36)
                                                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                                    _roots.operands[-1].append(value_37)
                                                    value_38 = _Cell(value_37)
                                                    _roots.operands[-1].append(value_38)
                                                    value_39 = local_t2p_l8254_6efe99038a_1.get()
                                                    _roots.operands[-1].append(value_39)
                                                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                                    _roots.operands[-1].append(value_40)
                                                    value_41 = _Cell(value_40)
                                                    _roots.operands[-1].append(value_41)
                                                    value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_38, value_41)
                                                    if value_42:
                                                        with _roots.heap.statement_context:
                                                            value_43 = local_t2p_l8258_7a6fa46bec_32.get()
                                                            _roots.operands[-1].append(value_43)
                                                            if value_43 is None:
                                                                raise PortableFault(1, None)
                                                            value_44 = value_43.get()
                                                            _roots.operands[-1].append(value_44)
                                                            value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
                                                            value_46 = _roots.keep(not (value_45))
                                                            value_47 = value_46
                                                            if value_46:
                                                                value_48 = local_t2p_l8258_7a6fa46bec_32.get()
                                                                _roots.operands[-1].append(value_48)
                                                                if value_48 is None:
                                                                    raise PortableFault(1, None)
                                                                value_49 = value_48.get()
                                                                _roots.operands[-1].append(value_49)
                                                                value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                                                                value_51 = _roots.keep(not (value_50))
                                                                value_47 = value_51
                                                            value_52 = value_47
                                                            if not value_47:
                                                                value_53 = local_t2p_l8258_7a6fa46bec_32.get()
                                                                _roots.operands[-1].append(value_53)
                                                                if value_53 is None:
                                                                    raise PortableFault(1, None)
                                                                value_54 = value_53.get()
                                                                _roots.operands[-1].append(value_54)
                                                                value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
                                                                value_56 = value_55
                                                                if value_55:
                                                                    value_57 = local_t2p_l8258_7a6fa46bec_32.get()
                                                                    _roots.operands[-1].append(value_57)
                                                                    if value_57 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_58 = value_57.get()
                                                                    _roots.operands[-1].append(value_58)
                                                                    value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                                                                    _roots.operands[-1].append(value_59)
                                                                    value_60 = _storage._read_tag_37f69ecb266d05(value_59, _roots.operands[-1])
                                                                    value_61 = value_60 == 0
                                                                    value_56 = value_61
                                                                value_52 = value_56
                                                            if value_52:
                                                                with _roots.heap.statement_context:
                                                                    value_62 = _Cell("t2p: Event readonly slot writes need native receiver diagnostics")
                                                                    _roots.operands[-1].append(value_62)
                                                                    value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_62)
                                                                    _roots.operands[-1].append(value_63)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_64 = local_t2p_l8253_441d7e8d85_0.get()
                                                            _roots.operands[-1].append(value_64)
                                                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                                            _roots.operands[-1].append(value_65)
                                                            value_66 = _Cell(value_65)
                                                            _roots.operands[-1].append(value_66)
                                                            value_67 = local_t2p_l8254_6efe99038a_1.get()
                                                            _roots.operands[-1].append(value_67)
                                                            value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                                            _roots.operands[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _roots.operands[-1].append(value_69)
                                                            value_70 = local_t2p_l8255_a35be723f0_2.get()
                                                            _roots.operands[-1].append(value_70)
                                                            value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                                            _roots.operands[-1].append(value_71)
                                                            value_72 = _Cell(value_71)
                                                            _roots.operands[-1].append(value_72)
                                                            value_73 = _Cell(True)
                                                            _roots.operands[-1].append(value_73)
                                                            value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_66, value_69, value_72, value_73)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                        value_23()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_75():
                                            nonlocal local_t2p_l8257_c1ad064def_10
                                            try:
                                                value_76 = local_t2p_l8257_c1ad064def_10
                                                value_77 = value_76 + 1.0
                                                local_t2p_l8257_c1ad064def_10 = value_77
                                            finally:
                                                _roots.heap.poll()
                                        value_75()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_78 = local_t2p_l8256_f9c385c66b_5.get()
                            _roots.operands[-1].append(value_78)
                            if value_78.tag != 6:
                                raise PortableFault(1, None)
                            value_79 = value_78._read(0)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_80)
                            _roots.operands[-1].append(value_81)
                            local_t2p_l8256_f9c385c66b_5.value = _storage._store_37f69ecb266d05(local_t2p_l8256_f9c385c66b_5.value, value_81)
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
                value_82 = local_t2p_l8253_441d7e8d85_0.get()
                _roots.operands[-1].append(value_82)
                value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = local_t2p_l8254_6efe99038a_1.get()
                _roots.operands[-1].append(value_85)
                value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = local_t2p_l8255_a35be723f0_2.get()
                _roots.operands[-1].append(value_88)
                value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(True)
                _roots.operands[-1].append(value_91)
                value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_84, value_87, value_90, value_91)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventCurrent_a715972a3a = False
def fn_t2p_rt_node_events_ts_jsNodeEventCurrent_a715972a3a(state, local_t2p_l8292_6018701298_0):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventCurrent_a715972a3a"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventCurrent_a715972a3a, unit_51fda80c043a, unit_54533631612d, unit_a98702188f29
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventCurrent_a715972a3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_b as unit_a98702188f29
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventCurrent_a715972a3a = True
    with state._heap.frame(state, (local_t2p_l8292_6018701298_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8292_6018701298_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_54533631612d.fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9(state, value_3)
                if value_4:
                    value_6 = local_t2p_l8292_6018701298_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _roots.operands[-1].append(value_7)
                    value_8 = unit_a98702188f29.fn_t2p_rt_node_events_ts_jsNodeEventTarget__663448fb2f(state, value_7)
                    _roots.operands[-1].append(value_8)
                    value_5 = value_8
                else:
                    value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_9)
                    value_5 = value_9
                _roots.operands[0].append(value_5)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeEventPhase_7_030b875ab9 = False
def fn_t2p_rt_node_events_ts_jsNodeEventPhase_7_030b875ab9(state, local_t2p_l8293_aad8ed4621_0) -> float:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventPhase_7_030b875ab9"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventPhase_7_030b875ab9, unit_54533631612d
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventPhase_7_030b875ab9:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_d as unit_54533631612d
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventPhase_7_030b875ab9 = True
    with state._heap.frame(state, (local_t2p_l8293_aad8ed4621_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8293_aad8ed4621_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_54533631612d.fn_t2p_rt_node_events_ts_jsNodeEventActive__295517f5b9(state, value_3)
                if value_4:
                    value_5 = 2.0
                else:
                    value_5 = 0.0
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76 = False
def fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76(state, local_t2p_l8296_22dde725ec_0, local_t2p_l8297_1f2ac160b2_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76"
    global _linked_fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76, unit_73e301235121
    if not _linked_fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_node_events_ts_uninstalledWarning_5faa11bb76 = True
    with state._heap.frame(state, (local_t2p_l8296_22dde725ec_0, local_t2p_l8297_1f2ac160b2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: Node EventTarget needs its warning owner")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeHandlerWrapp_ef7d50bc71 = False
def fn_t2p_rt_node_events_ts_jsNodeHandlerWrapp_ef7d50bc71(state, local_t2p_l8386_06de23aa21_0, local_t2p_l8387_76a899c2bb_1):
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeHandlerWrapp_ef7d50bc71"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeHandlerWrapp_ef7d50bc71, unit_5b21311afb88, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeHandlerWrapp_ef7d50bc71:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_events_ts_jsNodeHandlerWrapp_ef7d50bc71 = True
    with state._heap.frame(state, (local_t2p_l8386_06de23aa21_0, local_t2p_l8387_76a899c2bb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8386_06de23aa21_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l8387_76a899c2bb_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_handlerIndex_13410_f3b2dc4746(state, value_4, value_6)
                local_t2p_l8388_f738b01682_7 = value_7
            with _roots.heap.statement_context:
                value_9 = local_t2p_l8388_f738b01682_7
                value_10 = value_9 < 0.0
                if value_10:
                    value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_12)
                    value_11 = value_12
                else:
                    value_13 = local_t2p_l8386_06de23aa21_0.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = local_t2p_l8388_f738b01682_7
                    value_18 = _roots.keep(value_17)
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
                    _roots.operands[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                    _roots.operands[-1].append(value_23)
                    value_11 = value_23
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_handlerCount_14577_e0410ebb27 = False
def fn_t2p_rt_node_events_ts_handlerCount_14577_e0410ebb27(state, local_t2p_l8399_cf623b5bb4_0, local_t2p_l8400_50cfaf698a_1, local_t2p_l8401_1f152a043f_2, local_t2p_l8402_de9a3b15d2_3) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_handlerCount_14577_e0410ebb27"
    global _linked_fn_t2p_rt_node_events_ts_handlerCount_14577_e0410ebb27, unit_5b21311afb88, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_events_ts_handlerCount_14577_e0410ebb27:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_events_ts_handlerCount_14577_e0410ebb27 = True
    with state._heap.frame(state, (local_t2p_l8399_cf623b5bb4_0, local_t2p_l8400_50cfaf698a_1, local_t2p_l8401_1f152a043f_2, local_t2p_l8402_de9a3b15d2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8399_cf623b5bb4_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l8400_50cfaf698a_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, value_6, value_8)
                local_t2p_l8403_9e5bc54e97_9 = value_9
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8403_9e5bc54e97_9
                value_12 = value_11 < 0.0
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("Cannot read properties of undefined (reading 'size')")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_13)
                        _roots.operands[-1].append(value_14)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_15 = local_t2p_l8399_cf623b5bb4_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = local_t2p_l8403_9e5bc54e97_9
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_22 = value_18.cells[value_21].get()
                local_t2p_l8404_893e418db6_22 = _roots.bind(_Cell(value_22))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_24 = _roots.keep(None)
                try:
                    value_26 = local_t2p_l8404_893e418db6_22.get()
                    _roots.operands[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _roots.operands[-1].append(value_27)
                    value_25 = value_27
                except PortableFault as value_28:
                    value_24 = value_28
                    value_25 = None
                value_29 = local_t2p_l8404_893e418db6_22.get()
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                value_32 = local_t2p_l8402_de9a3b15d2_3.get()
                if value_32:
                    value_33 = 1.0
                else:
                    value_34 = _roots.keep(-(1.0))
                    value_33 = value_34
                value_35 = value_31 + value_33
                if value_24 is not None:
                    raise value_24
                value_25._cell(1).value = value_35
            with _roots.heap.statement_context:
                value_36 = local_t2p_l8402_de9a3b15d2_3.get()
                if value_36:
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l8399_cf623b5bb4_0.get()
                        _roots.operands[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l8404_893e418db6_22.get()
                        _roots.operands[-1].append(value_40)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                        value_43 = local_t2p_l8400_50cfaf698a_1.get()
                        value_44 = local_t2p_l8401_1f152a043f_2.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(False)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_46)
                        _roots.operands[-1].append(value_47)
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_48 = value_39.invoke(value_42, value_43, value_45, False, False, False, value_47)
                else:
                    with _roots.heap.statement_context:
                        value_49 = local_t2p_l8399_cf623b5bb4_0.get()
                        _roots.operands[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = (value_50._fields[7].get() if value_50._addressed & (1 << 7) else value_50._fields[7])
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l8404_893e418db6_22.get()
                        _roots.operands[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                        value_55 = local_t2p_l8400_50cfaf698a_1.get()
                        value_56 = local_t2p_l8401_1f152a043f_2.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                        _roots.operands[-1].append(value_57)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_58 = value_51.invoke(value_54, value_55, value_57, False)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_report_16080____d7bcab9242 = False
def fn_t2p_rt_node_events_ts_report_16080____d7bcab9242(state, local_t2p_l8411_1816f23b2c_0, local_t2p_l8412_1cff6ee566_1) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_report_16080____d7bcab9242"
    global _linked_fn_t2p_rt_node_events_ts_report_16080____d7bcab9242, unit_b0c8f1d7b34e, unit_e17f2f9c3af6
    if not _linked_fn_t2p_rt_node_events_ts_report_16080____d7bcab9242:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_6 as unit_b0c8f1d7b34e
        from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
        _linked_fn_t2p_rt_node_events_ts_report_16080____d7bcab9242 = True
    with state._heap.frame(state, (local_t2p_l8411_1816f23b2c_0, local_t2p_l8412_1cff6ee566_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8411_1816f23b2c_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l8412_1cff6ee566_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8(capture0, capture1):
                    def invoke():
                        return unit_b0c8f1d7b34e.fn_t2p_rt_node_events_ts_t2p_static_fn_1614_3899df120e(state, capture0, capture1)
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _Cell(value_9)
                        value_11 = capture1.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, True)
                        value_13 = _Cell(value_12)
                        return value_8(value_10, value_13)
                    return _Function(unit_b0c8f1d7b34e.fn_t2p_rt_node_events_ts_t2p_static_fn_1614_3899df120e, invoke, clone, state._function_code(unit_b0c8f1d7b34e.fn_t2p_rt_node_events_ts_t2p_static_fn_1614_3899df120e), (state, capture0, capture1,))
                value_14 = _roots.keep(value_8(value_4, value_7))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_jsNodeNextTick_374__1ec5ad7294(state, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_t2p_u7432705f72745_4ac712e009 = False
def fn_t2p_rt_node_events_ts_t2p_u7432705f72745_4ac712e009(state):
    "Generated function: fn_t2p_rt_node_events_ts_t2p_u7432705f72745_4ac712e009"
    global _linked_fn_t2p_rt_node_events_ts_t2p_u7432705f72745_4ac712e009, unit_0a5539e10ed5
    if not _linked_fn_t2p_rt_node_events_ts_t2p_u7432705f72745_4ac712e009:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_7 as unit_0a5539e10ed5
        _linked_fn_t2p_rt_node_events_ts_t2p_u7432705f72745_4ac712e009 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_0a5539e10ed5.fn_t2p_rt_node_events_ts_nativePassiveKey_9_5c67e5224d(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
