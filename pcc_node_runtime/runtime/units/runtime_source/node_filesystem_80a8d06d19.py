# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_7014903eeb = False
def fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_7014903eeb(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_7014903eeb"
    global _linked_fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_7014903eeb, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b64de4abed1, unit_978244ecfe9e, unit_afafec92a2a5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_7014903eeb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_constants_metadata_4276c3269e as unit_7b64de4abed1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_7014903eeb = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_3318eb991c(state)
                value_2 = value_1 != "macos"
                if value_2:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("t2p: filesystem constants require their qualified executing-platform profile")
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                        _roots.operands[-1].append(value_4)
                        _roots.operands[0].append(value_4)
                        return value_4
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = state.global_t2p_rt_node_filesystem_ts_constantsValue_4acc7991dc.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 != 0
                if value_7:
                    try:
                        value_8 = state.global_t2p_rt_node_filesystem_ts_constantsValue_4acc7991dc.get()
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[0].append(value_9)
                        return value_9
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_11, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l14955_5ab7be2417_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14956_c3e76277a6_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l14956_c3e76277a6_15
                            value_18 = state.global_t2p_rt_node_fs_constants_metadata_ts_nod_3330971c94.get()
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
                                    value_25 = state.global_t2p_rt_node_fs_constants_metadata_ts_nod_3330971c94.get()
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l14956_c3e76277a6_15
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
                                    local_t2p_l14957_94b61c9106_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_32 = local_t2p_l14955_5ab7be2417_14.get()
                                    _roots.operands[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _roots.operands[-1].append(value_33)
                                    value_34 = local_t2p_l14957_94b61c9106_30.get()
                                    _roots.operands[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = local_t2p_l14957_94b61c9106_30.get()
                                    _roots.operands[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _roots.operands[-1].append(value_39)
                                    value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                    value_41 = _Cell(value_40)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_41)
                                    _roots.operands[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _roots.operands[-1].append(value_43)
                                    value_44 = local_t2p_l14957_94b61c9106_30.get()
                                    _roots.operands[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _roots.operands[-1].append(value_45)
                                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                                    value_47 = _Cell(value_46)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = local_t2p_l14957_94b61c9106_30.get()
                                    _roots.operands[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = local_t2p_l14957_94b61c9106_30.get()
                                    _roots.operands[-1].append(value_52)
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    _roots.operands[-1].append(value_53)
                                    value_54 = (value_53._fields[4].get() if value_53._addressed & (1 << 4) else value_53._fields[4])
                                    value_55 = _Cell(value_54)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_33, value_37, value_43, value_47, value_51, value_55)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_57 = local_t2p_l14956_c3e76277a6_15
                                value_58 = value_57 + 1.0
                                local_t2p_l14956_c3e76277a6_15 = value_58
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_59 = None
                try:
                    value_61 = local_t2p_l14955_5ab7be2417_14.get()
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                value_64 = state.global_t2p_rt_node_fs_constants_metadata_ts_nod_d7226cfacb.get()
                if value_59 is not None:
                    raise value_59
                value_60._cell(8).value = value_64
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_65 = local_t2p_l14955_5ab7be2417_14.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_66)
                _roots.operands[-1].append(value_67)
                state.global_t2p_rt_node_filesystem_ts_constantsValue_4acc7991dc.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_filesystem_ts_constantsValue_4acc7991dc.value, value_67)
            try:
                value_68 = state.global_t2p_rt_node_filesystem_ts_constantsValue_4acc7991dc.get()
                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                _roots.operands[0].append(value_69)
                return value_69
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_accessMode_226_058806c2c7 = False
def fn_t2p_rt_node_filesystem_ts_accessMode_226_058806c2c7(state, local_t2p_l14958_7eeeec261c_0) -> float:
    "Generated function: fn_t2p_rt_node_filesystem_ts_accessMode_226_058806c2c7"
    global _linked_fn_t2p_rt_node_filesystem_ts_accessMode_226_058806c2c7, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_filesystem_ts_accessMode_226_058806c2c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_filesystem_ts_accessMode_226_058806c2c7 = True
    with state._heap.frame(state, (local_t2p_l14958_7eeeec261c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14958_7eeeec261c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l14958_7eeeec261c_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l14958_7eeeec261c_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 3
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("mode must be int32 or null/undefined")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, value_13, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_17)
                        _roots.operands[-1].append(value_18)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_19 = local_t2p_l14958_7eeeec261c_0.get()
                if value_19.tag != 3:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                local_t2p_l14959_7f99587d9b_20 = value_20
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_22 = local_t2p_l14959_7f99587d9b_20
                value_23 = local_t2p_l14959_7f99587d9b_20
                value_24 = value_22 != value_23
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l14959_7f99587d9b_20
                    if 0.0 == 0.0:
                        value_27 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_27 = 1.0 / 0.0
                    value_28 = value_26 == value_27
                    value_25 = value_28
                value_29 = value_25
                if not value_25:
                    value_30 = local_t2p_l14959_7f99587d9b_20
                    value_31 = _roots.keep(-(1.0))
                    if 0.0 == 0.0:
                        value_32 = float('nan') if value_31 == 0.0 or math.isnan(value_31) else math.copysign(float('inf'), value_31 * math.copysign(1.0, 0.0))
                    else:
                        value_32 = value_31 / 0.0
                    value_33 = value_30 == value_32
                    value_29 = value_33
                if value_29:
                    with _roots.heap.statement_context:
                        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell("mode is out of range")
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, value_35, value_36, value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_39)
                        _roots.operands[-1].append(value_40)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_41 = local_t2p_l14959_7f99587d9b_20
                value_42 = local_t2p_l14959_7f99587d9b_20
                if 1.0 == 0.0:
                    value_43 = float('nan')
                else:
                    try:
                        value_43 = math.fmod(value_42, 1.0)
                    except ValueError:
                        value_43 = float('nan')
                value_44 = value_41 - value_43
                local_t2p_l14960_60a5950cff_44 = value_44
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_46 = local_t2p_l14960_60a5950cff_44
                value_47 = value_46 < 0.0
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l14960_60a5950cff_44
                    value_50 = value_49 > 7.0
                    value_48 = value_50
                if value_48:
                    with _roots.heap.statement_context:
                        value_51 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell("ERR_OUT_OF_RANGE")
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell("mode is out of range: >= 0 && <= 7")
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeNativeError__5aad2f2f75(state, value_52, value_53, value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_56)
                        _roots.operands[-1].append(value_57)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_58 = local_t2p_l14960_60a5950cff_44
                return value_58
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090 = False
def fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090(state, local_t2p_l14961_32fa59b4a6_0, local_t2p_l14962_b3182ec1a3_1):
    "Generated function: fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090"
    global _linked_fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090, unit_17d8b380b5d6, unit_1939b7e81368, unit_6b7758a62fb4, unit_767dd32693a4, unit_894a00b7c76c, unit_8bbb157562b1, unit_978244ecfe9e, unit_d6b98c02d7a7, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090 = True
    with state._heap.frame(state, (local_t2p_l14961_32fa59b4a6_0, local_t2p_l14962_b3182ec1a3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14963_24ed559bbe_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = local_t2p_l14962_b3182ec1a3_1.get()
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _roots.operands[-1].append(value_8)
                                value_9 = _Cell(0.0)
                                _roots.operands[-1].append(value_9)
                                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_11)
                                local_t2p_l14964_c4193e32e7_12 = value_12
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l14962_b3182ec1a3_1.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(1.0)
                                _roots.operands[-1].append(value_16)
                                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = fn_t2p_rt_node_filesystem_ts_accessMode_226_058806c2c7(state, value_18)
                                local_t2p_l14965_c19d9b3ac3_19 = value_19
                            with _roots.heap.statement_context:
                                value_21 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3(state)
                            with _roots.heap.statement_context:
                                value_22 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                                _roots.operands[-1].append(value_22)
                                local_t2p_l14966_76f7fcc7fd_22 = _roots.bind(_Cell(value_22))
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l14966_76f7fcc7fd_22.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell("handleErrorFromBinding")
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(1.0)
                                _roots.operands[-1].append(value_32)
                                def value_33():
                                    def invoke(argument0, argument1):
                                        return fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75(state, _Cell(argument0), _Cell(argument1))
                                    def clone():
                                        return value_33()
                                    return _Function(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75), (state, ))
                                value_34 = _roots.keep(value_33())
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_31, value_32, value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_28, value_30, value_37)
                                _roots.operands[-1].append(value_38)
                                local_t2p_l14967_8ad7c8f7ac_38 = _roots.bind(_Cell(value_38))
                            with _roots.heap.statement_context:
                                value_40 = local_t2p_l14967_8ad7c8f7ac_38.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                _roots.operands[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = local_t2p_l14963_24ed559bbe_3.get()
                                _roots.operands[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                                _roots.operands[-1].append(value_45)
                                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = local_t2p_l14963_24ed559bbe_3.get()
                                _roots.operands[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _roots.operands[-1].append(value_49)
                                value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
                                _roots.operands[-1].append(value_50)
                                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                _roots.operands[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7(state, value_42, value_47, value_52)
                            with _roots.heap.statement_context:
                                value_54 = local_t2p_l14964_c4193e32e7_12
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = local_t2p_l14965_c19d9b3ac3_19
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_50c76a24fb(state, value_55, value_57)
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = local_t2p_l14964_c4193e32e7_12
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = local_t2p_l14966_76f7fcc7fd_22.get()
                                _roots.operands[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                def value_64(capture0, capture1):
                                    def invoke(argument2):
                                        return fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1(state, capture0, capture1, _Cell(argument2))
                                    def clone():
                                        value_65 = capture0.get()
                                        value_66 = _Cell(value_65)
                                        value_67 = capture1.get()
                                        value_68 = _Cell(value_67)
                                        return value_64(value_66, value_68)
                                    return _Function(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1), (state, capture0, capture1,))
                                value_69 = _roots.keep(value_64(value_61, value_63))
                                value_70 = _Cell(value_69)
                                _roots.operands[-1].append(value_70)
                                value_71 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, value_59, value_70)
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14968_50addc45a8_71 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_73 = local_t2p_l14963_24ed559bbe_3.get()
                                    _roots.operands[-1].append(value_73)
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _roots.operands[-1].append(value_74)
                                    value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _roots.operands[-1].append(value_77)
                                    value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _roots.operands[-1].append(value_79)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_80 = local_t2p_l14968_50addc45a8_71.get()
                                            value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                            value_82 = _Cell(value_81)
                                            value_83 = _Vector([value_82], 1)
                                            local_t2p_l14969_a11e8017ef_83 = _roots.bind(_Cell(value_83))
                                        finally:
                                            _roots.heap.poll()
                                        value_85 = _roots.keep(local_t2p_l14969_a11e8017ef_83)
                                        value_86 = _roots.keep(value_85)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_77, value_79, value_87)
                                    _roots.operands[-1].append(value_88)
                        else:
                            raise
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            pass
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            with _roots.heap.statement_context:
                value_89 = local_t2p_l14963_24ed559bbe_3.get()
                _roots.operands[-1].append(value_89)
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _roots.operands[-1].append(value_90)
                value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                _roots.operands[-1].append(value_91)
                value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                _roots.operands[-1].append(value_92)
                raise _Return(value_92)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23 = False
def fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23(state, local_t2p_l14970_3ee7c48141_0, local_t2p_l14971_b2adc7b93c_1):
    "Generated function: fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23"
    global _linked_fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23, unit_4128d6039985, unit_4d89f1d7a209, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23:
        from pcc_node_runtime.runtime.units.runtime_source import node_fileapi_metadata_28f5c047c5 as unit_4128d6039985
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23 = True
    with state._heap.frame(state, (local_t2p_l14970_3ee7c48141_0, local_t2p_l14971_b2adc7b93c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14970_3ee7c48141_0.get()
                if value_3:
                    value_4 = "writeFile"
                else:
                    value_4 = "readFile"
                local_t2p_l14972_13fc4ff5e1_4 = value_4
            with _roots.heap.statement_context:
                value_6 = local_t2p_l14970_3ee7c48141_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14971_b2adc7b93c_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                local_t2p_l14973_7260de8039_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l14972_13fc4ff5e1_4
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l14970_3ee7c48141_0.get()
                if value_19:
                    value_20 = 3.0
                else:
                    value_20 = 2.0
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l14970_3ee7c48141_0.get()
                if value_22:
                    value_24 = state.global_t2p_rt_node_fileapi_metadata_ts_nodeWrit_908d00fbbf.get()
                    value_23 = value_24
                else:
                    value_25 = state.global_t2p_rt_node_fileapi_metadata_ts_nodeRead_99c2702ec4.get()
                    value_23 = value_25
                value_26 = _Cell(value_23)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l14973_7260de8039_15.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_node_filesystem_ts_t2p_static_fn__2149f0c65c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = value_32.clone() if value_32 is not None else None
                        value_34 = _Cell(value_33)
                        return value_31(value_34)
                    return _Function(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__2149f0c65c, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__2149f0c65c), (state, capture0,))
                value_35 = _roots.keep(value_31(value_30))
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_18, value_21, value_26, value_27, value_28, value_36)
                _roots.operands[-1].append(value_37)
                local_t2p_l14974_56e2ccd639_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                value_39 = local_t2p_l14972_13fc4ff5e1_4
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l14970_3ee7c48141_0.get()
                if value_41:
                    value_42 = 3.0
                else:
                    value_42 = 2.0
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l14973_7260de8039_15.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_40, value_43, value_45)
                _roots.operands[-1].append(value_46)
                local_t2p_l14975_192e7f3532_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                value_48 = local_t2p_l14974_56e2ccd639_37.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                value_50 = value_49 == 6
                value_51 = value_50
                if value_50:
                    value_52 = local_t2p_l14975_192e7f3532_46.get()
                    _roots.operands[-1].append(value_52)
                    value_53 = _storage._read_tag_37f69ecb266d05(value_52, _roots.operands[-1])
                    value_54 = value_53 == 6
                    value_51 = value_54
                if value_51:
                    with _roots.heap.statement_context:
                        value_55 = _roots.keep(None)
                        try:
                            value_57 = local_t2p_l14974_56e2ccd639_37.get()
                            _roots.operands[-1].append(value_57)
                            if value_57.tag != 6:
                                raise PortableFault(1, None)
                            value_58 = value_57._read(0)
                            _roots.operands[-1].append(value_58)
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58.get()
                            _roots.operands[-1].append(value_59)
                            value_56 = value_59
                        except PortableFault as value_60:
                            value_55 = value_60
                            value_56 = None
                        value_61 = local_t2p_l14975_192e7f3532_46.get()
                        _roots.operands[-1].append(value_61)
                        if value_61.tag != 6:
                            raise PortableFault(1, None)
                        value_62 = value_61._read(0)
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_63)
                        _roots.operands[-1].append(value_64)
                        if value_55 is not None:
                            raise value_55
                        value_56._cell(0).value = _storage._store_37f69ecb266d05(value_56._cell(0).value, value_64)
                else:
                    pass
            try:
                value_65 = local_t2p_l14974_56e2ccd639_37.get()
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[0].append(value_66)
                return value_66
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_57ca7350da = False
def fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_57ca7350da(state, local_t2p_l14976_10818962d9_0):
    "Generated function: fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_57ca7350da"
    global _linked_fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_57ca7350da, unit_44b38b5183ab, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_bfd4cc96ab69, unit_c5fed1039dd5, unit_d6b4aabc186f, unit_e92b6b7da90d
    if not _linked_fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_57ca7350da:
        from pcc_node_runtime.runtime.units.runtime_source import node_rm_2e30c2922d as unit_44b38b5183ab
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_metadata_6bc1da8b8e as unit_bfd4cc96ab69
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_f971f75d42 as unit_d6b4aabc186f
        from pcc_node_runtime.runtime.units.runtime_source import node_mkdir_351712caea as unit_e92b6b7da90d
        _linked_fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_57ca7350da = True
    with state._heap.frame(state, (local_t2p_l14976_10818962d9_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14976_10818962d9_0.get()
                value_3 = value_2 == "mkdir"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = unit_e92b6b7da90d.fn_t2p_rt_node_mkdir_ts_jsNodeMkdirBinding__c347122e90(state)
                        _roots.operands[-1].append(value_4)
                        _roots.operands[0].append(value_4)
                        return value_4
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14976_10818962d9_0.get()
                value_6 = value_5 == "rename"
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = unit_d6b4aabc186f.fn_t2p_rt_node_rename_ts_jsNodeRenameBindin_24a6f8bc43(state)
                        _roots.operands[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14976_10818962d9_0.get()
                value_9 = value_8 == "rm"
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = unit_44b38b5183ab.fn_t2p_rt_node_rm_ts_jsNodeRmBinding_7988___dcdf76b1fc(state)
                        _roots.operands[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l14976_10818962d9_0.get()
                value_12 = value_11 == "constants"
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = fn_t2p_rt_node_filesystem_ts_jsNodeFilesyst_7014903eeb(state)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14976_10818962d9_0.get()
                value_15 = value_14 == "readFile"
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = state.global_t2p_rt_node_filesystem_ts_readValue_3699_654b5810b7.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                        value_18 = value_17 == 0
                        if value_18:
                            with _roots.heap.statement_context:
                                value_19 = _Cell(False)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(False)
                                _roots.operands[-1].append(value_20)
                                value_21 = fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23(state, value_19, value_20)
                                _roots.operands[-1].append(value_21)
                                state.global_t2p_rt_node_filesystem_ts_readValue_3699_654b5810b7.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_filesystem_ts_readValue_3699_654b5810b7.value, value_21)
                        else:
                            pass
                    try:
                        value_22 = state.global_t2p_rt_node_filesystem_ts_readValue_3699_654b5810b7.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[0].append(value_23)
                        return value_23
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l14976_10818962d9_0.get()
                value_25 = value_24 == "writeFile"
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = state.global_t2p_rt_node_filesystem_ts_writeValue_373_47be0769f3.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                        value_28 = value_27 == 0
                        if value_28:
                            with _roots.heap.statement_context:
                                value_29 = _Cell(True)
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(False)
                                _roots.operands[-1].append(value_30)
                                value_31 = fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23(state, value_29, value_30)
                                _roots.operands[-1].append(value_31)
                                state.global_t2p_rt_node_filesystem_ts_writeValue_373_47be0769f3.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_filesystem_ts_writeValue_373_47be0769f3.value, value_31)
                        else:
                            pass
                    try:
                        value_32 = state.global_t2p_rt_node_filesystem_ts_writeValue_373_47be0769f3.get()
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[0].append(value_33)
                        return value_33
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l14976_10818962d9_0.get()
                value_35 = value_34 != "access"
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l14976_10818962d9_0.get()
                        value_37 = "t2p: node:fs/promises." + value_36
                        value_38 = value_37 + " is not translated yet"
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_39)
                        _roots.operands[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = state.global_t2p_rt_node_filesystem_ts_accessValue_46_3f07699baf.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                value_43 = value_42 == 0
                if value_43:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_44 = _Cell("access")
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(1.0)
                            _roots.operands[-1].append(value_45)
                            value_46 = state.global_t2p_rt_node_filesystem_metadata_ts_nodeF_9870676733.get()
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(False)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(True)
                            _roots.operands[-1].append(value_49)
                            def value_50():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_t2p_rt_node_filesystem_ts_t2p_static_fn__6e5776778b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_50()
                                return _Function(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__6e5776778b, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__6e5776778b), (state, ))
                            value_51 = _roots.keep(value_50())
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_44, value_45, value_47, value_48, value_49, value_52)
                            _roots.operands[-1].append(value_53)
                            local_t2p_l14977_f2b4a43ff2_53 = _roots.bind(_Cell(value_53))
                        with _roots.heap.statement_context:
                            value_55 = _Cell("access")
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell(1.0)
                            _roots.operands[-1].append(value_56)
                            def value_57():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_57()
                                return _Function(fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090), (state, ))
                            value_58 = _roots.keep(value_57())
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_55, value_56, value_59)
                            _roots.operands[-1].append(value_60)
                            local_t2p_l14978_18086c4cc5_60 = _roots.bind(_Cell(value_60))
                        with _roots.heap.statement_context:
                            value_62 = local_t2p_l14977_f2b4a43ff2_53.get()
                            _roots.operands[-1].append(value_62)
                            value_63 = _storage._read_tag_37f69ecb266d05(value_62, _roots.operands[-1])
                            value_64 = value_63 == 6
                            value_65 = value_64
                            if value_64:
                                value_66 = local_t2p_l14978_18086c4cc5_60.get()
                                _roots.operands[-1].append(value_66)
                                value_67 = _storage._read_tag_37f69ecb266d05(value_66, _roots.operands[-1])
                                value_68 = value_67 == 6
                                value_65 = value_68
                            if value_65:
                                with _roots.heap.statement_context:
                                    value_69 = _roots.keep(None)
                                    try:
                                        value_71 = local_t2p_l14977_f2b4a43ff2_53.get()
                                        _roots.operands[-1].append(value_71)
                                        if value_71.tag != 6:
                                            raise PortableFault(1, None)
                                        value_72 = value_71._read(0)
                                        _roots.operands[-1].append(value_72)
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _roots.operands[-1].append(value_73)
                                        value_70 = value_73
                                    except PortableFault as value_74:
                                        value_69 = value_74
                                        value_70 = None
                                    value_75 = local_t2p_l14978_18086c4cc5_60.get()
                                    _roots.operands[-1].append(value_75)
                                    if value_75.tag != 6:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._read(0)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _roots.operands[-1].append(value_77)
                                    value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_77)
                                    _roots.operands[-1].append(value_78)
                                    if value_69 is not None:
                                        raise value_69
                                    value_70._cell(0).value = _storage._store_37f69ecb266d05(value_70._cell(0).value, value_78)
                            else:
                                pass
                        try:
                            value_79 = local_t2p_l14977_f2b4a43ff2_53.get()
                            value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                            state.global_t2p_rt_node_filesystem_ts_accessValue_46_3f07699baf.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_filesystem_ts_accessValue_46_3f07699baf.value, value_80)
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            try:
                value_81 = state.global_t2p_rt_node_filesystem_ts_accessValue_46_3f07699baf.get()
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[0].append(value_82)
                return value_82
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_jsElectronFile_5e711eb7d3 = False
def fn_t2p_rt_node_filesystem_ts_jsElectronFile_5e711eb7d3(state, local_t2p_l14979_ae64a0b314_0):
    "Generated function: fn_t2p_rt_node_filesystem_ts_jsElectronFile_5e711eb7d3"
    global _linked_fn_t2p_rt_node_filesystem_ts_jsElectronFile_5e711eb7d3, unit_4128d6039985, unit_73e301235121, unit_8bbb157562b1, unit_bfd4cc96ab69, unit_e92b6b7da90d
    if not _linked_fn_t2p_rt_node_filesystem_ts_jsElectronFile_5e711eb7d3:
        from pcc_node_runtime.runtime.units.runtime_source import node_fileapi_metadata_28f5c047c5 as unit_4128d6039985
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_metadata_6bc1da8b8e as unit_bfd4cc96ab69
        from pcc_node_runtime.runtime.units.runtime_source import node_mkdir_351712caea as unit_e92b6b7da90d
        _linked_fn_t2p_rt_node_filesystem_ts_jsElectronFile_5e711eb7d3 = True
    with state._heap.frame(state, (local_t2p_l14979_ae64a0b314_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14979_ae64a0b314_0.get()
                value_3 = value_2 == "mkdir"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = unit_e92b6b7da90d.fn_t2p_rt_node_mkdir_ts_jsNodeMkdirBinding__c347122e90(state)
                        _roots.operands[-1].append(value_4)
                        _roots.operands[0].append(value_4)
                        return value_4
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14979_ae64a0b314_0.get()
                value_6 = value_5 == "writeFile"
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = state.global_t2p_rt_node_filesystem_ts_electronWriteV_7057bd3b9b.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                        value_9 = value_8 == 0
                        if value_9:
                            with _roots.heap.statement_context:
                                value_10 = _Cell(True)
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(True)
                                _roots.operands[-1].append(value_11)
                                value_12 = fn_t2p_rt_node_filesystem_ts_fileApiValue_3_f3b934ba23(state, value_10, value_11)
                                _roots.operands[-1].append(value_12)
                                state.global_t2p_rt_node_filesystem_ts_electronWriteV_7057bd3b9b.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_filesystem_ts_electronWriteV_7057bd3b9b.value, value_12)
                        else:
                            pass
                    try:
                        value_13 = state.global_t2p_rt_node_filesystem_ts_electronWriteV_7057bd3b9b.get()
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[0].append(value_14)
                        return value_14
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l14979_ae64a0b314_0.get()
                value_16 = value_15 == "readFile"
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = state.global_t2p_rt_node_filesystem_ts_electronReadVa_26dc8e8ef8.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                        value_19 = value_18 == 0
                        if value_19:
                            with _roots.heap.statement_context:
                                value_20 = _Cell("")
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(2.0)
                                _roots.operands[-1].append(value_21)
                                value_22 = state.global_t2p_rt_node_fileapi_metadata_ts_electron_3d8c28a37c.get()
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(True)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(True)
                                _roots.operands[-1].append(value_25)
                                def value_26():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_26()
                                    return _Function(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9), (state, ))
                                value_27 = _roots.keep(value_26())
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_20, value_21, value_23, value_24, value_25, value_28)
                                _roots.operands[-1].append(value_29)
                                state.global_t2p_rt_node_filesystem_ts_electronReadVa_26dc8e8ef8.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_filesystem_ts_electronReadVa_26dc8e8ef8.value, value_29)
                        else:
                            pass
                    try:
                        value_30 = state.global_t2p_rt_node_filesystem_ts_electronReadVa_26dc8e8ef8.get()
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _roots.operands[0].append(value_31)
                        return value_31
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l14979_ae64a0b314_0.get()
                value_33 = value_32 != "access"
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l14979_ae64a0b314_0.get()
                        value_35 = "t2p: Electron fs/promises." + value_34
                        value_36 = value_35 + " is not translated yet"
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_37)
                        _roots.operands[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = state.global_t2p_rt_node_filesystem_ts_electronAccess_803d8ba0c2.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                value_41 = value_40 == 0
                if value_41:
                    with _roots.heap.statement_context:
                        value_42 = _Cell("")
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(2.0)
                        _roots.operands[-1].append(value_43)
                        value_44 = state.global_t2p_rt_node_filesystem_metadata_ts_elect_e8b31892d0.get()
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(True)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(True)
                        _roots.operands[-1].append(value_47)
                        def value_48():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_48()
                            return _Function(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99, invoke, clone, state._function_code(fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99), (state, ))
                        value_49 = _roots.keep(value_48())
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_42, value_43, value_45, value_46, value_47, value_50)
                        _roots.operands[-1].append(value_51)
                        state.global_t2p_rt_node_filesystem_ts_electronAccess_803d8ba0c2.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_filesystem_ts_electronAccess_803d8ba0c2.value, value_51)
                else:
                    pass
            try:
                value_52 = state.global_t2p_rt_node_filesystem_ts_electronAccess_803d8ba0c2.get()
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75 = False
def fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75(state, local_t2p_l14980_348c5342d7_0, local_t2p_l14981_8222e81a28_1):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75"
    global _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__eff304ad75 = True
    with state._heap.frame(state, (local_t2p_l14980_348c5342d7_0, local_t2p_l14981_8222e81a28_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14981_8222e81a28_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1 = False
def fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1(state, local_t2p_l14982_dba99f4020_0, local_t2p_l14983_62efb2e11c_1, local_t2p_l14984_cb37747826_2) -> None:
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1"
    global _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1, unit_17d8b380b5d6, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__d43156ddf1 = True
    with state._heap.frame(state, (local_t2p_l14982_dba99f4020_0, local_t2p_l14983_62efb2e11c_1, local_t2p_l14984_cb37747826_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14984_cb37747826_2.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                value_7 = value_6 == ""
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l14983_62efb2e11c_1.get()
                        _roots.operands[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = _roots.keep(_Vector([value_16], 1))
                                local_t2p_l14985_a327187965_17 = _roots.bind(_Cell(value_17))
                            value_19 = _roots.keep(local_t2p_l14985_a327187965_17)
                            value_20 = _roots.keep(value_19)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_12, value_14, value_21)
                        _roots.operands[-1].append(value_22)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l14983_62efb2e11c_1.get()
                        _roots.operands[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l14984_cb37747826_2.get()
                                _roots.operands[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = local_t2p_l14982_dba99f4020_0.get()
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell("access")
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell(True)
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7(state, value_33, value_35, value_36, value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = _roots.keep(_Vector([value_39], 1))
                                local_t2p_l14986_0b412ac3a0_40 = _roots.bind(_Cell(value_40))
                            value_42 = _roots.keep(local_t2p_l14986_0b412ac3a0_40)
                            value_43 = _roots.keep(value_42)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_27, value_29, value_44)
                        _roots.operands[-1].append(value_45)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f = False
def fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f(state, local_t2p_l14987_0241e9fbcf_0, local_t2p_l14988_f3df5dd5c9_1, local_t2p_l14989_fafab6a50b_2, local_t2p_l14990_acab0ca7be_3):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f"
    global _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f, unit_17d8b380b5d6, unit_73e301235121, unit_978244ecfe9e, unit_eb0f00255d7d
    if not _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import node_fileapi_bfcf4f57de as unit_eb0f00255d7d
        _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__1361e9049f = True
    with state._heap.frame(state, (local_t2p_l14987_0241e9fbcf_0, local_t2p_l14988_f3df5dd5c9_1, local_t2p_l14989_fafab6a50b_2, local_t2p_l14990_acab0ca7be_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14990_acab0ca7be_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l14991_d901e497eb_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l14988_f3df5dd5c9_1.get()
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l14991_d901e497eb_8.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                    value_14 = value_13 == 4
                    value_11 = value_14
                value_15 = value_11
                if value_11:
                    value_16 = local_t2p_l14991_d901e497eb_8.get()
                    _roots.operands[-1].append(value_16)
                    if value_16.tag != 4:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_b48f3fa3fa(state, value_18)
                    value_15 = value_19
                if value_15:
                    with _roots.heap.statement_context:
                        value_20 = _Cell("t2p: original Electron ASAR writeFile is not admitted")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                        _roots.operands[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l14987_0241e9fbcf_0.get()
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l14990_acab0ca7be_3.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_eb0f00255d7d.fn_t2p_rt_node_fileapi_ts_jsNodeFileApiCall_29f7719555(state, value_23, value_25)
                _roots.operands[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_ts_t2p_static_fn__2149f0c65c(state, local_t2p_l14992_9bd4b7b7cf_0, local_t2p_l14993_7cfda81928_1, local_t2p_l14994_8151c9fb2d_2, local_t2p_l14995_5cd50aac48_3, local_t2p_l14996_90b880c622_4):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_static_fn__2149f0c65c"
    with state._heap.frame(state, (local_t2p_l14992_9bd4b7b7cf_0, local_t2p_l14993_7cfda81928_1, local_t2p_l14994_8151c9fb2d_2, local_t2p_l14995_5cd50aac48_3, local_t2p_l14996_90b880c622_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l14992_9bd4b7b7cf_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14995_5cd50aac48_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l14996_90b880c622_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_ts_t2p_static_fn__6e5776778b(state, local_t2p_l14997_cf881a77ee_0, local_t2p_l14998_aa187298f9_1, local_t2p_l14999_2dc950a96a_2, local_t2p_l15000_09fbc2c688_3):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_static_fn__6e5776778b"
    with state._heap.frame(state, (local_t2p_l14997_cf881a77ee_0, local_t2p_l14998_aa187298f9_1, local_t2p_l14999_2dc950a96a_2, local_t2p_l15000_09fbc2c688_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14999_2dc950a96a_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15000_09fbc2c688_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9 = False
def fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9(state, local_t2p_l15001_31ab1683a3_0, local_t2p_l15002_e092bf1ea2_1, local_t2p_l15003_4d4582d46e_2, local_t2p_l15004_902f8db304_3):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9"
    global _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9, unit_17d8b380b5d6, unit_73e301235121, unit_978244ecfe9e, unit_eb0f00255d7d
    if not _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import node_fileapi_bfcf4f57de as unit_eb0f00255d7d
        _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__160d5a60b9 = True
    with state._heap.frame(state, (local_t2p_l15001_31ab1683a3_0, local_t2p_l15002_e092bf1ea2_1, local_t2p_l15003_4d4582d46e_2, local_t2p_l15004_902f8db304_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15004_902f8db304_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l15005_931b976b73_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l15005_931b976b73_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 4
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l15005_931b976b73_8.get()
                    _roots.operands[-1].append(value_14)
                    if value_14.tag != 4:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_b48f3fa3fa(state, value_16)
                    value_13 = value_17
                if value_13:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("t2p: original Electron ASAR readFile is not admitted")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l15005_931b976b73_8.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 == 6
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("t2p: original Electron ASAR Buffer/URL path is not admitted")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = _Cell(False)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l15004_902f8db304_3.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_eb0f00255d7d.fn_t2p_rt_node_fileapi_ts_jsNodeFileApiCall_29f7719555(state, value_25, value_27)
                _roots.operands[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99 = False
def fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99(state, local_t2p_l15006_460efa0688_0, local_t2p_l15007_09ab8f80a3_1, local_t2p_l15008_4b2f7b758e_2, local_t2p_l15009_9009b436d8_3):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99"
    global _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99, unit_17d8b380b5d6, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_filesystem_ts_t2p_static_fn__74c9e68c99 = True
    with state._heap.frame(state, (local_t2p_l15006_460efa0688_0, local_t2p_l15007_09ab8f80a3_1, local_t2p_l15008_4b2f7b758e_2, local_t2p_l15009_9009b436d8_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15009_9009b436d8_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l15010_b254290c05_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l15010_b254290c05_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 4
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l15010_b254290c05_8.get()
                    _roots.operands[-1].append(value_14)
                    if value_14.tag != 4:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_b48f3fa3fa(state, value_16)
                    value_13 = value_17
                if value_13:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("t2p: original Electron ASAR path selection is not admitted")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l15010_b254290c05_8.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 == 6
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("t2p: Electron ASAR Buffer/URL path selection is not admitted")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l15008_4b2f7b758e_2.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l15009_9009b436d8_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_node_filesystem_ts_accessCall_283_c3d9d13090(state, value_27, value_29)
                _roots.operands[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_filesystem_ts_constantsValue_365952cc78 = False
def fn_t2p_rt_node_filesystem_ts_constantsValue_365952cc78(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_constantsValue_365952cc78"
    global _linked_fn_t2p_rt_node_filesystem_ts_constantsValue_365952cc78, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_filesystem_ts_constantsValue_365952cc78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_filesystem_ts_constantsValue_365952cc78 = True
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

_linked_fn_t2p_rt_node_filesystem_ts_readValue_3699_b3e86c79e8 = False
def fn_t2p_rt_node_filesystem_ts_readValue_3699_b3e86c79e8(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_readValue_3699_b3e86c79e8"
    global _linked_fn_t2p_rt_node_filesystem_ts_readValue_3699_b3e86c79e8, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_filesystem_ts_readValue_3699_b3e86c79e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_filesystem_ts_readValue_3699_b3e86c79e8 = True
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

_linked_fn_t2p_rt_node_filesystem_ts_writeValue_373_01a0ec76fa = False
def fn_t2p_rt_node_filesystem_ts_writeValue_373_01a0ec76fa(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_writeValue_373_01a0ec76fa"
    global _linked_fn_t2p_rt_node_filesystem_ts_writeValue_373_01a0ec76fa, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_filesystem_ts_writeValue_373_01a0ec76fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_filesystem_ts_writeValue_373_01a0ec76fa = True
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

_linked_fn_t2p_rt_node_filesystem_ts_electronReadVa_a2c46c9d2c = False
def fn_t2p_rt_node_filesystem_ts_electronReadVa_a2c46c9d2c(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_electronReadVa_a2c46c9d2c"
    global _linked_fn_t2p_rt_node_filesystem_ts_electronReadVa_a2c46c9d2c, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_filesystem_ts_electronReadVa_a2c46c9d2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_filesystem_ts_electronReadVa_a2c46c9d2c = True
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

_linked_fn_t2p_rt_node_filesystem_ts_electronWriteV_952096d637 = False
def fn_t2p_rt_node_filesystem_ts_electronWriteV_952096d637(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_electronWriteV_952096d637"
    global _linked_fn_t2p_rt_node_filesystem_ts_electronWriteV_952096d637, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_filesystem_ts_electronWriteV_952096d637:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_filesystem_ts_electronWriteV_952096d637 = True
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

_linked_fn_t2p_rt_node_filesystem_ts_accessValue_46_c05f82667d = False
def fn_t2p_rt_node_filesystem_ts_accessValue_46_c05f82667d(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_accessValue_46_c05f82667d"
    global _linked_fn_t2p_rt_node_filesystem_ts_accessValue_46_c05f82667d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_filesystem_ts_accessValue_46_c05f82667d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_filesystem_ts_accessValue_46_c05f82667d = True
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

_linked_fn_t2p_rt_node_filesystem_ts_electronAccess_e5d9afa869 = False
def fn_t2p_rt_node_filesystem_ts_electronAccess_e5d9afa869(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_electronAccess_e5d9afa869"
    global _linked_fn_t2p_rt_node_filesystem_ts_electronAccess_e5d9afa869, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_filesystem_ts_electronAccess_e5d9afa869:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_filesystem_ts_electronAccess_e5d9afa869 = True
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

def fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_ea7c1ff855(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_ea7c1ff855"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_ts_constantsValue_365952cc78(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_31e8aa0ff5(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_31e8aa0ff5"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_ts_readValue_3699_b3e86c79e8(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_7dd9380ee8(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_7dd9380ee8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_ts_writeValue_373_01a0ec76fa(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_fcc42304ec(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_fcc42304ec"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_ts_electronReadVa_a2c46c9d2c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_0ac14901fd(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_0ac14901fd"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_ts_electronWriteV_952096d637(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_4922fca7aa(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_4922fca7aa"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_ts_accessValue_46_c05f82667d(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_080187355f(state):
    "Generated function: fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_080187355f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_ts_electronAccess_e5d9afa869(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
