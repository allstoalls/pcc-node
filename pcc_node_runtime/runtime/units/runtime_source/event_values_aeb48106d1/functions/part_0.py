# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76 = False
def fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, local_t2p_l8745_cb9fec00b0_0) -> None:
    "Generated function: fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76"
    global _linked_fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76, unit_49f9072a3d15, unit_ea26b4595e7f
    if not _linked_fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_3 as unit_49f9072a3d15
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_4 as unit_ea26b4595e7f
        _linked_fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76 = True
    with state._heap.frame(state, (local_t2p_l8745_cb9fec00b0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8745_cb9fec00b0_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_isEvent_4587____8094834632(state, value_4)
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("Event")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_invalidThis_4428__7710f9a617(state, value_7)
                        _roots.operands[-1].append(value_8)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_missingType_5272__e5ec32a924 = False
def fn_t2p_rt_event_values_ts_missingType_5272__e5ec32a924(state):
    "Generated function: fn_t2p_rt_event_values_ts_missingType_5272__e5ec32a924"
    global _linked_fn_t2p_rt_event_values_ts_missingType_5272__e5ec32a924, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_event_values_ts_missingType_5272__e5ec32a924:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_event_values_ts_missingType_5272__e5ec32a924 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("ERR_MISSING_ARGS")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("The \"type\" argument must be specified")
                _roots.operands[-1].append(value_4)
                value_5 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_2, value_3, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_installInventory__6165930c3d = False
def fn_t2p_rt_event_values_ts_installInventory__6165930c3d(state, local_t2p_l8748_253cfdd8d5_0, local_t2p_l8749_e485fa4e72_1) -> None:
    "Generated function: fn_t2p_rt_event_values_ts_installInventory__6165930c3d"
    global _linked_fn_t2p_rt_event_values_ts_installInventory__6165930c3d, unit_0c013d66158f, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_installInventory__6165930c3d:
        from pcc_node_runtime.runtime.units.runtime_source import event_metadata_e15dc49819 as unit_0c013d66158f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_installInventory__6165930c3d = True
    with state._heap.frame(state, (local_t2p_l8748_253cfdd8d5_0, local_t2p_l8749_e485fa4e72_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8749_e485fa4e72_1.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_0c013d66158f.fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l8750_05a98f7005_5 = _roots.bind(_Cell(value_5))
            try:
                value_7 = local_t2p_l8748_253cfdd8d5_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                local_t2p_l8751_e0ae23d8f0_9 = _roots.bind(_Cell(value_9))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l8752_18c6dd821a_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    value_13 = _roots.keep(local_t2p_l8752_18c6dd821a_11)
                    value_14 = _roots.keep(value_13)
                local_t2p_l8753_5775f67800_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8754_987a6f7f3e_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l8754_987a6f7f3e_15
                            value_18 = local_t2p_l8750_05a98f7005_5.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l8750_05a98f7005_5.get()
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l8754_987a6f7f3e_15
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l8755_fed4b14062_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_32 = local_t2p_l8755_fed4b14062_30.get()
                                    _roots.operands[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _roots.operands[-1].append(value_33)
                                    value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                                    value_35 = value_34 < 0.0
                                    if value_35:
                                        value_37 = local_t2p_l8755_fed4b14062_30.get()
                                        _roots.operands[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _roots.operands[-1].append(value_38)
                                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                        value_40 = _Cell(value_39)
                                        _roots.operands[-1].append(value_40)
                                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_40)
                                        _roots.operands[-1].append(value_41)
                                        value_36 = value_41
                                    else:
                                        value_42 = state.global_t2p_rt_event_values_ts_symbolValues_2045_7111d644ce.get()
                                        _roots.operands[-1].append(value_42)
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _roots.operands[-1].append(value_43)
                                        value_44 = local_t2p_l8755_fed4b14062_30.get()
                                        _roots.operands[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        value_47 = _roots.keep(value_46)
                                        if math.isnan(value_47):
                                            value_47 = 0
                                        elif math.isinf(value_47):
                                            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                        else:
                                            value_47 = int(value_47)
                                        value_48 = int(value_47) & ((1 << 64) - 1)
                                        if value_48 < 0 or value_48 >= len(value_43.cells):
                                            raise PortableFault(1, None)
                                        value_49 = value_43.cells[value_48].get()
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                        _roots.operands[-1].append(value_50)
                                        value_36 = value_50
                                    local_t2p_l8756_21e839c747_50 = _roots.bind(_Cell(value_36))
                                try:
                                    value_52 = -(1.0)
                                    local_t2p_l8757_d61e198881_52 = value_52
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l8758_b11165f2d0_53 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_55 = local_t2p_l8758_b11165f2d0_53
                                                value_56 = local_t2p_l8751_e0ae23d8f0_9.get()
                                                if value_56 is None:
                                                    raise PortableFault(1, None)
                                                value_57 = value_56.get()
                                                value_58 = len(value_57.cells)
                                                value_59 = int(value_58) & ((1 << 64) - 1)
                                                value_60 = float(value_59)
                                                value_61 = value_55 < value_60
                                                value_62 = value_61
                                            finally:
                                                _roots.heap.poll()
                                            if not value_62:
                                                break
                                            try:
                                                def value_63():
                                                    nonlocal local_t2p_l8754_987a6f7f3e_15, local_t2p_l8757_d61e198881_52, local_t2p_l8758_b11165f2d0_53
                                                    with _roots.heap.statement_context:
                                                        value_64 = local_t2p_l8751_e0ae23d8f0_9.get()
                                                        _roots.operands[-1].append(value_64)
                                                        if value_64 is None:
                                                            raise PortableFault(1, None)
                                                        value_65 = value_64.get()
                                                        _roots.operands[-1].append(value_65)
                                                        value_66 = local_t2p_l8758_b11165f2d0_53
                                                        value_67 = _roots.keep(value_66)
                                                        if math.isnan(value_67):
                                                            value_67 = 0
                                                        elif math.isinf(value_67):
                                                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                                        else:
                                                            value_67 = int(value_67)
                                                        value_68 = int(value_67) & ((1 << 64) - 1)
                                                        if value_68 < 0 or value_68 >= len(value_65.cells):
                                                            raise PortableFault(1, None)
                                                        value_69 = value_65.cells[value_68].get()
                                                        _roots.operands[-1].append(value_69)
                                                        if value_69 is None:
                                                            raise PortableFault(1, None)
                                                        value_70 = value_69.get()
                                                        _roots.operands[-1].append(value_70)
                                                        value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                                        _roots.operands[-1].append(value_71)
                                                        value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                                        _roots.operands[-1].append(value_72)
                                                        value_73 = _Cell(value_72)
                                                        _roots.operands[-1].append(value_73)
                                                        value_74 = local_t2p_l8756_21e839c747_50.get()
                                                        _roots.operands[-1].append(value_74)
                                                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                                        _roots.operands[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _roots.operands[-1].append(value_76)
                                                        value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_73, value_76)
                                                        if value_77:
                                                            try:
                                                                value_78 = local_t2p_l8758_b11165f2d0_53
                                                                local_t2p_l8757_d61e198881_52 = value_78
                                                            finally:
                                                                _roots.heap.poll()
                                                        else:
                                                            pass
                                                value_63()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_79():
                                                    nonlocal local_t2p_l8754_987a6f7f3e_15, local_t2p_l8757_d61e198881_52, local_t2p_l8758_b11165f2d0_53
                                                    try:
                                                        value_80 = local_t2p_l8758_b11165f2d0_53
                                                        value_81 = value_80 + 1.0
                                                        local_t2p_l8758_b11165f2d0_53 = value_81
                                                    finally:
                                                        _roots.heap.poll()
                                                value_79()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_82 = local_t2p_l8756_21e839c747_50.get()
                                            _roots.operands[-1].append(value_82)
                                            value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                            _roots.operands[-1].append(value_83)
                                            value_84 = local_t2p_l8755_fed4b14062_30.get()
                                            _roots.operands[-1].append(value_84)
                                            if value_84 is None:
                                                raise PortableFault(1, None)
                                            value_85 = value_84.get()
                                            _roots.operands[-1].append(value_85)
                                            value_86 = (value_85._fields[7].get() if value_85._addressed & (1 << 7) else value_85._fields[7])
                                            _roots.operands[-1].append(value_86)
                                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                            _roots.operands[-1].append(value_87)
                                            value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_88)
                                            value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_89)
                                            value_90 = local_t2p_l8755_fed4b14062_30.get()
                                            _roots.operands[-1].append(value_90)
                                            if value_90 is None:
                                                raise PortableFault(1, None)
                                            value_91 = value_90.get()
                                            _roots.operands[-1].append(value_91)
                                            value_92 = (value_91._fields[5].get() if value_91._addressed & (1 << 5) else value_91._fields[5])
                                            value_93 = local_t2p_l8755_fed4b14062_30.get()
                                            _roots.operands[-1].append(value_93)
                                            if value_93 is None:
                                                raise PortableFault(1, None)
                                            value_94 = value_93.get()
                                            _roots.operands[-1].append(value_94)
                                            value_95 = (value_94._fields[4].get() if value_94._addressed & (1 << 4) else value_94._fields[4])
                                            value_96 = local_t2p_l8755_fed4b14062_30.get()
                                            _roots.operands[-1].append(value_96)
                                            if value_96 is None:
                                                raise PortableFault(1, None)
                                            value_97 = value_96.get()
                                            _roots.operands[-1].append(value_97)
                                            value_98 = (value_97._fields[2].get() if value_97._addressed & (1 << 2) else value_97._fields[2])
                                            value_99 = local_t2p_l8755_fed4b14062_30.get()
                                            _roots.operands[-1].append(value_99)
                                            if value_99 is None:
                                                raise PortableFault(1, None)
                                            value_100 = value_99.get()
                                            _roots.operands[-1].append(value_100)
                                            value_101 = (value_100._fields[3].get() if value_100._addressed & (1 << 3) else value_100._fields[3])
                                            value_102 = local_t2p_l8755_fed4b14062_30.get()
                                            _roots.operands[-1].append(value_102)
                                            if value_102 is None:
                                                raise PortableFault(1, None)
                                            value_103 = value_102.get()
                                            _roots.operands[-1].append(value_103)
                                            value_104 = (value_103._fields[6].get() if value_103._addressed & (1 << 6) else value_103._fields[6])
                                            if value_104:
                                                value_105 = ""
                                            else:
                                                value_106 = local_t2p_l8749_e485fa4e72_1.get()
                                                value_107 = value_106 + "."
                                                value_108 = local_t2p_l8755_fed4b14062_30.get()
                                                _roots.operands[-1].append(value_108)
                                                if value_108 is None:
                                                    raise PortableFault(1, None)
                                                value_109 = value_108.get()
                                                _roots.operands[-1].append(value_109)
                                                value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                                                value_111 = value_110 < 0.0
                                                if value_111:
                                                    value_113 = local_t2p_l8755_fed4b14062_30.get()
                                                    _roots.operands[-1].append(value_113)
                                                    if value_113 is None:
                                                        raise PortableFault(1, None)
                                                    value_114 = value_113.get()
                                                    _roots.operands[-1].append(value_114)
                                                    value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                                                    value_112 = value_115
                                                else:
                                                    value_116 = state.global_t2p_rt_event_values_ts_symbolDescription_50a08b2517.get()
                                                    _roots.operands[-1].append(value_116)
                                                    if value_116 is None:
                                                        raise PortableFault(1, None)
                                                    value_117 = value_116.get()
                                                    _roots.operands[-1].append(value_117)
                                                    value_118 = local_t2p_l8755_fed4b14062_30.get()
                                                    _roots.operands[-1].append(value_118)
                                                    if value_118 is None:
                                                        raise PortableFault(1, None)
                                                    value_119 = value_118.get()
                                                    _roots.operands[-1].append(value_119)
                                                    value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                                                    value_121 = _roots.keep(value_120)
                                                    if math.isnan(value_121):
                                                        value_121 = 0
                                                    elif math.isinf(value_121):
                                                        value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                                                    else:
                                                        value_121 = int(value_121)
                                                    value_122 = int(value_121) & ((1 << 64) - 1)
                                                    if value_122 < 0 or value_122 >= len(value_117.cells):
                                                        raise PortableFault(1, None)
                                                    value_123 = value_117.cells[value_122].get()
                                                    _roots.operands[-1].append(value_123)
                                                    if value_123 is None:
                                                        raise PortableFault(1, None)
                                                    value_124 = value_123.get()
                                                    _roots.operands[-1].append(value_124)
                                                    value_125 = (value_124._fields[1].get() if value_124._addressed & (1 << 1) else value_124._fields[1])
                                                    value_126 = "[" + value_125
                                                    value_127 = value_126 + "]"
                                                    value_112 = value_127
                                                value_128 = value_107 + value_112
                                                value_105 = value_128
                                            value_129 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_83, value_87, value_88, value_89, value_92, value_98, value_95, value_101, value_105))
                                            local_t2p_l8759_2722f4b8c3_129 = _roots.bind(_Cell(value_129))
                                        value_131 = _roots.keep(local_t2p_l8759_2722f4b8c3_129)
                                        value_132 = _roots.keep(value_131)
                                    local_t2p_l8760_ca7b1a03dc_132 = _roots.bind(_Cell(value_132))
                                with _roots.heap.statement_context:
                                    value_134 = local_t2p_l8757_d61e198881_52
                                    value_135 = value_134 >= 0.0
                                    if value_135:
                                        def value_136():
                                            nonlocal local_t2p_l8754_987a6f7f3e_15, local_t2p_l8757_d61e198881_52
                                            try:
                                                value_137 = local_t2p_l8751_e0ae23d8f0_9.get()
                                                if value_137 is None:
                                                    raise PortableFault(1, None)
                                                value_138 = value_137.get()
                                                value_139 = local_t2p_l8757_d61e198881_52
                                                value_140 = value_139
                                                if math.isnan(value_140):
                                                    value_140 = 0
                                                elif math.isinf(value_140):
                                                    value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                                                else:
                                                    value_140 = int(value_140)
                                                value_141 = int(value_140) & ((1 << 64) - 1)
                                                if value_141 < 0 or value_141 >= len(value_138.cells):
                                                    raise PortableFault(1, None)
                                                value_142 = value_138.cells[value_141].get()
                                                local_t2p_l8760_ca7b1a03dc_132.value = value_142
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_143 = local_t2p_l8760_ca7b1a03dc_132.get()
                                                _roots.operands[-1].append(value_143)
                                                if value_143 is None:
                                                    raise PortableFault(1, None)
                                                value_144 = value_143.get()
                                                _roots.operands[-1].append(value_144)
                                                value_145 = (value_144._fields[4].get() if value_144._addressed & (1 << 4) else value_144._fields[4])
                                                value_146 = local_t2p_l8755_fed4b14062_30.get()
                                                _roots.operands[-1].append(value_146)
                                                if value_146 is None:
                                                    raise PortableFault(1, None)
                                                value_147 = value_146.get()
                                                _roots.operands[-1].append(value_147)
                                                value_148 = (value_147._fields[5].get() if value_147._addressed & (1 << 5) else value_147._fields[5])
                                                value_149 = value_145 != value_148
                                                if value_149:
                                                    with _roots.heap.statement_context:
                                                        value_150 = _Cell("t2p: Event native descriptor kind changed")
                                                        _roots.operands[-1].append(value_150)
                                                        value_151 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_150)
                                                        _roots.operands[-1].append(value_151)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            try:
                                                value_152 = None
                                                try:
                                                    value_154 = local_t2p_l8760_ca7b1a03dc_132.get()
                                                    if value_154 is None:
                                                        raise PortableFault(1, None)
                                                    value_155 = value_154.get()
                                                    value_153 = value_155
                                                except PortableFault as value_156:
                                                    value_152 = value_156
                                                    value_153 = None
                                                value_157 = local_t2p_l8755_fed4b14062_30.get()
                                                if value_157 is None:
                                                    raise PortableFault(1, None)
                                                value_158 = value_157.get()
                                                value_159 = (value_158._fields[4].get() if value_158._addressed & (1 << 4) else value_158._fields[4])
                                                if value_152 is not None:
                                                    raise value_152
                                                value_153._cell(6).value = value_159
                                            finally:
                                                _roots.heap.poll()
                                            try:
                                                value_160 = None
                                                try:
                                                    value_162 = local_t2p_l8760_ca7b1a03dc_132.get()
                                                    if value_162 is None:
                                                        raise PortableFault(1, None)
                                                    value_163 = value_162.get()
                                                    value_161 = value_163
                                                except PortableFault as value_164:
                                                    value_160 = value_164
                                                    value_161 = None
                                                value_165 = local_t2p_l8755_fed4b14062_30.get()
                                                if value_165 is None:
                                                    raise PortableFault(1, None)
                                                value_166 = value_165.get()
                                                value_167 = (value_166._fields[2].get() if value_166._addressed & (1 << 2) else value_166._fields[2])
                                                if value_160 is not None:
                                                    raise value_160
                                                value_161._cell(5).value = value_167
                                            finally:
                                                _roots.heap.poll()
                                            try:
                                                value_168 = None
                                                try:
                                                    value_170 = local_t2p_l8760_ca7b1a03dc_132.get()
                                                    if value_170 is None:
                                                        raise PortableFault(1, None)
                                                    value_171 = value_170.get()
                                                    value_169 = value_171
                                                except PortableFault as value_172:
                                                    value_168 = value_172
                                                    value_169 = None
                                                value_173 = local_t2p_l8755_fed4b14062_30.get()
                                                if value_173 is None:
                                                    raise PortableFault(1, None)
                                                value_174 = value_173.get()
                                                value_175 = (value_174._fields[3].get() if value_174._addressed & (1 << 3) else value_174._fields[3])
                                                if value_168 is not None:
                                                    raise value_168
                                                value_169._cell(7).value = value_175
                                            finally:
                                                _roots.heap.poll()
                                        value_136()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_176 = local_t2p_l8753_5775f67800_14.get()
                                    _roots.operands[-1].append(value_176)
                                    if value_176 is None:
                                        raise PortableFault(1, None)
                                    value_177 = value_176.get()
                                    _roots.operands[-1].append(value_177)
                                    value_178 = local_t2p_l8760_ca7b1a03dc_132.get()
                                    _roots.operands[-1].append(value_178)
                                    value_179 = _roots.keep(value_177.capacity)
                                    try:
                                        value_177.cells.append(_Cell(value_178))
                                        value_180 = _roots.keep(len(value_177.cells))
                                        value_177.capacity = value_179 if value_180 <= value_179 else max(value_180, max(1, value_179 * 2))
                                        if value_177.capacity != value_179:
                                            value_177.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_181 = local_t2p_l8754_987a6f7f3e_15
                                value_182 = value_181 + 1.0
                                local_t2p_l8754_987a6f7f3e_15 = value_182
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_183 = local_t2p_l8748_253cfdd8d5_0.get()
                _roots.operands[-1].append(value_183)
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                value_185 = local_t2p_l8753_5775f67800_14.get()
                _roots.operands[-1].append(value_185)
                value_186 = _Cell(value_185)
                _roots.operands[-1].append(value_186)
                value_187 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_184, value_186)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381(state, local_t2p_l8855_b960797f1f_0, local_t2p_l8856_9e0c5c2e63_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381, unit_6a3c49a34b26
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_147_c9d3e4f381 = True
    with state._heap.frame(state, (local_t2p_l8855_b960797f1f_0, local_t2p_l8856_9e0c5c2e63_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8855_b960797f1f_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l8856_9e0c5c2e63_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_eventConstruct_85_9106fe68b7(state, value_5, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8(state, local_t2p_l8869_0e78526888_0, local_t2p_l8870_5c32695e91_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8, unit_85937ab24578, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_162_c0cc6a2ae8 = True
    with state._heap.frame(state, (local_t2p_l8869_0e78526888_0, local_t2p_l8870_5c32695e91_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8869_0e78526888_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8869_0e78526888_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("cancelable")
                _roots.operands[-1].append(value_10)
                value_11 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[9].get() if value_14._addressed & (1 << 9) else value_14._fields[9])
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c(state, local_t2p_l8877_1f2e182d56_0, local_t2p_l8878_badc95354f_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c, unit_85937ab24578, unit_c5fed1039dd5, unit_f16e77630568
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_node_runtime.runtime.units.runtime_source import event_values_aeb48106d1 as unit_f16e77630568
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_169_0168d7526c = True
    with state._heap.frame(state, (local_t2p_l8877_1f2e182d56_0, local_t2p_l8878_badc95354f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8877_1f2e182d56_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                value_6 = value_5
                if value_5:
                    value_7 = state.global_t2p_rt_event_values_ts_views_1988____b23d2a1022.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = local_t2p_l8877_1f2e182d56_0.get()
                    _roots.operands[-1].append(value_8)
                    if value_8.tag != 6:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _roots.operands[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_6 = value_10
                value_11 = value_6
                if value_6:
                    value_12 = local_t2p_l8877_1f2e182d56_0.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = _Cell("")
                    _roots.operands[-1].append(value_15)
                    value_16 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_14, value_15)
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                    value_11 = value_18
                value_19 = _Cell(value_11)
                _roots.operands[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960(state, local_t2p_l8883_74a1e500bb_0, local_t2p_l8884_b8af41915b_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960, unit_85937ab24578, unit_8bbb157562b1, unit_978244ecfe9e, unit_9f1977b686e8
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_8 as unit_9f1977b686e8
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_175_c7fbb70960 = True
    with state._heap.frame(state, (local_t2p_l8883_74a1e500bb_0, local_t2p_l8884_b8af41915b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8883_74a1e500bb_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8884_b8af41915b_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(0.0)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_11)
                value_13 = _roots.keep(not (value_12))
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l8883_74a1e500bb_0.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("cancelable")
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_16, value_17)
                        _roots.operands[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_9f1977b686e8.fn_t2p_rt_node_events_ts_jsNodeEventPrevent_9e81df53d8(state, value_21)
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60(state, local_t2p_l8885_6e8aada529_0, local_t2p_l8886_59e1544c9d_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60, unit_85937ab24578, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_178_4fe9eaaa60 = True
    with state._heap.frame(state, (local_t2p_l8885_6e8aada529_0, local_t2p_l8886_59e1544c9d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8885_6e8aada529_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8885_6e8aada529_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("propagationStopped")
                _roots.operands[-1].append(value_10)
                value_11 = unit_85937ab24578.fn_t2p_rt_event_values_ts_view_3793____20722783d2(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[8].get() if value_14._addressed & (1 << 8) else value_14._fields[8])
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887(state, local_t2p_l8891_130fcde5c5_0, local_t2p_l8892_fa05dc91c4_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887, unit_2f696e277df8, unit_8bbb157562b1, unit_f644a50f4ecd
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_2 as unit_2f696e277df8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_d as unit_f644a50f4ecd
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_184_e41e4ff887 = True
    with state._heap.frame(state, (local_t2p_l8891_130fcde5c5_0, local_t2p_l8892_fa05dc91c4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8891_130fcde5c5_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_event_values_ts_eventBrand_4780___5c4f649e76(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l8891_130fcde5c5_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("propagationStopped")
                _roots.operands[-1].append(value_10)
                value_11 = unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_viewWrite_4108____1eec512091(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_2f696e277df8.fn_t2p_rt_node_events_ts_jsNodeEventStop_73_5bb2fe2f50(state, value_14)
            with _roots.heap.statement_context:
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_messageConstructo_33801cb29c = False
def fn_t2p_rt_event_values_ts_messageConstructo_33801cb29c(state):
    "Generated function: fn_t2p_rt_event_values_ts_messageConstructo_33801cb29c"
    global _linked_fn_t2p_rt_event_values_ts_messageConstructo_33801cb29c, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_event_values_ts_messageConstructo_33801cb29c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_event_values_ts_messageConstructo_33801cb29c = True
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
