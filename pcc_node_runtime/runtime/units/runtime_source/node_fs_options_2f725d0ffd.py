# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6 = False
def fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6(state, local_t2p_l14609_8453b2bc9f_0) -> str:
    "Generated function: fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6"
    global _linked_fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6, unit_73e301235121, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6 = True
    with state._heap.frame(state, (local_t2p_l14609_8453b2bc9f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14609_8453b2bc9f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 2
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l14609_8453b2bc9f_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l14609_8453b2bc9f_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 4
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: fs argument diagnostics for this value require source inspect")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l14609_8453b2bc9f_0.get()
                        if value_14.tag != 4:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        value_16 = value_15.encode('utf-16-le')
                        def value_17(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_18 = value_17(value_16)
                        local_t2p_l14610_9752173078_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l14610_9752173078_18)
                    value_21 = _roots.keep(value_20)
                local_t2p_l14611_a5b0d26a83_21 = _roots.bind(_Cell(value_21))
            try:
                local_t2p_l14612_20de0910c8_22 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l14613_3c766da2eb_23 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14614_a406c952d1_24 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = local_t2p_l14614_a406c952d1_24
                            value_27 = local_t2p_l14611_a5b0d26a83_21.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_26 < value_31
                            value_33 = value_32
                        finally:
                            _roots.heap.poll()
                        if not value_33:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l14611_a5b0d26a83_21.get()
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                value_36 = local_t2p_l14614_a406c952d1_24
                                value_37 = value_36
                                if math.isnan(value_37):
                                    value_37 = 0
                                elif math.isinf(value_37):
                                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                else:
                                    value_37 = int(value_37)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                if value_38 < 0 or value_38 >= len(value_35.cells):
                                    raise PortableFault(1, None)
                                value_39 = value_35.cells[value_38].get()
                                local_t2p_l14615_3459883d9f_39 = value_39
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_41 = local_t2p_l14615_3459883d9f_39
                                value_42 = value_41 == 39.0
                                if value_42:
                                    try:
                                        local_t2p_l14612_20de0910c8_22 = True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    with _roots.heap.statement_context:
                                        value_43 = local_t2p_l14615_3459883d9f_39
                                        value_44 = value_43 == 34.0
                                        if value_44:
                                            def value_45():
                                                nonlocal local_t2p_l14612_20de0910c8_22, local_t2p_l14613_3c766da2eb_23, local_t2p_l14614_a406c952d1_24, local_t2p_l14615_3459883d9f_39
                                                try:
                                                    local_t2p_l14613_3c766da2eb_23 = True
                                                finally:
                                                    _roots.heap.poll()
                                            value_45()
                                        else:
                                            def value_46():
                                                nonlocal local_t2p_l14612_20de0910c8_22, local_t2p_l14613_3c766da2eb_23, local_t2p_l14614_a406c952d1_24, local_t2p_l14615_3459883d9f_39
                                                with _roots.heap.statement_context:
                                                    value_47 = local_t2p_l14615_3459883d9f_39
                                                    value_48 = value_47 < 32.0
                                                    value_49 = value_48
                                                    if not value_48:
                                                        value_50 = local_t2p_l14615_3459883d9f_39
                                                        value_51 = value_50 == 92.0
                                                        value_49 = value_51
                                                    value_52 = value_49
                                                    if not value_49:
                                                        value_53 = local_t2p_l14615_3459883d9f_39
                                                        value_54 = value_53 == 96.0
                                                        value_52 = value_54
                                                    value_55 = value_52
                                                    if not value_52:
                                                        value_56 = local_t2p_l14615_3459883d9f_39
                                                        value_57 = value_56 == 127.0
                                                        value_55 = value_57
                                                    if value_55:
                                                        with _roots.heap.statement_context:
                                                            value_58 = _Cell("t2p: fs argument diagnostics for this string require source inspect")
                                                            _roots.operands[-1].append(value_58)
                                                            value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_58)
                                                            _roots.operands[-1].append(value_59)
                                                        with _roots.heap.statement_context:
                                                            raise _Return("")
                                                    else:
                                                        pass
                                            value_46()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_60 = local_t2p_l14614_a406c952d1_24
                                value_61 = value_60 + 1.0
                                local_t2p_l14614_a406c952d1_24 = value_61
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_62 = local_t2p_l14612_20de0910c8_22
                value_63 = _roots.keep(not (value_62))
                if value_63:
                    try:
                        value_64 = local_t2p_l14609_8453b2bc9f_0.get()
                        if value_64.tag != 4:
                            raise PortableFault(1, None)
                        value_65 = value_64._read(0)
                        value_66 = "'" + value_65
                        value_67 = value_66 + "'"
                        return value_67
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l14613_3c766da2eb_23
                value_69 = _roots.keep(not (value_68))
                if value_69:
                    try:
                        value_70 = local_t2p_l14609_8453b2bc9f_0.get()
                        if value_70.tag != 4:
                            raise PortableFault(1, None)
                        value_71 = value_70._read(0)
                        value_72 = "\"" + value_71
                        value_73 = value_72 + "\""
                        return value_73
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = _Cell("t2p: fs argument diagnostics for this string require source inspect")
                _roots.operands[-1].append(value_74)
                value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_74)
                _roots.operands[-1].append(value_75)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a = False
def fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a(state, local_t2p_l14616_ea259a3166_0, local_t2p_l14617_2bb77a5924_1, local_t2p_l14618_71ba16019c_2) -> None:
    "Generated function: fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a"
    global _linked_fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_b469c5e5fcf3
    if not _linked_fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        _linked_fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a = True
    with state._heap.frame(state, (local_t2p_l14616_ea259a3166_0, local_t2p_l14617_2bb77a5924_1, local_t2p_l14618_71ba16019c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("ERR_OUT_OF_RANGE")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14616_ea259a3166_0.get()
                value_8 = "The value of \"" + value_7
                value_9 = value_8 + "\" is out of range. It must be "
                value_10 = local_t2p_l14617_2bb77a5924_1.get()
                value_11 = value_9 + value_10
                value_12 = value_11 + ". Received "
                value_13 = local_t2p_l14618_71ba16019c_2.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_14)
                value_16 = value_12 + value_15
                value_17 = value_16 + ""
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_5, value_6, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_20)
                _roots.operands[-1].append(value_21)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_options_ts_integral_1495__f3e6553839(state, local_t2p_l14619_d594b98fe7_0) -> bool:
    "Generated function: fn_t2p_rt_node_fs_options_ts_integral_1495__f3e6553839"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14619_d594b98fe7_0.get()
            value_3 = local_t2p_l14619_d594b98fe7_0.get()
            value_4 = value_2 == value_3
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l14619_d594b98fe7_0.get()
                if 0.0 == 0.0:
                    value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_7 = 1.0 / 0.0
                value_8 = value_6 != value_7
                value_5 = value_8
            value_9 = value_5
            if value_5:
                value_10 = local_t2p_l14619_d594b98fe7_0.get()
                value_11 = -(1.0)
                if 0.0 == 0.0:
                    value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                else:
                    value_12 = value_11 / 0.0
                value_13 = value_10 != value_12
                value_9 = value_13
            value_14 = value_9
            if value_9:
                value_15 = local_t2p_l14619_d594b98fe7_0.get()
                if 1.0 == 0.0:
                    value_16 = float('nan')
                else:
                    try:
                        value_16 = math.fmod(value_15, 1.0)
                    except ValueError:
                        value_16 = float('nan')
                value_17 = value_16 == 0.0
                value_14 = value_17
            _leaf_result = value_14
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14619_d594b98fe7_0, _leaf_result))

