# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
def fn_t2p_rt_console_ts_findUnit_818____c087d4ccaa(state, local_t2p_l7929_359696d6cb_0, local_t2p_l7930_ab8a9dd858_1) -> float:
    "Generated function: fn_t2p_rt_console_ts_findUnit_818____c087d4ccaa"
    with state._heap.frame(state, (local_t2p_l7929_359696d6cb_0, local_t2p_l7930_ab8a9dd858_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7931_773f5dd822_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l7931_773f5dd822_2
                            value_5 = local_t2p_l7929_359696d6cb_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            _roots.heap.poll()
                        if not value_11:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l7929_359696d6cb_0.get()
                                _roots.operands[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l7931_773f5dd822_2
                                value_15 = _roots.keep(value_14)
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                value_18 = local_t2p_l7930_ab8a9dd858_1.get()
                                value_19 = value_17 == value_18
                                if value_19:
                                    try:
                                        value_20 = local_t2p_l7931_773f5dd822_2
                                        return value_20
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
                                value_21 = local_t2p_l7931_773f5dd822_2
                                value_22 = value_21 + 1.0
                                local_t2p_l7931_773f5dd822_2 = value_22
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_23 = -(1.0)
                return value_23
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_console_ts_hasInterpolation_964___0a6d323e9b(state, local_t2p_l7932_c364756c91_0) -> bool:
    "Generated function: fn_t2p_rt_console_ts_hasInterpolation_964___0a6d323e9b"
    with state._heap.frame(state, (local_t2p_l7932_c364756c91_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7933_65564fed4f_1 = 1.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l7933_65564fed4f_1
                            value_4 = local_t2p_l7932_c364756c91_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            _roots.heap.poll()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_11 = local_t2p_l7932_c364756c91_0.get()
                                _roots.operands[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _roots.operands[-1].append(value_12)
                                value_13 = local_t2p_l7933_65564fed4f_1
                                value_14 = value_13 - 1.0
                                value_15 = _roots.keep(value_14)
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_12.cells[value_16].get()
                                value_18 = value_17 == 36.0
                                value_19 = value_18
                                if value_18:
                                    value_20 = local_t2p_l7932_c364756c91_0.get()
                                    _roots.operands[-1].append(value_20)
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    _roots.operands[-1].append(value_21)
                                    value_22 = local_t2p_l7933_65564fed4f_1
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
                                    value_26 = value_25 == 123.0
                                    value_19 = value_26
                                if value_19:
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
                                value_27 = local_t2p_l7933_65564fed4f_1
                                value_28 = value_27 + 1.0
                                local_t2p_l7933_65564fed4f_1 = value_28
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

_linked_fn_t2p_rt_console_ts_inspectPrimitive_1134__4cf27c3d16 = False
def fn_t2p_rt_console_ts_inspectPrimitive_1134__4cf27c3d16(state, local_t2p_l7934_4c47999a01_0) -> str:
    "Generated function: fn_t2p_rt_console_ts_inspectPrimitive_1134__4cf27c3d16"
    global _linked_fn_t2p_rt_console_ts_inspectPrimitive_1134__4cf27c3d16, unit_73e301235121
    if not _linked_fn_t2p_rt_console_ts_inspectPrimitive_1134__4cf27c3d16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_console_ts_inspectPrimitive_1134__4cf27c3d16 = True
    with state._heap.frame(state, (local_t2p_l7934_4c47999a01_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l7934_4c47999a01_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 4
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l7934_4c47999a01_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3(state, value_7)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l7934_4c47999a01_0.get()
                        if value_9.tag != 4:
                            raise PortableFault(1, None)
                        value_10 = value_9._read(0)
                        value_11 = value_10.encode('utf-16-le')
                        def value_12(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_13 = value_12(value_11)
                        local_t2p_l7935_56050ee2b4_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l7935_56050ee2b4_13)
                    value_16 = _roots.keep(value_15)
                local_t2p_l7936_682b4903c5_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l7936_682b4903c5_16.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = _roots.keep(len(value_19.cells))
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 > 10000.0
                if value_23:
                    value_24 = 10000.0
                else:
                    value_25 = local_t2p_l7936_682b4903c5_16.get()
                    _roots.operands[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _roots.keep(len(value_26.cells))
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_24 = value_29
                local_t2p_l7937_b121eb27a6_29 = value_24
            try:
                local_t2p_l7938_870d46c4f5_30 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_32 = local_t2p_l7936_682b4903c5_16.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = _roots.keep(len(value_33.cells))
                value_35 = int(value_34) & ((1 << 64) - 1)
                value_36 = float(value_35)
                value_37 = local_t2p_l7937_b121eb27a6_29
                value_38 = value_36 > value_37
                if value_38:
                    try:
                        value_39 = local_t2p_l7936_682b4903c5_16.get()
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        value_41 = len(value_40.cells)
                        value_42 = int(value_41) & ((1 << 64) - 1)
                        value_43 = float(value_42)
                        value_44 = local_t2p_l7937_b121eb27a6_29
                        value_45 = value_43 - value_44
                        local_t2p_l7939_92ce8b3f10_45 = value_45
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_47 = local_t2p_l7939_92ce8b3f10_45
                                local_t2p_l7940_6e99d247a6_47 = value_47
                            finally:
                                _roots.heap.poll()
                            value_49 = local_t2p_l7940_6e99d247a6_47
                            value_50 = value_49 == 0.0
                            if value_50:
                                value_51 = "0"
                            else:
                                value_52 = local_t2p_l7940_6e99d247a6_47
                                value_53 = _roots.keep(_t2p_float_text(value_52, 64, "Decimal"))
                                value_51 = value_53
                            value_54 = _roots.keep(value_51)
                        value_55 = "... " + value_54
                        value_56 = value_55 + " more character"
                        value_57 = local_t2p_l7939_92ce8b3f10_45
                        value_58 = value_57 > 1.0
                        if value_58:
                            value_59 = "s"
                        else:
                            value_59 = ""
                        value_60 = value_56 + value_59
                        value_61 = value_60 + ""
                        local_t2p_l7938_870d46c4f5_30 = value_61
                else:
                    pass
            try:
                local_t2p_l7941_ba21f5dc26_61 = ""
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l7942_a983d3aace_62 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_64 = local_t2p_l7937_b121eb27a6_29
                value_65 = value_64 > 76.0
                if value_65:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l7943_6ebd6a024f_65 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_67 = local_t2p_l7943_6ebd6a024f_65
                                    value_68 = local_t2p_l7937_b121eb27a6_29
                                    value_69 = value_67 < value_68
                                    value_70 = value_69
                                finally:
                                    _roots.heap.poll()
                                if not value_70:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_71 = local_t2p_l7936_682b4903c5_16.get()
                                        _roots.operands[-1].append(value_71)
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        _roots.operands[-1].append(value_72)
                                        value_73 = local_t2p_l7943_6ebd6a024f_65
                                        value_74 = _roots.keep(value_73)
                                        if math.isnan(value_74):
                                            value_74 = 0
                                        elif math.isinf(value_74):
                                            value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                        else:
                                            value_74 = int(value_74)
                                        value_75 = int(value_74) & ((1 << 64) - 1)
                                        if value_75 < 0 or value_75 >= len(value_72.cells):
                                            raise PortableFault(1, None)
                                        value_76 = value_72.cells[value_75].get()
                                        value_77 = value_76 == 10.0
                                        if value_77:
                                            def value_78():
                                                nonlocal local_t2p_l7937_b121eb27a6_29, local_t2p_l7938_870d46c4f5_30, local_t2p_l7941_ba21f5dc26_61, local_t2p_l7942_a983d3aace_62, local_t2p_l7943_6ebd6a024f_65
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l7942_a983d3aace_62
                                                    value_80 = value_79 > 0.0
                                                    if value_80:
                                                        try:
                                                            value_81 = local_t2p_l7941_ba21f5dc26_61
                                                            value_82 = value_81 + " +\n  "
                                                            local_t2p_l7941_ba21f5dc26_61 = value_82
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_83 = local_t2p_l7941_ba21f5dc26_61
                                                    value_84 = local_t2p_l7936_682b4903c5_16.get()
                                                    _roots.operands[-1].append(value_84)
                                                    if value_84 is None:
                                                        raise PortableFault(1, None)
                                                    value_85 = value_84.get()
                                                    _roots.operands[-1].append(value_85)
                                                    value_86 = local_t2p_l7942_a983d3aace_62
                                                    value_87 = _roots.keep(value_86)
                                                    if math.isnan(value_87):
                                                        value_87 = 0
                                                    elif math.isinf(value_87):
                                                        value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                                                    else:
                                                        value_87 = int(value_87)
                                                    value_88 = int(value_87) & ((1 << 64) - 1)
                                                    value_89 = local_t2p_l7943_6ebd6a024f_65
                                                    value_90 = value_89 + 1.0
                                                    value_91 = _roots.keep(value_90)
                                                    if math.isnan(value_91):
                                                        value_91 = 0
                                                    elif math.isinf(value_91):
                                                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                                    else:
                                                        value_91 = int(value_91)
                                                    value_92 = int(value_91) & ((1 << 64) - 1)
                                                    if value_88 < 0 or value_92 < value_88 or value_92 > len(value_85.cells):
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_93 = _roots.keep(bytearray())
                                                    for value_94 in range(value_88, value_92):
                                                        value_95 = _roots.keep(value_85.cells[value_94].get())
                                                        if not (0 <= value_95 <= 65535) or int(value_95) != value_95:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_96 = _roots.keep(int(value_95))
                                                        value_93.append(value_96 & 255)
                                                        value_93.append(value_96 >> 8)
                                                    try:
                                                        value_97 = value_93.decode('utf-16-le')
                                                    except UnicodeDecodeError:
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_98 = _Cell(value_97)
                                                    _roots.operands[-1].append(value_98)
                                                    value_99 = fn_t2p_rt_console_ts_quoteString_1961____a2acea8fa8(state, value_98)
                                                    value_100 = value_83 + value_99
                                                    local_t2p_l7941_ba21f5dc26_61 = value_100
                                                try:
                                                    value_101 = local_t2p_l7943_6ebd6a024f_65
                                                    value_102 = value_101 + 1.0
                                                    local_t2p_l7942_a983d3aace_62 = value_102
                                                finally:
                                                    _roots.heap.poll()
                                            value_78()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_103 = local_t2p_l7943_6ebd6a024f_65
                                        value_104 = value_103 + 1.0
                                        local_t2p_l7943_6ebd6a024f_65 = value_104
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_105 = local_t2p_l7942_a983d3aace_62
                value_106 = local_t2p_l7937_b121eb27a6_29
                value_107 = value_105 < value_106
                value_108 = value_107
                if not value_107:
                    value_109 = local_t2p_l7937_b121eb27a6_29
                    value_110 = value_109 == 0.0
                    value_108 = value_110
                if value_108:
                    with _roots.heap.statement_context:
                        value_111 = local_t2p_l7942_a983d3aace_62
                        value_112 = value_111 > 0.0
                        if value_112:
                            try:
                                value_113 = local_t2p_l7941_ba21f5dc26_61
                                value_114 = value_113 + " +\n  "
                                local_t2p_l7941_ba21f5dc26_61 = value_114
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_115 = local_t2p_l7941_ba21f5dc26_61
                        value_116 = local_t2p_l7936_682b4903c5_16.get()
                        _roots.operands[-1].append(value_116)
                        if value_116 is None:
                            raise PortableFault(1, None)
                        value_117 = value_116.get()
                        _roots.operands[-1].append(value_117)
                        value_118 = local_t2p_l7942_a983d3aace_62
                        value_119 = _roots.keep(value_118)
                        if math.isnan(value_119):
                            value_119 = 0
                        elif math.isinf(value_119):
                            value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                        else:
                            value_119 = int(value_119)
                        value_120 = int(value_119) & ((1 << 64) - 1)
                        value_121 = local_t2p_l7937_b121eb27a6_29
                        value_122 = _roots.keep(value_121)
                        if math.isnan(value_122):
                            value_122 = 0
                        elif math.isinf(value_122):
                            value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                        else:
                            value_122 = int(value_122)
                        value_123 = int(value_122) & ((1 << 64) - 1)
                        if value_120 < 0 or value_123 < value_120 or value_123 > len(value_117.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_124 = _roots.keep(bytearray())
                        for value_125 in range(value_120, value_123):
                            value_126 = _roots.keep(value_117.cells[value_125].get())
                            if not (0 <= value_126 <= 65535) or int(value_126) != value_126:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_127 = _roots.keep(int(value_126))
                            value_124.append(value_127 & 255)
                            value_124.append(value_127 >> 8)
                        try:
                            value_128 = value_124.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_129 = _Cell(value_128)
                        _roots.operands[-1].append(value_129)
                        value_130 = fn_t2p_rt_console_ts_quoteString_1961____a2acea8fa8(state, value_129)
                        value_131 = value_115 + value_130
                        local_t2p_l7941_ba21f5dc26_61 = value_131
                else:
                    pass
            try:
                value_132 = local_t2p_l7941_ba21f5dc26_61
                value_133 = local_t2p_l7938_870d46c4f5_30
                value_134 = value_132 + value_133
                return value_134
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_console_ts_quoteString_1961____a2acea8fa8(state, local_t2p_l7944_91564f73e1_0) -> str:
    "Generated function: fn_t2p_rt_console_ts_quoteString_1961____a2acea8fa8"
    with state._heap.frame(state, (local_t2p_l7944_91564f73e1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7944_91564f73e1_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l7945_f8797a448f_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l7945_f8797a448f_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l7946_5fce14ce4f_8 = _roots.bind(_Cell(value_8))
            try:
                local_t2p_l7947_6abe2f98c8_9 = "'"
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l7946_5fce14ce4f_8.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(39.0)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_console_ts_findUnit_818____c087d4ccaa(state, value_12, value_13)
                value_15 = value_14 >= 0.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l7946_5fce14ce4f_8.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(34.0)
                    _roots.operands[-1].append(value_19)
                    value_20 = fn_t2p_rt_console_ts_findUnit_818____c087d4ccaa(state, value_18, value_19)
                    value_21 = value_20 < 0.0
                    value_16 = value_21
                if value_16:
                    try:
                        local_t2p_l7947_6abe2f98c8_9 = "\""
                    finally:
                        _roots.heap.poll()
                else:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l7946_5fce14ce4f_8.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(39.0)
                        _roots.operands[-1].append(value_24)
                        value_25 = fn_t2p_rt_console_ts_findUnit_818____c087d4ccaa(state, value_23, value_24)
                        value_26 = value_25 >= 0.0
                        value_27 = value_26
                        if value_26:
                            value_28 = local_t2p_l7946_5fce14ce4f_8.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(96.0)
                            _roots.operands[-1].append(value_30)
                            value_31 = fn_t2p_rt_console_ts_findUnit_818____c087d4ccaa(state, value_29, value_30)
                            value_32 = value_31 < 0.0
                            value_27 = value_32
                        value_33 = value_27
                        if value_27:
                            value_34 = local_t2p_l7946_5fce14ce4f_8.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = fn_t2p_rt_console_ts_hasInterpolation_964___0a6d323e9b(state, value_35)
                            value_37 = _roots.keep(not (value_36))
                            value_33 = value_37
                        if value_33:
                            try:
                                local_t2p_l7947_6abe2f98c8_9 = "`"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_38 = local_t2p_l7947_6abe2f98c8_9
                        value_39 = value_38.encode('utf-16-le')
                        def value_40(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_41 = value_40(value_39)
                        local_t2p_l7948_0ec0de14a6_41 = _roots.bind(_Cell(value_41))
                    finally:
                        _roots.heap.poll()
                    value_43 = _roots.keep(local_t2p_l7948_0ec0de14a6_41)
                    value_44 = _roots.keep(value_43)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _roots.operands[-1].append(value_45)
                value_46 = _roots.keep(0.0)
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_48 = value_45.cells[value_47].get()
                local_t2p_l7949_e28ab1333f_48 = value_48
            try:
                local_t2p_l7950_8049cf60d5_49 = "0123456789ABCDEF"
            finally:
                _roots.heap.poll()
            try:
                value_51 = local_t2p_l7947_6abe2f98c8_9
                local_t2p_l7951_e51704fb56_51 = value_51
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l7952_cacfc82b09_52 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7953_4564c29450_53 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_55 = local_t2p_l7953_4564c29450_53
                            value_56 = local_t2p_l7946_5fce14ce4f_8.get()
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
                            try:
                                value_63 = local_t2p_l7946_5fce14ce4f_8.get()
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                value_65 = local_t2p_l7953_4564c29450_53
                                value_66 = value_65
                                if math.isnan(value_66):
                                    value_66 = 0
                                elif math.isinf(value_66):
                                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                                else:
                                    value_66 = int(value_66)
                                value_67 = int(value_66) & ((1 << 64) - 1)
                                if value_67 < 0 or value_67 >= len(value_64.cells):
                                    raise PortableFault(1, None)
                                value_68 = value_64.cells[value_67].get()
                                local_t2p_l7954_fe5a82550a_68 = value_68
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_70 = local_t2p_l7954_fe5a82550a_68
                                value_71 = local_t2p_l7949_e28ab1333f_48
                                value_72 = value_70 == value_71
                                value_73 = value_72
                                if not value_72:
                                    value_74 = local_t2p_l7954_fe5a82550a_68
                                    value_75 = value_74 == 92.0
                                    value_73 = value_75
                                value_76 = value_73
                                if not value_73:
                                    value_77 = local_t2p_l7954_fe5a82550a_68
                                    value_78 = value_77 < 32.0
                                    value_76 = value_78
                                value_79 = value_76
                                if not value_76:
                                    value_80 = local_t2p_l7954_fe5a82550a_68
                                    value_81 = value_80 > 126.0
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l7954_fe5a82550a_68
                                        value_84 = value_83 < 160.0
                                        value_82 = value_84
                                    value_79 = value_82
                                if value_79:
                                    with _roots.heap.statement_context:
                                        value_85 = local_t2p_l7951_e51704fb56_51
                                        value_86 = local_t2p_l7946_5fce14ce4f_8.get()
                                        _roots.operands[-1].append(value_86)
                                        if value_86 is None:
                                            raise PortableFault(1, None)
                                        value_87 = value_86.get()
                                        _roots.operands[-1].append(value_87)
                                        value_88 = local_t2p_l7952_cacfc82b09_52
                                        value_89 = _roots.keep(value_88)
                                        if math.isnan(value_89):
                                            value_89 = 0
                                        elif math.isinf(value_89):
                                            value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                        else:
                                            value_89 = int(value_89)
                                        value_90 = int(value_89) & ((1 << 64) - 1)
                                        value_91 = local_t2p_l7953_4564c29450_53
                                        value_92 = _roots.keep(value_91)
                                        if math.isnan(value_92):
                                            value_92 = 0
                                        elif math.isinf(value_92):
                                            value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                        else:
                                            value_92 = int(value_92)
                                        value_93 = int(value_92) & ((1 << 64) - 1)
                                        if value_90 < 0 or value_93 < value_90 or value_93 > len(value_87.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_94 = _roots.keep(bytearray())
                                        for value_95 in range(value_90, value_93):
                                            value_96 = _roots.keep(value_87.cells[value_95].get())
                                            if not (0 <= value_96 <= 65535) or int(value_96) != value_96:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_97 = _roots.keep(int(value_96))
                                            value_94.append(value_97 & 255)
                                            value_94.append(value_97 >> 8)
                                        try:
                                            value_98 = value_94.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_99 = value_85 + value_98
                                        local_t2p_l7951_e51704fb56_51 = value_99
                                    with _roots.heap.statement_context:
                                        value_100 = local_t2p_l7954_fe5a82550a_68
                                        value_101 = local_t2p_l7949_e28ab1333f_48
                                        value_102 = value_100 == value_101
                                        if value_102:
                                            def value_103():
                                                nonlocal local_t2p_l7947_6abe2f98c8_9, local_t2p_l7949_e28ab1333f_48, local_t2p_l7950_8049cf60d5_49, local_t2p_l7951_e51704fb56_51, local_t2p_l7952_cacfc82b09_52, local_t2p_l7953_4564c29450_53, local_t2p_l7954_fe5a82550a_68
                                                try:
                                                    value_104 = local_t2p_l7951_e51704fb56_51
                                                    value_105 = local_t2p_l7947_6abe2f98c8_9
                                                    value_106 = "\\" + value_105
                                                    value_107 = value_104 + value_106
                                                    local_t2p_l7951_e51704fb56_51 = value_107
                                                finally:
                                                    _roots.heap.poll()
                                            value_103()
                                        else:
                                            def value_108():
                                                nonlocal local_t2p_l7947_6abe2f98c8_9, local_t2p_l7949_e28ab1333f_48, local_t2p_l7950_8049cf60d5_49, local_t2p_l7951_e51704fb56_51, local_t2p_l7952_cacfc82b09_52, local_t2p_l7953_4564c29450_53, local_t2p_l7954_fe5a82550a_68
                                                with _roots.heap.statement_context:
                                                    value_109 = local_t2p_l7954_fe5a82550a_68
                                                    value_110 = value_109 == 92.0
                                                    if value_110:
                                                        try:
                                                            value_111 = local_t2p_l7951_e51704fb56_51
                                                            value_112 = value_111 + "\\\\"
                                                            local_t2p_l7951_e51704fb56_51 = value_112
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_113 = local_t2p_l7954_fe5a82550a_68
                                                            value_114 = value_113 == 8.0
                                                            if value_114:
                                                                try:
                                                                    value_115 = local_t2p_l7951_e51704fb56_51
                                                                    value_116 = value_115 + "\\b"
                                                                    local_t2p_l7951_e51704fb56_51 = value_116
                                                                finally:
                                                                    _roots.heap.poll()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_117 = local_t2p_l7954_fe5a82550a_68
                                                                    value_118 = value_117 == 9.0
                                                                    if value_118:
                                                                        try:
                                                                            value_119 = local_t2p_l7951_e51704fb56_51
                                                                            value_120 = value_119 + "\\t"
                                                                            local_t2p_l7951_e51704fb56_51 = value_120
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_121 = local_t2p_l7954_fe5a82550a_68
                                                                            value_122 = value_121 == 10.0
                                                                            if value_122:
                                                                                try:
                                                                                    value_123 = local_t2p_l7951_e51704fb56_51
                                                                                    value_124 = value_123 + "\\n"
                                                                                    local_t2p_l7951_e51704fb56_51 = value_124
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_125 = local_t2p_l7954_fe5a82550a_68
                                                                                    value_126 = value_125 == 11.0
                                                                                    if value_126:
                                                                                        def value_127():
                                                                                            nonlocal local_t2p_l7947_6abe2f98c8_9, local_t2p_l7949_e28ab1333f_48, local_t2p_l7950_8049cf60d5_49, local_t2p_l7951_e51704fb56_51, local_t2p_l7952_cacfc82b09_52, local_t2p_l7953_4564c29450_53, local_t2p_l7954_fe5a82550a_68
                                                                                            try:
                                                                                                value_128 = local_t2p_l7951_e51704fb56_51
                                                                                                value_129 = value_128 + "\\v"
                                                                                                local_t2p_l7951_e51704fb56_51 = value_129
                                                                                            finally:
                                                                                                _roots.heap.poll()
                                                                                        value_127()
                                                                                    else:
                                                                                        def value_130():
                                                                                            nonlocal local_t2p_l7947_6abe2f98c8_9, local_t2p_l7949_e28ab1333f_48, local_t2p_l7950_8049cf60d5_49, local_t2p_l7951_e51704fb56_51, local_t2p_l7952_cacfc82b09_52, local_t2p_l7953_4564c29450_53, local_t2p_l7954_fe5a82550a_68
                                                                                            with _roots.heap.statement_context:
                                                                                                value_131 = local_t2p_l7954_fe5a82550a_68
                                                                                                value_132 = value_131 == 12.0
                                                                                                if value_132:
                                                                                                    try:
                                                                                                        value_133 = local_t2p_l7951_e51704fb56_51
                                                                                                        value_134 = value_133 + "\\f"
                                                                                                        local_t2p_l7951_e51704fb56_51 = value_134
                                                                                                    finally:
                                                                                                        _roots.heap.poll()
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_135 = local_t2p_l7954_fe5a82550a_68
                                                                                                        value_136 = value_135 == 13.0
                                                                                                        if value_136:
                                                                                                            try:
                                                                                                                value_137 = local_t2p_l7951_e51704fb56_51
                                                                                                                value_138 = value_137 + "\\r"
                                                                                                                local_t2p_l7951_e51704fb56_51 = value_138
                                                                                                            finally:
                                                                                                                _roots.heap.poll()
                                                                                                        else:
                                                                                                            try:
                                                                                                                value_139 = local_t2p_l7951_e51704fb56_51
                                                                                                                value_140 = local_t2p_l7950_8049cf60d5_49
                                                                                                                value_141 = local_t2p_l7954_fe5a82550a_68
                                                                                                                value_142 = local_t2p_l7954_fe5a82550a_68
                                                                                                                if 16.0 == 0.0:
                                                                                                                    value_143 = float('nan')
                                                                                                                else:
                                                                                                                    try:
                                                                                                                        value_143 = math.fmod(value_142, 16.0)
                                                                                                                    except ValueError:
                                                                                                                        value_143 = float('nan')
                                                                                                                value_144 = value_141 - value_143
                                                                                                                if 16.0 == 0.0:
                                                                                                                    value_145 = float('nan') if value_144 == 0.0 or math.isnan(value_144) else math.copysign(float('inf'), value_144 * math.copysign(1.0, 16.0))
                                                                                                                else:
                                                                                                                    value_145 = value_144 / 16.0
                                                                                                                value_146 = value_145
                                                                                                                if math.isnan(value_146):
                                                                                                                    value_146 = 0
                                                                                                                elif math.isinf(value_146):
                                                                                                                    value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                                                                                                                else:
                                                                                                                    value_146 = int(value_146)
                                                                                                                value_147 = int(value_146) & ((1 << 64) - 1)
                                                                                                                if value_147 < 0 or value_147 >= len(value_140):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_148 = value_140[value_147]
                                                                                                                value_149 = "\\x" + value_148
                                                                                                                value_150 = local_t2p_l7950_8049cf60d5_49
                                                                                                                value_151 = local_t2p_l7954_fe5a82550a_68
                                                                                                                if 16.0 == 0.0:
                                                                                                                    value_152 = float('nan')
                                                                                                                else:
                                                                                                                    try:
                                                                                                                        value_152 = math.fmod(value_151, 16.0)
                                                                                                                    except ValueError:
                                                                                                                        value_152 = float('nan')
                                                                                                                value_153 = value_152
                                                                                                                if math.isnan(value_153):
                                                                                                                    value_153 = 0
                                                                                                                elif math.isinf(value_153):
                                                                                                                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                                                                                                else:
                                                                                                                    value_153 = int(value_153)
                                                                                                                value_154 = int(value_153) & ((1 << 64) - 1)
                                                                                                                if value_154 < 0 or value_154 >= len(value_150):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_155 = value_150[value_154]
                                                                                                                value_156 = value_149 + value_155
                                                                                                                value_157 = value_139 + value_156
                                                                                                                local_t2p_l7951_e51704fb56_51 = value_157
                                                                                                            finally:
                                                                                                                _roots.heap.poll()
                                                                                        value_130()
                                            value_108()
                                    try:
                                        value_158 = local_t2p_l7953_4564c29450_53
                                        value_159 = value_158 + 1.0
                                        local_t2p_l7952_cacfc82b09_52 = value_159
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
                                value_160 = local_t2p_l7953_4564c29450_53
                                value_161 = value_160 + 1.0
                                local_t2p_l7953_4564c29450_53 = value_161
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_162 = local_t2p_l7951_e51704fb56_51
                value_163 = local_t2p_l7946_5fce14ce4f_8.get()
                _roots.operands[-1].append(value_163)
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                _roots.operands[-1].append(value_164)
                value_165 = local_t2p_l7952_cacfc82b09_52
                value_166 = _roots.keep(value_165)
                if math.isnan(value_166):
                    value_166 = 0
                elif math.isinf(value_166):
                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                else:
                    value_166 = int(value_166)
                value_167 = int(value_166) & ((1 << 64) - 1)
                value_168 = local_t2p_l7946_5fce14ce4f_8.get()
                _roots.operands[-1].append(value_168)
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
                _roots.operands[-1].append(value_169)
                value_170 = _roots.keep(len(value_169.cells))
                value_171 = int(value_170) & ((1 << 64) - 1)
                value_172 = float(value_171)
                value_173 = _roots.keep(value_172)
                if math.isnan(value_173):
                    value_173 = 0
                elif math.isinf(value_173):
                    value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                else:
                    value_173 = int(value_173)
                value_174 = int(value_173) & ((1 << 64) - 1)
                if value_167 < 0 or value_174 < value_167 or value_174 > len(value_164.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_175 = _roots.keep(bytearray())
                for value_176 in range(value_167, value_174):
                    value_177 = _roots.keep(value_164.cells[value_176].get())
                    if not (0 <= value_177 <= 65535) or int(value_177) != value_177:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_178 = _roots.keep(int(value_177))
                    value_175.append(value_178 & 255)
                    value_175.append(value_178 >> 8)
                try:
                    value_179 = value_175.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_180 = value_162 + value_179
                value_181 = local_t2p_l7947_6abe2f98c8_9
                value_182 = value_180 + value_181
                return value_182
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_jsonFormat_3138____e8c5d1b095 = False
def fn_t2p_rt_console_ts_jsonFormat_3138____e8c5d1b095(state, local_t2p_l7955_8aedf30841_0) -> str:
    "Generated function: fn_t2p_rt_console_ts_jsonFormat_3138____e8c5d1b095"
    global _linked_fn_t2p_rt_console_ts_jsonFormat_3138____e8c5d1b095, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_be57b8cdc201, unit_de618a50001c
    if not _linked_fn_t2p_rt_console_ts_jsonFormat_3138____e8c5d1b095:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_console_ts_jsonFormat_3138____e8c5d1b095 = True
    with state._heap.frame(state, (local_t2p_l7955_8aedf30841_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_4 = local_t2p_l7955_8aedf30841_0.get()
                            _roots.operands[-1].append(value_4)
                            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                            _roots.operands[-1].append(value_5)
                            value_6 = _Cell(value_5)
                            _roots.operands[-1].append(value_6)
                            value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _roots.operands[-1].append(value_8)
                            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _roots.operands[-1].append(value_10)
                            value_11 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8(state, value_6, value_8, value_10)
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_12)
                            raise _Return(value_13)
                    except _Thrown as value_3:
                        if value_3.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l7956_577e4246f6_13 = _roots.bind(_Cell(value_3.value))
                                try:
                                    value_15 = local_t2p_l7956_577e4246f6_13.get()
                                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                    local_t2p_l7957_bfd9246e2c_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_18 = local_t2p_l7957_bfd9246e2c_16.get()
                                    _roots.operands[-1].append(value_18)
                                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                    _roots.operands[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _roots.operands[-1].append(value_20)
                                    value_21 = _Cell("name")
                                    _roots.operands[-1].append(value_21)
                                    value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                                    _roots.operands[-1].append(value_22)
                                    local_t2p_l7958_3080726ecd_22 = _roots.bind(_Cell(value_22))
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l7958_3080726ecd_22.get()
                                    _roots.operands[-1].append(value_24)
                                    value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                                    value_26 = value_25 == 4
                                    value_27 = value_26
                                    if value_26:
                                        value_28 = local_t2p_l7958_3080726ecd_22.get()
                                        _roots.operands[-1].append(value_28)
                                        if value_28.tag != 4:
                                            raise PortableFault(1, None)
                                        value_29 = value_28._read(0)
                                        value_30 = value_29 == "TypeError"
                                        value_27 = value_30
                                    if value_27:
                                        def value_31():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_32 = local_t2p_l7957_bfd9246e2c_16.get()
                                                    _roots.operands[-1].append(value_32)
                                                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                                    _roots.operands[-1].append(value_33)
                                                    value_34 = _Cell(value_33)
                                                    _roots.operands[-1].append(value_34)
                                                    value_35 = _Cell("message")
                                                    _roots.operands[-1].append(value_35)
                                                    value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_34, value_35)
                                                    _roots.operands[-1].append(value_36)
                                                    local_t2p_l7959_ec2f6063ae_36 = _roots.bind(_Cell(value_36))
                                                with _roots.heap.statement_context:
                                                    value_38 = local_t2p_l7959_ec2f6063ae_36.get()
                                                    _roots.operands[-1].append(value_38)
                                                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                                    _roots.operands[-1].append(value_39)
                                                    value_40 = _Cell(value_39)
                                                    _roots.operands[-1].append(value_40)
                                                    value_41 = _Cell("\n")
                                                    _roots.operands[-1].append(value_41)
                                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_41)
                                                    _roots.operands[-1].append(value_42)
                                                    value_43 = _Cell(value_42)
                                                    _roots.operands[-1].append(value_43)
                                                    value_44 = _Cell(1.0)
                                                    _roots.operands[-1].append(value_44)
                                                    value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_44)
                                                    _roots.operands[-1].append(value_45)
                                                    value_46 = _Cell(value_45)
                                                    _roots.operands[-1].append(value_46)
                                                    value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStringSplitBuiltin_1353_63e78e1c50(state, value_40, value_43, value_46)
                                                    _roots.operands[-1].append(value_47)
                                                    local_t2p_l7960_0512393665_47 = _roots.bind(_Cell(value_47))
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l7960_0512393665_47.get()
                                                    _roots.operands[-1].append(value_49)
                                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                                    _roots.operands[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _roots.operands[-1].append(value_51)
                                                    value_52 = _Cell("0")
                                                    _roots.operands[-1].append(value_52)
                                                    value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                                                    _roots.operands[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _roots.operands[-1].append(value_54)
                                                    value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_54)
                                                    value_56 = value_55 == "Converting circular structure to JSON"
                                                    if value_56:
                                                        with _roots.heap.statement_context:
                                                            raise _Return("[Circular]")
                                                    else:
                                                        pass
                                        value_31()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_57 = local_t2p_l7957_bfd9246e2c_16.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_59)
                                    _roots.operands[-1].append(value_60)
                                with _roots.heap.statement_context:
                                    raise _Return("")
                        else:
                            raise
                except BaseException as value_3:
                    value_2 = value_3
                if not isinstance(value_2, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_2):
                            pass
                    except BaseException as value_3:
                        value_2 = value_3
                if value_2 is not None:
                    raise value_2
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_stringFormat_3705____0400d36ecd = False
def fn_t2p_rt_console_ts_stringFormat_3705____0400d36ecd(state, local_t2p_l7961_a24b000935_0) -> str:
    "Generated function: fn_t2p_rt_console_ts_stringFormat_3705____0400d36ecd"
    global _linked_fn_t2p_rt_console_ts_stringFormat_3705____0400d36ecd, unit_73e301235121, unit_8bbb157562b1, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_console_ts_stringFormat_3705____0400d36ecd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_console_ts_stringFormat_3705____0400d36ecd = True
    with state._heap.frame(state, (local_t2p_l7961_a24b000935_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l7961_a24b000935_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l7961_a24b000935_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3(state, value_7)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l7961_a24b000935_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("toString")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l7962_f1a8e34287_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l7962_f1a8e34287_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_17)
                if value_18:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l7963_0ae29a4b4b_18 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_20 = local_t2p_l7963_0ae29a4b4b_18
                                    value_21 = local_t2p_l7961_a24b000935_0.get()
                                    if value_21.tag != 6:
                                        raise PortableFault(1, None)
                                    value_22 = value_21._read(0)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = len(value_25.cells)
                                    value_27 = int(value_26) & ((1 << 64) - 1)
                                    value_28 = float(value_27)
                                    value_29 = value_20 < value_28
                                    value_30 = value_29
                                finally:
                                    _roots.heap.poll()
                                if not value_30:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_31 = local_t2p_l7961_a24b000935_0.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31.tag != 6:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        _roots.operands[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _roots.operands[-1].append(value_33)
                                        value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                                        _roots.operands[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _roots.operands[-1].append(value_35)
                                        value_36 = local_t2p_l7963_0ae29a4b4b_18
                                        value_37 = _roots.keep(value_36)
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
                                        _roots.operands[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _roots.operands[-1].append(value_40)
                                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                        _roots.operands[-1].append(value_41)
                                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                        _roots.operands[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _roots.operands[-1].append(value_43)
                                        value_44 = _Cell("toString")
                                        _roots.operands[-1].append(value_44)
                                        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_43, value_44)
                                        if value_45:
                                            def value_46():
                                                nonlocal local_t2p_l7963_0ae29a4b4b_18
                                                with _roots.heap.statement_context:
                                                    value_47 = local_t2p_l7961_a24b000935_0.get()
                                                    _roots.operands[-1].append(value_47)
                                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                                    _roots.operands[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _roots.operands[-1].append(value_49)
                                                    value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_49)
                                                    raise _Return(value_50)
                                            value_46()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_51 = local_t2p_l7963_0ae29a4b4b_18
                                        value_52 = value_51 + 1.0
                                        local_t2p_l7963_0ae29a4b4b_18 = value_52
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_53 = _Cell("t2p: console %s of this object requires the source inspection protocol")
                _roots.operands[-1].append(value_53)
                value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_53)
                _roots.operands[-1].append(value_54)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_jsConsoleFormat_4449___ecad323265 = False
def fn_t2p_rt_console_ts_jsConsoleFormat_4449___ecad323265(state, local_t2p_l7964_f905f4f808_0) -> str:
    "Generated function: fn_t2p_rt_console_ts_jsConsoleFormat_4449___ecad323265"
    global _linked_fn_t2p_rt_console_ts_jsConsoleFormat_4449___ecad323265, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_console_ts_jsConsoleFormat_4449___ecad323265:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_console_ts_jsConsoleFormat_4449___ecad323265 = True
    with state._heap.frame(state, (local_t2p_l7964_f905f4f808_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l7964_f905f4f808_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = _roots.keep(len(value_3.cells))
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                value_7 = value_6 == 0.0
                if value_7:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_8 = local_t2p_l7964_f905f4f808_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = 0.0
                if math.isnan(value_10):
                    value_10 = 0
                elif math.isinf(value_10):
                    value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
                else:
                    value_10 = int(value_10)
                value_11 = int(value_10) & ((1 << 64) - 1)
                if value_11 < 0 or value_11 >= len(value_9.cells):
                    raise PortableFault(1, None)
                value_12 = value_9.cells[value_11].get()
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                local_t2p_l7965_8b1a52d4dc_13 = _roots.bind(_Cell(value_13))
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l7966_297c01ee3b_14 = ""
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l7967_9374922dd9_15 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_17 = local_t2p_l7965_8b1a52d4dc_13.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 == 4
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l7964_f905f4f808_0.get()
                    _roots.operands[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _roots.keep(len(value_22.cells))
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = float(value_24)
                    value_26 = value_25 > 1.0
                    value_20 = value_26
                if value_20:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = local_t2p_l7965_8b1a52d4dc_13.get()
                                    if value_27.tag != 4:
                                        raise PortableFault(1, None)
                                    value_28 = value_27._read(0)
                                    value_29 = value_28.encode('utf-16-le')
                                    def value_30(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_31 = value_30(value_29)
                                    local_t2p_l7968_4d52f512f2_31 = _roots.bind(_Cell(value_31))
                                finally:
                                    _roots.heap.poll()
                                value_33 = _roots.keep(local_t2p_l7968_4d52f512f2_31)
                                value_34 = _roots.keep(value_33)
                            local_t2p_l7969_c221ac033f_34 = _roots.bind(_Cell(value_34))
                        try:
                            local_t2p_l7970_929031bd6a_35 = 0.0
                        finally:
                            _roots.heap.poll()
                        try:
                            local_t2p_l7967_9374922dd9_15 = 1.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l7971_ec3bdb1dc9_36 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_38 = local_t2p_l7971_ec3bdb1dc9_36
                                        value_39 = value_38 + 1.0
                                        value_40 = local_t2p_l7969_c221ac033f_34.get()
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = len(value_41.cells)
                                        value_43 = int(value_42) & ((1 << 64) - 1)
                                        value_44 = float(value_43)
                                        value_45 = value_39 < value_44
                                        value_46 = value_45
                                    finally:
                                        _roots.heap.poll()
                                    if not value_46:
                                        break
                                    try:
                                        def value_47():
                                            nonlocal local_t2p_l7966_297c01ee3b_14, local_t2p_l7967_9374922dd9_15, local_t2p_l7970_929031bd6a_35, local_t2p_l7971_ec3bdb1dc9_36
                                            with _roots.heap.statement_context:
                                                value_48 = local_t2p_l7969_c221ac033f_34.get()
                                                _roots.operands[-1].append(value_48)
                                                if value_48 is None:
                                                    raise PortableFault(1, None)
                                                value_49 = value_48.get()
                                                _roots.operands[-1].append(value_49)
                                                value_50 = local_t2p_l7971_ec3bdb1dc9_36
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
                                                value_54 = value_53 != 37.0
                                                if value_54:
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                            try:
                                                value_55 = local_t2p_l7969_c221ac033f_34.get()
                                                if value_55 is None:
                                                    raise PortableFault(1, None)
                                                value_56 = value_55.get()
                                                value_57 = local_t2p_l7971_ec3bdb1dc9_36
                                                value_58 = value_57 + 1.0
                                                value_59 = value_58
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
                                                local_t2p_l7972_3fac254a68_61 = value_61
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_63 = local_t2p_l7972_3fac254a68_61
                                                value_64 = value_63 == 37.0
                                                if value_64:
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l7966_297c01ee3b_14
                                                        value_66 = local_t2p_l7969_c221ac033f_34.get()
                                                        _roots.operands[-1].append(value_66)
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        _roots.operands[-1].append(value_67)
                                                        value_68 = local_t2p_l7970_929031bd6a_35
                                                        value_69 = _roots.keep(value_68)
                                                        if math.isnan(value_69):
                                                            value_69 = 0
                                                        elif math.isinf(value_69):
                                                            value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                                        else:
                                                            value_69 = int(value_69)
                                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                                        value_71 = local_t2p_l7971_ec3bdb1dc9_36
                                                        value_72 = _roots.keep(value_71)
                                                        if math.isnan(value_72):
                                                            value_72 = 0
                                                        elif math.isinf(value_72):
                                                            value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                                        else:
                                                            value_72 = int(value_72)
                                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                                        if value_70 < 0 or value_73 < value_70 or value_73 > len(value_67.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_74 = _roots.keep(bytearray())
                                                        for value_75 in range(value_70, value_73):
                                                            value_76 = _roots.keep(value_67.cells[value_75].get())
                                                            if not (0 <= value_76 <= 65535) or int(value_76) != value_76:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_77 = _roots.keep(int(value_76))
                                                            value_74.append(value_77 & 255)
                                                            value_74.append(value_77 >> 8)
                                                        try:
                                                            value_78 = value_74.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_79 = value_78 + "%"
                                                        value_80 = value_65 + value_79
                                                        local_t2p_l7966_297c01ee3b_14 = value_80
                                                    try:
                                                        value_81 = local_t2p_l7971_ec3bdb1dc9_36
                                                        value_82 = value_81 + 2.0
                                                        local_t2p_l7970_929031bd6a_35 = value_82
                                                    finally:
                                                        _roots.heap.poll()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l7967_9374922dd9_15
                                                        value_84 = local_t2p_l7964_f905f4f808_0.get()
                                                        _roots.operands[-1].append(value_84)
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        _roots.operands[-1].append(value_85)
                                                        value_86 = _roots.keep(len(value_85.cells))
                                                        value_87 = int(value_86) & ((1 << 64) - 1)
                                                        value_88 = float(value_87)
                                                        value_89 = value_83 < value_88
                                                        if value_89:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    local_t2p_l7973_9765da5ed3_89 = ""
                                                                finally:
                                                                    _roots.heap.poll()
                                                                try:
                                                                    local_t2p_l7974_3afcfe0aa0_90 = True
                                                                finally:
                                                                    _roots.heap.poll()
                                                                try:
                                                                    value_92 = local_t2p_l7964_f905f4f808_0.get()
                                                                    if value_92 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_93 = value_92.get()
                                                                    value_94 = local_t2p_l7967_9374922dd9_15
                                                                    value_95 = value_94
                                                                    if math.isnan(value_95):
                                                                        value_95 = 0
                                                                    elif math.isinf(value_95):
                                                                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                                                    else:
                                                                        value_95 = int(value_95)
                                                                    value_96 = int(value_95) & ((1 << 64) - 1)
                                                                    if value_96 < 0 or value_96 >= len(value_93.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_97 = value_93.cells[value_96].get()
                                                                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                                                    local_t2p_l7975_4ee0526cbd_98 = _roots.bind(_Cell(value_98))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    value_100 = local_t2p_l7972_3fac254a68_61
                                                                    value_101 = value_100 == 115.0
                                                                    if value_101:
                                                                        with _roots.heap.statement_context:
                                                                            value_102 = local_t2p_l7975_4ee0526cbd_98.get()
                                                                            _roots.operands[-1].append(value_102)
                                                                            value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                                                            _roots.operands[-1].append(value_103)
                                                                            value_104 = _Cell(value_103)
                                                                            _roots.operands[-1].append(value_104)
                                                                            value_105 = fn_t2p_rt_console_ts_stringFormat_3705____0400d36ecd(state, value_104)
                                                                            local_t2p_l7973_9765da5ed3_89 = value_105
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_106 = local_t2p_l7972_3fac254a68_61
                                                                            value_107 = value_106 == 100.0
                                                                            value_108 = value_107
                                                                            if not value_107:
                                                                                value_109 = local_t2p_l7972_3fac254a68_61
                                                                                value_110 = value_109 == 105.0
                                                                                value_108 = value_110
                                                                            value_111 = value_108
                                                                            if not value_108:
                                                                                value_112 = local_t2p_l7972_3fac254a68_61
                                                                                value_113 = value_112 == 102.0
                                                                                value_111 = value_113
                                                                            value_114 = value_111
                                                                            if value_111:
                                                                                value_115 = local_t2p_l7975_4ee0526cbd_98.get()
                                                                                _roots.operands[-1].append(value_115)
                                                                                value_116 = _storage._read_tag_37f69ecb266d05(value_115, _roots.operands[-1])
                                                                                value_117 = value_116 == 5
                                                                                value_114 = value_117
                                                                            if value_114:
                                                                                try:
                                                                                    local_t2p_l7973_9765da5ed3_89 = "NaN"
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_118 = local_t2p_l7972_3fac254a68_61
                                                                                    value_119 = value_118 == 100.0
                                                                                    if value_119:
                                                                                        def value_120():
                                                                                            nonlocal local_t2p_l7966_297c01ee3b_14, local_t2p_l7967_9374922dd9_15, local_t2p_l7970_929031bd6a_35, local_t2p_l7971_ec3bdb1dc9_36, local_t2p_l7972_3fac254a68_61, local_t2p_l7973_9765da5ed3_89, local_t2p_l7974_3afcfe0aa0_90
                                                                                            with _roots.heap.statement_context:
                                                                                                value_121 = local_t2p_l7975_4ee0526cbd_98.get()
                                                                                                _roots.operands[-1].append(value_121)
                                                                                                value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                                                                                _roots.operands[-1].append(value_122)
                                                                                                value_123 = _Cell(value_122)
                                                                                                _roots.operands[-1].append(value_123)
                                                                                                value_124 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_123)
                                                                                                value_125 = _Cell(value_124)
                                                                                                _roots.operands[-1].append(value_125)
                                                                                                value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_125)
                                                                                                _roots.operands[-1].append(value_126)
                                                                                                value_127 = _Cell(value_126)
                                                                                                _roots.operands[-1].append(value_127)
                                                                                                value_128 = unit_73e301235121.fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3(state, value_127)
                                                                                                local_t2p_l7973_9765da5ed3_89 = value_128
                                                                                        value_120()
                                                                                    else:
                                                                                        def value_129():
                                                                                            nonlocal local_t2p_l7966_297c01ee3b_14, local_t2p_l7967_9374922dd9_15, local_t2p_l7970_929031bd6a_35, local_t2p_l7971_ec3bdb1dc9_36, local_t2p_l7972_3fac254a68_61, local_t2p_l7973_9765da5ed3_89, local_t2p_l7974_3afcfe0aa0_90
                                                                                            with _roots.heap.statement_context:
                                                                                                value_130 = local_t2p_l7972_3fac254a68_61
                                                                                                value_131 = value_130 == 105.0
                                                                                                if value_131:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_132 = local_t2p_l7975_4ee0526cbd_98.get()
                                                                                                        _roots.operands[-1].append(value_132)
                                                                                                        value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                                                                                        _roots.operands[-1].append(value_133)
                                                                                                        value_134 = _Cell(value_133)
                                                                                                        _roots.operands[-1].append(value_134)
                                                                                                        value_135 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_134)
                                                                                                        value_136 = _Cell(value_135)
                                                                                                        _roots.operands[-1].append(value_136)
                                                                                                        value_137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                                                                        _roots.operands[-1].append(value_137)
                                                                                                        value_138 = _Cell(value_137)
                                                                                                        _roots.operands[-1].append(value_138)
                                                                                                        value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsParseInt_270321____5351159b7c(state, value_136, value_138)
                                                                                                        value_140 = _Cell(value_139)
                                                                                                        _roots.operands[-1].append(value_140)
                                                                                                        value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_140)
                                                                                                        _roots.operands[-1].append(value_141)
                                                                                                        value_142 = _Cell(value_141)
                                                                                                        _roots.operands[-1].append(value_142)
                                                                                                        value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3(state, value_142)
                                                                                                        local_t2p_l7973_9765da5ed3_89 = value_143
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_144 = local_t2p_l7972_3fac254a68_61
                                                                                                        value_145 = value_144 == 102.0
                                                                                                        if value_145:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_146 = local_t2p_l7975_4ee0526cbd_98.get()
                                                                                                                _roots.operands[-1].append(value_146)
                                                                                                                value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                                                                                                                _roots.operands[-1].append(value_147)
                                                                                                                value_148 = _Cell(value_147)
                                                                                                                _roots.operands[-1].append(value_148)
                                                                                                                value_149 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_148)
                                                                                                                value_150 = _Cell(value_149)
                                                                                                                _roots.operands[-1].append(value_150)
                                                                                                                value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsParseFloat_269336____68606d68c8(state, value_150)
                                                                                                                value_152 = _Cell(value_151)
                                                                                                                _roots.operands[-1].append(value_152)
                                                                                                                value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_152)
                                                                                                                _roots.operands[-1].append(value_153)
                                                                                                                value_154 = _Cell(value_153)
                                                                                                                _roots.operands[-1].append(value_154)
                                                                                                                value_155 = unit_73e301235121.fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3(state, value_154)
                                                                                                                local_t2p_l7973_9765da5ed3_89 = value_155
                                                                                                        else:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_156 = local_t2p_l7972_3fac254a68_61
                                                                                                                value_157 = value_156 == 106.0
                                                                                                                if value_157:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_158 = local_t2p_l7975_4ee0526cbd_98.get()
                                                                                                                        _roots.operands[-1].append(value_158)
                                                                                                                        value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                                                                                                                        _roots.operands[-1].append(value_159)
                                                                                                                        value_160 = _Cell(value_159)
                                                                                                                        _roots.operands[-1].append(value_160)
                                                                                                                        value_161 = fn_t2p_rt_console_ts_jsonFormat_3138____e8c5d1b095(state, value_160)
                                                                                                                        local_t2p_l7973_9765da5ed3_89 = value_161
                                                                                                                else:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_162 = local_t2p_l7972_3fac254a68_61
                                                                                                                        value_163 = value_162 == 111.0
                                                                                                                        value_164 = value_163
                                                                                                                        if not value_163:
                                                                                                                            value_165 = local_t2p_l7972_3fac254a68_61
                                                                                                                            value_166 = value_165 == 79.0
                                                                                                                            value_164 = value_166
                                                                                                                        if value_164:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_167 = local_t2p_l7975_4ee0526cbd_98.get()
                                                                                                                                _roots.operands[-1].append(value_167)
                                                                                                                                value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                                                                                                                                _roots.operands[-1].append(value_168)
                                                                                                                                value_169 = _Cell(value_168)
                                                                                                                                _roots.operands[-1].append(value_169)
                                                                                                                                value_170 = fn_t2p_rt_console_ts_inspectPrimitive_1134__4cf27c3d16(state, value_169)
                                                                                                                                local_t2p_l7973_9765da5ed3_89 = value_170
                                                                                                                        else:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_171 = local_t2p_l7972_3fac254a68_61
                                                                                                                                value_172 = value_171 != 99.0
                                                                                                                                if value_172:
                                                                                                                                    def value_173():
                                                                                                                                        nonlocal local_t2p_l7966_297c01ee3b_14, local_t2p_l7967_9374922dd9_15, local_t2p_l7970_929031bd6a_35, local_t2p_l7971_ec3bdb1dc9_36, local_t2p_l7972_3fac254a68_61, local_t2p_l7973_9765da5ed3_89, local_t2p_l7974_3afcfe0aa0_90
                                                                                                                                        try:
                                                                                                                                            local_t2p_l7974_3afcfe0aa0_90 = False
                                                                                                                                        finally:
                                                                                                                                            _roots.heap.poll()
                                                                                                                                    value_173()
                                                                                                                                else:
                                                                                                                                    pass
                                                                                        value_129()
                                                                with _roots.heap.statement_context:
                                                                    value_174 = local_t2p_l7974_3afcfe0aa0_90
                                                                    if value_174:
                                                                        with _roots.heap.statement_context:
                                                                            value_175 = local_t2p_l7966_297c01ee3b_14
                                                                            value_176 = local_t2p_l7969_c221ac033f_34.get()
                                                                            _roots.operands[-1].append(value_176)
                                                                            if value_176 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_177 = value_176.get()
                                                                            _roots.operands[-1].append(value_177)
                                                                            value_178 = local_t2p_l7970_929031bd6a_35
                                                                            value_179 = _roots.keep(value_178)
                                                                            if math.isnan(value_179):
                                                                                value_179 = 0
                                                                            elif math.isinf(value_179):
                                                                                value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                                                            else:
                                                                                value_179 = int(value_179)
                                                                            value_180 = int(value_179) & ((1 << 64) - 1)
                                                                            value_181 = local_t2p_l7971_ec3bdb1dc9_36
                                                                            value_182 = _roots.keep(value_181)
                                                                            if math.isnan(value_182):
                                                                                value_182 = 0
                                                                            elif math.isinf(value_182):
                                                                                value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                                                            else:
                                                                                value_182 = int(value_182)
                                                                            value_183 = int(value_182) & ((1 << 64) - 1)
                                                                            if value_180 < 0 or value_183 < value_180 or value_183 > len(value_177.cells):
                                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                            value_184 = _roots.keep(bytearray())
                                                                            for value_185 in range(value_180, value_183):
                                                                                value_186 = _roots.keep(value_177.cells[value_185].get())
                                                                                if not (0 <= value_186 <= 65535) or int(value_186) != value_186:
                                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                value_187 = _roots.keep(int(value_186))
                                                                                value_184.append(value_187 & 255)
                                                                                value_184.append(value_187 >> 8)
                                                                            try:
                                                                                value_188 = value_184.decode('utf-16-le')
                                                                            except UnicodeDecodeError:
                                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                            value_189 = local_t2p_l7973_9765da5ed3_89
                                                                            value_190 = value_188 + value_189
                                                                            value_191 = value_175 + value_190
                                                                            local_t2p_l7966_297c01ee3b_14 = value_191
                                                                        try:
                                                                            value_192 = local_t2p_l7971_ec3bdb1dc9_36
                                                                            value_193 = value_192 + 2.0
                                                                            local_t2p_l7970_929031bd6a_35 = value_193
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        try:
                                                                            value_194 = local_t2p_l7967_9374922dd9_15
                                                                            value_195 = value_194 + 1.0
                                                                            local_t2p_l7967_9374922dd9_15 = value_195
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                    else:
                                                                        pass
                                                        else:
                                                            pass
                                            try:
                                                value_196 = local_t2p_l7971_ec3bdb1dc9_36
                                                value_197 = value_196 + 1.0
                                                local_t2p_l7971_ec3bdb1dc9_36 = value_197
                                            finally:
                                                _roots.heap.poll()
                                        value_47()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_198():
                                            nonlocal local_t2p_l7966_297c01ee3b_14, local_t2p_l7967_9374922dd9_15, local_t2p_l7970_929031bd6a_35, local_t2p_l7971_ec3bdb1dc9_36
                                            try:
                                                value_199 = local_t2p_l7971_ec3bdb1dc9_36
                                                value_200 = value_199 + 1.0
                                                local_t2p_l7971_ec3bdb1dc9_36 = value_200
                                            finally:
                                                _roots.heap.poll()
                                        value_198()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_201 = local_t2p_l7966_297c01ee3b_14
                            value_202 = local_t2p_l7969_c221ac033f_34.get()
                            _roots.operands[-1].append(value_202)
                            if value_202 is None:
                                raise PortableFault(1, None)
                            value_203 = value_202.get()
                            _roots.operands[-1].append(value_203)
                            value_204 = local_t2p_l7970_929031bd6a_35
                            value_205 = _roots.keep(value_204)
                            if math.isnan(value_205):
                                value_205 = 0
                            elif math.isinf(value_205):
                                value_205 = ((1 << 64) - 1) if value_205 > 0 else 0
                            else:
                                value_205 = int(value_205)
                            value_206 = int(value_205) & ((1 << 64) - 1)
                            value_207 = local_t2p_l7969_c221ac033f_34.get()
                            _roots.operands[-1].append(value_207)
                            if value_207 is None:
                                raise PortableFault(1, None)
                            value_208 = value_207.get()
                            _roots.operands[-1].append(value_208)
                            value_209 = _roots.keep(len(value_208.cells))
                            value_210 = int(value_209) & ((1 << 64) - 1)
                            value_211 = float(value_210)
                            value_212 = _roots.keep(value_211)
                            if math.isnan(value_212):
                                value_212 = 0
                            elif math.isinf(value_212):
                                value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                            else:
                                value_212 = int(value_212)
                            value_213 = int(value_212) & ((1 << 64) - 1)
                            if value_206 < 0 or value_213 < value_206 or value_213 > len(value_203.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_214 = _roots.keep(bytearray())
                            for value_215 in range(value_206, value_213):
                                value_216 = _roots.keep(value_203.cells[value_215].get())
                                if not (0 <= value_216 <= 65535) or int(value_216) != value_216:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_217 = _roots.keep(int(value_216))
                                value_214.append(value_217 & 255)
                                value_214.append(value_217 >> 8)
                            try:
                                value_218 = value_214.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_219 = value_201 + value_218
                            local_t2p_l7966_297c01ee3b_14 = value_219
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_220 = local_t2p_l7967_9374922dd9_15
                            value_221 = local_t2p_l7964_f905f4f808_0.get()
                            if value_221 is None:
                                raise PortableFault(1, None)
                            value_222 = value_221.get()
                            value_223 = len(value_222.cells)
                            value_224 = int(value_223) & ((1 << 64) - 1)
                            value_225 = float(value_224)
                            value_226 = value_220 < value_225
                            value_227 = value_226
                        finally:
                            _roots.heap.poll()
                        if not value_227:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_228 = local_t2p_l7967_9374922dd9_15
                                value_229 = value_228 > 0.0
                                if value_229:
                                    try:
                                        value_230 = local_t2p_l7966_297c01ee3b_14
                                        value_231 = value_230 + " "
                                        local_t2p_l7966_297c01ee3b_14 = value_231
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_232 = local_t2p_l7966_297c01ee3b_14
                                value_233 = local_t2p_l7964_f905f4f808_0.get()
                                _roots.operands[-1].append(value_233)
                                if value_233 is None:
                                    raise PortableFault(1, None)
                                value_234 = value_233.get()
                                _roots.operands[-1].append(value_234)
                                value_235 = local_t2p_l7967_9374922dd9_15
                                value_236 = _roots.keep(value_235)
                                if math.isnan(value_236):
                                    value_236 = 0
                                elif math.isinf(value_236):
                                    value_236 = ((1 << 64) - 1) if value_236 > 0 else 0
                                else:
                                    value_236 = int(value_236)
                                value_237 = int(value_236) & ((1 << 64) - 1)
                                if value_237 < 0 or value_237 >= len(value_234.cells):
                                    raise PortableFault(1, None)
                                value_238 = value_234.cells[value_237].get()
                                _roots.operands[-1].append(value_238)
                                value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                                _roots.operands[-1].append(value_239)
                                value_240 = _Cell(value_239)
                                _roots.operands[-1].append(value_240)
                                value_241 = unit_73e301235121.fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3(state, value_240)
                                value_242 = value_232 + value_241
                                local_t2p_l7966_297c01ee3b_14 = value_242
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_243 = local_t2p_l7967_9374922dd9_15
                                value_244 = value_243 + 1.0
                                local_t2p_l7967_9374922dd9_15 = value_244
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_245 = local_t2p_l7966_297c01ee3b_14
                return value_245
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_stdout_6150____467fdb1b62 = False
def fn_t2p_rt_console_ts_stdout_6150____467fdb1b62(state, local_t2p_l7976_d28c435a6c_0, local_t2p_l7977_5e2c080c85_1):
    "Generated function: fn_t2p_rt_console_ts_stdout_6150____467fdb1b62"
    global _linked_fn_t2p_rt_console_ts_stdout_6150____467fdb1b62, unit_8bbb157562b1, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_console_ts_stdout_6150____467fdb1b62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_console_ts_stdout_6150____467fdb1b62 = True
    with state._heap.frame(state, (local_t2p_l7976_d28c435a6c_0, local_t2p_l7977_5e2c080c85_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l7977_5e2c080c85_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(False)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_console_ts_checkColorProfile_6477_c00296c222(state, value_4, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l7977_5e2c080c85_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_console_ts_jsConsoleFormat_4449___ecad323265(state, value_8)
                value_10 = value_9 + "\n"
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostStdoutText_57_53150b3f52(state, value_11)
            with _roots.heap.statement_context:
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_stderr_6314____7f77de8445 = False
def fn_t2p_rt_console_ts_stderr_6314____7f77de8445(state, local_t2p_l7978_e54892b66d_0, local_t2p_l7979_db1af7797d_1):
    "Generated function: fn_t2p_rt_console_ts_stderr_6314____7f77de8445"
    global _linked_fn_t2p_rt_console_ts_stderr_6314____7f77de8445, unit_8bbb157562b1, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_console_ts_stderr_6314____7f77de8445:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_console_ts_stderr_6314____7f77de8445 = True
    with state._heap.frame(state, (local_t2p_l7978_e54892b66d_0, local_t2p_l7979_db1af7797d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l7979_db1af7797d_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_console_ts_checkColorProfile_6477_c00296c222(state, value_4, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l7979_db1af7797d_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_console_ts_jsConsoleFormat_4449___ecad323265(state, value_8)
                value_10 = value_9 + "\n"
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostStderrText_58_0c22da56af(state, value_11)
            with _roots.heap.statement_context:
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_checkColorProfile_6477_c00296c222 = False
def fn_t2p_rt_console_ts_checkColorProfile_6477_c00296c222(state, local_t2p_l7980_da38b598f4_0, local_t2p_l7981_13b5af3ec5_1) -> None:
    "Generated function: fn_t2p_rt_console_ts_checkColorProfile_6477_c00296c222"
    global _linked_fn_t2p_rt_console_ts_checkColorProfile_6477_c00296c222, unit_73e301235121, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_console_ts_checkColorProfile_6477_c00296c222:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_console_ts_checkColorProfile_6477_c00296c222 = True
    with state._heap.frame(state, (local_t2p_l7980_da38b598f4_0, local_t2p_l7981_13b5af3ec5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l7980_da38b598f4_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = _roots.keep(len(value_4.cells))
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 == 1.0
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l7980_da38b598f4_0.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _roots.keep(0.0)
                    if math.isnan(value_12):
                        value_12 = 0
                    elif math.isinf(value_12):
                        value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                    else:
                        value_12 = int(value_12)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    if value_13 < 0 or value_13 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_14 = value_11.cells[value_13].get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                    value_16 = value_15 == 4
                    value_9 = value_16
                if value_9:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = _Cell("FORCE_COLOR")
                _roots.operands[-1].append(value_17)
                value_18 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l7982_2a9eea3673_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l7982_2a9eea3673_18.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l7982_2a9eea3673_18.get()
                        _roots.operands[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                        value_26 = value_25 == ""
                        value_27 = value_26
                        if not value_26:
                            value_28 = local_t2p_l7982_2a9eea3673_18.get()
                            _roots.operands[-1].append(value_28)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                            value_31 = value_30 == "1"
                            value_27 = value_31
                        value_32 = value_27
                        if not value_27:
                            value_33 = local_t2p_l7982_2a9eea3673_18.get()
                            _roots.operands[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                            value_36 = value_35 == "true"
                            value_32 = value_36
                        value_37 = value_32
                        if not value_32:
                            value_38 = local_t2p_l7982_2a9eea3673_18.get()
                            _roots.operands[-1].append(value_38)
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                            value_41 = value_40 == "2"
                            value_37 = value_41
                        value_42 = value_37
                        if not value_37:
                            value_43 = local_t2p_l7982_2a9eea3673_18.get()
                            _roots.operands[-1].append(value_43)
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            _roots.operands[-1].append(value_44)
                            value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                            value_46 = value_45 == "3"
                            value_42 = value_46
                        if value_42:
                            with _roots.heap.statement_context:
                                value_47 = _Cell("t2p: console color formatting/warnings require the original Node terminal policy")
                                _roots.operands[-1].append(value_47)
                                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_47)
                                _roots.operands[-1].append(value_48)
                        else:
                            pass
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l7981_13b5af3ec5_1.get()
                if value_49:
                    value_51 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostStderrIsTermi_dfec5a5931(state)
                    value_50 = value_51
                else:
                    value_52 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostStdoutIsTermi_6fdbde6558(state)
                    value_50 = value_52
                local_t2p_l7983_7443f8fc5e_52 = value_50
            with _roots.heap.statement_context:
                value_54 = local_t2p_l7983_7443f8fc5e_52
                value_55 = _roots.keep(not (value_54))
                if value_55:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = _Cell("NODE_DISABLE_COLORS")
                _roots.operands[-1].append(value_56)
                value_57 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_56)
                _roots.operands[-1].append(value_57)
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _roots.operands[-1].append(value_58)
                value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                value_60 = value_59
                if not value_59:
                    value_61 = _Cell("NO_COLOR")
                    _roots.operands[-1].append(value_61)
                    value_62 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_61)
                    _roots.operands[-1].append(value_62)
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    _roots.operands[-1].append(value_63)
                    value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                    value_60 = value_64
                if value_60:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_65 = _Cell("TERM")
                _roots.operands[-1].append(value_65)
                value_66 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_65)
                _roots.operands[-1].append(value_66)
                local_t2p_l7984_bf1b8936bf_66 = _roots.bind(_Cell(value_66))
            with _roots.heap.statement_context:
                value_68 = local_t2p_l7984_bf1b8936bf_66.get()
                _roots.operands[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _roots.operands[-1].append(value_69)
                value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                value_71 = value_70
                if value_70:
                    value_72 = local_t2p_l7984_bf1b8936bf_66.get()
                    _roots.operands[-1].append(value_72)
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72.get()
                    _roots.operands[-1].append(value_73)
                    value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                    value_75 = value_74 == "dumb"
                    value_71 = value_75
                if value_71:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = _Cell("t2p: console color formatting/warnings require the original Node terminal policy")
                _roots.operands[-1].append(value_76)
                value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_76)
                _roots.operands[-1].append(value_77)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_boundMethod_7410____09733cf069 = False
def fn_t2p_rt_console_ts_boundMethod_7410____09733cf069(state, local_t2p_l7985_d8c5063a4f_0, local_t2p_l7986_cde1ed5499_1):
    "Generated function: fn_t2p_rt_console_ts_boundMethod_7410____09733cf069"
    global _linked_fn_t2p_rt_console_ts_boundMethod_7410____09733cf069, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_console_ts_boundMethod_7410____09733cf069:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_console_ts_boundMethod_7410____09733cf069 = True
    with state._heap.frame(state, (local_t2p_l7985_d8c5063a4f_0, local_t2p_l7986_cde1ed5499_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l7985_d8c5063a4f_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l7986_cde1ed5499_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l7987_43bcede148_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l7987_43bcede148_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 6
                if value_12:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l7987_43bcede148_8.get()
                            if value_15.tag != 6:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_14 = value_17
                        except PortableFault as value_18:
                            value_13 = value_18
                            value_14 = None
                        value_19 = _Cell("")
                        value_20 = local_t2p_l7986_cde1ed5499_1.get()
                        value_21 = _Cell(value_20)
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, [value_19, value_21])
                        if value_13 is not None:
                            raise value_13
                        value_14._cell(5).value = _storage._store_798546d244897c(value_14._cell(5).value, value_22)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_23 = local_t2p_l7987_43bcede148_8.get()
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[0].append(value_24)
                return value_24
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_jsNodeConsole_7847____8050a9feaa = False
def fn_t2p_rt_console_ts_jsNodeConsole_7847____8050a9feaa(state):
    "Generated function: fn_t2p_rt_console_ts_jsNodeConsole_7847____8050a9feaa"
    global _linked_fn_t2p_rt_console_ts_jsNodeConsole_7847____8050a9feaa, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_console_ts_jsNodeConsole_7847____8050a9feaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_console_ts_jsNodeConsole_7847____8050a9feaa = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _roots.operands[-1].append(value_4)
                            local_t2p_l7988_527f9b6c68_4 = _roots.bind(_Cell(value_4))
                        with _roots.heap.statement_context:
                            value_6 = local_t2p_l7988_527f9b6c68_4.get()
                            _roots.operands[-1].append(value_6)
                            value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _roots.operands[-1].append(value_8)
                            value_9 = _Cell("Node console")
                            _roots.operands[-1].append(value_9)
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = [_Cell(item) for item in ("dir", "time", "timeEnd", "timeLog", "trace", "assert", "clear", "count", "countReset", "group", "groupEnd", "table", "dirxml", "groupCollapsed", "_stdoutErrorHandler", "_stderrErrorHandler", "_ignoreErrors", "_times", "Console", "profile", "profileEnd", "timeStamp", "context", "createTask", "_stdout", "_stderr",)]
                                    value_11 = _Vector(value_10, 26)
                                    local_t2p_l7989_076cdfdca7_11 = _roots.bind(_Cell(value_11))
                                finally:
                                    _roots.heap.poll()
                                value_13 = _roots.keep(local_t2p_l7989_076cdfdca7_11)
                                value_14 = _roots.keep(value_13)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af(state, value_8, value_9, value_15)
                            _roots.operands[-1].append(value_16)
                            state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.value, value_16)
                        with _roots.heap.statement_context:
                            value_17 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                            value_19 = value_18 != 6
                            if value_19:
                                with _roots.heap.statement_context:
                                    value_20 = _Cell("t2p: missing source console object")
                                    _roots.operands[-1].append(value_20)
                                    value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                                    _roots.operands[-1].append(value_21)
                                    _roots.operands[0].append(value_21)
                                    return value_21
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_22 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_25 = _Cell("toPrimitive")
                                    _roots.operands[-1].append(value_25)
                                    value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_25)
                                    _roots.operands[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _roots.operands[-1].append(value_27)
                                    value_28 = _Cell("toStringTag")
                                    _roots.operands[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_28)
                                    _roots.operands[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _roots.operands[-1].append(value_30)
                                    value_31 = _roots.keep(_Vector([value_27, value_30], 2))
                                    local_t2p_l7990_f3d25a37f4_31 = _roots.bind(_Cell(value_31))
                                value_33 = _roots.keep(local_t2p_l7990_f3d25a37f4_31)
                                value_34 = _roots.keep(value_33)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_24, value_35)
                            _roots.operands[-1].append(value_36)
                        with _roots.heap.statement_context:
                            value_37 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                            _roots.operands[-1].append(value_37)
                            if value_37.tag != 6:
                                raise PortableFault(1, None)
                            value_38 = value_37._read(0)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("toStringTag")
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("console")
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(False)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(False)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(True)
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_39, value_42, value_45, value_46, value_47, value_48)
                        with _roots.heap.statement_context:
                            value_50 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                            _roots.operands[-1].append(value_50)
                            if value_50.tag != 6:
                                raise PortableFault(1, None)
                            value_51 = value_50._read(0)
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = _Cell("log")
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell("log")
                            _roots.operands[-1].append(value_54)
                            def value_55():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_console_ts_stdout_6150____467fdb1b62(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_55()
                                return _Function(fn_t2p_rt_console_ts_stdout_6150____467fdb1b62, invoke, clone, state._function_code(fn_t2p_rt_console_ts_stdout_6150____467fdb1b62), (state, ))
                            value_56 = _roots.keep(value_55())
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = fn_t2p_rt_console_ts_boundMethod_7410____09733cf069(state, value_54, value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = _Cell(True)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell(True)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell(True)
                            _roots.operands[-1].append(value_62)
                            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_52, value_53, value_59, value_60, value_61, value_62)
                        with _roots.heap.statement_context:
                            value_64 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                            _roots.operands[-1].append(value_64)
                            if value_64.tag != 6:
                                raise PortableFault(1, None)
                            value_65 = value_64._read(0)
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = _Cell("info")
                            _roots.operands[-1].append(value_67)
                            value_68 = _Cell("info")
                            _roots.operands[-1].append(value_68)
                            def value_69():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_console_ts_stdout_6150____467fdb1b62(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_69()
                                return _Function(fn_t2p_rt_console_ts_stdout_6150____467fdb1b62, invoke, clone, state._function_code(fn_t2p_rt_console_ts_stdout_6150____467fdb1b62), (state, ))
                            value_70 = _roots.keep(value_69())
                            value_71 = _Cell(value_70)
                            _roots.operands[-1].append(value_71)
                            value_72 = fn_t2p_rt_console_ts_boundMethod_7410____09733cf069(state, value_68, value_71)
                            _roots.operands[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _roots.operands[-1].append(value_73)
                            value_74 = _Cell(True)
                            _roots.operands[-1].append(value_74)
                            value_75 = _Cell(True)
                            _roots.operands[-1].append(value_75)
                            value_76 = _Cell(True)
                            _roots.operands[-1].append(value_76)
                            value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_66, value_67, value_73, value_74, value_75, value_76)
                        with _roots.heap.statement_context:
                            value_78 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                            _roots.operands[-1].append(value_78)
                            if value_78.tag != 6:
                                raise PortableFault(1, None)
                            value_79 = value_78._read(0)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell("debug")
                            _roots.operands[-1].append(value_81)
                            value_82 = _Cell("debug")
                            _roots.operands[-1].append(value_82)
                            def value_83():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_console_ts_stdout_6150____467fdb1b62(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_83()
                                return _Function(fn_t2p_rt_console_ts_stdout_6150____467fdb1b62, invoke, clone, state._function_code(fn_t2p_rt_console_ts_stdout_6150____467fdb1b62), (state, ))
                            value_84 = _roots.keep(value_83())
                            value_85 = _Cell(value_84)
                            _roots.operands[-1].append(value_85)
                            value_86 = fn_t2p_rt_console_ts_boundMethod_7410____09733cf069(state, value_82, value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell(True)
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell(True)
                            _roots.operands[-1].append(value_89)
                            value_90 = _Cell(True)
                            _roots.operands[-1].append(value_90)
                            value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_80, value_81, value_87, value_88, value_89, value_90)
                        with _roots.heap.statement_context:
                            value_92 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                            _roots.operands[-1].append(value_92)
                            if value_92.tag != 6:
                                raise PortableFault(1, None)
                            value_93 = value_92._read(0)
                            _roots.operands[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _roots.operands[-1].append(value_94)
                            value_95 = _Cell("warn")
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell("warn")
                            _roots.operands[-1].append(value_96)
                            def value_97():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_console_ts_stderr_6314____7f77de8445(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_97()
                                return _Function(fn_t2p_rt_console_ts_stderr_6314____7f77de8445, invoke, clone, state._function_code(fn_t2p_rt_console_ts_stderr_6314____7f77de8445), (state, ))
                            value_98 = _roots.keep(value_97())
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = fn_t2p_rt_console_ts_boundMethod_7410____09733cf069(state, value_96, value_99)
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell(True)
                            _roots.operands[-1].append(value_102)
                            value_103 = _Cell(True)
                            _roots.operands[-1].append(value_103)
                            value_104 = _Cell(True)
                            _roots.operands[-1].append(value_104)
                            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_94, value_95, value_101, value_102, value_103, value_104)
                        with _roots.heap.statement_context:
                            value_106 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                            _roots.operands[-1].append(value_106)
                            if value_106.tag != 6:
                                raise PortableFault(1, None)
                            value_107 = value_106._read(0)
                            _roots.operands[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = _Cell("error")
                            _roots.operands[-1].append(value_109)
                            value_110 = _Cell("error")
                            _roots.operands[-1].append(value_110)
                            def value_111():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_console_ts_stderr_6314____7f77de8445(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_111()
                                return _Function(fn_t2p_rt_console_ts_stderr_6314____7f77de8445, invoke, clone, state._function_code(fn_t2p_rt_console_ts_stderr_6314____7f77de8445), (state, ))
                            value_112 = _roots.keep(value_111())
                            value_113 = _Cell(value_112)
                            _roots.operands[-1].append(value_113)
                            value_114 = fn_t2p_rt_console_ts_boundMethod_7410____09733cf069(state, value_110, value_113)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _roots.operands[-1].append(value_115)
                            value_116 = _Cell(True)
                            _roots.operands[-1].append(value_116)
                            value_117 = _Cell(True)
                            _roots.operands[-1].append(value_117)
                            value_118 = _Cell(True)
                            _roots.operands[-1].append(value_118)
                            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_108, value_109, value_115, value_116, value_117, value_118)
                else:
                    pass
            try:
                value_120 = state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.get()
                value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                _roots.operands[0].append(value_121)
                return value_121
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_console_ts_consoleValue_7785___in_4662dc4916 = False
def fn_t2p_rt_console_ts_consoleValue_7785___in_4662dc4916(state):
    "Generated function: fn_t2p_rt_console_ts_consoleValue_7785___in_4662dc4916"
    global _linked_fn_t2p_rt_console_ts_consoleValue_7785___in_4662dc4916, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_console_ts_consoleValue_7785___in_4662dc4916:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_console_ts_consoleValue_7785___in_4662dc4916 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_console_ts_t2p_u7432705f72745f636_23f6b90740(state):
    "Generated function: fn_t2p_rt_console_ts_t2p_u7432705f72745f636_23f6b90740"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_console_ts_consoleValue_7785___in_4662dc4916(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
