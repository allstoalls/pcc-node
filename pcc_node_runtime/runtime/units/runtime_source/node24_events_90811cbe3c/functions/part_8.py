# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_cloneArray_4095__aef688ec57 = False
def fn_t2p_rt_node24_events_ts_cloneArray_4095__aef688ec57(state, local_t2p_l10479_d95913a9cc_0, local_t2p_l10480_5cf1be6cb5_1):
    "Generated function: fn_t2p_rt_node24_events_ts_cloneArray_4095__aef688ec57"
    global _linked_fn_t2p_rt_node24_events_ts_cloneArray_4095__aef688ec57, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node24_events_ts_cloneArray_4095__aef688ec57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node24_events_ts_cloneArray_4095__aef688ec57 = True
    with state._heap.frame(state, (local_t2p_l10479_d95913a9cc_0, local_t2p_l10480_5cf1be6cb5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10480_5cf1be6cb5_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("length")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l10481_aa2f3829f0_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l10481_aa2f3829f0_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 3
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l10481_aa2f3829f0_7.get()
                    _roots.operands[-1].append(value_13)
                    if value_13.tag != 3:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    value_15 = value_14 == 2.0
                    value_16 = value_15
                    if not value_15:
                        value_17 = local_t2p_l10481_aa2f3829f0_7.get()
                        _roots.operands[-1].append(value_17)
                        if value_17.tag != 3:
                            raise PortableFault(1, None)
                        value_18 = value_17._read(0)
                        value_19 = value_18 == 3.0
                        value_16 = value_19
                    value_20 = value_16
                    if not value_16:
                        value_21 = local_t2p_l10481_aa2f3829f0_7.get()
                        _roots.operands[-1].append(value_21)
                        if value_21.tag != 3:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        value_23 = value_22 == 4.0
                        value_20 = value_23
                    value_24 = value_20
                    if not value_20:
                        value_25 = local_t2p_l10481_aa2f3829f0_7.get()
                        _roots.operands[-1].append(value_25)
                        if value_25.tag != 3:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        value_27 = value_26 == 5.0
                        value_24 = value_27
                    value_28 = value_24
                    if not value_24:
                        value_29 = local_t2p_l10481_aa2f3829f0_7.get()
                        _roots.operands[-1].append(value_29)
                        if value_29.tag != 3:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        value_31 = value_30 == 6.0
                        value_28 = value_31
                    value_12 = value_28
                if value_12:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = _Vector([], 0)
                                    local_t2p_l10482_6e48f23129_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    _roots.heap.poll()
                                value_34 = _roots.keep(local_t2p_l10482_6e48f23129_32)
                                value_35 = _roots.keep(value_34)
                            local_t2p_l10483_9e4e1542a6_35 = _roots.bind(_Cell(value_35))
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l10484_8d732797d8_36 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_38 = local_t2p_l10484_8d732797d8_36
                                        value_39 = local_t2p_l10481_aa2f3829f0_7.get()
                                        if value_39.tag != 3:
                                            raise PortableFault(1, None)
                                        value_40 = value_39._read(0)
                                        value_41 = value_38 < value_40
                                        value_42 = value_41
                                    finally:
                                        _roots.heap.poll()
                                    if not value_42:
                                        break
                                    try:
                                        def value_43():
                                            nonlocal local_t2p_l10484_8d732797d8_36
                                            with _roots.heap.statement_context:
                                                value_44 = local_t2p_l10483_9e4e1542a6_35.get()
                                                _roots.operands[-1].append(value_44)
                                                if value_44 is None:
                                                    raise PortableFault(1, None)
                                                value_45 = value_44.get()
                                                _roots.operands[-1].append(value_45)
                                                value_46 = local_t2p_l10480_5cf1be6cb5_1.get()
                                                _roots.operands[-1].append(value_46)
                                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                                _roots.operands[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _roots.operands[-1].append(value_48)
                                                value_49 = local_t2p_l10484_8d732797d8_36
                                                value_50 = _Cell(value_49)
                                                _roots.operands[-1].append(value_50)
                                                value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_48, value_50)
                                                _roots.operands[-1].append(value_51)
                                                value_52 = _roots.keep(value_45.capacity)
                                                try:
                                                    value_45.cells.append(_Cell(value_51))
                                                    value_53 = _roots.keep(len(value_45.cells))
                                                    value_45.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                                    if value_45.capacity != value_52:
                                                        value_45.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_43()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_54():
                                            nonlocal local_t2p_l10484_8d732797d8_36
                                            try:
                                                value_55 = local_t2p_l10484_8d732797d8_36
                                                value_56 = value_55 + 1.0
                                                local_t2p_l10484_8d732797d8_36 = value_56
                                            finally:
                                                _roots.heap.poll()
                                        value_54()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_57 = local_t2p_l10483_9e4e1542a6_35.get()
                            _roots.operands[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_58)
                            _roots.operands[-1].append(value_59)
                            _roots.operands[0].append(value_59)
                            return value_59
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l10479_d95913a9cc_0.get()
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = (value_61._fields[8].get() if value_61._addressed & (1 << 8) else value_61._fields[8])
                _roots.operands[-1].append(value_62)
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l10480_5cf1be6cb5_1.get()
                _roots.operands[-1].append(value_65)
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                with _roots.heap.scope_context:
                    try:
                        value_68 = _Vector([], 0)
                        local_t2p_l10485_bab8e11206_68 = _roots.bind(_Cell(value_68))
                    finally:
                        _roots.heap.poll()
                    value_70 = _roots.keep(local_t2p_l10485_bab8e11206_68)
                    value_71 = _roots.keep(value_70)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_64, value_67, value_72)
                _roots.operands[-1].append(value_73)
                _roots.operands[0].append(value_73)
                return value_73
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b = False
def fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b(state, local_t2p_l10583_15d73f8b2c_0, local_t2p_l10584_8a6b415635_1, local_t2p_l10585_6f6ad7fd98_2, local_t2p_l10586_8033a46749_3) -> None:
    "Generated function: fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b"
    global _linked_fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b = True
    with state._heap.frame(state, (local_t2p_l10583_15d73f8b2c_0, local_t2p_l10584_8a6b415635_1, local_t2p_l10585_6f6ad7fd98_2, local_t2p_l10586_8033a46749_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10584_8a6b415635_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 != 6
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("t2p: emitter property owner is not an object")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _roots.operands[-1].append(value_9)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l10586_8033a46749_3.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.invoke()
                _roots.operands[-1].append(value_11)
                local_t2p_l10587_32431441d3_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l10588_782ad042da_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l10588_782ad042da_13)
                    value_16 = _roots.keep(value_15)
                local_t2p_l10589_80aedbfe36_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10590_c555331b3c_17 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_19 = local_t2p_l10590_c555331b3c_17
                            value_20 = local_t2p_l10587_32431441d3_11.get()
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_19 < value_24
                            value_26 = value_25
                        finally:
                            _roots.heap.poll()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = local_t2p_l10587_32431441d3_11.get()
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_29 = local_t2p_l10590_c555331b3c_17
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
                                    local_t2p_l10591_53012484de_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_34 = local_t2p_l10591_53012484de_32.get()
                                    _roots.operands[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                    value_37 = local_t2p_l10585_6f6ad7fd98_2.get()
                                    value_38 = value_36 != value_37
                                    if value_38:
                                        def value_39():
                                            nonlocal local_t2p_l10590_c555331b3c_17
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_39()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_40 = local_t2p_l10591_53012484de_32.get()
                                    _roots.operands[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _roots.operands[-1].append(value_41)
                                    value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                    value_43 = _Cell(value_42)
                                    _roots.operands[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_43)
                                    _roots.operands[-1].append(value_44)
                                    local_t2p_l10592_39d47c113b_44 = _roots.bind(_Cell(value_44))
                                with _roots.heap.statement_context:
                                    value_46 = local_t2p_l10591_53012484de_32.get()
                                    _roots.operands[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                    if value_48:
                                        def value_49():
                                            nonlocal local_t2p_l10590_c555331b3c_17
                                            with _roots.heap.statement_context:
                                                value_50 = local_t2p_l10591_53012484de_32.get()
                                                _roots.operands[-1].append(value_50)
                                                if value_50 is None:
                                                    raise PortableFault(1, None)
                                                value_51 = value_50.get()
                                                _roots.operands[-1].append(value_51)
                                                value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                                                value_53 = value_52 == "kCapture"
                                                if value_53:
                                                    try:
                                                        value_54 = local_t2p_l10583_15d73f8b2c_0.get()
                                                        if value_54 is None:
                                                            raise PortableFault(1, None)
                                                        value_55 = value_54.get()
                                                        value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                                                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                                        local_t2p_l10592_39d47c113b_44.value = _storage._store_37f69ecb266d05(local_t2p_l10592_39d47c113b_44.value, value_57)
                                                    finally:
                                                        _roots.heap.poll()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_58 = _Cell("t2p: emitter symbol metadata requires admission")
                                                        _roots.operands[-1].append(value_58)
                                                        value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_58)
                                                        _roots.operands[-1].append(value_59)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                        value_49()
                                    else:
                                        pass
                                try:
                                    local_t2p_l10593_a79ef7110c_59 = False
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l10594_ab815a5341_60 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_62 = local_t2p_l10594_ab815a5341_60
                                                value_63 = local_t2p_l10584_8a6b415635_1.get()
                                                if value_63.tag != 6:
                                                    raise PortableFault(1, None)
                                                value_64 = value_63._read(0)
                                                if value_64 is None:
                                                    raise PortableFault(1, None)
                                                value_65 = value_64.get()
                                                value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                                                if value_66 is None:
                                                    raise PortableFault(1, None)
                                                value_67 = value_66.get()
                                                value_68 = len(value_67.cells)
                                                value_69 = int(value_68) & ((1 << 64) - 1)
                                                value_70 = float(value_69)
                                                value_71 = value_62 < value_70
                                                value_72 = value_71
                                            finally:
                                                _roots.heap.poll()
                                            if not value_72:
                                                break
                                            try:
                                                def value_73():
                                                    nonlocal local_t2p_l10590_c555331b3c_17, local_t2p_l10593_a79ef7110c_59, local_t2p_l10594_ab815a5341_60
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_74 = local_t2p_l10584_8a6b415635_1.get()
                                                            if value_74.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74._read(0)
                                                            if value_75 is None:
                                                                raise PortableFault(1, None)
                                                            value_76 = value_75.get()
                                                            value_77 = (value_76._fields[3].get() if value_76._addressed & (1 << 3) else value_76._fields[3])
                                                            if value_77 is None:
                                                                raise PortableFault(1, None)
                                                            value_78 = value_77.get()
                                                            value_79 = local_t2p_l10594_ab815a5341_60
                                                            value_80 = value_79
                                                            if math.isnan(value_80):
                                                                value_80 = 0
                                                            elif math.isinf(value_80):
                                                                value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                                            else:
                                                                value_80 = int(value_80)
                                                            value_81 = int(value_80) & ((1 << 64) - 1)
                                                            if value_81 < 0 or value_81 >= len(value_78.cells):
                                                                raise PortableFault(1, None)
                                                            value_82 = value_78.cells[value_81].get()
                                                            local_t2p_l10595_67c4e37619_82 = _roots.bind(_Cell(value_82))
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            value_84 = local_t2p_l10595_67c4e37619_82.get()
                                                            _roots.operands[-1].append(value_84)
                                                            if value_84 is None:
                                                                raise PortableFault(1, None)
                                                            value_85 = value_84.get()
                                                            _roots.operands[-1].append(value_85)
                                                            value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                                                            _roots.operands[-1].append(value_86)
                                                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                                            _roots.operands[-1].append(value_87)
                                                            value_88 = _Cell(value_87)
                                                            _roots.operands[-1].append(value_88)
                                                            value_89 = local_t2p_l10592_39d47c113b_44.get()
                                                            _roots.operands[-1].append(value_89)
                                                            value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                                            _roots.operands[-1].append(value_90)
                                                            value_91 = _Cell(value_90)
                                                            _roots.operands[-1].append(value_91)
                                                            value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_88, value_91)
                                                            if value_92:
                                                                with _roots.heap.statement_context:
                                                                    value_93 = local_t2p_l10589_80aedbfe36_16.get()
                                                                    _roots.operands[-1].append(value_93)
                                                                    if value_93 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_94 = value_93.get()
                                                                    _roots.operands[-1].append(value_94)
                                                                    value_95 = local_t2p_l10595_67c4e37619_82.get()
                                                                    _roots.operands[-1].append(value_95)
                                                                    value_96 = _roots.keep(value_94.capacity)
                                                                    try:
                                                                        value_94.cells.append(_Cell(value_95))
                                                                        value_97 = _roots.keep(len(value_94.cells))
                                                                        value_94.capacity = value_96 if value_97 <= value_96 else max(value_97, max(1, value_96 * 2))
                                                                        if value_94.capacity != value_96:
                                                                            value_94.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                try:
                                                                    local_t2p_l10593_a79ef7110c_59 = True
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                                value_73()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_98():
                                                    nonlocal local_t2p_l10590_c555331b3c_17, local_t2p_l10593_a79ef7110c_59, local_t2p_l10594_ab815a5341_60
                                                    try:
                                                        value_99 = local_t2p_l10594_ab815a5341_60
                                                        value_100 = value_99 + 1.0
                                                        local_t2p_l10594_ab815a5341_60 = value_100
                                                    finally:
                                                        _roots.heap.poll()
                                                value_98()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_101 = local_t2p_l10593_a79ef7110c_59
                                    value_102 = _roots.keep(not (value_101))
                                    if value_102:
                                        def value_103():
                                            nonlocal local_t2p_l10590_c555331b3c_17, local_t2p_l10593_a79ef7110c_59
                                            with _roots.heap.statement_context:
                                                value_104 = local_t2p_l10589_80aedbfe36_16.get()
                                                _roots.operands[-1].append(value_104)
                                                if value_104 is None:
                                                    raise PortableFault(1, None)
                                                value_105 = value_104.get()
                                                _roots.operands[-1].append(value_105)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_106 = local_t2p_l10592_39d47c113b_44.get()
                                                        _roots.operands[-1].append(value_106)
                                                        value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                                        _roots.operands[-1].append(value_107)
                                                        value_108 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _roots.operands[-1].append(value_108)
                                                        value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _roots.operands[-1].append(value_109)
                                                        value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _roots.operands[-1].append(value_110)
                                                        value_111 = local_t2p_l10591_53012484de_32.get()
                                                        _roots.operands[-1].append(value_111)
                                                        if value_111 is None:
                                                            raise PortableFault(1, None)
                                                        value_112 = value_111.get()
                                                        _roots.operands[-1].append(value_112)
                                                        value_113 = (value_112._fields[6].get() if value_112._addressed & (1 << 6) else value_112._fields[6])
                                                        value_114 = local_t2p_l10591_53012484de_32.get()
                                                        _roots.operands[-1].append(value_114)
                                                        if value_114 is None:
                                                            raise PortableFault(1, None)
                                                        value_115 = value_114.get()
                                                        _roots.operands[-1].append(value_115)
                                                        value_116 = (value_115._fields[3].get() if value_115._addressed & (1 << 3) else value_115._fields[3])
                                                        value_117 = local_t2p_l10591_53012484de_32.get()
                                                        _roots.operands[-1].append(value_117)
                                                        if value_117 is None:
                                                            raise PortableFault(1, None)
                                                        value_118 = value_117.get()
                                                        _roots.operands[-1].append(value_118)
                                                        value_119 = (value_118._fields[5].get() if value_118._addressed & (1 << 5) else value_118._fields[5])
                                                        value_120 = local_t2p_l10591_53012484de_32.get()
                                                        _roots.operands[-1].append(value_120)
                                                        if value_120 is None:
                                                            raise PortableFault(1, None)
                                                        value_121 = value_120.get()
                                                        _roots.operands[-1].append(value_121)
                                                        value_122 = (value_121._fields[4].get() if value_121._addressed & (1 << 4) else value_121._fields[4])
                                                        value_123 = local_t2p_l10585_6f6ad7fd98_2.get()
                                                        value_124 = "Node24 " + value_123
                                                        value_125 = value_124 + "."
                                                        value_126 = local_t2p_l10591_53012484de_32.get()
                                                        _roots.operands[-1].append(value_126)
                                                        if value_126 is None:
                                                            raise PortableFault(1, None)
                                                        value_127 = value_126.get()
                                                        _roots.operands[-1].append(value_127)
                                                        value_128 = (value_127._fields[1].get() if value_127._addressed & (1 << 1) else value_127._fields[1])
                                                        value_129 = value_125 + value_128
                                                        value_130 = value_129 + " needs its original source protocol"
                                                        value_131 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_107, value_108, value_109, value_110, value_113, value_116, value_119, value_122, value_130))
                                                        local_t2p_l10596_b35fc29b38_131 = _roots.bind(_Cell(value_131))
                                                    value_133 = _roots.keep(local_t2p_l10596_b35fc29b38_131)
                                                    value_134 = _roots.keep(value_133)
                                                value_135 = _roots.keep(value_105.capacity)
                                                try:
                                                    value_105.cells.append(_Cell(value_134))
                                                    value_136 = _roots.keep(len(value_105.cells))
                                                    value_105.capacity = value_135 if value_136 <= value_135 else max(value_136, max(1, value_135 * 2))
                                                    if value_105.capacity != value_135:
                                                        value_105.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_103()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_137 = local_t2p_l10590_c555331b3c_17
                                value_138 = value_137 + 1.0
                                local_t2p_l10590_c555331b3c_17 = value_138
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_139 = local_t2p_l10584_8a6b415635_1.get()
                _roots.operands[-1].append(value_139)
                if value_139.tag != 6:
                    raise PortableFault(1, None)
                value_140 = value_139._read(0)
                _roots.operands[-1].append(value_140)
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                value_142 = local_t2p_l10589_80aedbfe36_16.get()
                _roots.operands[-1].append(value_142)
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_141, value_143)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb(state, local_t2p_l10631_9d06452d95_0, local_t2p_l10632_78f884c8ed_1, local_t2p_l10633_65581539d8_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_94_1830f15fcb = True
    with state._heap.frame(state, (local_t2p_l10631_9d06452d95_0, local_t2p_l10632_78f884c8ed_1, local_t2p_l10633_65581539d8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10633_65581539d8_2.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("listener")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l10634_8630d4ae1c_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("removeListener")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l10631_9d06452d95_0.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l10634_8630d4ae1c_9.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_19)
                        if value_20:
                            value_22 = local_t2p_l10634_8630d4ae1c_9.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_21 = value_23
                        else:
                            value_24 = local_t2p_l10632_78f884c8ed_1.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _roots.operands[-1].append(value_25)
                            value_21 = value_25
                        value_26 = _Cell(value_21)
                        _roots.operands[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_13, value_16, value_26], 3))
                        local_t2p_l10635_99522c478d_27 = _roots.bind(_Cell(value_27))
                    value_29 = _roots.keep(local_t2p_l10635_99522c478d_27)
                    value_30 = _roots.keep(value_29)
                _roots.operands[0].append(value_30)
                return value_30
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1029ebfc4c = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1029ebfc4c(state, local_t2p_l10673_2b27fce0a8_0, local_t2p_l10674_b8d4d73ebb_1, local_t2p_l10675_a1181ece88_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1029ebfc4c"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1029ebfc4c, unit_978244ecfe9e, unit_f7fb2c430173
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1029ebfc4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_6 as unit_f7fb2c430173
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_1029ebfc4c = True
    with state._heap.frame(state, (local_t2p_l10673_2b27fce0a8_0, local_t2p_l10674_b8d4d73ebb_1, local_t2p_l10675_a1181ece88_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10673_2b27fce0a8_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10674_b8d4d73ebb_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10675_a1181ece88_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10675_a1181ece88_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(1.0)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_add_5029____a2674210b7(state, value_5, value_8, value_13, value_18, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_e66c8a8094 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_15_e66c8a8094(state, local_t2p_l10676_b28bedf111_0, local_t2p_l10677_6cd7a90458_1, local_t2p_l10678_33c2916a6f_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_15_e66c8a8094"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_e66c8a8094, unit_47baa0ffc110, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_e66c8a8094:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_0 as unit_47baa0ffc110
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_15_e66c8a8094 = True
    with state._heap.frame(state, (local_t2p_l10676_b28bedf111_0, local_t2p_l10677_6cd7a90458_1, local_t2p_l10678_33c2916a6f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10676_b28bedf111_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10677_6cd7a90458_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10678_33c2916a6f_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10678_33c2916a6f_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(1.0)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(False)
                _roots.operands[-1].append(value_19)
                value_20 = unit_47baa0ffc110.fn_t2p_rt_node24_events_ts_once_6859____b1ca32be6c(state, value_5, value_8, value_13, value_18, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value
