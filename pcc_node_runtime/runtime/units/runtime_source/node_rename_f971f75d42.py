# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_node_rename_ts_renameError_626____490fa0e1b9 = False
def fn_t2p_rt_node_rename_ts_renameError_626____490fa0e1b9(state, local_t2p_l14846_f6a9fae489_0, local_t2p_l14847_0e57a44fb8_1, local_t2p_l14848_8cbcb0fc41_2):
    "Generated function: fn_t2p_rt_node_rename_ts_renameError_626____490fa0e1b9"
    global _linked_fn_t2p_rt_node_rename_ts_renameError_626____490fa0e1b9, unit_17d8b380b5d6, unit_4140921543a1, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node_rename_ts_renameError_626____490fa0e1b9:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node_rename_ts_renameError_626____490fa0e1b9 = True
    with state._heap.frame(state, (local_t2p_l14846_f6a9fae489_0, local_t2p_l14847_0e57a44fb8_1, local_t2p_l14848_8cbcb0fc41_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l14846_f6a9fae489_0.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14847_0e57a44fb8_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("rename")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(True)
                _roots.operands[-1].append(value_11)
                value_12 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a7fa4d8c1(state, value_5, value_7, value_9, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l14849_83dbd47fb8_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14849_83dbd47fb8_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("message")
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l14850_407b43d680_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l14849_83dbd47fb8_12.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 != 6
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l14850_407b43d680_18.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                    value_26 = value_25 != 4
                    value_23 = value_26
                if value_23:
                    with _roots.heap.statement_context:
                        value_27 = _Cell("t2p: rename error storage unavailable")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_27)
                        _roots.operands[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l14849_83dbd47fb8_12.get()
                _roots.operands[-1].append(value_29)
                if value_29.tag != 6:
                    raise PortableFault(1, None)
                value_30 = value_29._read(0)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("message")
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l14850_407b43d680_18.get()
                _roots.operands[-1].append(value_33)
                if value_33.tag != 4:
                    raise PortableFault(1, None)
                value_34 = value_33._read(0)
                value_35 = "" + value_34
                value_36 = value_35 + " -> '"
                value_37 = local_t2p_l14848_8cbcb0fc41_2.get()
                value_38 = value_36 + value_37
                value_39 = value_38 + "'"
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(True)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(True)
                _roots.operands[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_31, value_32, value_42, value_43, value_44, value_45)
            with _roots.heap.statement_context:
                value_47 = local_t2p_l14849_83dbd47fb8_12.get()
                _roots.operands[-1].append(value_47)
                if value_47.tag != 6:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell("dest")
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l14848_8cbcb0fc41_2.get()
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(True)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(True)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(True)
                _roots.operands[-1].append(value_57)
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_49, value_50, value_54, value_55, value_56, value_57)
            try:
                value_59 = local_t2p_l14849_83dbd47fb8_12.get()
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _roots.operands[0].append(value_60)
                return value_60
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651 = False
def fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651(state, local_t2p_l14851_ba8c135409_0, local_t2p_l14852_4076172fe5_1):
    "Generated function: fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651"
    global _linked_fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651, unit_17d8b380b5d6, unit_1939b7e81368, unit_6b7758a62fb4, unit_767dd32693a4, unit_894a00b7c76c, unit_8bbb157562b1, unit_978244ecfe9e, unit_d6b98c02d7a7, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651 = True
    with state._heap.frame(state, (local_t2p_l14851_ba8c135409_0, local_t2p_l14852_4076172fe5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14853_fcca4400b9_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = local_t2p_l14852_4076172fe5_1.get()
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _roots.operands[-1].append(value_8)
                                value_9 = _Cell(0.0)
                                _roots.operands[-1].append(value_9)
                                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = _Cell("oldPath")
                                _roots.operands[-1].append(value_12)
                                value_13 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55(state, value_11, value_12)
                                local_t2p_l14854_94d520868b_13 = value_13
                            with _roots.heap.statement_context:
                                value_15 = local_t2p_l14852_4076172fe5_1.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(1.0)
                                _roots.operands[-1].append(value_17)
                                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell("newPath")
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_95f0b8de55(state, value_19, value_20)
                                local_t2p_l14855_0ec9ae0417_21 = value_21
                            with _roots.heap.statement_context:
                                value_23 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3(state)
                            with _roots.heap.statement_context:
                                value_24 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                                _roots.operands[-1].append(value_24)
                                local_t2p_l14856_c7a483985e_24 = _roots.bind(_Cell(value_24))
                            with _roots.heap.statement_context:
                                value_26 = local_t2p_l14856_c7a483985e_24.get()
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                _roots.operands[-1].append(value_28)
                                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell("handleErrorFromBinding")
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(1.0)
                                _roots.operands[-1].append(value_34)
                                def value_35():
                                    def invoke(argument0, argument1):
                                        return fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522(state, _Cell(argument0), _Cell(argument1))
                                    def clone():
                                        return value_35()
                                    return _Function(fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522, invoke, clone, state._function_code(fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522), (state, ))
                                value_36 = _roots.keep(value_35())
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_33, value_34, value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_30, value_32, value_39)
                                _roots.operands[-1].append(value_40)
                                local_t2p_l14857_66eea0c4b5_40 = _roots.bind(_Cell(value_40))
                            with _roots.heap.statement_context:
                                value_42 = local_t2p_l14857_66eea0c4b5_40.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = local_t2p_l14853_fcca4400b9_3.get()
                                _roots.operands[-1].append(value_45)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _roots.operands[-1].append(value_46)
                                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                _roots.operands[-1].append(value_47)
                                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = local_t2p_l14853_fcca4400b9_3.get()
                                _roots.operands[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                                _roots.operands[-1].append(value_52)
                                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7(state, value_44, value_49, value_54)
                            with _roots.heap.statement_context:
                                value_56 = local_t2p_l14854_94d520868b_13
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = local_t2p_l14855_0ec9ae0417_21
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_f3b47f6301(state, value_57, value_59)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = local_t2p_l14854_94d520868b_13
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = local_t2p_l14855_0ec9ae0417_21
                                value_65 = _Cell(value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = local_t2p_l14856_c7a483985e_24.get()
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _roots.operands[-1].append(value_67)
                                def value_68(capture0, capture1, capture2):
                                    def invoke(argument3):
                                        return fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f(state, capture0, capture1, capture2, _Cell(argument3))
                                    def clone():
                                        value_69 = capture0.get()
                                        value_70 = _Cell(value_69)
                                        value_71 = capture1.get()
                                        value_72 = _Cell(value_71)
                                        value_73 = capture2.get()
                                        value_74 = _Cell(value_73)
                                        return value_68(value_70, value_72, value_74)
                                    return _Function(fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f, invoke, clone, state._function_code(fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f), (state, capture0, capture1, capture2,))
                                value_75 = _roots.keep(value_68(value_63, value_65, value_67))
                                value_76 = _Cell(value_75)
                                _roots.operands[-1].append(value_76)
                                value_77 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_c36af4b51a(state, value_61, value_76)
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14858_7c7f6fdf6e_77 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_79 = local_t2p_l14853_fcca4400b9_3.get()
                                    _roots.operands[-1].append(value_79)
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _roots.operands[-1].append(value_80)
                                    value_81 = (value_80._fields[2].get() if value_80._addressed & (1 << 2) else value_80._fields[2])
                                    _roots.operands[-1].append(value_81)
                                    value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_86 = local_t2p_l14858_7c7f6fdf6e_77.get()
                                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                            value_88 = _Cell(value_87)
                                            value_89 = _Vector([value_88], 1)
                                            local_t2p_l14859_8629a292a8_89 = _roots.bind(_Cell(value_89))
                                        finally:
                                            _roots.heap.poll()
                                        value_91 = _roots.keep(local_t2p_l14859_8629a292a8_89)
                                        value_92 = _roots.keep(value_91)
                                    value_93 = _Cell(value_92)
                                    _roots.operands[-1].append(value_93)
                                    value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_83, value_85, value_93)
                                    _roots.operands[-1].append(value_94)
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
                value_95 = local_t2p_l14853_fcca4400b9_3.get()
                _roots.operands[-1].append(value_95)
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _roots.operands[-1].append(value_96)
                value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                _roots.operands[-1].append(value_97)
                value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                _roots.operands[-1].append(value_98)
                raise _Return(value_98)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rename_ts_jsNodeRenameBindin_24a6f8bc43 = False
def fn_t2p_rt_node_rename_ts_jsNodeRenameBindin_24a6f8bc43(state):
    "Generated function: fn_t2p_rt_node_rename_ts_jsNodeRenameBindin_24a6f8bc43"
    global _linked_fn_t2p_rt_node_rename_ts_jsNodeRenameBindin_24a6f8bc43, unit_4140921543a1, unit_4d89f1d7a209, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_rename_ts_jsNodeRenameBindin_24a6f8bc43:
        from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_rename_ts_jsNodeRenameBindin_24a6f8bc43 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_node_rename_ts_renameValue_2012___5da2e639c7.get()
                _roots.operands[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_4 = _Cell("rename")
                            _roots.operands[-1].append(value_4)
                            value_5 = _Cell(2.0)
                            _roots.operands[-1].append(value_5)
                            value_6 = state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_a86c4f4eb1.get()
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(False)
                            _roots.operands[-1].append(value_8)
                            value_9 = _Cell(True)
                            _roots.operands[-1].append(value_9)
                            def value_10():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_t2p_rt_node_rename_ts_t2p_static_fn_2199_63cd1c31d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_10()
                                return _Function(fn_t2p_rt_node_rename_ts_t2p_static_fn_2199_63cd1c31d4, invoke, clone, state._function_code(fn_t2p_rt_node_rename_ts_t2p_static_fn_2199_63cd1c31d4), (state, ))
                            value_11 = _roots.keep(value_10())
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_4, value_5, value_7, value_8, value_9, value_12)
                            _roots.operands[-1].append(value_13)
                            local_t2p_l14860_7ca47c6f88_13 = _roots.bind(_Cell(value_13))
                        with _roots.heap.statement_context:
                            value_15 = _Cell("rename")
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(2.0)
                            _roots.operands[-1].append(value_16)
                            def value_17():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_17()
                                return _Function(fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651, invoke, clone, state._function_code(fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651), (state, ))
                            value_18 = _roots.keep(value_17())
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_15, value_16, value_19)
                            _roots.operands[-1].append(value_20)
                            local_t2p_l14861_ff96a0a624_20 = _roots.bind(_Cell(value_20))
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l14860_7ca47c6f88_13.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                            value_24 = value_23 == 6
                            value_25 = value_24
                            if value_24:
                                value_26 = local_t2p_l14861_ff96a0a624_20.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                                value_28 = value_27 == 6
                                value_25 = value_28
                            if value_25:
                                with _roots.heap.statement_context:
                                    value_29 = _roots.keep(None)
                                    try:
                                        value_31 = local_t2p_l14860_7ca47c6f88_13.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31.tag != 6:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        _roots.operands[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _roots.operands[-1].append(value_33)
                                        value_30 = value_33
                                    except PortableFault as value_34:
                                        value_29 = value_34
                                        value_30 = None
                                    value_35 = local_t2p_l14861_ff96a0a624_20.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35.tag != 6:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(0)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_37)
                                    _roots.operands[-1].append(value_38)
                                    if value_29 is not None:
                                        raise value_29
                                    value_30._cell(0).value = _storage._store_37f69ecb266d05(value_30._cell(0).value, value_38)
                            else:
                                pass
                        try:
                            value_39 = local_t2p_l14860_7ca47c6f88_13.get()
                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                            state.global_t2p_rt_node_rename_ts_renameValue_2012___5da2e639c7.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_node_rename_ts_renameValue_2012___5da2e639c7.value, value_40)
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            try:
                value_41 = state.global_t2p_rt_node_rename_ts_renameValue_2012___5da2e639c7.get()
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522 = False
def fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522(state, local_t2p_l14862_1fc1a5a58a_0, local_t2p_l14863_289b8cce42_1):
    "Generated function: fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522"
    global _linked_fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_rename_ts_t2p_static_fn_1518_505604f522 = True
    with state._heap.frame(state, (local_t2p_l14862_1fc1a5a58a_0, local_t2p_l14863_289b8cce42_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14863_289b8cce42_1.get()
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

_linked_fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f = False
def fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f(state, local_t2p_l14864_e225ac943b_0, local_t2p_l14865_1e85f27296_1, local_t2p_l14866_bbaaf23009_2, local_t2p_l14867_5562b4142a_3) -> None:
    "Generated function: fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f"
    global _linked_fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_rename_ts_t2p_static_fn_1707_76472f412f = True
    with state._heap.frame(state, (local_t2p_l14864_e225ac943b_0, local_t2p_l14865_1e85f27296_1, local_t2p_l14866_bbaaf23009_2, local_t2p_l14867_5562b4142a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14867_5562b4142a_3.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 == ""
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l14866_bbaaf23009_2.get()
                        _roots.operands[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = _roots.keep(_Vector([value_17], 1))
                                local_t2p_l14868_d42539a048_18 = _roots.bind(_Cell(value_18))
                            value_20 = _roots.keep(local_t2p_l14868_d42539a048_18)
                            value_21 = _roots.keep(value_20)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_13, value_15, value_22)
                        _roots.operands[-1].append(value_23)
                else:
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l14866_bbaaf23009_2.get()
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_31 = local_t2p_l14867_5562b4142a_3.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l14864_e225ac943b_0.get()
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l14865_1e85f27296_1.get()
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = fn_t2p_rt_node_rename_ts_renameError_626____490fa0e1b9(state, value_34, value_36, value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = _roots.keep(_Vector([value_40], 1))
                                local_t2p_l14869_ee6f849e88_41 = _roots.bind(_Cell(value_41))
                            value_43 = _roots.keep(local_t2p_l14869_ee6f849e88_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_28, value_30, value_45)
                        _roots.operands[-1].append(value_46)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_rename_ts_t2p_static_fn_2199_63cd1c31d4(state, local_t2p_l14870_12db03c44e_0, local_t2p_l14871_c1005b70e1_1, local_t2p_l14872_bdfc9c3150_2, local_t2p_l14873_8573306e86_3):
    "Generated function: fn_t2p_rt_node_rename_ts_t2p_static_fn_2199_63cd1c31d4"
    with state._heap.frame(state, (local_t2p_l14870_12db03c44e_0, local_t2p_l14871_c1005b70e1_1, local_t2p_l14872_bdfc9c3150_2, local_t2p_l14873_8573306e86_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14872_bdfc9c3150_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14873_8573306e86_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_rename_ts_renameCall_1114____efcf4d2651(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_rename_ts_renameValue_2012___523547e4ba = False
def fn_t2p_rt_node_rename_ts_renameValue_2012___523547e4ba(state):
    "Generated function: fn_t2p_rt_node_rename_ts_renameValue_2012___523547e4ba"
    global _linked_fn_t2p_rt_node_rename_ts_renameValue_2012___523547e4ba, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_rename_ts_renameValue_2012___523547e4ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_rename_ts_renameValue_2012___523547e4ba = True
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

def fn_t2p_rt_node_rename_ts_t2p_u7432705f72745_f22d4e49f6(state):
    "Generated function: fn_t2p_rt_node_rename_ts_t2p_u7432705f72745_f22d4e49f6"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_rename_ts_renameValue_2012___523547e4ba(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