_linked_fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358 = False
def fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358(state, local_t2p_l14620_3f64ae9efe_0, local_t2p_l14621_bedf9e02cf_1) -> float:
    "Generated function: fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358"
    global _linked_fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358, unit_232313f05355
    if not _linked_fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358 = True
    with state._heap.frame(state, (local_t2p_l14620_3f64ae9efe_0, local_t2p_l14621_bedf9e02cf_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14620_3f64ae9efe_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l14621_bedf9e02cf_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("mode")
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b(state, value_5, value_9, value_10)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b = False
def fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b(state, local_t2p_l14622_1cace2a5b5_0, local_t2p_l14623_24c0132198_1, local_t2p_l14624_c80c95994b_2) -> float:
    "Generated function: fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b"
    global _linked_fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b, unit_73e301235121, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_fs_options_ts_nodeFilesystem_fc2460e10b = True
    with state._heap.frame(state, (local_t2p_l14622_1cace2a5b5_0, local_t2p_l14623_24c0132198_1, local_t2p_l14624_c80c95994b_2,)) as _roots:
        try:
            try:
                value_4 = local_t2p_l14622_1cace2a5b5_0.get()
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                local_t2p_l14625_89d9f1a102_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l14625_89d9f1a102_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l14625_89d9f1a102_5.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                    value_13 = value_12 == 1
                    value_10 = value_13
                if value_10:
                    try:
                        value_14 = local_t2p_l14623_24c0132198_1.get()
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        local_t2p_l14625_89d9f1a102_5.value = _storage._store_37f69ecb266d05(local_t2p_l14625_89d9f1a102_5.value, value_15)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l14624_c80c95994b_2.get()
                value_17 = value_16 == "options.mode"
                if value_17:
                    value_18 = "property"
                else:
                    value_18 = "argument"
                local_t2p_l14626_e3e181570a_18 = value_18
            try:
                local_t2p_l14627_fe8c27842a_19 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_21 = local_t2p_l14625_89d9f1a102_5.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 == 4
                if value_23:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_24 = local_t2p_l14625_89d9f1a102_5.get()
                                    if value_24.tag != 4:
                                        raise PortableFault(1, None)
                                    value_25 = value_24._read(0)
                                    value_26 = value_25.encode('utf-16-le')
                                    def value_27(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_28 = value_27(value_26)
                                    local_t2p_l14628_7f8c164553_28 = _roots.bind(_Cell(value_28))
                                finally:
                                    _roots.heap.poll()
                                value_30 = _roots.keep(local_t2p_l14628_7f8c164553_28)
                                value_31 = _roots.keep(value_30)
                            local_t2p_l14629_f3a3291563_31 = _roots.bind(_Cell(value_31))
                        try:
                            value_33 = local_t2p_l14629_f3a3291563_31.get()
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = len(value_34.cells)
                            value_36 = int(value_35) & ((1 << 64) - 1)
                            value_37 = float(value_36)
                            value_38 = value_37 != 0.0
                            local_t2p_l14630_f48be5d860_38 = value_38
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l14631_d4ebdd3940_39 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_41 = local_t2p_l14631_d4ebdd3940_39
                                        value_42 = local_t2p_l14629_f3a3291563_31.get()
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        value_44 = len(value_43.cells)
                                        value_45 = int(value_44) & ((1 << 64) - 1)
                                        value_46 = float(value_45)
                                        value_47 = value_41 < value_46
                                        value_48 = value_47
                                    finally:
                                        _roots.heap.poll()
                                    if not value_48:
                                        break
                                    try:
                                        def value_49():
                                            nonlocal local_t2p_l14626_e3e181570a_18, local_t2p_l14627_fe8c27842a_19, local_t2p_l14630_f48be5d860_38, local_t2p_l14631_d4ebdd3940_39
                                            with _roots.heap.statement_context:
                                                value_50 = local_t2p_l14629_f3a3291563_31.get()
                                                _roots.operands[-1].append(value_50)
                                                if value_50 is None:
                                                    raise PortableFault(1, None)
                                                value_51 = value_50.get()
                                                _roots.operands[-1].append(value_51)
                                                value_52 = local_t2p_l14631_d4ebdd3940_39
                                                value_53 = _roots.keep(value_52)
                                                if math.isnan(value_53):
                                                    value_53 = 0
                                                elif math.isinf(value_53):
                                                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                                else:
                                                    value_53 = int(value_53)
                                                value_54 = int(value_53) & ((1 << 64) - 1)
                                                if value_54 < 0 or value_54 >= len(value_51.cells):
                                                    raise PortableFault(1, None)
                                                value_55 = value_51.cells[value_54].get()
                                                value_56 = value_55 < 48.0
                                                value_57 = value_56
                                                if not value_56:
                                                    value_58 = local_t2p_l14629_f3a3291563_31.get()
                                                    _roots.operands[-1].append(value_58)
                                                    if value_58 is None:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_58.get()
                                                    _roots.operands[-1].append(value_59)
                                                    value_60 = local_t2p_l14631_d4ebdd3940_39
                                                    value_61 = _roots.keep(value_60)
                                                    if math.isnan(value_61):
                                                        value_61 = 0
                                                    elif math.isinf(value_61):
                                                        value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                    else:
                                                        value_61 = int(value_61)
                                                    value_62 = int(value_61) & ((1 << 64) - 1)
                                                    if value_62 < 0 or value_62 >= len(value_59.cells):
                                                        raise PortableFault(1, None)
                                                    value_63 = value_59.cells[value_62].get()
                                                    value_64 = value_63 > 55.0
                                                    value_57 = value_64
                                                if value_57:
                                                    try:
                                                        local_t2p_l14630_f48be5d860_38 = False
                                                    finally:
                                                        _roots.heap.poll()
                                                else:
                                                    pass
                                        value_49()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_65():
                                            nonlocal local_t2p_l14626_e3e181570a_18, local_t2p_l14627_fe8c27842a_19, local_t2p_l14630_f48be5d860_38, local_t2p_l14631_d4ebdd3940_39
                                            try:
                                                value_66 = local_t2p_l14631_d4ebdd3940_39
                                                value_67 = value_66 + 1.0
                                                local_t2p_l14631_d4ebdd3940_39 = value_67
                                            finally:
                                                _roots.heap.poll()
                                        value_65()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_68 = local_t2p_l14630_f48be5d860_38
                            value_69 = _roots.keep(not (value_68))
                            if value_69:
                                with _roots.heap.statement_context:
                                    value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell("ERR_INVALID_ARG_VALUE")
                                    _roots.operands[-1].append(value_72)
                                    value_73 = local_t2p_l14626_e3e181570a_18
                                    value_74 = "The " + value_73
                                    value_75 = value_74 + " '"
                                    value_76 = local_t2p_l14624_c80c95994b_2.get()
                                    value_77 = value_75 + value_76
                                    value_78 = value_77 + "' must be a 32-bit unsigned integer or an octal string. Received "
                                    value_79 = local_t2p_l14625_89d9f1a102_5.get()
                                    _roots.operands[-1].append(value_79)
                                    value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                    _roots.operands[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6(state, value_81)
                                    value_83 = value_78 + value_82
                                    value_84 = value_83 + ""
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_71, value_72, value_85)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_87)
                                    _roots.operands[-1].append(value_88)
                                try:
                                    return 0.0
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l14632_82ed51ca5c_88 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_90 = local_t2p_l14632_82ed51ca5c_88
                                        value_91 = local_t2p_l14629_f3a3291563_31.get()
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        value_93 = len(value_92.cells)
                                        value_94 = int(value_93) & ((1 << 64) - 1)
                                        value_95 = float(value_94)
                                        value_96 = value_90 < value_95
                                        value_97 = value_96
                                    finally:
                                        _roots.heap.poll()
                                    if not value_97:
                                        break
                                    try:
                                        def value_98():
                                            nonlocal local_t2p_l14626_e3e181570a_18, local_t2p_l14627_fe8c27842a_19, local_t2p_l14630_f48be5d860_38, local_t2p_l14632_82ed51ca5c_88
                                            try:
                                                value_99 = local_t2p_l14627_fe8c27842a_19
                                                value_100 = value_99 * 8.0
                                                value_101 = local_t2p_l14629_f3a3291563_31.get()
                                                if value_101 is None:
                                                    raise PortableFault(1, None)
                                                value_102 = value_101.get()
                                                value_103 = local_t2p_l14632_82ed51ca5c_88
                                                value_104 = value_103
                                                if math.isnan(value_104):
                                                    value_104 = 0
                                                elif math.isinf(value_104):
                                                    value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                                else:
                                                    value_104 = int(value_104)
                                                value_105 = int(value_104) & ((1 << 64) - 1)
                                                if value_105 < 0 or value_105 >= len(value_102.cells):
                                                    raise PortableFault(1, None)
                                                value_106 = value_102.cells[value_105].get()
                                                value_107 = value_106 - 48.0
                                                value_108 = value_100 + value_107
                                                local_t2p_l14627_fe8c27842a_19 = value_108
                                            finally:
                                                _roots.heap.poll()
                                        value_98()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_109():
                                            nonlocal local_t2p_l14626_e3e181570a_18, local_t2p_l14627_fe8c27842a_19, local_t2p_l14630_f48be5d860_38, local_t2p_l14632_82ed51ca5c_88
                                            try:
                                                value_110 = local_t2p_l14632_82ed51ca5c_88
                                                value_111 = value_110 + 1.0
                                                local_t2p_l14632_82ed51ca5c_88 = value_111
                                            finally:
                                                _roots.heap.poll()
                                        value_109()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    with _roots.heap.statement_context:
                        value_112 = local_t2p_l14625_89d9f1a102_5.get()
                        _roots.operands[-1].append(value_112)
                        value_113 = _storage._read_tag_37f69ecb266d05(value_112, _roots.operands[-1])
                        value_114 = value_113 == 3
                        if value_114:
                            try:
                                value_115 = local_t2p_l14625_89d9f1a102_5.get()
                                if value_115.tag != 3:
                                    raise PortableFault(1, None)
                                value_116 = value_115._read(0)
                                local_t2p_l14627_fe8c27842a_19 = value_116
                            finally:
                                _roots.heap.poll()
                        else:
                            with _roots.heap.statement_context:
                                value_117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                _roots.operands[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _roots.operands[-1].append(value_118)
                                value_119 = _Cell("ERR_INVALID_ARG_TYPE")
                                _roots.operands[-1].append(value_119)
                                value_120 = local_t2p_l14624_c80c95994b_2.get()
                                value_121 = "The \"" + value_120
                                value_122 = value_121 + "\" "
                                value_123 = local_t2p_l14626_e3e181570a_18
                                value_124 = value_122 + value_123
                                value_125 = value_124 + " must be of type number. Received "
                                value_126 = local_t2p_l14625_89d9f1a102_5.get()
                                _roots.operands[-1].append(value_126)
                                value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                _roots.operands[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _roots.operands[-1].append(value_128)
                                value_129 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_128)
                                value_130 = value_125 + value_129
                                value_131 = value_130 + ""
                                value_132 = _Cell(value_131)
                                _roots.operands[-1].append(value_132)
                                value_133 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_118, value_119, value_132)
                                _roots.operands[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _roots.operands[-1].append(value_134)
                                value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_134)
                                _roots.operands[-1].append(value_135)
                            try:
                                return 0.0
                            finally:
                                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_136 = local_t2p_l14627_fe8c27842a_19
                value_137 = _Cell(value_136)
                _roots.operands[-1].append(value_137)
                value_138 = fn_t2p_rt_node_fs_options_ts_integral_1495__f3e6553839(state, value_137)
                value_139 = _roots.keep(not (value_138))
                if value_139:
                    with _roots.heap.statement_context:
                        value_140 = local_t2p_l14624_c80c95994b_2.get()
                        value_141 = _Cell(value_140)
                        _roots.operands[-1].append(value_141)
                        value_142 = _Cell("an integer")
                        _roots.operands[-1].append(value_142)
                        value_143 = local_t2p_l14627_fe8c27842a_19
                        value_144 = _Cell(value_143)
                        _roots.operands[-1].append(value_144)
                        value_145 = fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a(state, value_141, value_142, value_144)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_146 = local_t2p_l14627_fe8c27842a_19
                value_147 = value_146 < 0.0
                value_148 = value_147
                if not value_147:
                    value_149 = local_t2p_l14627_fe8c27842a_19
                    value_150 = value_149 > 4294967295.0
                    value_148 = value_150
                if value_148:
                    with _roots.heap.statement_context:
                        value_151 = local_t2p_l14624_c80c95994b_2.get()
                        value_152 = _Cell(value_151)
                        _roots.operands[-1].append(value_152)
                        value_153 = _Cell(">= 0 && <= 4294967295")
                        _roots.operands[-1].append(value_153)
                        value_154 = local_t2p_l14627_fe8c27842a_19
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        value_156 = fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a(state, value_152, value_153, value_155)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_157 = local_t2p_l14627_fe8c27842a_19
                value_158 = value_157 > 511.0
                if value_158:
                    with _roots.heap.statement_context:
                        value_159 = _Cell("t2p: file modes beyond the permission bits require their native profile")
                        _roots.operands[-1].append(value_159)
                        value_160 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_159)
                        _roots.operands[-1].append(value_160)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_161 = local_t2p_l14627_fe8c27842a_19
                return value_161
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_options_ts_exclusiveFlags_b158355569 = False
def fn_t2p_rt_node_fs_options_ts_exclusiveFlags_b158355569(state, local_t2p_l14633_b3415a311a_0) -> None:
    "Generated function: fn_t2p_rt_node_fs_options_ts_exclusiveFlags_b158355569"
    global _linked_fn_t2p_rt_node_fs_options_ts_exclusiveFlags_b158355569, unit_73e301235121, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_fs_options_ts_exclusiveFlags_b158355569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_fs_options_ts_exclusiveFlags_b158355569 = True
    with state._heap.frame(state, (local_t2p_l14633_b3415a311a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14633_b3415a311a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l14633_b3415a311a_0.get()
                        _roots.operands[-1].append(value_5)
                        if value_5.tag != 3:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = fn_t2p_rt_node_fs_options_ts_integral_1495__f3e6553839(state, value_7)
                        value_9 = _roots.keep(not (value_8))
                        if value_9:
                            with _roots.heap.statement_context:
                                value_10 = _Cell("flags")
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell("an integer")
                                _roots.operands[-1].append(value_11)
                                value_12 = local_t2p_l14633_b3415a311a_0.get()
                                _roots.operands[-1].append(value_12)
                                if value_12.tag != 3:
                                    raise PortableFault(1, None)
                                value_13 = value_12._read(0)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a(state, value_10, value_11, value_14)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l14633_b3415a311a_0.get()
                        _roots.operands[-1].append(value_16)
                        if value_16.tag != 3:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        value_18 = _roots.keep(-(2147483648.0))
                        value_19 = value_17 < value_18
                        value_20 = value_19
                        if not value_19:
                            value_21 = local_t2p_l14633_b3415a311a_0.get()
                            _roots.operands[-1].append(value_21)
                            if value_21.tag != 3:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            value_23 = value_22 > 2147483647.0
                            value_20 = value_23
                        if value_20:
                            with _roots.heap.statement_context:
                                value_24 = _Cell("flags")
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(">= -2147483648 && <= 2147483647")
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l14633_b3415a311a_0.get()
                                _roots.operands[-1].append(value_26)
                                if value_26.tag != 3:
                                    raise PortableFault(1, None)
                                value_27 = value_26._read(0)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = fn_t2p_rt_node_fs_options_ts_outOfRange_125_5d2da2e37a(state, value_24, value_25, value_28)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_30 = _Cell("t2p: numeric open flags require their native platform constants")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_30)
                        _roots.operands[-1].append(value_31)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l14633_b3415a311a_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._read_tag_37f69ecb266d05(value_32, _roots.operands[-1])
                value_34 = value_33 == 0
                value_35 = value_34
                if not value_34:
                    value_36 = local_t2p_l14633_b3415a311a_0.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = _storage._read_tag_37f69ecb266d05(value_36, _roots.operands[-1])
                    value_38 = value_37 == 1
                    value_35 = value_38
                if value_35:
                    with _roots.heap.statement_context:
                        value_39 = _Cell("t2p: openSync flag 'r' requires its admitted native disposition")
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_39)
                        _roots.operands[-1].append(value_40)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l14633_b3415a311a_0.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                value_43 = value_42 == 4
                if value_43:
                    try:
                        value_44 = local_t2p_l14633_b3415a311a_0.get()
                        if value_44.tag != 4:
                            raise PortableFault(1, None)
                        value_45 = value_44._read(0)
                        local_t2p_l14634_1eaf281ef6_45 = value_45
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_47 = local_t2p_l14634_1eaf281ef6_45
                        value_48 = value_47 == "wx"
                        value_49 = value_48
                        if not value_48:
                            value_50 = local_t2p_l14634_1eaf281ef6_45
                            value_51 = value_50 == "xw"
                            value_49 = value_51
                        if value_49:
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l14634_1eaf281ef6_45
                        value_53 = value_52 == "r"
                        value_54 = value_53
                        if not value_53:
                            value_55 = local_t2p_l14634_1eaf281ef6_45
                            value_56 = value_55 == "rs"
                            value_54 = value_56
                        value_57 = value_54
                        if not value_54:
                            value_58 = local_t2p_l14634_1eaf281ef6_45
                            value_59 = value_58 == "sr"
                            value_57 = value_59
                        value_60 = value_57
                        if not value_57:
                            value_61 = local_t2p_l14634_1eaf281ef6_45
                            value_62 = value_61 == "r+"
                            value_60 = value_62
                        value_63 = value_60
                        if not value_60:
                            value_64 = local_t2p_l14634_1eaf281ef6_45
                            value_65 = value_64 == "rs+"
                            value_63 = value_65
                        value_66 = value_63
                        if not value_63:
                            value_67 = local_t2p_l14634_1eaf281ef6_45
                            value_68 = value_67 == "sr+"
                            value_66 = value_68
                        value_69 = value_66
                        if not value_66:
                            value_70 = local_t2p_l14634_1eaf281ef6_45
                            value_71 = value_70 == "w"
                            value_69 = value_71
                        value_72 = value_69
                        if not value_69:
                            value_73 = local_t2p_l14634_1eaf281ef6_45
                            value_74 = value_73 == "w+"
                            value_72 = value_74
                        value_75 = value_72
                        if not value_72:
                            value_76 = local_t2p_l14634_1eaf281ef6_45
                            value_77 = value_76 == "wx+"
                            value_75 = value_77
                        value_78 = value_75
                        if not value_75:
                            value_79 = local_t2p_l14634_1eaf281ef6_45
                            value_80 = value_79 == "xw+"
                            value_78 = value_80
                        value_81 = value_78
                        if not value_78:
                            value_82 = local_t2p_l14634_1eaf281ef6_45
                            value_83 = value_82 == "a"
                            value_81 = value_83
                        value_84 = value_81
                        if not value_81:
                            value_85 = local_t2p_l14634_1eaf281ef6_45
                            value_86 = value_85 == "ax"
                            value_84 = value_86
                        value_87 = value_84
                        if not value_84:
                            value_88 = local_t2p_l14634_1eaf281ef6_45
                            value_89 = value_88 == "xa"
                            value_87 = value_89
                        value_90 = value_87
                        if not value_87:
                            value_91 = local_t2p_l14634_1eaf281ef6_45
                            value_92 = value_91 == "as"
                            value_90 = value_92
                        value_93 = value_90
                        if not value_90:
                            value_94 = local_t2p_l14634_1eaf281ef6_45
                            value_95 = value_94 == "sa"
                            value_93 = value_95
                        value_96 = value_93
                        if not value_93:
                            value_97 = local_t2p_l14634_1eaf281ef6_45
                            value_98 = value_97 == "a+"
                            value_96 = value_98
                        value_99 = value_96
                        if not value_96:
                            value_100 = local_t2p_l14634_1eaf281ef6_45
                            value_101 = value_100 == "ax+"
                            value_99 = value_101
                        value_102 = value_99
                        if not value_99:
                            value_103 = local_t2p_l14634_1eaf281ef6_45
                            value_104 = value_103 == "xa+"
                            value_102 = value_104
                        value_105 = value_102
                        if not value_102:
                            value_106 = local_t2p_l14634_1eaf281ef6_45
                            value_107 = value_106 == "as+"
                            value_105 = value_107
                        value_108 = value_105
                        if not value_105:
                            value_109 = local_t2p_l14634_1eaf281ef6_45
                            value_110 = value_109 == "sa+"
                            value_108 = value_110
                        if value_108:
                            with _roots.heap.statement_context:
                                value_111 = local_t2p_l14634_1eaf281ef6_45
                                value_112 = "t2p: openSync flag '" + value_111
                                value_113 = value_112 + "' requires its admitted native disposition"
                                value_114 = _Cell(value_113)
                                _roots.operands[-1].append(value_114)
                                value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_114)
                                _roots.operands[-1].append(value_115)
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = _Cell("ERR_INVALID_ARG_VALUE")
                _roots.operands[-1].append(value_118)
                value_119 = local_t2p_l14633_b3415a311a_0.get()
                _roots.operands[-1].append(value_119)
                value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6(state, value_121)
                value_123 = "The argument 'flags' is invalid. Received " + value_122
                value_124 = value_123 + ""
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                value_126 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_117, value_118, value_125)
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_127)
                _roots.operands[-1].append(value_128)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_options_ts_encodingInspec_a4bbaec9f1 = False
