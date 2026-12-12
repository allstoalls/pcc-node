# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_node_environment_ts_nativeText_48_2930c776c2(state, local_t2p_l8078_b1caf3b4be_0) -> str:
    "Generated function: fn_t2p_rt_node_environment_ts_nativeText_48_2930c776c2"
    with state._heap.frame(state, (local_t2p_l8078_b1caf3b4be_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l8078_b1caf3b4be_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l8079_225acbde76_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l8079_225acbde76_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l8080_24722d97e5_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8081_241b37559f_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l8081_241b37559f_9
                            value_12 = local_t2p_l8080_24722d97e5_8.get()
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
                                value_19 = local_t2p_l8080_24722d97e5_8.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l8081_241b37559f_9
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
                                value_25 = value_24 == 0.0
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = local_t2p_l8080_24722d97e5_8.get()
                                        _roots.operands[-1].append(value_26)
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        _roots.operands[-1].append(value_27)
                                        value_28 = _roots.keep(0.0)
                                        if math.isnan(value_28):
                                            value_28 = 0
                                        elif math.isinf(value_28):
                                            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                        else:
                                            value_28 = int(value_28)
                                        value_29 = int(value_28) & ((1 << 64) - 1)
                                        value_30 = local_t2p_l8081_241b37559f_9
                                        value_31 = _roots.keep(value_30)
                                        if math.isnan(value_31):
                                            value_31 = 0
                                        elif math.isinf(value_31):
                                            value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                        else:
                                            value_31 = int(value_31)
                                        value_32 = int(value_31) & ((1 << 64) - 1)
                                        if value_29 < 0 or value_32 < value_29 or value_32 > len(value_27.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_33 = _roots.keep(bytearray())
                                        for value_34 in range(value_29, value_32):
                                            value_35 = _roots.keep(value_27.cells[value_34].get())
                                            if not (0 <= value_35 <= 65535) or int(value_35) != value_35:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_36 = _roots.keep(int(value_35))
                                            value_33.append(value_36 & 255)
                                            value_33.append(value_36 >> 8)
                                        try:
                                            value_37 = value_33.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        return value_37
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_38 = local_t2p_l8081_241b37559f_9
                                value_39 = value_38 + 1.0
                                local_t2p_l8081_241b37559f_9 = value_39
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_40 = local_t2p_l8078_b1caf3b4be_0.get()
                return value_40
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9 = False
def fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9(state, local_t2p_l8082_a618616cd7_0):
    "Generated function: fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9"
    global _linked_fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9, unit_8bbb157562b1, unit_a3f5c78ce292, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9 = True
    with state._heap.frame(state, (local_t2p_l8082_a618616cd7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8082_a618616cd7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 4
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_5)
                        _roots.operands[0].append(value_5)
                        return value_5
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8082_a618616cd7_0.get()
                _roots.operands[-1].append(value_6)
                if value_6.tag != 4:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_node_environment_ts_nativeText_48_2930c776c2(state, value_8)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l8083_cb4dca2e9b_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l8083_cb4dca2e9b_11.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                if value_15:
                    value_17 = local_t2p_l8083_cb4dca2e9b_11.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_20)
                    _roots.operands[-1].append(value_21)
                    value_16 = value_21
                else:
                    value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_22)
                    value_16 = value_22
                _roots.operands[0].append(value_16)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875 = False
def fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875(state, local_t2p_l8084_faf0db90e5_0, local_t2p_l8085_8d279ac1e8_1) -> None:
    "Generated function: fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875"
    global _linked_fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875, unit_afafec92a2a5, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875 = True
    with state._heap.frame(state, (local_t2p_l8084_faf0db90e5_0, local_t2p_l8085_8d279ac1e8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8084_faf0db90e5_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_5)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_environment_ts_nativeText_48_2930c776c2(state, value_7)
                local_t2p_l8086_706fb9d782_8 = value_8
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8085_8d279ac1e8_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_12)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_node_environment_ts_nativeText_48_2930c776c2(state, value_14)
                local_t2p_l8087_85de5c1a13_15 = value_15
            with _roots.heap.statement_context:
                value_17 = local_t2p_l8086_706fb9d782_8
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l8087_85de5c1a13_15
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_9e83e52983(state, value_18, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_environment_ts_remove_1248___84781e5903 = False
def fn_t2p_rt_node_environment_ts_remove_1248___84781e5903(state, local_t2p_l8088_5441bc94c8_0) -> bool:
    "Generated function: fn_t2p_rt_node_environment_ts_remove_1248___84781e5903"
    global _linked_fn_t2p_rt_node_environment_ts_remove_1248___84781e5903, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_environment_ts_remove_1248___84781e5903:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_environment_ts_remove_1248___84781e5903 = True
    with state._heap.frame(state, (local_t2p_l8088_5441bc94c8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8088_5441bc94c8_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l8088_5441bc94c8_0.get()
                        _roots.operands[-1].append(value_5)
                        if value_5.tag != 4:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = fn_t2p_rt_node_environment_ts_nativeText_48_2930c776c2(state, value_7)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_6407c1cdc9(state, value_9)
                else:
                    pass
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61 = False
def fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61(state, local_t2p_l8089_003a3fe9a7_0, local_t2p_l8090_4fbfaffebe_1, local_t2p_l8091_2042a139ea_2, local_t2p_l8092_b41a597ed0_3) -> None:
    "Generated function: fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61"
    global _linked_fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61 = True
    with state._heap.frame(state, (local_t2p_l8089_003a3fe9a7_0, local_t2p_l8090_4fbfaffebe_1, local_t2p_l8091_2042a139ea_2, local_t2p_l8092_b41a597ed0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8092_b41a597ed0_3.get()
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("ERR_INVALID_OBJECT_DEFINE_PROPERTY")
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("'process.env' does not accept an accessor(getter/setter) descriptor")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_7, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_11)
                        _roots.operands[-1].append(value_12)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l8091_2042a139ea_2.get()
                value_14 = _roots.keep(not (value_13))
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("ERR_INVALID_OBJECT_DEFINE_PROPERTY")
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell("'process.env' only accepts a configurable, writable, and enumerable data descriptor")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_16, value_17, value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_20)
                        _roots.operands[-1].append(value_21)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8089_003a3fe9a7_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l8090_4fbfaffebe_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875(state, value_24, value_27)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36 = False
def fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36(state):
    "Generated function: fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36"
    global _linked_fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_1)
                local_t2p_l8093_ca107e7dd0_1 = _roots.bind(_Cell(value_1))
            with _roots.heap.statement_context:
                value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l8094_10949e45de_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = local_t2p_l8093_ca107e7dd0_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 == 6
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l8094_10949e45de_3.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                    value_11 = value_10 == 6
                    value_8 = value_11
                if value_8:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l8093_ca107e7dd0_1.get()
                        _roots.operands[-1].append(value_12)
                        if value_12.tag != 6:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        _roots.operands[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                        _roots.operands[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _roots.operands[-1].append(value_16)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_17 = _Cell("constructor")
                                _roots.operands[-1].append(value_17)
                                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_19)
                                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_21)
                                value_22 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_18, value_19, value_20, value_21, False, False, True, True, "Node environment constructor"))
                                local_t2p_l8095_94cb069e31_22 = _roots.bind(_Cell(value_22))
                            value_24 = _roots.keep(local_t2p_l8095_94cb069e31_22)
                            value_25 = _roots.keep(value_24)
                        value_26 = _roots.keep(value_16.capacity)
                        try:
                            value_16.cells.append(_Cell(value_25))
                            value_27 = _roots.keep(len(value_16.cells))
                            value_16.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                            if value_16.capacity != value_26:
                                value_16.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    try:
                        value_28 = None
                        try:
                            value_30 = local_t2p_l8094_10949e45de_3.get()
                            if value_30.tag != 6:
                                raise PortableFault(1, None)
                            value_31 = value_30._read(0)
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_29 = value_32
                        except PortableFault as value_33:
                            value_28 = value_33
                            value_29 = None
                        value_34 = local_t2p_l8093_ca107e7dd0_1.get()
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        if value_28 is not None:
                            raise value_28
                        value_29._cell(0).value = _storage._store_37f69ecb266d05(value_29._cell(0).value, value_35)
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_36 = _roots.keep(None)
                        try:
                            value_38 = local_t2p_l8094_10949e45de_3.get()
                            _roots.operands[-1].append(value_38)
                            if value_38.tag != 6:
                                raise PortableFault(1, None)
                            value_39 = value_38._read(0)
                            _roots.operands[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _roots.operands[-1].append(value_40)
                            value_37 = value_40
                        except PortableFault as value_41:
                            value_36 = value_41
                            value_37 = None
                        def value_42():
                            def invoke(argument0):
                                return fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9(state, _Cell(argument0))
                            def clone():
                                return value_42()
                            return _Function(fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9, invoke, clone, state._function_code(fn_t2p_rt_node_environment_ts_read_692____92aecb5aa9), (state, ))
                        value_43 = _roots.keep(value_42())
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        def value_45():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_45()
                            return _Function(fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875, invoke, clone, state._function_code(fn_t2p_rt_node_environment_ts_write_912____cbd1ce0875), (state, ))
                        value_46 = _roots.keep(value_45())
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        def value_48():
                            def invoke(argument0):
                                return fn_t2p_rt_node_environment_ts_remove_1248___84781e5903(state, _Cell(argument0))
                            def clone():
                                return value_48()
                            return _Function(fn_t2p_rt_node_environment_ts_remove_1248___84781e5903, invoke, clone, state._function_code(fn_t2p_rt_node_environment_ts_remove_1248___84781e5903), (state, ))
                        value_49 = _roots.keep(value_48())
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        def value_51():
                            def invoke(argument0):
                                return fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661(state, _Cell(argument0))
                            def clone():
                                return value_51()
                            return _Function(fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661, invoke, clone, state._function_code(fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661), (state, ))
                        value_52 = _roots.keep(value_51())
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        def value_54():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_54()
                            return _Function(fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61, invoke, clone, state._function_code(fn_t2p_rt_node_environment_ts_define_1387___ec5c673f61), (state, ))
                        value_55 = _roots.keep(value_54())
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(16, [value_44, value_47, value_50, value_53, value_56])
                        _roots.operands[-1].append(value_57)
                        if value_36 is not None:
                            raise value_36
                        value_37._cell(5).value = _storage._store_798546d244897c(value_37._cell(5).value, value_57)
                else:
                    pass
            try:
                value_58 = local_t2p_l8094_10949e45de_3.get()
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661 = False
def fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661(state, local_t2p_l8096_45cc366f12_0):
    "Generated function: fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661"
    global _linked_fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_node_environment_ts_t2p_static_fn_45e6d21661 = True
    with state._heap.frame(state, (local_t2p_l8096_45cc366f12_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_0d5308ee19(state)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            return None
        except _Return as returned:
            return returned.value
