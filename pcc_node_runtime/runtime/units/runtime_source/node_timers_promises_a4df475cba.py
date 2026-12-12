# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_timers_promises_ts_validate__2ddbf1e42a = False
def fn_t2p_rt_node_timers_promises_ts_validate__2ddbf1e42a(state, local_t2p_l15356_312265d491_0, local_t2p_l15357_e3b3f537f3_1) -> None:
    "Generated function: fn_t2p_rt_node_timers_promises_ts_validate__2ddbf1e42a"
    global _linked_fn_t2p_rt_node_timers_promises_ts_validate__2ddbf1e42a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_timers_promises_ts_validate__2ddbf1e42a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_timers_promises_ts_validate__2ddbf1e42a = True
    with state._heap.frame(state, (local_t2p_l15356_312265d491_0, local_t2p_l15357_e3b3f537f3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15356_312265d491_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l15356_312265d491_0.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 != 3
                    value_6 = value_9
                if value_6:
                    with _roots.heap.statement_context:
                        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l15356_312265d491_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_15)
                        value_17 = "The \"delay\" argument must be of type number. Received " + value_16
                        value_18 = value_17 + ""
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_11, value_12, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_21)
                        _roots.operands[-1].append(value_22)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l15357_e3b3f537f3_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._read_tag_37f69ecb266d05(value_23, _roots.operands[-1])
                value_25 = value_24 != 6
                value_26 = value_25
                if not value_25:
                    value_27 = local_t2p_l15357_e3b3f537f3_1.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_29)
                    value_26 = value_30
                value_31 = value_26
                if not value_26:
                    value_32 = local_t2p_l15357_e3b3f537f3_1.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_34)
                    value_31 = value_35
                if value_31:
                    with _roots.heap.statement_context:
                        value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("ERR_INVALID_ARG_TYPE")
                        _roots.operands[-1].append(value_38)
                        value_39 = local_t2p_l15357_e3b3f537f3_1.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_41)
                        value_43 = "The \"options\" argument must be of type object. Received " + value_42
                        value_44 = value_43 + ""
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_37, value_38, value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_47)
                        _roots.operands[-1].append(value_48)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l15357_e3b3f537f3_1.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell("signal")
                _roots.operands[-1].append(value_52)
                value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                _roots.operands[-1].append(value_53)
                value_54 = value_53.tag
                value_55 = value_54 != 0
                if value_55:
                    with _roots.heap.statement_context:
                        value_56 = _Cell("t2p: timers/promises AbortSignal cancellation requires its original Node event protocol")
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_56)
                        _roots.operands[-1].append(value_57)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_58 = local_t2p_l15357_e3b3f537f3_1.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell("ref")
                _roots.operands[-1].append(value_61)
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_60, value_61)
                _roots.operands[-1].append(value_62)
                value_63 = value_62.tag
                value_64 = value_63 != 0
                if value_64:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_65 = local_t2p_l15357_e3b3f537f3_1.get()
                            _roots.operands[-1].append(value_65)
                            value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                            _roots.operands[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _roots.operands[-1].append(value_67)
                            value_68 = _Cell("ref")
                            _roots.operands[-1].append(value_68)
                            value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_67, value_68)
                            _roots.operands[-1].append(value_69)
                            local_t2p_l15358_5ee6d07037_69 = _roots.bind(_Cell(value_69))
                        with _roots.heap.statement_context:
                            value_71 = local_t2p_l15358_5ee6d07037_69.get()
                            _roots.operands[-1].append(value_71)
                            value_72 = _storage._read_tag_37f69ecb266d05(value_71, _roots.operands[-1])
                            value_73 = value_72 != 2
                            if value_73:
                                with _roots.heap.statement_context:
                                    value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _Cell("ERR_INVALID_ARG_TYPE")
                                    _roots.operands[-1].append(value_76)
                                    value_77 = local_t2p_l15358_5ee6d07037_69.get()
                                    _roots.operands[-1].append(value_77)
                                    value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_79)
                                    value_81 = "The \"options.ref\" property must be of type boolean. Received " + value_80
                                    value_82 = value_81 + ""
                                    value_83 = _Cell(value_82)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_75, value_76, value_83)
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_85)
                                    _roots.operands[-1].append(value_86)
                            else:
                                pass
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_timers_promises_ts_setTimeou_8f0aa972b3 = False
def fn_t2p_rt_node_timers_promises_ts_setTimeou_8f0aa972b3(state, local_t2p_l15359_115f722dbb_0, local_t2p_l15360_5c4da0eb0a_1):
    "Generated function: fn_t2p_rt_node_timers_promises_ts_setTimeou_8f0aa972b3"
    global _linked_fn_t2p_rt_node_timers_promises_ts_setTimeou_8f0aa972b3, unit_314b80af8b0c, unit_6f99ff2b8ed8, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3368f93cc37, unit_c5fed1039dd5, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_timers_promises_ts_setTimeou_8f0aa972b3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_node_runtime.runtime.units.runtime_source import node_session_f4c2cc06d6 as unit_6f99ff2b8ed8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import node_timers_1c3a539749 as unit_a3368f93cc37
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_timers_promises_ts_setTimeou_8f0aa972b3 = True
    with state._heap.frame(state, (local_t2p_l15359_115f722dbb_0, local_t2p_l15360_5c4da0eb0a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15360_5c4da0eb0a_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l15361_5dbb94632f_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15360_5c4da0eb0a_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(1.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l15362_61750bb5c3_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l15360_5c4da0eb0a_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(2.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l15363_f5407af5a8_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l15363_f5407af5a8_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 0
                if value_20:
                    value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                    _roots.operands[-1].append(value_22)
                    value_21 = value_22
                else:
                    value_23 = local_t2p_l15363_f5407af5a8_16.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_21 = value_24
                local_t2p_l15364_293906bb1a_24 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_26 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l15361_5dbb94632f_6.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = local_t2p_l15364_293906bb1a_24.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = fn_t2p_rt_node_timers_promises_ts_validate__2ddbf1e42a(state, value_30, value_33)
                    except _Thrown as value_27:
                        if value_27.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l15365_5ac7dd0da1_34 = _roots.bind(_Cell(value_27.value))
                                with _roots.heap.statement_context:
                                    value_36 = local_t2p_l15365_5ac7dd0da1_34.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _roots.operands[-1].append(value_38)
                                    value_39 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_4201d4c04a(state, value_38)
                                    _roots.operands[-1].append(value_39)
                                    raise _Return(value_39)
                        else:
                            raise
                except BaseException as value_27:
                    value_26 = value_27
                if not isinstance(value_26, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_26):
                            pass
                    except BaseException as value_27:
                        value_26 = value_27
                if value_26 is not None:
                    raise value_26
            with _roots.heap.statement_context:
                value_40 = local_t2p_l15364_293906bb1a_24.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("signal")
                _roots.operands[-1].append(value_43)
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_42, value_43)
                _roots.operands[-1].append(value_44)
                value_45 = value_44.tag
                value_46 = value_45 != 0
                if value_46:
                    with _roots.heap.statement_context:
                        value_47 = _Cell("t2p: timers/promises AbortSignal cancellation requires its original Node event protocol")
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_47)
                        _roots.operands[-1].append(value_48)
                        raise _Return(value_48)
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l15364_293906bb1a_24.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell("ref")
                _roots.operands[-1].append(value_52)
                value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                _roots.operands[-1].append(value_53)
                local_t2p_l15366_a7822843e9_53 = _roots.bind(_Cell(value_53))
            with _roots.heap.statement_context:
                value_55 = local_t2p_l15366_a7822843e9_53.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                value_57 = value_56 == 0
                if value_57:
                    value_58 = True
                else:
                    value_59 = local_t2p_l15366_a7822843e9_53.get()
                    _roots.operands[-1].append(value_59)
                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                    _roots.operands[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _roots.operands[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_61)
                    value_58 = value_62
                local_t2p_l15367_1bc3f8394e_62 = value_58
            with _roots.heap.statement_context:
                value_64 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_64)
                local_t2p_l15368_f43fe9cc15_64 = _roots.bind(_Cell(value_64))
            with _roots.heap.statement_context:
                value_66 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4(state)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l15361_5dbb94632f_6.get()
                _roots.operands[-1].append(value_67)
                value_68 = _storage._read_tag_37f69ecb266d05(value_67, _roots.operands[-1])
                value_69 = value_68 == 3
                if value_69:
                    value_71 = local_t2p_l15361_5dbb94632f_6.get()
                    _roots.operands[-1].append(value_71)
                    if value_71.tag != 3:
                        raise PortableFault(1, None)
                    value_72 = value_71._read(0)
                    value_70 = value_72
                else:
                    if 0.0 == 0.0:
                        value_73 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_73 = 0.0 / 0.0
                    value_70 = value_73
                value_74 = _Cell(value_70)
                _roots.operands[-1].append(value_74)
                value_75 = local_t2p_l15367_1bc3f8394e_62
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = local_t2p_l15362_61750bb5c3_11.get()
                _roots.operands[-1].append(value_77)
                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = local_t2p_l15368_f43fe9cc15_64.get()
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                def value_82(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050(state, capture0, capture1)
                    def clone():
                        value_83 = capture0.get()
                        value_84 = _storage._copy_37f69ecb266d05(value_83, True)
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = _Cell(value_86)
                        return value_82(value_85, value_87)
                    return _Function(fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050, invoke, clone, state._function_code(fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050), (state, capture0, capture1,))
                value_88 = _roots.keep(value_82(value_79, value_81))
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_jsNodeTimerInsert__0b7687dc34(state, value_74, value_76, value_89)
            with _roots.heap.statement_context:
                value_91 = local_t2p_l15368_f43fe9cc15_64.get()
                _roots.operands[-1].append(value_91)
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91.get()
                _roots.operands[-1].append(value_92)
                value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                _roots.operands[-1].append(value_93)
                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                _roots.operands[-1].append(value_94)
                raise _Return(value_94)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_timers_promises_ts_jsNodeTim_377e4a25be = False
def fn_t2p_rt_node_timers_promises_ts_jsNodeTim_377e4a25be(state, local_t2p_l15369_648521d226_0):
    "Generated function: fn_t2p_rt_node_timers_promises_ts_jsNodeTim_377e4a25be"
    global _linked_fn_t2p_rt_node_timers_promises_ts_jsNodeTim_377e4a25be, unit_201b5cbcfa51, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_timers_promises_ts_jsNodeTim_377e4a25be:
        from pcc_node_runtime.runtime.units.runtime_source import node_timers_metadata_37494edc89 as unit_201b5cbcfa51
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_timers_promises_ts_jsNodeTim_377e4a25be = True
    with state._heap.frame(state, (local_t2p_l15369_648521d226_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15369_648521d226_0.get()
                value_3 = value_2 == "setTimeout"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = state.global_t2p_rt_node_timers_promises_ts_setTimeou_970c8bd8b6.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                        value_6 = value_5 == 0
                        if value_6:
                            with _roots.heap.statement_context:
                                value_7 = _Cell("setTimeout")
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(2.0)
                                _roots.operands[-1].append(value_8)
                                value_9 = state.global_t2p_rt_node_timers_metadata_ts_nodeTimer_7f59b93d5d.get()
                                value_10 = _Cell(value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(True)
                                _roots.operands[-1].append(value_11)
                                value_12 = _Cell(True)
                                _roots.operands[-1].append(value_12)
                                def value_13():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_t2p_rt_node_timers_promises_ts_t2p_stati_7aede3b355(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_13()
                                    return _Function(fn_t2p_rt_node_timers_promises_ts_t2p_stati_7aede3b355, invoke, clone, state._function_code(fn_t2p_rt_node_timers_promises_ts_t2p_stati_7aede3b355), (state, ))
                                value_14 = _roots.keep(value_13())
                                value_15 = _Cell(value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_7, value_8, value_10, value_11, value_12, value_15)
                                _roots.operands[-1].append(value_16)
                                state.global_t2p_rt_node_timers_promises_ts_setTimeou_970c8bd8b6.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_timers_promises_ts_setTimeou_970c8bd8b6.value, value_16)
                        else:
                            pass
                    try:
                        value_17 = state.global_t2p_rt_node_timers_promises_ts_setTimeou_970c8bd8b6.get()
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[0].append(value_18)
                        return value_18
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l15369_648521d226_0.get()
                value_20 = "t2p: timers/promises." + value_19
                value_21 = value_20 + " is not translated yet"
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050 = False
def fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050(state, local_t2p_l15370_c14d27ce34_0, local_t2p_l15371_36f6149f83_1) -> None:
    "Generated function: fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050"
    global _linked_fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_timers_promises_ts_t2p_stati_feb053f050 = True
    with state._heap.frame(state, (local_t2p_l15370_c14d27ce34_0, local_t2p_l15371_36f6149f83_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15371_36f6149f83_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l15370_c14d27ce34_0.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l15372_300c35c11d_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l15372_300c35c11d_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_timers_promises_ts_t2p_stati_7aede3b355(state, local_t2p_l15373_e00bafb2f3_0, local_t2p_l15374_c67393c557_1, local_t2p_l15375_943b79065d_2, local_t2p_l15376_298b56366c_3):
    "Generated function: fn_t2p_rt_node_timers_promises_ts_t2p_stati_7aede3b355"
    with state._heap.frame(state, (local_t2p_l15373_e00bafb2f3_0, local_t2p_l15374_c67393c557_1, local_t2p_l15375_943b79065d_2, local_t2p_l15376_298b56366c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15375_943b79065d_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15376_298b56366c_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_timers_promises_ts_setTimeou_8f0aa972b3(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_timers_promises_ts_setTimeou_652e7f42b6 = False
def fn_t2p_rt_node_timers_promises_ts_setTimeou_652e7f42b6(state):
    "Generated function: fn_t2p_rt_node_timers_promises_ts_setTimeou_652e7f42b6"
    global _linked_fn_t2p_rt_node_timers_promises_ts_setTimeou_652e7f42b6, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_timers_promises_ts_setTimeou_652e7f42b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_timers_promises_ts_setTimeou_652e7f42b6 = True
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

def fn_t2p_rt_node_timers_promises_ts_t2p_u7432_99c60ebda9(state):
    "Generated function: fn_t2p_rt_node_timers_promises_ts_t2p_u7432_99c60ebda9"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_timers_promises_ts_setTimeou_652e7f42b6(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