def fn_t2p_rt_node_fs_options_ts_encodingInspec_a4bbaec9f1(state, local_t2p_l14635_a1d94cdd76_0) -> str:
    "Generated function: fn_t2p_rt_node_fs_options_ts_encodingInspec_a4bbaec9f1"
    global _linked_fn_t2p_rt_node_fs_options_ts_encodingInspec_a4bbaec9f1, unit_b469c5e5fcf3, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_fs_options_ts_encodingInspec_a4bbaec9f1:
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_fs_options_ts_encodingInspec_a4bbaec9f1 = True
    with state._heap.frame(state, (local_t2p_l14635_a1d94cdd76_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14635_a1d94cdd76_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l14635_a1d94cdd76_0.get()
                        _roots.operands[-1].append(value_5)
                        if value_5.tag != 3:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeRangeReceive_9e55d308f3(state, value_7)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l14635_a1d94cdd76_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 1
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l14635_a1d94cdd76_0.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                    value_15 = value_14 == 0
                    value_12 = value_15
                if value_12:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l14635_a1d94cdd76_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_18)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l14635_a1d94cdd76_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_rt_node_fs_options_ts_inspected_527__0e517c58f6(state, value_22)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, local_t2p_l14636_33f016f5e8_0) -> str:
    "Generated function: fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758"
    with state._heap.frame(state, (local_t2p_l14636_33f016f5e8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14636_33f016f5e8_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l14637_605c7e901b_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l14637_605c7e901b_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l14638_8913f33c8d_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14639_33ca743bd5_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l14639_33ca743bd5_9
                            value_12 = local_t2p_l14638_8913f33c8d_8.get()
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
                                value_19 = local_t2p_l14638_8913f33c8d_8.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l14639_33ca743bd5_9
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
                                value_25 = value_24 >= 65.0
                                value_26 = value_25
                                if value_25:
                                    value_27 = local_t2p_l14638_8913f33c8d_8.get()
                                    _roots.operands[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _roots.operands[-1].append(value_28)
                                    value_29 = local_t2p_l14639_33ca743bd5_9
                                    value_30 = _roots.keep(value_29)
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
                                    value_33 = value_32 <= 90.0
                                    value_26 = value_33
                                if value_26:
                                    try:
                                        value_34 = None
                                        try:
                                            value_36 = local_t2p_l14638_8913f33c8d_8.get()
                                            if value_36 is None:
                                                raise PortableFault(1, None)
                                            value_37 = value_36.get()
                                            value_35 = value_37
                                        except PortableFault as value_38:
                                            value_34 = value_38
                                            value_35 = None
                                        value_39 = local_t2p_l14639_33ca743bd5_9
                                        value_40 = value_39
                                        if math.isnan(value_40):
                                            value_40 = 0
                                        elif math.isinf(value_40):
                                            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                        else:
                                            value_40 = int(value_40)
                                        value_41 = int(value_40) & ((1 << 64) - 1)
                                        value_42 = local_t2p_l14638_8913f33c8d_8.get()
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        value_44 = local_t2p_l14639_33ca743bd5_9
                                        value_45 = value_44
                                        if math.isnan(value_45):
                                            value_45 = 0
                                        elif math.isinf(value_45):
                                            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                        else:
                                            value_45 = int(value_45)
                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                        if value_46 < 0 or value_46 >= len(value_43.cells):
                                            raise PortableFault(1, None)
                                        value_47 = value_43.cells[value_46].get()
                                        value_48 = value_47 + 32.0
                                        if value_34 is not None:
                                            raise value_34
                                        if value_41 < 0 or value_41 >= len(value_35.cells):
                                            raise PortableFault(1, None)
                                        value_35.cells[value_41].value = value_48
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
                                value_49 = local_t2p_l14639_33ca743bd5_9
                                value_50 = value_49 + 1.0
                                local_t2p_l14639_33ca743bd5_9 = value_50
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_51 = local_t2p_l14638_8913f33c8d_8.get()
                _roots.operands[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _roots.operands[-1].append(value_52)
                value_53 = _roots.keep(0.0)
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                value_55 = local_t2p_l14638_8913f33c8d_8.get()
                _roots.operands[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _roots.operands[-1].append(value_56)
                value_57 = _roots.keep(len(value_56.cells))
                value_58 = int(value_57) & ((1 << 64) - 1)
                value_59 = float(value_58)
                value_60 = _roots.keep(value_59)
                if math.isnan(value_60):
                    value_60 = 0
                elif math.isinf(value_60):
                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                else:
                    value_60 = int(value_60)
                value_61 = int(value_60) & ((1 << 64) - 1)
                if value_54 < 0 or value_61 < value_54 or value_61 > len(value_52.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_62 = _roots.keep(bytearray())
                for value_63 in range(value_54, value_61):
                    value_64 = _roots.keep(value_52.cells[value_63].get())
                    if not (0 <= value_64 <= 65535) or int(value_64) != value_64:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_65 = _roots.keep(int(value_64))
                    value_62.append(value_65 & 255)
                    value_62.append(value_65 >> 8)
                try:
                    value_66 = value_62.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_66
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fs_options_ts_validEncoding__c59df79a2e = False
def fn_t2p_rt_node_fs_options_ts_validEncoding__c59df79a2e(state, local_t2p_l14640_963381520f_0) -> None:
    "Generated function: fn_t2p_rt_node_fs_options_ts_validEncoding__c59df79a2e"
    global _linked_fn_t2p_rt_node_fs_options_ts_validEncoding__c59df79a2e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_fs_options_ts_validEncoding__c59df79a2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_fs_options_ts_validEncoding__c59df79a2e = True
    with state._heap.frame(state, (local_t2p_l14640_963381520f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14640_963381520f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_4)
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l14640_963381520f_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 4
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l14640_963381520f_0.get()
                        _roots.operands[-1].append(value_10)
                        if value_10.tag != 4:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = fn_t2p_rt_node_fs_options_ts_encodingName_4_a9285cd758(state, value_12)
                        local_t2p_l14641_a50fd958d0_13 = value_13
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l14641_a50fd958d0_13
                        value_16 = value_15 == "utf8"
                        value_17 = value_16
                        if not value_16:
                            value_18 = local_t2p_l14641_a50fd958d0_13
                            value_19 = value_18 == "utf-8"
                            value_17 = value_19
                        value_20 = value_17
                        if not value_17:
                            value_21 = local_t2p_l14641_a50fd958d0_13
                            value_22 = value_21 == "UTF8"
                            value_20 = value_22
                        value_23 = value_20
                        if not value_20:
                            value_24 = local_t2p_l14641_a50fd958d0_13
                            value_25 = value_24 == "UTF-8"
                            value_23 = value_25
                        value_26 = value_23
                        if not value_23:
                            value_27 = local_t2p_l14641_a50fd958d0_13
                            value_28 = value_27 == "ascii"
                            value_26 = value_28
                        value_29 = value_26
                        if not value_26:
                            value_30 = local_t2p_l14641_a50fd958d0_13
                            value_31 = value_30 == "latin1"
                            value_29 = value_31
                        value_32 = value_29
                        if not value_29:
                            value_33 = local_t2p_l14641_a50fd958d0_13
                            value_34 = value_33 == "binary"
                            value_32 = value_34
                        value_35 = value_32
                        if not value_32:
                            value_36 = local_t2p_l14641_a50fd958d0_13
                            value_37 = value_36 == "hex"
                            value_35 = value_37
                        value_38 = value_35
                        if not value_35:
                            value_39 = local_t2p_l14641_a50fd958d0_13
                            value_40 = value_39 == "base64"
                            value_38 = value_40
                        value_41 = value_38
                        if not value_38:
                            value_42 = local_t2p_l14641_a50fd958d0_13
                            value_43 = value_42 == "base64url"
                            value_41 = value_43
                        value_44 = value_41
                        if not value_41:
                            value_45 = local_t2p_l14641_a50fd958d0_13
                            value_46 = value_45 == "ucs2"
                            value_44 = value_46
                        value_47 = value_44
                        if not value_44:
                            value_48 = local_t2p_l14641_a50fd958d0_13
                            value_49 = value_48 == "ucs-2"
                            value_47 = value_49
                        value_50 = value_47
                        if not value_47:
                            value_51 = local_t2p_l14641_a50fd958d0_13
                            value_52 = value_51 == "utf16le"
                            value_50 = value_52
                        value_53 = value_50
                        if not value_50:
                            value_54 = local_t2p_l14641_a50fd958d0_13
                            value_55 = value_54 == "utf-16le"
                            value_53 = value_55
                        if value_53:
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell("ERR_INVALID_ARG_VALUE")
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l14640_963381520f_0.get()
                _roots.operands[-1].append(value_59)
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = fn_t2p_rt_node_fs_options_ts_encodingInspec_a4bbaec9f1(state, value_61)
                value_63 = "The argument 'encoding' is invalid encoding. Received " + value_62
                value_64 = value_63 + ""
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_57, value_58, value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_67)
                _roots.operands[-1].append(value_68)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_options_ts_nodeFilesystem_bd34220764(state, local_t2p_l14642_7c8d3ddc08_0) -> str:
    "Generated function: fn_t2p_rt_node_fs_options_ts_nodeFilesystem_bd34220764"
    with state._heap.frame(state, (local_t2p_l14642_7c8d3ddc08_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14642_7c8d3ddc08_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l14642_7c8d3ddc08_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6.tag != 4:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    value_8 = value_7 == "a"
                    value_9 = value_8
                    if not value_8:
                        value_10 = local_t2p_l14642_7c8d3ddc08_0.get()
                        _roots.operands[-1].append(value_10)
                        if value_10.tag != 4:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = value_11 == "w"
                        value_9 = value_12
                    value_13 = value_9
                    if not value_9:
                        value_14 = local_t2p_l14642_7c8d3ddc08_0.get()
                        _roots.operands[-1].append(value_14)
                        if value_14.tag != 4:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        value_16 = value_15 == "wx"
                        value_13 = value_16
                    value_17 = value_13
                    if not value_13:
                        value_18 = local_t2p_l14642_7c8d3ddc08_0.get()
                        _roots.operands[-1].append(value_18)
                        if value_18.tag != 4:
                            raise PortableFault(1, None)
                        value_19 = value_18._read(0)
                        value_20 = value_19 == "xw"
                        value_17 = value_20
                    value_21 = value_17
                    if not value_17:
                        value_22 = local_t2p_l14642_7c8d3ddc08_0.get()
                        _roots.operands[-1].append(value_22)
                        if value_22.tag != 4:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(0)
                        value_24 = value_23 == "r+"
                        value_21 = value_24
                    value_25 = value_21
                    if not value_21:
                        value_26 = local_t2p_l14642_7c8d3ddc08_0.get()
                        _roots.operands[-1].append(value_26)
                        if value_26.tag != 4:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        value_28 = value_27 == "r"
                        value_25 = value_28
                    value_5 = value_25
                if value_5:
                    try:
                        value_29 = local_t2p_l14642_7c8d3ddc08_0.get()
                        if value_29.tag != 4:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        return value_30
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_31 = local_t2p_l14642_7c8d3ddc08_0.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = fn_t2p_rt_node_fs_options_ts_exclusiveFlags_b158355569(state, value_33)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
