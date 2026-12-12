# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, local_t2p_l14586_8a83887d1f_0) -> str:
    "Generated function: fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb"
    with state._heap.frame(state, (local_t2p_l14586_8a83887d1f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14586_8a83887d1f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("path")
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55(state, value_4, value_5)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55 = False
def fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55(state, local_t2p_l14587_9d42c9a529_0, local_t2p_l14588_f5a353062d_1) -> str:
    "Generated function: fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55"
    global _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55, unit_73e301235121, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55 = True
    with state._heap.frame(state, (local_t2p_l14587_9d42c9a529_0, local_t2p_l14588_f5a353062d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14587_9d42c9a529_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 4
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l14587_9d42c9a529_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                        value_8 = value_7 == 6
                        if value_8:
                            with _roots.heap.statement_context:
                                value_9 = _Cell("t2p: Node filesystem Buffer/URL/object path protocol is not admitted")
                                _roots.operands[-1].append(value_9)
                                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                                _roots.operands[-1].append(value_10)
                            try:
                                return ""
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l14588_f5a353062d_1.get()
                        value_15 = "The \"" + value_14
                        value_16 = value_15 + "\" argument must be of type string or an instance of Buffer or URL. Received "
                        value_17 = local_t2p_l14587_9d42c9a529_0.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_19)
                        value_21 = value_16 + value_20
                        value_22 = value_21 + ""
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_12, value_13, value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_25)
                        _roots.operands[-1].append(value_26)
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l14587_9d42c9a529_0.get()
                        if value_27.tag != 4:
                            raise PortableFault(1, None)
                        value_28 = value_27._read(0)
                        value_29 = value_28.encode('utf-16-le')
                        def value_30(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_31 = value_30(value_29)
                        local_t2p_l14589_1a1a6ea92b_31 = _roots.bind(_Cell(value_31))
                    finally:
                        _roots.heap.poll()
                    value_33 = _roots.keep(local_t2p_l14589_1a1a6ea92b_31)
                    value_34 = _roots.keep(value_33)
                local_t2p_l14590_1d679af28e_34 = _roots.bind(_Cell(value_34))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14591_d466523598_35 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_37 = local_t2p_l14591_d466523598_35
                            value_38 = local_t2p_l14590_1d679af28e_34.get()
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = len(value_39.cells)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            value_42 = float(value_41)
                            value_43 = value_37 < value_42
                            value_44 = value_43
                        finally:
                            _roots.heap.poll()
                        if not value_44:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_45 = local_t2p_l14590_1d679af28e_34.get()
                                _roots.operands[-1].append(value_45)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _roots.operands[-1].append(value_46)
                                value_47 = local_t2p_l14591_d466523598_35
                                value_48 = _roots.keep(value_47)
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                if value_49 < 0 or value_49 >= len(value_46.cells):
                                    raise PortableFault(1, None)
                                value_50 = value_46.cells[value_49].get()
                                value_51 = value_50 == 0.0
                                if value_51:
                                    with _roots.heap.statement_context:
                                        value_52 = _Cell("t2p: Node filesystem null-byte path diagnostic requires source inspect")
                                        _roots.operands[-1].append(value_52)
                                        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_52)
                                        _roots.operands[-1].append(value_53)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_54 = local_t2p_l14591_d466523598_35
                                value_55 = value_54 + 1.0
                                local_t2p_l14591_d466523598_35 = value_55
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_56 = local_t2p_l14587_9d42c9a529_0.get()
                if value_56.tag != 4:
                    raise PortableFault(1, None)
                value_57 = value_56._read(0)
                return value_57
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7 = False
def fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7(state, local_t2p_l14592_539387f5b4_0, local_t2p_l14593_84cb795950_1, local_t2p_l14594_4cc8c807e1_2, local_t2p_l14595_e032393b30_3):
    "Generated function: fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7"
    global _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7, unit_bfd4cc96ab69
    if not _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_metadata_6bc1da8b8e as unit_bfd4cc96ab69
        _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7 = True
    with state._heap.frame(state, (local_t2p_l14592_539387f5b4_0, local_t2p_l14593_84cb795950_1, local_t2p_l14594_4cc8c807e1_2, local_t2p_l14595_e032393b30_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = state.global_t2p_rt_node_filesystem_metadata_ts_nodeF_3cb28326d4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14592_539387f5b4_0.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l14593_84cb795950_1.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l14594_4cc8c807e1_2.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l14595_e032393b30_3.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, value_6, value_8, value_10, value_12, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1 = False
def fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, local_t2p_l14596_60a8dc71dc_0, local_t2p_l14597_0dbe8df7f1_1, local_t2p_l14598_13f7f9c47d_2, local_t2p_l14599_c18769bc01_3, local_t2p_l14600_a6ebf734d2_4):
    "Generated function: fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1"
    global _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1 = True
    with state._heap.frame(state, (local_t2p_l14596_60a8dc71dc_0, local_t2p_l14597_0dbe8df7f1_1, local_t2p_l14598_13f7f9c47d_2, local_t2p_l14599_c18769bc01_3, local_t2p_l14600_a6ebf734d2_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14601_e8fdd16721_5 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l14601_e8fdd16721_5
                            value_8 = local_t2p_l14596_60a8dc71dc_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l14596_60a8dc71dc_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = local_t2p_l14601_e8fdd16721_5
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
                                    local_t2p_l14602_07d10edb61_20 = _roots.bind(_Cell(value_20))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_22 = local_t2p_l14602_07d10edb61_20.get()
                                    _roots.operands[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _roots.operands[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    value_25 = local_t2p_l14597_0dbe8df7f1_1.get()
                                    value_26 = value_24 != value_25
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l14601_e8fdd16721_5
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_27()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_28 = local_t2p_l14602_07d10edb61_20.get()
                                    _roots.operands[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _roots.operands[-1].append(value_29)
                                    value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                    value_31 = "" + value_30
                                    value_32 = value_31 + ": "
                                    value_33 = local_t2p_l14602_07d10edb61_20.get()
                                    _roots.operands[-1].append(value_33)
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    _roots.operands[-1].append(value_34)
                                    value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                                    value_36 = value_32 + value_35
                                    value_37 = value_36 + ", "
                                    value_38 = local_t2p_l14599_c18769bc01_3.get()
                                    value_39 = value_37 + value_38
                                    value_40 = value_39 + ""
                                    value_41 = local_t2p_l14600_a6ebf734d2_4.get()
                                    if value_41:
                                        value_43 = local_t2p_l14598_13f7f9c47d_2.get()
                                        value_44 = " '" + value_43
                                        value_45 = value_44 + "'"
                                        value_42 = value_45
                                    else:
                                        value_42 = ""
                                    value_46 = value_40 + value_42
                                    local_t2p_l14603_5f85176e03_46 = value_46
                                with _roots.heap.statement_context:
                                    value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = local_t2p_l14603_5f85176e03_46
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_49, value_51)
                                    _roots.operands[-1].append(value_52)
                                    local_t2p_l14604_4df3b5bd95_52 = _roots.bind(_Cell(value_52))
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l14604_4df3b5bd95_52.get()
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _storage._read_tag_37f69ecb266d05(value_54, _roots.operands[-1])
                                    value_56 = value_55 != 6
                                    if value_56:
                                        def value_57():
                                            nonlocal local_t2p_l14601_e8fdd16721_5, local_t2p_l14603_5f85176e03_46
                                            with _roots.heap.statement_context:
                                                value_58 = _Cell("t2p: filesystem Error storage unavailable")
                                                _roots.operands[-1].append(value_58)
                                                value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_58)
                                                _roots.operands[-1].append(value_59)
                                                raise _Return(value_59)
                                        value_57()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l14604_4df3b5bd95_52.get()
                                    _roots.operands[-1].append(value_60)
                                    if value_60.tag != 6:
                                        raise PortableFault(1, None)
                                    value_61 = value_60._read(0)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell("errno")
                                    _roots.operands[-1].append(value_63)
                                    value_64 = local_t2p_l14602_07d10edb61_20.get()
                                    _roots.operands[-1].append(value_64)
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                    value_67 = _Cell(value_66)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_67)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _Cell(True)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell(True)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell(True)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_62, value_63, value_69, value_70, value_71, value_72)
                                with _roots.heap.statement_context:
                                    value_74 = local_t2p_l14604_4df3b5bd95_52.get()
                                    _roots.operands[-1].append(value_74)
                                    if value_74.tag != 6:
                                        raise PortableFault(1, None)
                                    value_75 = value_74._read(0)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _Cell("code")
                                    _roots.operands[-1].append(value_77)
                                    value_78 = local_t2p_l14602_07d10edb61_20.get()
                                    _roots.operands[-1].append(value_78)
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    _roots.operands[-1].append(value_79)
                                    value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                                    value_81 = _Cell(value_80)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_81)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = _Cell(True)
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell(True)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _Cell(True)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_76, value_77, value_83, value_84, value_85, value_86)
                                with _roots.heap.statement_context:
                                    value_88 = local_t2p_l14604_4df3b5bd95_52.get()
                                    _roots.operands[-1].append(value_88)
                                    if value_88.tag != 6:
                                        raise PortableFault(1, None)
                                    value_89 = value_88._read(0)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = _Cell("syscall")
                                    _roots.operands[-1].append(value_91)
                                    value_92 = local_t2p_l14599_c18769bc01_3.get()
                                    value_93 = _Cell(value_92)
                                    _roots.operands[-1].append(value_93)
                                    value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_93)
                                    _roots.operands[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _roots.operands[-1].append(value_95)
                                    value_96 = _Cell(True)
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _Cell(True)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _Cell(True)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_90, value_91, value_95, value_96, value_97, value_98)
                                with _roots.heap.statement_context:
                                    value_100 = local_t2p_l14600_a6ebf734d2_4.get()
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l14601_e8fdd16721_5, local_t2p_l14603_5f85176e03_46
                                            with _roots.heap.statement_context:
                                                value_102 = local_t2p_l14604_4df3b5bd95_52.get()
                                                _roots.operands[-1].append(value_102)
                                                if value_102.tag != 6:
                                                    raise PortableFault(1, None)
                                                value_103 = value_102._read(0)
                                                _roots.operands[-1].append(value_103)
                                                value_104 = _Cell(value_103)
                                                _roots.operands[-1].append(value_104)
                                                value_105 = _Cell("path")
                                                _roots.operands[-1].append(value_105)
                                                value_106 = local_t2p_l14598_13f7f9c47d_2.get()
                                                value_107 = _Cell(value_106)
                                                _roots.operands[-1].append(value_107)
                                                value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_107)
                                                _roots.operands[-1].append(value_108)
                                                value_109 = _Cell(value_108)
                                                _roots.operands[-1].append(value_109)
                                                value_110 = _Cell(True)
                                                _roots.operands[-1].append(value_110)
                                                value_111 = _Cell(True)
                                                _roots.operands[-1].append(value_111)
                                                value_112 = _Cell(True)
                                                _roots.operands[-1].append(value_112)
                                                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_104, value_105, value_109, value_110, value_111, value_112)
                                        value_101()
                                    else:
                                        pass
                                try:
                                    value_114 = local_t2p_l14604_4df3b5bd95_52.get()
                                    value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                                    _roots.operands[0].append(value_115)
                                    return value_115
                                finally:
                                    _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_116 = local_t2p_l14601_e8fdd16721_5
                                value_117 = value_116 + 1.0
                                local_t2p_l14601_e8fdd16721_5 = value_117
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_118 = _Cell("t2p: filesystem error classification is outside the selected Node provider")
                _roots.operands[-1].append(value_118)
                value_119 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_118)
                _roots.operands[-1].append(value_119)
                _roots.operands[0].append(value_119)
                return value_119
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3 = False
def fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3(state) -> None:
    "Generated function: fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3"
    global _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3, unit_6b7758a62fb4, unit_6f99ff2b8ed8, unit_73e301235121, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_node_runtime.runtime.units.runtime_source import node_session_f4c2cc06d6 as unit_6f99ff2b8ed8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                value_2 = value_1 != "macos"
                if value_2:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("t2p: Node filesystem error provider is not qualified on this platform")
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                        _roots.operands[-1].append(value_4)
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_8ea1fd2fd3(state)
            with _roots.heap.statement_context:
                value_6 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4(state)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_common_ts_nodeFil_b48f3fa3fa(state, local_t2p_l14605_506d7a7327_0) -> bool:
    "Generated function: fn_t2p_rt_node_filesystem_common_ts_nodeFil_b48f3fa3fa"
    with state._heap.frame(state, (local_t2p_l14605_506d7a7327_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14605_506d7a7327_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l14606_ac058e0167_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l14606_ac058e0167_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l14607_5c802b546f_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14608_270f0545ee_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l14608_270f0545ee_9
                            value_12 = value_11 + 4.0
                            value_13 = local_t2p_l14607_5c802b546f_8.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            _roots.heap.poll()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l14607_5c802b546f_8.get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l14608_270f0545ee_9
                                value_23 = _roots.keep(value_22)
                                if math.isnan(value_23):
                                    value_23 = 0
                                elif math.isinf(value_23):
                                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                else:
                                    value_23 = int(value_23)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                if value_24 < 0 or value_24 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_25 = value_21.cells[value_24].get()
                                value_26 = value_25 == 46.0
                                value_27 = value_26
                                if value_26:
                                    value_28 = local_t2p_l14607_5c802b546f_8.get()
                                    _roots.operands[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _roots.operands[-1].append(value_29)
                                    value_30 = local_t2p_l14608_270f0545ee_9
                                    value_31 = value_30 + 1.0
                                    value_32 = _roots.keep(value_31)
                                    if math.isnan(value_32):
                                        value_32 = 0
                                    elif math.isinf(value_32):
                                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                    else:
                                        value_32 = int(value_32)
                                    value_33 = int(value_32) & ((1 << 64) - 1)
                                    if value_33 < 0 or value_33 >= len(value_29.cells):
                                        raise PortableFault(1, None)
                                    value_34 = value_29.cells[value_33].get()
                                    value_35 = value_34 == 97.0
                                    value_36 = value_35
                                    if not value_35:
                                        value_37 = local_t2p_l14607_5c802b546f_8.get()
                                        _roots.operands[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _roots.operands[-1].append(value_38)
                                        value_39 = local_t2p_l14608_270f0545ee_9
                                        value_40 = value_39 + 1.0
                                        value_41 = _roots.keep(value_40)
                                        if math.isnan(value_41):
                                            value_41 = 0
                                        elif math.isinf(value_41):
                                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                        else:
                                            value_41 = int(value_41)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        if value_42 < 0 or value_42 >= len(value_38.cells):
                                            raise PortableFault(1, None)
                                        value_43 = value_38.cells[value_42].get()
                                        value_44 = value_43 == 65.0
                                        value_36 = value_44
                                    value_27 = value_36
                                value_45 = value_27
                                if value_27:
                                    value_46 = local_t2p_l14607_5c802b546f_8.get()
                                    _roots.operands[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = local_t2p_l14608_270f0545ee_9
                                    value_49 = value_48 + 2.0
                                    value_50 = _roots.keep(value_49)
                                    if math.isnan(value_50):
                                        value_50 = 0
                                    elif math.isinf(value_50):
                                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                    else:
                                        value_50 = int(value_50)
                                    value_51 = int(value_50) & ((1 << 64) - 1)
                                    if value_51 < 0 or value_51 >= len(value_47.cells):
                                        raise PortableFault(1, None)
                                    value_52 = value_47.cells[value_51].get()
                                    value_53 = value_52 == 115.0
                                    value_54 = value_53
                                    if not value_53:
                                        value_55 = local_t2p_l14607_5c802b546f_8.get()
                                        _roots.operands[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _roots.operands[-1].append(value_56)
                                        value_57 = local_t2p_l14608_270f0545ee_9
                                        value_58 = value_57 + 2.0
                                        value_59 = _roots.keep(value_58)
                                        if math.isnan(value_59):
                                            value_59 = 0
                                        elif math.isinf(value_59):
                                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                        else:
                                            value_59 = int(value_59)
                                        value_60 = int(value_59) & ((1 << 64) - 1)
                                        if value_60 < 0 or value_60 >= len(value_56.cells):
                                            raise PortableFault(1, None)
                                        value_61 = value_56.cells[value_60].get()
                                        value_62 = value_61 == 83.0
                                        value_54 = value_62
                                    value_45 = value_54
                                value_63 = value_45
                                if value_45:
                                    value_64 = local_t2p_l14607_5c802b546f_8.get()
                                    _roots.operands[-1].append(value_64)
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = local_t2p_l14608_270f0545ee_9
                                    value_67 = value_66 + 3.0
                                    value_68 = _roots.keep(value_67)
                                    if math.isnan(value_68):
                                        value_68 = 0
                                    elif math.isinf(value_68):
                                        value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                    else:
                                        value_68 = int(value_68)
                                    value_69 = int(value_68) & ((1 << 64) - 1)
                                    if value_69 < 0 or value_69 >= len(value_65.cells):
                                        raise PortableFault(1, None)
                                    value_70 = value_65.cells[value_69].get()
                                    value_71 = value_70 == 97.0
                                    value_72 = value_71
                                    if not value_71:
                                        value_73 = local_t2p_l14607_5c802b546f_8.get()
                                        _roots.operands[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _roots.operands[-1].append(value_74)
                                        value_75 = local_t2p_l14608_270f0545ee_9
                                        value_76 = value_75 + 3.0
                                        value_77 = _roots.keep(value_76)
                                        if math.isnan(value_77):
                                            value_77 = 0
                                        elif math.isinf(value_77):
                                            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                        else:
                                            value_77 = int(value_77)
                                        value_78 = int(value_77) & ((1 << 64) - 1)
                                        if value_78 < 0 or value_78 >= len(value_74.cells):
                                            raise PortableFault(1, None)
                                        value_79 = value_74.cells[value_78].get()
                                        value_80 = value_79 == 65.0
                                        value_72 = value_80
                                    value_63 = value_72
                                value_81 = value_63
                                if value_63:
                                    value_82 = local_t2p_l14607_5c802b546f_8.get()
                                    _roots.operands[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _roots.operands[-1].append(value_83)
                                    value_84 = local_t2p_l14608_270f0545ee_9
                                    value_85 = value_84 + 4.0
                                    value_86 = _roots.keep(value_85)
                                    if math.isnan(value_86):
                                        value_86 = 0
                                    elif math.isinf(value_86):
                                        value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                    else:
                                        value_86 = int(value_86)
                                    value_87 = int(value_86) & ((1 << 64) - 1)
                                    if value_87 < 0 or value_87 >= len(value_83.cells):
                                        raise PortableFault(1, None)
                                    value_88 = value_83.cells[value_87].get()
                                    value_89 = value_88 == 114.0
                                    value_90 = value_89
                                    if not value_89:
                                        value_91 = local_t2p_l14607_5c802b546f_8.get()
                                        _roots.operands[-1].append(value_91)
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        _roots.operands[-1].append(value_92)
                                        value_93 = local_t2p_l14608_270f0545ee_9
                                        value_94 = value_93 + 4.0
                                        value_95 = _roots.keep(value_94)
                                        if math.isnan(value_95):
                                            value_95 = 0
                                        elif math.isinf(value_95):
                                            value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                        else:
                                            value_95 = int(value_95)
                                        value_96 = int(value_95) & ((1 << 64) - 1)
                                        if value_96 < 0 or value_96 >= len(value_92.cells):
                                            raise PortableFault(1, None)
                                        value_97 = value_92.cells[value_96].get()
                                        value_98 = value_97 == 82.0
                                        value_90 = value_98
                                    value_81 = value_90
                                if value_81:
                                    try:
                                        return True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_99 = local_t2p_l14608_270f0545ee_9
                                value_100 = value_99 + 1.0
                                local_t2p_l14608_270f0545ee_9 = value_100
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
