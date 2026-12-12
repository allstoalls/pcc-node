# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node24_events_ts_mutable_4474____a71e296e1a = False
def fn_t2p_rt_node24_events_ts_mutable_4474____a71e296e1a(state, local_t2p_l10486_eabe0ebb8c_0, local_t2p_l10487_fc46e847cd_1, local_t2p_l10488_d1c9d47c07_2, local_t2p_l10489_1bcce66379_3):
    "Generated function: fn_t2p_rt_node24_events_ts_mutable_4474____a71e296e1a"
    global _linked_fn_t2p_rt_node24_events_ts_mutable_4474____a71e296e1a, unit_232313f05355, unit_37fa0439de43, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_node24_events_ts_mutable_4474____a71e296e1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_37fa0439de43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node24_events_ts_mutable_4474____a71e296e1a = True
    with state._heap.frame(state, (local_t2p_l10486_eabe0ebb8c_0, local_t2p_l10487_fc46e847cd_1, local_t2p_l10488_d1c9d47c07_2, local_t2p_l10489_1bcce66379_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10489_1bcce66379_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l10486_eabe0ebb8c_0.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_7, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("Gt")
                _roots.operands[-1].append(value_18)
                value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_14, value_17, value_18)
                if value_19:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_20 = local_t2p_l10486_eabe0ebb8c_0.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = local_t2p_l10489_1bcce66379_3.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = unit_37fa0439de43.fn_t2p_rt_node24_events_ts_cloneArray_4095__aef688ec57(state, value_21, value_24)
                            _roots.operands[-1].append(value_25)
                            local_t2p_l10490_505c28f1fc_25 = _roots.bind(_Cell(value_25))
                        with _roots.heap.statement_context:
                            value_27 = local_t2p_l10490_505c28f1fc_25.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = local_t2p_l10486_eabe0ebb8c_0.get()
                            _roots.operands[-1].append(value_30)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                            _roots.operands[-1].append(value_32)
                            value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(0.0)
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_29, value_34, value_37)
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l10489_1bcce66379_3.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell("warned")
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_41, value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_44)
                            if value_45:
                                with _roots.heap.statement_context:
                                    value_46 = local_t2p_l10490_505c28f1fc_25.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell("warned")
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(True)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_48, value_49, value_52)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_54 = local_t2p_l10487_fc46e847cd_1.get()
                            _roots.operands[-1].append(value_54)
                            value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = local_t2p_l10488_d1c9d47c07_2.get()
                            _roots.operands[-1].append(value_57)
                            value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = local_t2p_l10490_505c28f1fc_25.get()
                            _roots.operands[-1].append(value_60)
                            value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _roots.operands[-1].append(value_62)
                            value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_56, value_59, value_62)
                        try:
                            value_64 = local_t2p_l10490_505c28f1fc_25.get()
                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                            _roots.operands[0].append(value_65)
                            return value_65
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            try:
                value_66 = local_t2p_l10489_1bcce66379_3.get()
                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_listeners_11984__b3badb87f3 = False
