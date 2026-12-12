# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_events_ts_jsNodeEventMarkImm_1f5966e433 = False
def fn_t2p_rt_node_events_ts_jsNodeEventMarkImm_1f5966e433(state, local_t2p_l8282_89c7d79e81_0) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeEventMarkImm_1f5966e433"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeEventMarkImm_1f5966e433, unit_c5b759cbee62, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeEventMarkImm_1f5966e433:
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_events_ts_jsNodeEventMarkImm_1f5966e433 = True
    with state._heap.frame(state, (local_t2p_l8282_89c7d79e81_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l8282_89c7d79e81_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(7).value = True
            finally:
                _roots.heap.poll()
            try:
                value_7 = local_t2p_l8282_89c7d79e81_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = _storage._copy_a23f0f416c0c47(value_9, False)
                local_t2p_l8283_0f840fac32_10 = _roots.bind(_Cell(value_10))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8283_0f840fac32_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_a23f0f416c0c47(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = value_13.tag
                value_15 = value_14 == 1
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l8282_89c7d79e81_0.get()
                        _roots.operands[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l8283_0f840fac32_10.get()
                        _roots.operands[-1].append(value_21)
                        if value_21.tag != 1:
                            raise PortableFault(1, None)
                        value_22 = value_21.cells[4].get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(True)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeEventWriteSl_8eed89a764(state, value_20, value_24, value_27)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_jsNodeAddWithWeak__840669b42d = False
def fn_t2p_rt_node_events_ts_jsNodeAddWithWeak__840669b42d(state, local_t2p_l8341_766dbf9c23_0, local_t2p_l8342_b162f4751e_1, local_t2p_l8343_c29f5a2bfd_2, local_t2p_l8344_1bd2b91c6a_3, local_t2p_l8345_33a0397cb8_4, local_t2p_l8346_36d661d20a_5, local_t2p_l8347_13b3d0f96c_6, local_t2p_l8348_21d0c130d0_7, local_t2p_l8349_5ed7097a55_8) -> None:
    "Generated function: fn_t2p_rt_node_events_ts_jsNodeAddWithWeak__840669b42d"
    global _linked_fn_t2p_rt_node_events_ts_jsNodeAddWithWeak__840669b42d, unit_232313f05355, unit_49c1a88cceb2, unit_5b21311afb88, unit_62e7f3cd3e6b, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_events_ts_jsNodeAddWithWeak__840669b42d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3 import types as unit_49c1a88cceb2
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_5 as unit_5b21311afb88
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_3 as unit_62e7f3cd3e6b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_events_ts_jsNodeAddWithWeak__840669b42d = True
    with state._heap.frame(state, (local_t2p_l8341_766dbf9c23_0, local_t2p_l8342_b162f4751e_1, local_t2p_l8343_c29f5a2bfd_2, local_t2p_l8344_1bd2b91c6a_3, local_t2p_l8345_33a0397cb8_4, local_t2p_l8346_36d661d20a_5, local_t2p_l8347_13b3d0f96c_6, local_t2p_l8348_21d0c130d0_7, local_t2p_l8349_5ed7097a55_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8349_5ed7097a55_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_12)
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("t2p: EventTarget weak listeners need native weak retention and retirement")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                        _roots.operands[-1].append(value_15)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8343_c29f5a2bfd_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_18)
                value_20 = _roots.keep(not (value_19))
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l8343_c29f5a2bfd_2.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                    value_24 = value_23 != 6
                    value_21 = value_24
                if value_21:
                    with _roots.heap.statement_context:
                        value_25 = _Cell("t2p: EventTarget registration needs a validated listener")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                        _roots.operands[-1].append(value_26)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l8341_766dbf9c23_0.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l8342_b162f4751e_1.get()
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, value_28, value_30)
                local_t2p_l8350_a0bfd075c0_31 = value_31
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l8342_b162f4751e_1.get()
                        value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(False)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_62e7f3cd3e6b.fn_t2p_rt_node_events_ts_listenerNode_9877__18bfbc95b0(state, value_35, value_36, value_37, value_38, value_39, value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l8348_21d0c130d0_7.get()
                        value_43 = _roots.keep(unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_ListenerRoot_1528__031f89104a(value_33, 0.0, value_41, value_42))
                        local_t2p_l8351_5a5bd8be31_43 = _roots.bind(_Cell(value_43))
                    value_45 = _roots.keep(local_t2p_l8351_5a5bd8be31_43)
                    value_46 = _roots.keep(value_45)
                local_t2p_l8352_a651aca646_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                value_48 = local_t2p_l8350_a0bfd075c0_31
                value_49 = value_48 >= 0.0
                if value_49:
                    try:
                        value_50 = local_t2p_l8341_766dbf9c23_0.get()
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        value_54 = local_t2p_l8350_a0bfd075c0_31
                        value_55 = value_54
                        if math.isnan(value_55):
                            value_55 = 0
                        elif math.isinf(value_55):
                            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                        else:
                            value_55 = int(value_55)
                        value_56 = int(value_55) & ((1 << 64) - 1)
                        if value_56 < 0 or value_56 >= len(value_53.cells):
                            raise PortableFault(1, None)
                        value_57 = value_53.cells[value_56].get()
                        local_t2p_l8352_a651aca646_46.value = value_57
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_58 = local_t2p_l8352_a651aca646_46.get()
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                local_t2p_l8353_2a7f1d2a30_60 = _roots.bind(_Cell(value_60))
            finally:
                _roots.heap.poll()
            try:
                value_62 = local_t2p_l8353_2a7f1d2a30_60.get()
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                value_65 = _storage._copy_9539da2b88e4f3(value_64, False)
                local_t2p_l8354_08cf25d922_65 = _roots.bind(_Cell(value_65))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_67 = local_t2p_l8354_08cf25d922_65.get()
                        value_68 = _storage._read_tag_9539da2b88e4f3(value_67, None)
                        value_69 = value_68 == 1
                        value_70 = value_69
                    finally:
                        _roots.heap.poll()
                    if not value_70:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = local_t2p_l8354_08cf25d922_65.get()
                                if value_71.tag != 1:
                                    raise PortableFault(1, None)
                                value_72 = value_71._read(0)
                                local_t2p_l8355_fd8e825ef7_72 = _roots.bind(_Cell(value_72))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_74 = local_t2p_l8355_fd8e825ef7_72.get()
                                _roots.operands[-1].append(value_74)
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                _roots.operands[-1].append(value_75)
                                value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                                _roots.operands[-1].append(value_76)
                                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                _roots.operands[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _roots.operands[-1].append(value_78)
                                value_79 = local_t2p_l8343_c29f5a2bfd_2.get()
                                _roots.operands[-1].append(value_79)
                                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                _roots.operands[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _roots.operands[-1].append(value_81)
                                value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_78, value_81)
                                value_83 = value_82
                                if value_82:
                                    value_84 = local_t2p_l8355_fd8e825ef7_72.get()
                                    _roots.operands[-1].append(value_84)
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = (value_85._fields[5].get() if value_85._addressed & (1 << 5) else value_85._fields[5])
                                    value_87 = local_t2p_l8345_33a0397cb8_4.get()
                                    value_88 = value_86 == value_87
                                    value_83 = value_88
                                if value_83:
                                    try:
                                        return None
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            try:
                                value_89 = local_t2p_l8355_fd8e825ef7_72.get()
                                local_t2p_l8353_2a7f1d2a30_60.value = value_89
                            finally:
                                _roots.heap.poll()
                            try:
                                value_90 = local_t2p_l8355_fd8e825ef7_72.get()
                                if value_90 is None:
                                    raise PortableFault(1, None)
                                value_91 = value_90.get()
                                value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                value_93 = _storage._copy_9539da2b88e4f3(value_92, False)
                                local_t2p_l8354_08cf25d922_65.value = _storage._store_9539da2b88e4f3(local_t2p_l8354_08cf25d922_65.value, value_93)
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
            with _roots.heap.statement_context:
                value_94 = local_t2p_l8343_c29f5a2bfd_2.get()
                _roots.operands[-1].append(value_94)
                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = local_t2p_l8344_1bd2b91c6a_3.get()
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = local_t2p_l8345_33a0397cb8_4.get()
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = local_t2p_l8346_36d661d20a_5.get()
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = local_t2p_l8347_13b3d0f96c_6.get()
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = local_t2p_l8348_21d0c130d0_7.get()
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = unit_62e7f3cd3e6b.fn_t2p_rt_node_events_ts_listenerNode_9877__18bfbc95b0(state, value_96, value_98, value_100, value_102, value_104, value_106)
                _roots.operands[-1].append(value_107)
                local_t2p_l8356_a3909a00e3_107 = _roots.bind(_Cell(value_107))
            try:
                value_109 = None
                try:
                    value_111 = local_t2p_l8356_a3909a00e3_107.get()
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111.get()
                    value_110 = value_112
                except PortableFault as value_113:
                    value_109 = value_113
                    value_110 = None
                value_114 = local_t2p_l8353_2a7f1d2a30_60.get()
                value_115 = value_114
                value_116 = unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_Link_1247____af1c3d8b34(1, (value_115,))
                if value_109 is not None:
                    raise value_109
                value_110._cell(0).value = _storage._store_9539da2b88e4f3(value_110._cell(0).value, value_116)
            finally:
                _roots.heap.poll()
            try:
                value_117 = None
                try:
                    value_119 = local_t2p_l8353_2a7f1d2a30_60.get()
                    if value_119 is None:
                        raise PortableFault(1, None)
                    value_120 = value_119.get()
                    value_118 = value_120
                except PortableFault as value_121:
                    value_117 = value_121
                    value_118 = None
                value_122 = local_t2p_l8356_a3909a00e3_107.get()
                value_123 = value_122
                value_124 = unit_49c1a88cceb2.Type_t2p_rt_node_events_ts_Link_1247____af1c3d8b34(1, (value_123,))
                if value_117 is not None:
                    raise value_117
                value_118._cell(1).value = _storage._store_9539da2b88e4f3(value_118._cell(1).value, value_124)
            finally:
                _roots.heap.poll()
            try:
                value_125 = None
                try:
                    value_127 = local_t2p_l8352_a651aca646_46.get()
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127.get()
                    value_126 = value_128
                except PortableFault as value_129:
                    value_125 = value_129
                    value_126 = None
                value_130 = local_t2p_l8352_a651aca646_46.get()
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130.get()
                value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                value_133 = value_132 + 1.0
                if value_125 is not None:
                    raise value_125
                value_126._cell(1).value = value_133
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_134 = local_t2p_l8348_21d0c130d0_7.get()
                if value_134:
                    try:
                        value_135 = None
                        try:
                            value_137 = local_t2p_l8352_a651aca646_46.get()
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_138 = value_137.get()
                            value_136 = value_138
                        except PortableFault as value_139:
                            value_135 = value_139
                            value_136 = None
                        if value_135 is not None:
                            raise value_135
                        value_136._cell(3).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_140 = local_t2p_l8341_766dbf9c23_0.get()
                _roots.operands[-1].append(value_140)
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140.get()
                _roots.operands[-1].append(value_141)
                value_142 = (value_141._fields[6].get() if value_141._addressed & (1 << 6) else value_141._fields[6])
                _roots.operands[-1].append(value_142)
                value_143 = local_t2p_l8352_a651aca646_46.get()
                _roots.operands[-1].append(value_143)
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143.get()
                _roots.operands[-1].append(value_144)
                value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                value_146 = local_t2p_l8342_b162f4751e_1.get()
                value_147 = local_t2p_l8343_c29f5a2bfd_2.get()
                _roots.operands[-1].append(value_147)
                value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                _roots.operands[-1].append(value_148)
                value_149 = local_t2p_l8344_1bd2b91c6a_3.get()
                value_150 = local_t2p_l8345_33a0397cb8_4.get()
                value_151 = local_t2p_l8346_36d661d20a_5.get()
                value_152 = local_t2p_l8349_5ed7097a55_8.get()
                _roots.operands[-1].append(value_152)
                value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                _roots.operands[-1].append(value_153)
                if value_142 is None:
                    raise PortableFault(1, None)
                value_154 = value_142.invoke(value_145, value_146, value_148, value_149, value_150, value_151, value_153)
            with _roots.heap.statement_context:
                value_155 = local_t2p_l8350_a0bfd075c0_31
                value_156 = value_155 < 0.0
                if value_156:
                    with _roots.heap.statement_context:
                        value_157 = local_t2p_l8341_766dbf9c23_0.get()
                        _roots.operands[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _roots.operands[-1].append(value_158)
                        value_159 = local_t2p_l8342_b162f4751e_1.get()
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        value_161 = unit_5b21311afb88.fn_t2p_rt_node_events_ts_rootIndex_9353____772789bd59(state, value_158, value_160)
                        local_t2p_l8357_4974fa05fb_161 = value_161
                    with _roots.heap.statement_context:
                        value_163 = local_t2p_l8357_4974fa05fb_161
                        value_164 = value_163 < 0.0
                        if value_164:
                            with _roots.heap.statement_context:
                                value_165 = local_t2p_l8341_766dbf9c23_0.get()
                                _roots.operands[-1].append(value_165)
                                if value_165 is None:
                                    raise PortableFault(1, None)
                                value_166 = value_165.get()
                                _roots.operands[-1].append(value_166)
                                value_167 = (value_166._fields[1].get() if value_166._addressed & (1 << 1) else value_166._fields[1])
                                _roots.operands[-1].append(value_167)
                                if value_167 is None:
                                    raise PortableFault(1, None)
                                value_168 = value_167.get()
                                _roots.operands[-1].append(value_168)
                                value_169 = local_t2p_l8352_a651aca646_46.get()
                                _roots.operands[-1].append(value_169)
                                value_170 = _roots.keep(value_168.capacity)
                                try:
                                    value_168.cells.append(_Cell(value_169))
                                    value_171 = _roots.keep(len(value_168.cells))
                                    value_168.capacity = value_170 if value_171 <= value_170 else max(value_171, max(1, value_170 * 2))
                                    if value_168.capacity != value_170:
                                        value_168.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        else:
                            try:
                                value_172 = None
                                try:
                                    value_174 = local_t2p_l8341_766dbf9c23_0.get()
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174.get()
                                    value_176 = (value_175._fields[1].get() if value_175._addressed & (1 << 1) else value_175._fields[1])
                                    if value_176 is None:
                                        raise PortableFault(1, None)
                                    value_177 = value_176.get()
                                    value_173 = value_177
                                except PortableFault as value_178:
                                    value_172 = value_178
                                    value_173 = None
                                value_179 = local_t2p_l8357_4974fa05fb_161
                                value_180 = value_179
                                if math.isnan(value_180):
                                    value_180 = 0
                                elif math.isinf(value_180):
                                    value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                                else:
                                    value_180 = int(value_180)
                                value_181 = int(value_180) & ((1 << 64) - 1)
                                value_182 = local_t2p_l8352_a651aca646_46.get()
                                if value_172 is not None:
                                    raise value_172
                                if value_181 < 0 or value_181 >= len(value_173.cells):
                                    raise PortableFault(1, None)
                                value_173.cells[value_181].value = value_182
                            finally:
                                _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_events_ts_nativePassiveKey_9_5c67e5224d = False
def fn_t2p_rt_node_events_ts_nativePassiveKey_9_5c67e5224d(state):
    "Generated function: fn_t2p_rt_node_events_ts_nativePassiveKey_9_5c67e5224d"
    global _linked_fn_t2p_rt_node_events_ts_nativePassiveKey_9_5c67e5224d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_events_ts_nativePassiveKey_9_5c67e5224d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_events_ts_nativePassiveKey_9_5c67e5224d = True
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