def fn_t2p_rt_node24_events_ts_listeners_11984__b3badb87f3(state, local_t2p_l10548_5823220a7c_0, local_t2p_l10549_34cd64380d_1, local_t2p_l10550_55c18bd172_2, local_t2p_l10551_99d1776252_3):
    "Generated function: fn_t2p_rt_node24_events_ts_listeners_11984__b3badb87f3"
    global _linked_fn_t2p_rt_node24_events_ts_listeners_11984__b3badb87f3, unit_232313f05355, unit_37fa0439de43, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node24_events_ts_listeners_11984__b3badb87f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_37fa0439de43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node24_events_ts_listeners_11984__b3badb87f3 = True
    with state._heap.frame(state, (local_t2p_l10548_5823220a7c_0, local_t2p_l10549_34cd64380d_1, local_t2p_l10550_55c18bd172_2, local_t2p_l10551_99d1776252_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10549_34cd64380d_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("_events")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l10552_91d2722c0c_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l10552_91d2722c0c_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 == 0
                if value_13:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_14 = _Vector([], 0)
                                local_t2p_l10553_e7b032d296_14 = _roots.bind(_Cell(value_14))
                            finally:
                                _roots.heap.poll()
                            value_16 = _roots.keep(local_t2p_l10553_e7b032d296_14)
                            value_17 = _roots.keep(value_16)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l10552_91d2722c0c_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l10550_55c18bd172_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_22, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l10554_fbf510e357_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                value_28 = local_t2p_l10554_fbf510e357_26.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 0
                if value_30:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_31 = _Vector([], 0)
                                local_t2p_l10555_3aeccb7792_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l10555_3aeccb7792_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_35)
                        _roots.operands[-1].append(value_36)
                        _roots.operands[0].append(value_36)
                        return value_36
                else:
                    pass
            with _roots.heap.statement_context:
                value_37 = local_t2p_l10554_fbf510e357_26.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_39)
                value_41 = value_40 == "function"
                if value_41:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l10551_99d1776252_3.get()
                            value_43 = _roots.keep(not (value_42))
                            if value_43:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_44 = local_t2p_l10554_fbf510e357_26.get()
                                            value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                            value_46 = _Cell(value_45)
                                            value_47 = _Vector([value_46], 1)
                                            local_t2p_l10556_8415dae0f6_47 = _roots.bind(_Cell(value_47))
                                        finally:
                                            _roots.heap.poll()
                                        value_49 = _roots.keep(local_t2p_l10556_8415dae0f6_47)
                                        value_50 = _roots.keep(value_49)
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_51)
                                    _roots.operands[-1].append(value_52)
                                    _roots.operands[0].append(value_52)
                                    return value_52
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_53 = local_t2p_l10554_fbf510e357_26.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                            _roots.operands[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell("listener")
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_55, value_56)
                            _roots.operands[-1].append(value_57)
                            local_t2p_l10557_43c8042fc8_57 = _roots.bind(_Cell(value_57))
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l10557_43c8042fc8_57.get()
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_61)
                                    if value_62:
                                        value_64 = local_t2p_l10557_43c8042fc8_57.get()
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                        _roots.operands[-1].append(value_65)
                                        value_63 = value_65
                                    else:
                                        value_66 = local_t2p_l10554_fbf510e357_26.get()
                                        _roots.operands[-1].append(value_66)
                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                        _roots.operands[-1].append(value_67)
                                        value_63 = value_67
                                    value_68 = _Cell(value_63)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = _roots.keep(_Vector([value_68], 1))
                                    local_t2p_l10558_09fc2a22da_69 = _roots.bind(_Cell(value_69))
                                value_71 = _roots.keep(local_t2p_l10558_09fc2a22da_69)
                                value_72 = _roots.keep(value_71)
                            value_73 = _Cell(value_72)
                            _roots.operands[-1].append(value_73)
                            value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_73)
                            _roots.operands[-1].append(value_74)
                            _roots.operands[0].append(value_74)
                            return value_74
                else:
                    pass
            with _roots.heap.statement_context:
                value_75 = local_t2p_l10548_5823220a7c_0.get()
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = local_t2p_l10554_fbf510e357_26.get()
                _roots.operands[-1].append(value_77)
                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = unit_37fa0439de43.fn_t2p_rt_node24_events_ts_cloneArray_4095__aef688ec57(state, value_76, value_79)
                _roots.operands[-1].append(value_80)
                local_t2p_l10559_c97109cc81_80 = _roots.bind(_Cell(value_80))
            with _roots.heap.statement_context:
                value_82 = local_t2p_l10551_99d1776252_3.get()
                if value_82:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l10560_3c2c79b8f2_82 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                with _roots.heap.statement_context:
                                    value_84 = local_t2p_l10560_3c2c79b8f2_82
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_85)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = local_t2p_l10559_c97109cc81_80.get()
                                    _roots.operands[-1].append(value_88)
                                    value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = _Cell("length")
                                    _roots.operands[-1].append(value_91)
                                    value_92 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_90, value_91)
                                    _roots.operands[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _roots.operands[-1].append(value_93)
                                    value_94 = _Cell("Lt")
                                    _roots.operands[-1].append(value_94)
                                    value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_87, value_93, value_94)
                                    value_96 = value_95
                                if not value_96:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_97 = local_t2p_l10559_c97109cc81_80.get()
                                            _roots.operands[-1].append(value_97)
                                            value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                            _roots.operands[-1].append(value_98)
                                            value_99 = _Cell(value_98)
                                            _roots.operands[-1].append(value_99)
                                            value_100 = local_t2p_l10560_3c2c79b8f2_82
                                            value_101 = _Cell(value_100)
                                            _roots.operands[-1].append(value_101)
                                            value_102 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_99, value_101)
                                            _roots.operands[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _roots.operands[-1].append(value_103)
                                            value_104 = _Cell("listener")
                                            _roots.operands[-1].append(value_104)
                                            value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_103, value_104)
                                            _roots.operands[-1].append(value_105)
                                            local_t2p_l10561_0f3840c05a_105 = _roots.bind(_Cell(value_105))
                                        with _roots.heap.statement_context:
                                            value_107 = local_t2p_l10561_0f3840c05a_105.get()
                                            _roots.operands[-1].append(value_107)
                                            value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                            _roots.operands[-1].append(value_108)
                                            value_109 = _Cell(value_108)
                                            _roots.operands[-1].append(value_109)
                                            value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_109)
                                            value_111 = value_110 == "function"
                                            if value_111:
                                                def value_112():
                                                    nonlocal local_t2p_l10560_3c2c79b8f2_82
                                                    with _roots.heap.statement_context:
                                                        value_113 = local_t2p_l10559_c97109cc81_80.get()
                                                        _roots.operands[-1].append(value_113)
                                                        value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                                                        _roots.operands[-1].append(value_114)
                                                        value_115 = _Cell(value_114)
                                                        _roots.operands[-1].append(value_115)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_116 = local_t2p_l10560_3c2c79b8f2_82
                                                                local_t2p_l10562_c3f1580c53_116 = value_116
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_118 = local_t2p_l10562_c3f1580c53_116
                                                            value_119 = value_118 == 0.0
                                                            if value_119:
                                                                value_120 = "0"
                                                            else:
                                                                value_121 = local_t2p_l10562_c3f1580c53_116
                                                                value_122 = _roots.keep(_t2p_float_text(value_121, 64, "Decimal"))
                                                                value_120 = value_122
                                                            value_123 = _roots.keep(value_120)
                                                        value_124 = "" + value_123
                                                        value_125 = _Cell(value_124)
                                                        _roots.operands[-1].append(value_125)
                                                        value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_125)
                                                        _roots.operands[-1].append(value_126)
                                                        value_127 = _Cell(value_126)
                                                        _roots.operands[-1].append(value_127)
                                                        value_128 = local_t2p_l10561_0f3840c05a_105.get()
                                                        _roots.operands[-1].append(value_128)
                                                        value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                                                        _roots.operands[-1].append(value_129)
                                                        value_130 = _Cell(value_129)
                                                        _roots.operands[-1].append(value_130)
                                                        value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_115, value_127, value_130)
                                                value_112()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_132 = local_t2p_l10560_3c2c79b8f2_82
                                        value_133 = value_132 + 1.0
                                        local_t2p_l10560_3c2c79b8f2_82 = value_133
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_134 = local_t2p_l10559_c97109cc81_80.get()
                value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                _roots.operands[0].append(value_135)
                return value_135
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4(state, local_t2p_l10649_858aa4fc6c_0, local_t2p_l10650_b70da242b5_1, local_t2p_l10651_e5b274a2d8_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_11_f0129064e4 = True
    with state._heap.frame(state, (local_t2p_l10649_858aa4fc6c_0, local_t2p_l10650_b70da242b5_1, local_t2p_l10651_e5b274a2d8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l10649_858aa4fc6c_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = local_t2p_l10650_b70da242b5_1.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l10651_e5b274a2d8_2.get()
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_9, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_6, value_13], 2))
                        local_t2p_l10652_967a6b61eb_14 = _roots.bind(_Cell(value_14))
                    value_16 = _roots.keep(local_t2p_l10652_967a6b61eb_14)
                    value_17 = _roots.keep(value_16)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_12bdada051 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_16_12bdada051(state, local_t2p_l10694_64affb863a_0, local_t2p_l10695_7d82067fed_1):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_16_12bdada051"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_12bdada051, unit_47baa0ffc110, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_12bdada051:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_0 as unit_47baa0ffc110
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_12bdada051 = True
    with state._heap.frame(state, (local_t2p_l10694_64affb863a_0, local_t2p_l10695_7d82067fed_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10694_64affb863a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10695_7d82067fed_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l10695_7d82067fed_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(1.0)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_47baa0ffc110.fn_t2p_rt_node24_events_ts_listenerCount_12_c6134a570d(state, value_5, value_10, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_309c3d3358 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_16_309c3d3358(state, local_t2p_l10699_1c48fd631c_0, local_t2p_l10700_81d6a7465f_1, local_t2p_l10701_06954157d2_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_16_309c3d3358"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_309c3d3358, unit_232313f05355, unit_60442216a399, unit_711cab51423d, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_309c3d3358:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_5 as unit_60442216a399
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_3 as unit_711cab51423d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_309c3d3358 = True
    with state._heap.frame(state, (local_t2p_l10699_1c48fd631c_0, local_t2p_l10700_81d6a7465f_1, local_t2p_l10701_06954157d2_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10700_81d6a7465f_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("_eventsCount")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_9, value_12)
                if value_13:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_14 = _Vector([], 0)
                                local_t2p_l10702_02c9ba91ae_14 = _roots.bind(_Cell(value_14))
                            finally:
                                _roots.heap.poll()
                            value_16 = _roots.keep(local_t2p_l10702_02c9ba91ae_14)
                            value_17 = _roots.keep(value_16)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l10700_81d6a7465f_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("_events")
                _roots.operands[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_22, value_23)
                _roots.operands[-1].append(value_24)
                local_t2p_l10703_c336940f6f_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_26 = _Vector([], 0)
                        local_t2p_l10704_7a708b69ef_26 = _roots.bind(_Cell(value_26))
                    finally:
                        _roots.heap.poll()
                    value_28 = _roots.keep(local_t2p_l10704_7a708b69ef_26)
                    value_29 = _roots.keep(value_28)
                local_t2p_l10705_422ae8797a_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l10699_1c48fd631c_0.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = (value_32._fields[9].get() if value_32._addressed & (1 << 9) else value_32._fields[9])
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                with _roots.heap.scope_context:
                    try:
                        value_38 = local_t2p_l10703_c336940f6f_24.get()
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        value_40 = _Cell(value_39)
                        value_41 = _Vector([value_40], 1)
                        local_t2p_l10706_ff96dc537e_41 = _roots.bind(_Cell(value_41))
                    finally:
                        _roots.heap.poll()
                    value_43 = _roots.keep(local_t2p_l10706_ff96dc537e_41)
                    value_44 = _roots.keep(value_43)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_35, value_37, value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l10703_c336940f6f_24.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l10705_422ae8797a_29.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                def value_53(capture0, capture1):
                    def invoke(argument2):
                        return unit_711cab51423d.fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _storage._copy_37f69ecb266d05(value_54, True)
                        value_56 = _Cell(value_55)
                        value_57 = capture1.get()
                        value_58 = _Cell(value_57)
                        return value_53(value_56, value_58)
                    return _Function(unit_711cab51423d.fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd, invoke, clone, state._function_code(unit_711cab51423d.fn_t2p_rt_node24_events_ts_t2p_static_fn_16_4c2b4de1cd), (state, capture0, capture1,))
                value_59 = _roots.keep(value_53(value_50, value_52))
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_60442216a399.fn_t2p_rt_node24_events_ts_each_2967____13ea0a0a96(state, value_47, value_60)
            with _roots.heap.statement_context:
                value_62 = local_t2p_l10705_422ae8797a_29.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_63)
                _roots.operands[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_812dea60b8 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_16_812dea60b8(state, local_t2p_l10707_64bb35ceb6_0, local_t2p_l10708_d2674b2797_1, local_t2p_l10709_1ad14ae9ed_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_16_812dea60b8"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_812dea60b8, unit_978244ecfe9e, unit_f7fb2c430173
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_812dea60b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_6 as unit_f7fb2c430173
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_16_812dea60b8 = True
    with state._heap.frame(state, (local_t2p_l10707_64bb35ceb6_0, local_t2p_l10708_d2674b2797_1, local_t2p_l10709_1ad14ae9ed_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10707_64bb35ceb6_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10708_d2674b2797_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10709_1ad14ae9ed_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_f7fb2c430173.fn_t2p_rt_node24_events_ts_init_3229____356b29e530(state, value_5, value_8, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_25d5a522a8 = False
def fn_t2p_rt_node24_events_ts_t2p_static_fn_17_25d5a522a8(state, local_t2p_l10730_ce9b468198_0, local_t2p_l10731_8c4afa5f5f_1, local_t2p_l10732_7bfdf74236_2):
    "Generated function: fn_t2p_rt_node24_events_ts_t2p_static_fn_17_25d5a522a8"
    global _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_25d5a522a8, unit_3f738d404a83, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_25d5a522a8:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node24_events_ts_t2p_static_fn_17_25d5a522a8 = True
    with state._heap.frame(state, (local_t2p_l10730_ce9b468198_0, local_t2p_l10731_8c4afa5f5f_1, local_t2p_l10732_7bfdf74236_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l10730_ce9b468198_0.get()
                        _roots.operands[-1].append(value_4)
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("captureRejections")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Cell("get")
                                value_13 = _Cell("set")
                                value_14 = _Cell("enumerable")
                                value_15 = _Vector([value_12, value_13, value_14], 3)
                                local_t2p_l10733_b09562b74c_15 = _roots.bind(_Cell(value_15))
                            finally:
                                _roots.heap.poll()
                            value_17 = _roots.keep(local_t2p_l10733_b09562b74c_15)
                            value_18 = _roots.keep(value_17)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l10731_8c4afa5f5f_1.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l10732_7bfdf74236_2.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(True)
                                _roots.operands[-1].append(value_26)
                                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = _roots.keep(_Vector([value_22, value_25, value_28], 3))
                                local_t2p_l10734_2fb3e4efb2_29 = _roots.bind(_Cell(value_29))
                            value_31 = _roots.keep(local_t2p_l10734_2fb3e4efb2_29)
                            value_32 = _roots.keep(value_31)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_property_1535____8aa0ef77ba(state, value_19, value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_8, value_11, value_35], 3))
                        local_t2p_l10735_5b62dd10ab_36 = _roots.bind(_Cell(value_36))
                    value_38 = _roots.keep(local_t2p_l10735_5b62dd10ab_36)
                    value_39 = _roots.keep(value_38)
                _roots.operands[0].append(value_39)
                return value_39
            return None
        except _Return as returned:
            return returned.value
