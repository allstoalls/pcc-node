# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_globals_ts_AccessorSlot_4451____39596c5c73(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636373663366636323631366337333566373437335f7334313633363336353733373336663732353336633666373435663334333433353331"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_assigned_2ebb929480(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

_linked_fn_t2p_rt_globals_ts_nativeValue_1031____c2f157cd21 = False
def fn_t2p_rt_globals_ts_nativeValue_1031____c2f157cd21(state, local_t2p_l9838_b5b9f5ac86_0):
    "Generated function: fn_t2p_rt_globals_ts_nativeValue_1031____c2f157cd21"
    global _linked_fn_t2p_rt_globals_ts_nativeValue_1031____c2f157cd21, unit_0f4a46721635, unit_3a9701d466b8, unit_706d868a4c67, unit_73e301235121, unit_7687066f878b, unit_8b49204a12b0, unit_a298ed1acb5f, unit_a8ed0ec34860, unit_e68cf73bed47, unit_f644a50f4ecd, unit_f65b274fe43f
    if not _linked_fn_t2p_rt_globals_ts_nativeValue_1031____c2f157cd21:
        from pcc_node_runtime.runtime.units.runtime_source import console_f4ef688322 as unit_0f4a46721635
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_2 as unit_3a9701d466b8
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_a as unit_706d868a4c67
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_e as unit_8b49204a12b0
        from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
        from pcc_node_runtime.runtime.units.runtime_source import node_performance_1871400775 as unit_a8ed0ec34860
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_0 as unit_e68cf73bed47
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_d as unit_f644a50f4ecd
        from pcc_node_runtime.runtime.units.runtime_source import node_process_b9b1ec8d20 as unit_f65b274fe43f
        _linked_fn_t2p_rt_globals_ts_nativeValue_1031____c2f157cd21 = True
    with state._heap.frame(state, (local_t2p_l9838_b5b9f5ac86_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_68e730b0f9(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l9839_1832297d70_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9839_1832297d70_4.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 != 0
                if value_8:
                    try:
                        value_9 = local_t2p_l9839_1832297d70_4.get()
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[0].append(value_10)
                        return value_10
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_12 = value_11 == "console"
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = unit_0f4a46721635.fn_t2p_rt_console_ts_jsNodeConsole_7847____8050a9feaa(state)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_15 = value_14 == "process"
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = unit_f65b274fe43f.fn_t2p_rt_node_process_ts_jsNodeProcess_119_1113ff0a8c(state)
                        _roots.operands[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_18 = value_17 == "MessageChannel"
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = unit_8b49204a12b0.fn_t2p_rt_port_objects_ts_jsNodeMessageChan_fe3d7af6bb(state)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_21 = value_20 == "MessagePort"
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = unit_e68cf73bed47.fn_t2p_rt_port_objects_ts_jsNodeMessagePort_f16bf6544f(state)
                        _roots.operands[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_24 = value_23 == "Event"
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = unit_3a9701d466b8.fn_t2p_rt_event_values_ts_jsEventClass_2196_1b872c50fa(state)
                        _roots.operands[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_27 = value_26 == "CustomEvent"
                if value_27:
                    with _roots.heap.statement_context:
                        value_28 = unit_706d868a4c67.fn_t2p_rt_event_values_ts_jsCustomEventClas_49fae9fdb8(state)
                        _roots.operands[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_30 = value_29 == "MessageEvent"
                if value_30:
                    with _roots.heap.statement_context:
                        value_31 = unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_jsMessageEventCla_68d317e37b(state)
                        _roots.operands[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_33 = value_32 == "EventTarget"
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsEventTargetClas_686e83b25f(state)
                        _roots.operands[-1].append(value_34)
                        _roots.operands[0].append(value_34)
                        return value_34
                else:
                    pass
            with _roots.heap.statement_context:
                value_35 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_36 = value_35 == "performance"
                if value_36:
                    with _roots.heap.statement_context:
                        value_37 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_jsNodePerform_23d4c69986(state)
                        _roots.operands[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_39 = value_38 == "Performance"
                if value_39:
                    with _roots.heap.statement_context:
                        value_40 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_jsNodePerform_5df2982271(state)
                        _roots.operands[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l9838_b5b9f5ac86_0.get()
                value_42 = "t2p: Node global." + value_41
                value_43 = value_42 + " needs its original builtin value protocol"
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_44)
                _roots.operands[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_ef59f419fd = False
def fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_ef59f419fd(state, local_t2p_l9840_dcffd256a3_0, local_t2p_l9841_ce8901390e_1):
    "Generated function: fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_ef59f419fd"
    global _linked_fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_ef59f419fd, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_ef59f419fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_ef59f419fd = True
    with state._heap.frame(state, (local_t2p_l9840_dcffd256a3_0, local_t2p_l9841_ce8901390e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9840_dcffd256a3_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: isolated global scope needs its caller-owned object")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                        raise _Return(value_7)
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5._empty_0
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d(state, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l9842_d6ab72676a_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l9840_dcffd256a3_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_globals_ts_t2p_static_fn_2127____ee572a6da3(state, capture0, _Cell(argument1))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _storage._copy_37f69ecb266d05(value_16, True)
                                value_18 = _Cell(value_17)
                                return value_15(value_18)
                            return _Function(fn_t2p_rt_globals_ts_t2p_static_fn_2127____ee572a6da3, invoke, clone, state._function_code(fn_t2p_rt_globals_ts_t2p_static_fn_2127____ee572a6da3), (state, capture0,))
                        value_19 = _roots.keep(value_15(value_14))
                        value_20 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(value_19))
                        local_t2p_l9843_7f6838b41c_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l9843_7f6838b41c_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l9844_df3aafbe3d_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l9840_dcffd256a3_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _roots.keep(value_28.capacity)
                try:
                    value_28.cells.append(_Cell(value_30))
                    value_32 = _roots.keep(len(value_28.cells))
                    value_28.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                    if value_28.capacity != value_31:
                        value_28.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_33 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_35 = local_t2p_l9841_ce8901390e_1.get()
                            _roots.operands[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.invoke()
                            _roots.operands[-1].append(value_36)
                            raise _Return(value_36)
                    except _Thrown as value_34:
                        raise
                except BaseException as value_34:
                    value_33 = value_34
                if not isinstance(value_33, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_33):
                            with _roots.heap.statement_context:
                                value_37 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                                _roots.operands[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = _roots.keep(len(value_38.cells))
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                value_41 = value_40 > 0
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_42 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                                        _roots.operands[-1].append(value_42)
                                        value_43 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                                        _roots.operands[-1].append(value_43)
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _roots.operands[-1].append(value_44)
                                        value_45 = _roots.keep(len(value_44.cells))
                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                        value_47 = value_46 - 1
                                        value_48 = int(value_47) & ((1 << 64) - 1)
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_49 = value_42.get()
                                        _roots.operands[-1].append(value_49)
                                        if value_48 < 0 or value_48 > len(value_49.cells):
                                            raise PortableFault(1, None)
                                        for value_50 in value_49.cells[value_48:]:
                                            value_50.clear()
                                        del value_49.cells[value_48:]
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l9842_d6ab72676a_10.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_477cc2338fb90c(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d(state, value_53)
                                _roots.operands[-1].append(value_54)
                            with _roots.heap.statement_context:
                                value_55 = local_t2p_l9844_df3aafbe3d_25.get()
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_56)
                                _roots.operands[-1].append(value_57)
                    except BaseException as value_34:
                        value_33 = value_34
                if value_33 is not None:
                    raise value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d = False
def fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d(state, local_t2p_l9845_196fd9023a_0, local_t2p_l9846_112bc6e342_1):
    "Generated function: fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d"
    global _linked_fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d = True
    with state._heap.frame(state, (local_t2p_l9845_196fd9023a_0, local_t2p_l9846_112bc6e342_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9845_196fd9023a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l9845_196fd9023a_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_798546d244897c(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 33
                    value_6 = value_13
                if value_6:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("t2p: browser global scope needs its original Window owner")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                        _roots.operands[-1].append(value_15)
                        raise _Return(value_15)
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l9845_196fd9023a_0.get()
                _roots.operands[-1].append(value_16)
                if value_16.tag != 6:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                _roots.operands[-1].append(value_19)
                if value_19.tag != 33:
                    raise PortableFault(1, None)
                value_20 = value_19.cells[1].get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_477cc2338fb90c(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d(state, value_22)
                _roots.operands[-1].append(value_23)
                local_t2p_l9847_90b9f3d588_23 = _roots.bind(_Cell(value_23))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l9845_196fd9023a_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        def value_28(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_globals_ts_t2p_static_fn_2676____0082d84755(state, capture0, _Cell(argument1))
                            def clone():
                                value_29 = capture0.get()
                                value_30 = _storage._copy_37f69ecb266d05(value_29, True)
                                value_31 = _Cell(value_30)
                                return value_28(value_31)
                            return _Function(fn_t2p_rt_globals_ts_t2p_static_fn_2676____0082d84755, invoke, clone, state._function_code(fn_t2p_rt_globals_ts_t2p_static_fn_2676____0082d84755), (state, capture0,))
                        value_32 = _roots.keep(value_28(value_27))
                        value_33 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(value_32))
                        local_t2p_l9848_493c6b1c17_33 = _roots.bind(_Cell(value_33))
                    value_35 = _roots.keep(local_t2p_l9848_493c6b1c17_33)
                    value_36 = _roots.keep(value_35)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l9849_6110214eb7_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                value_40 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                _roots.operands[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l9845_196fd9023a_0.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _roots.keep(value_41.capacity)
                try:
                    value_41.cells.append(_Cell(value_43))
                    value_45 = _roots.keep(len(value_41.cells))
                    value_41.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                    if value_41.capacity != value_44:
                        value_41.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_46 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_48 = local_t2p_l9846_112bc6e342_1.get()
                            _roots.operands[-1].append(value_48)
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.invoke()
                            _roots.operands[-1].append(value_49)
                            raise _Return(value_49)
                    except _Thrown as value_47:
                        raise
                except BaseException as value_47:
                    value_46 = value_47
                if not isinstance(value_46, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_46):
                            with _roots.heap.statement_context:
                                value_50 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                                _roots.operands[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _roots.keep(len(value_51.cells))
                                value_53 = int(value_52) & ((1 << 64) - 1)
                                value_54 = value_53 > 0
                                if value_54:
                                    with _roots.heap.statement_context:
                                        value_55 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                                        _roots.operands[-1].append(value_55)
                                        value_56 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                                        _roots.operands[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _roots.operands[-1].append(value_57)
                                        value_58 = _roots.keep(len(value_57.cells))
                                        value_59 = int(value_58) & ((1 << 64) - 1)
                                        value_60 = value_59 - 1
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_55.get()
                                        _roots.operands[-1].append(value_62)
                                        if value_61 < 0 or value_61 > len(value_62.cells):
                                            raise PortableFault(1, None)
                                        for value_63 in value_62.cells[value_61:]:
                                            value_63.clear()
                                        del value_62.cells[value_61:]
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_64 = local_t2p_l9847_90b9f3d588_23.get()
                                _roots.operands[-1].append(value_64)
                                value_65 = _storage._copy_477cc2338fb90c(value_64, False)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d(state, value_66)
                                _roots.operands[-1].append(value_67)
                            with _roots.heap.statement_context:
                                value_68 = local_t2p_l9849_6110214eb7_38.get()
                                _roots.operands[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_69)
                                _roots.operands[-1].append(value_70)
                    except BaseException as value_47:
                        value_46 = value_47
                if value_46 is not None:
                    raise value_46
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd = False
def fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd(state):
    "Generated function: fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd"
    global _linked_fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd, unit_73e301235121
    if not _linked_fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = _roots.keep(len(value_2.cells))
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                value_6 = value_5 == 0.0
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: source browser global requires an active browser component owner")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                        _roots.operands[0].append(value_8)
                        return value_8
                else:
                    pass
            try:
                value_9 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 - 1.0
                value_17 = value_16
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_10.cells):
                    raise PortableFault(1, None)
                value_19 = value_10.cells[value_18].get()
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_browserReference_3087__1206c06223 = False
def fn_t2p_rt_globals_ts_browserReference_3087__1206c06223(state, local_t2p_l9850_12c36a68f2_0) -> None:
    "Generated function: fn_t2p_rt_globals_ts_browserReference_3087__1206c06223"
    global _linked_fn_t2p_rt_globals_ts_browserReference_3087__1206c06223, unit_73e301235121
    if not _linked_fn_t2p_rt_globals_ts_browserReference_3087__1206c06223:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_globals_ts_browserReference_3087__1206c06223 = True
    with state._heap.frame(state, (local_t2p_l9850_12c36a68f2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9850_12c36a68f2_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l9850_12c36a68f2_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._copy_798546d244897c(value_9, False)
                    _roots.operands[-1].append(value_10)
                    value_11 = value_10.tag
                    value_12 = value_11 == 15
                    value_5 = value_12
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_13 = local_t2p_l9850_12c36a68f2_0.get()
                            if value_13.tag != 6:
                                raise PortableFault(1, None)
                            value_14 = value_13._read(0)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                            if value_16.tag != 15:
                                raise PortableFault(1, None)
                            value_17 = value_16.cells[3].get()
                            value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                            local_t2p_l9851_1b407468ca_18 = _roots.bind(_Cell(value_18))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_20 = local_t2p_l9851_1b407468ca_18.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                            value_22 = value_21 == 6
                            value_23 = value_22
                            if value_22:
                                value_24 = local_t2p_l9851_1b407468ca_18.get()
                                _roots.operands[-1].append(value_24)
                                if value_24.tag != 6:
                                    raise PortableFault(1, None)
                                value_25 = value_24._read(0)
                                _roots.operands[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                                _roots.operands[-1].append(value_27)
                                value_28 = _storage._copy_798546d244897c(value_27, False)
                                _roots.operands[-1].append(value_28)
                                value_29 = value_28.tag
                                value_30 = value_29 == 33
                                value_23 = value_30
                            if value_23:
                                try:
                                    return None
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_31 = _Cell("t2p: source browser Reference has no original Window owner")
                _roots.operands[-1].append(value_31)
                value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_31)
                _roots.operands[-1].append(value_32)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsBrowserGlobalObject__c7de0ec5d6(state):
    "Generated function: fn_t2p_rt_globals_ts_jsBrowserGlobalObject__c7de0ec5d6"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsBrowserGlobalResolve_0183204412(state, local_t2p_l9852_d642835d17_0, local_t2p_l9853_429cb3b35f_1):
    "Generated function: fn_t2p_rt_globals_ts_jsBrowserGlobalResolve_0183204412"
    with state._heap.frame(state, (local_t2p_l9852_d642835d17_0, local_t2p_l9853_429cb3b35f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd(state)
                _roots.operands[-1].append(value_3)
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9852_d642835d17_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9853_429cb3b35f_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_globals_ts_jsGlobalResolve_8075___afad541921(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, local_t2p_l9854_202f1a9271_0, local_t2p_l9855_5ab6f4779d_1):
    "Generated function: fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843"
    with state._heap.frame(state, (local_t2p_l9854_202f1a9271_0, local_t2p_l9855_5ab6f4779d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd(state)
                _roots.operands[-1].append(value_3)
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9854_202f1a9271_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9855_5ab6f4779d_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__41790bb987(state, local_t2p_l9856_d5663f431d_0, local_t2p_l9857_f3993768dc_1) -> str:
    "Generated function: fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__41790bb987"
    with state._heap.frame(state, (local_t2p_l9856_d5663f431d_0, local_t2p_l9857_f3993768dc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd(state)
                _roots.operands[-1].append(value_3)
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9856_d5663f431d_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9857_f3993768dc_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_globals_ts_jsGlobalTypeof_9778____b8eb5b689c(state, value_5, value_7)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsBrowserGlobalDelete__0e64e62031(state, local_t2p_l9858_73fa7fdb4c_0) -> bool:
    "Generated function: fn_t2p_rt_globals_ts_jsBrowserGlobalDelete__0e64e62031"
    with state._heap.frame(state, (local_t2p_l9858_73fa7fdb4c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd(state)
                _roots.operands[-1].append(value_2)
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9858_73fa7fdb4c_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_globals_ts_jsGlobalDelete_9955____f069b63c03(state, value_4)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsBrowserGlobalReferen_d0b6b86b7b(state, local_t2p_l9859_236d66f35f_0):
    "Generated function: fn_t2p_rt_globals_ts_jsBrowserGlobalReferen_d0b6b86b7b"
    with state._heap.frame(state, (local_t2p_l9859_236d66f35f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9859_236d66f35f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_globals_ts_browserReference_3087__1206c06223(state, value_4)
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9859_236d66f35f_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsBrowserGlobalReferen_8296cd7533(state, local_t2p_l9860_b3fce30766_0, local_t2p_l9861_eed0a121bd_1) -> None:
    "Generated function: fn_t2p_rt_globals_ts_jsBrowserGlobalReferen_8296cd7533"
    with state._heap.frame(state, (local_t2p_l9860_b3fce30766_0, local_t2p_l9861_eed0a121bd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9860_b3fce30766_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_globals_ts_browserReference_3087__1206c06223(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9860_b3fce30766_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l9861_eed0a121bd_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_9717b39280(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsBrowserGlobalUpdate__e08146decf(state, local_t2p_l9862_476245a67e_0, local_t2p_l9863_d130726aca_1, local_t2p_l9864_f52ca5a726_2) -> float:
    "Generated function: fn_t2p_rt_globals_ts_jsBrowserGlobalUpdate__e08146decf"
    with state._heap.frame(state, (local_t2p_l9862_476245a67e_0, local_t2p_l9863_d130726aca_1, local_t2p_l9864_f52ca5a726_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9862_476245a67e_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_globals_ts_browserReference_3087__1206c06223(state, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9862_476245a67e_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9863_d130726aca_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l9864_f52ca5a726_2.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_globals_ts_jsGlobalUpdate_10075___699a090039(state, value_10, value_12, value_14)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_accessorValue_4564____a50e720fcb(state, local_t2p_l9865_c65c6cba69_0):
    "Generated function: fn_t2p_rt_globals_ts_accessorValue_4564____a50e720fcb"
    with state._heap.frame(state, (local_t2p_l9865_c65c6cba69_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9865_c65c6cba69_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _roots.keep(None)
                        try:
                            value_8 = local_t2p_l9865_c65c6cba69_0.get()
                            _roots.operands[-1].append(value_8)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            _roots.operands[-1].append(value_9)
                            value_7 = value_9
                        except PortableFault as value_10:
                            value_6 = value_10
                            value_7 = None
                        value_11 = local_t2p_l9865_c65c6cba69_0.get()
                        _roots.operands[-1].append(value_11)
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = fn_t2p_rt_globals_ts_nativeValue_1031____c2f157cd21(state, value_14)
                        _roots.operands[-1].append(value_15)
                        if value_6 is not None:
                            raise value_6
                        value_7._cell(2).value = _storage._store_37f69ecb266d05(value_7._cell(2).value, value_15)
                    try:
                        value_16 = None
                        try:
                            value_18 = local_t2p_l9865_c65c6cba69_0.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_17 = value_19
                        except PortableFault as value_20:
                            value_16 = value_20
                            value_17 = None
                        if value_16 is not None:
                            raise value_16
                        value_17._cell(1).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_21 = local_t2p_l9865_c65c6cba69_0.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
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

_linked_fn_t2p_rt_globals_ts_accessorFunction_4718__807d54f094 = False
def fn_t2p_rt_globals_ts_accessorFunction_4718__807d54f094(state, local_t2p_l9866_fec3aae54f_0, local_t2p_l9867_dc7843995d_1, local_t2p_l9868_d4c79c2bd0_2):
    "Generated function: fn_t2p_rt_globals_ts_accessorFunction_4718__807d54f094"
    global _linked_fn_t2p_rt_globals_ts_accessorFunction_4718__807d54f094, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_globals_ts_accessorFunction_4718__807d54f094:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_globals_ts_accessorFunction_4718__807d54f094 = True
    with state._heap.frame(state, (local_t2p_l9866_fec3aae54f_0, local_t2p_l9867_dc7843995d_1, local_t2p_l9868_d4c79c2bd0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9868_d4c79c2bd0_2.get()
                if value_4:
                    value_6 = local_t2p_l9866_fec3aae54f_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = (value_7._fields[13].get() if value_7._addressed & (1 << 13) else value_7._fields[13])
                    value_5 = value_8
                else:
                    value_9 = local_t2p_l9866_fec3aae54f_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = (value_10._fields[9].get() if value_10._addressed & (1 << 9) else value_10._fields[9])
                    value_5 = value_11
                local_t2p_l9869_52c592ad88_11 = value_5
            with _roots.heap.statement_context:
                value_13 = local_t2p_l9869_52c592ad88_11
                value_14 = value_13 == ""
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l9868_d4c79c2bd0_2.get()
                if value_16:
                    value_18 = local_t2p_l9866_fec3aae54f_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = (value_19._fields[11].get() if value_19._addressed & (1 << 11) else value_19._fields[11])
                    value_17 = value_20
                else:
                    value_21 = local_t2p_l9866_fec3aae54f_0.get()
                    _roots.operands[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = (value_22._fields[7].get() if value_22._addressed & (1 << 7) else value_22._fields[7])
                    value_17 = value_23
                local_t2p_l9870_6cbe6e90ec_23 = value_17
            with _roots.heap.statement_context:
                value_25 = local_t2p_l9868_d4c79c2bd0_2.get()
                if value_25:
                    value_27 = local_t2p_l9866_fec3aae54f_0.get()
                    _roots.operands[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = (value_28._fields[12].get() if value_28._addressed & (1 << 12) else value_28._fields[12])
                    value_26 = value_29
                else:
                    value_30 = local_t2p_l9866_fec3aae54f_0.get()
                    _roots.operands[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = (value_31._fields[8].get() if value_31._addressed & (1 << 8) else value_31._fields[8])
                    value_26 = value_32
                local_t2p_l9871_4217349b77_32 = value_26
            with _roots.heap.statement_context:
                value_34 = local_t2p_l9868_d4c79c2bd0_2.get()
                if value_34:
                    value_36 = local_t2p_l9866_fec3aae54f_0.get()
                    _roots.operands[-1].append(value_36)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _roots.operands[-1].append(value_37)
                    value_38 = (value_37._fields[14].get() if value_37._addressed & (1 << 14) else value_37._fields[14])
                    value_35 = value_38
                else:
                    value_39 = local_t2p_l9866_fec3aae54f_0.get()
                    _roots.operands[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _roots.operands[-1].append(value_40)
                    value_41 = (value_40._fields[10].get() if value_40._addressed & (1 << 10) else value_40._fields[10])
                    value_35 = value_41
                local_t2p_l9872_23f00317b6_41 = value_35
            with _roots.heap.statement_context:
                value_43 = local_t2p_l9870_6cbe6e90ec_23
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l9871_4217349b77_32
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l9869_52c592ad88_11
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l9872_23f00317b6_41
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(True)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l9867_dc7843995d_1.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l9868_d4c79c2bd0_2.get()
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                def value_56(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture1.get()
                        value_60 = _Cell(value_59)
                        return value_56(value_58, value_60)
                    return _Function(fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0, invoke, clone, state._function_code(fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0), (state, capture0, capture1,))
                value_61 = _roots.keep(value_56(value_53, value_55))
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_44, value_46, value_48, value_50, value_51, value_62)
                _roots.operands[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_materialize_5654____e9b0810386 = False
def fn_t2p_rt_globals_ts_materialize_5654____e9b0810386(state, local_t2p_l9873_008141fa6a_0) -> None:
    "Generated function: fn_t2p_rt_globals_ts_materialize_5654____e9b0810386"
    global _linked_fn_t2p_rt_globals_ts_materialize_5654____e9b0810386, unit_232313f05355, unit_73e301235121
    if not _linked_fn_t2p_rt_globals_ts_materialize_5654____e9b0810386:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_globals_ts_materialize_5654____e9b0810386 = True
    with state._heap.frame(state, (local_t2p_l9873_008141fa6a_0,)) as _roots:
        try:
            try:
                value_2 = state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d.get()
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                local_t2p_l9874_c0ef462189_3 = _roots.bind(_Cell(value_3))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9874_c0ef462189_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 != 6
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("t2p: missing source global object")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _roots.operands[-1].append(value_9)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9875_2e878f121b_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l9875_2e878f121b_9
                            value_12 = local_t2p_l9874_c0ef462189_3.get()
                            if value_12.tag != 6:
                                raise PortableFault(1, None)
                            value_13 = value_12._read(0)
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_11 < value_19
                            value_21 = value_20
                        finally:
                            _roots.heap.poll()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = local_t2p_l9874_c0ef462189_3.get()
                                    if value_22.tag != 6:
                                        raise PortableFault(1, None)
                                    value_23 = value_22._read(0)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l9875_2e878f121b_9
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
                                    local_t2p_l9876_d178f08563_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_32 = local_t2p_l9876_d178f08563_30.get()
                                    _roots.operands[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _roots.operands[-1].append(value_33)
                                    value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                    _roots.operands[-1].append(value_34)
                                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = local_t2p_l9873_008141fa6a_0.get()
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                    _roots.operands[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_36, value_39)
                                    if value_40:
                                        def value_41():
                                            nonlocal local_t2p_l9875_2e878f121b_9
                                            with _roots.heap.statement_context:
                                                value_42 = local_t2p_l9876_d178f08563_30.get()
                                                _roots.operands[-1].append(value_42)
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _roots.operands[-1].append(value_43)
                                                value_44 = (value_43._fields[8].get() if value_43._addressed & (1 << 8) else value_43._fields[8])
                                                value_45 = value_44 == ""
                                                if value_45:
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_46 = local_t2p_l9873_008141fa6a_0.get()
                                                _roots.operands[-1].append(value_46)
                                                value_47 = _storage._read_tag_37f69ecb266d05(value_46, _roots.operands[-1])
                                                value_48 = value_47 != 4
                                                if value_48:
                                                    with _roots.heap.statement_context:
                                                        value_49 = _Cell("t2p: unknown native global Symbol value")
                                                        _roots.operands[-1].append(value_49)
                                                        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_49)
                                                        _roots.operands[-1].append(value_50)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_51 = local_t2p_l9876_d178f08563_30.get()
                                                _roots.operands[-1].append(value_51)
                                                if value_51 is None:
                                                    raise PortableFault(1, None)
                                                value_52 = value_51.get()
                                                _roots.operands[-1].append(value_52)
                                                value_53 = (value_52._fields[4].get() if value_52._addressed & (1 << 4) else value_52._fields[4])
                                                if value_53:
                                                    with _roots.heap.statement_context:
                                                        value_54 = _Cell("t2p: missing native global accessor binding")
                                                        _roots.operands[-1].append(value_54)
                                                        value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_54)
                                                        _roots.operands[-1].append(value_55)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_56 = _roots.keep(None)
                                                try:
                                                    value_58 = local_t2p_l9876_d178f08563_30.get()
                                                    _roots.operands[-1].append(value_58)
                                                    if value_58 is None:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_58.get()
                                                    _roots.operands[-1].append(value_59)
                                                    value_57 = value_59
                                                except PortableFault as value_60:
                                                    value_56 = value_60
                                                    value_57 = None
                                                value_61 = local_t2p_l9873_008141fa6a_0.get()
                                                _roots.operands[-1].append(value_61)
                                                if value_61.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_62 = value_61._read(0)
                                                value_63 = _Cell(value_62)
                                                _roots.operands[-1].append(value_63)
                                                value_64 = fn_t2p_rt_globals_ts_nativeValue_1031____c2f157cd21(state, value_63)
                                                _roots.operands[-1].append(value_64)
                                                if value_56 is not None:
                                                    raise value_56
                                                value_57._cell(1).value = _storage._store_37f69ecb266d05(value_57._cell(1).value, value_64)
                                            try:
                                                value_65 = None
                                                try:
                                                    value_67 = local_t2p_l9876_d178f08563_30.get()
                                                    if value_67 is None:
                                                        raise PortableFault(1, None)
                                                    value_68 = value_67.get()
                                                    value_66 = value_68
                                                except PortableFault as value_69:
                                                    value_65 = value_69
                                                    value_66 = None
                                                if value_65 is not None:
                                                    raise value_65
                                                value_66._cell(8).value = ""
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_41()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_70 = local_t2p_l9875_2e878f121b_9
                                value_71 = value_70 + 1.0
                                local_t2p_l9875_2e878f121b_9 = value_71
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da = False
def fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da(state):
    "Generated function: fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da"
    global _linked_fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da, unit_232313f05355, unit_51fda80c043a, unit_73732ab0e4e5, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import global_metadata_af4a277a86 as unit_73732ab0e4e5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.get()
                _roots.operands[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _roots.operands[-1].append(value_2)
                value_3 = _roots.keep(len(value_2.cells))
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                value_6 = value_5 != 0.0
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = fn_t2p_rt_globals_ts_browserGlobal_2885____22d2ecf5bd(state)
                        _roots.operands[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 0
                if value_10:
                    try:
                        value_11 = state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[0].append(value_12)
                        return value_12
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_16, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l9877_dc77011c82_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l9877_dc77011c82_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("constructor")
                _roots.operands[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_22, value_23, value_25, value_26, value_27, value_28)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l9877_dc77011c82_19.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                def value_34():
                    def invoke(argument0):
                        return fn_t2p_rt_globals_ts_materialize_5654____e9b0810386(state, _Cell(argument0))
                    def clone():
                        return value_34()
                    return _Function(fn_t2p_rt_globals_ts_materialize_5654____e9b0810386, invoke, clone, state._function_code(fn_t2p_rt_globals_ts_materialize_5654____e9b0810386), (state, ))
                value_35 = _roots.keep(value_34())
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(14, [value_36])
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_33, value_38)
                _roots.operands[-1].append(value_39)
                local_t2p_l9878_2f29ee58d3_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                value_41 = local_t2p_l9878_2f29ee58d3_39.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_42)
                _roots.operands[-1].append(value_43)
                state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d.value, value_43)
            with _roots.heap.statement_context:
                value_44 = unit_73732ab0e4e5.fn_t2p_rt_global_metadata_ts_globalNativePr_b10ff01748(state)
                _roots.operands[-1].append(value_44)
                local_t2p_l9879_4686e55719_44 = _roots.bind(_Cell(value_44))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9880_354b1a1148_45 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_47 = local_t2p_l9880_354b1a1148_45
                            value_48 = local_t2p_l9879_4686e55719_44.get()
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = len(value_49.cells)
                            value_51 = int(value_50) & ((1 << 64) - 1)
                            value_52 = float(value_51)
                            value_53 = value_47 < value_52
                            value_54 = value_53
                        finally:
                            _roots.heap.poll()
                        if not value_54:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_55 = local_t2p_l9879_4686e55719_44.get()
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    value_57 = local_t2p_l9880_354b1a1148_45
                                    value_58 = value_57
                                    if math.isnan(value_58):
                                        value_58 = 0
                                    elif math.isinf(value_58):
                                        value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                    else:
                                        value_58 = int(value_58)
                                    value_59 = int(value_58) & ((1 << 64) - 1)
                                    if value_59 < 0 or value_59 >= len(value_56.cells):
                                        raise PortableFault(1, None)
                                    value_60 = value_56.cells[value_59].get()
                                    local_t2p_l9881_1f330bd490_60 = _roots.bind(_Cell(value_60))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_62 = local_t2p_l9881_1f330bd490_60.get()
                                    _roots.operands[-1].append(value_62)
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    _roots.operands[-1].append(value_63)
                                    value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                                    if value_64:
                                        value_66 = local_t2p_l9881_1f330bd490_60.get()
                                        _roots.operands[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _roots.operands[-1].append(value_67)
                                        value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                                        value_69 = _Cell(value_68)
                                        _roots.operands[-1].append(value_69)
                                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_69)
                                        _roots.operands[-1].append(value_70)
                                        value_65 = value_70
                                    else:
                                        value_71 = local_t2p_l9881_1f330bd490_60.get()
                                        _roots.operands[-1].append(value_71)
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        _roots.operands[-1].append(value_72)
                                        value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                                        value_74 = _Cell(value_73)
                                        _roots.operands[-1].append(value_74)
                                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_74)
                                        _roots.operands[-1].append(value_75)
                                        value_65 = value_75
                                    local_t2p_l9882_6be6ef8b67_75 = _roots.bind(_Cell(value_65))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_77 = local_t2p_l9882_6be6ef8b67_75.get()
                                            _roots.operands[-1].append(value_77)
                                            value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                            _roots.operands[-1].append(value_78)
                                            value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_79)
                                            value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_80)
                                            value_81 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_81)
                                            value_82 = local_t2p_l9881_1f330bd490_60.get()
                                            _roots.operands[-1].append(value_82)
                                            if value_82 is None:
                                                raise PortableFault(1, None)
                                            value_83 = value_82.get()
                                            _roots.operands[-1].append(value_83)
                                            value_84 = (value_83._fields[5].get() if value_83._addressed & (1 << 5) else value_83._fields[5])
                                            value_85 = local_t2p_l9881_1f330bd490_60.get()
                                            _roots.operands[-1].append(value_85)
                                            if value_85 is None:
                                                raise PortableFault(1, None)
                                            value_86 = value_85.get()
                                            _roots.operands[-1].append(value_86)
                                            value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
                                            value_88 = local_t2p_l9881_1f330bd490_60.get()
                                            _roots.operands[-1].append(value_88)
                                            if value_88 is None:
                                                raise PortableFault(1, None)
                                            value_89 = value_88.get()
                                            _roots.operands[-1].append(value_89)
                                            value_90 = (value_89._fields[4].get() if value_89._addressed & (1 << 4) else value_89._fields[4])
                                            value_91 = local_t2p_l9881_1f330bd490_60.get()
                                            _roots.operands[-1].append(value_91)
                                            if value_91 is None:
                                                raise PortableFault(1, None)
                                            value_92 = value_91.get()
                                            _roots.operands[-1].append(value_92)
                                            value_93 = (value_92._fields[3].get() if value_92._addressed & (1 << 3) else value_92._fields[3])
                                            value_94 = local_t2p_l9881_1f330bd490_60.get()
                                            _roots.operands[-1].append(value_94)
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            _roots.operands[-1].append(value_95)
                                            value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                                            value_97 = "Node global." + value_96
                                            value_98 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_78, value_79, value_80, value_81, value_84, value_87, value_90, value_93, value_97))
                                            local_t2p_l9883_0a5cb7b745_98 = _roots.bind(_Cell(value_98))
                                        value_100 = _roots.keep(local_t2p_l9883_0a5cb7b745_98)
                                        value_101 = _roots.keep(value_100)
                                    local_t2p_l9884_836c078954_101 = _roots.bind(_Cell(value_101))
                                with _roots.heap.statement_context:
                                    value_103 = local_t2p_l9881_1f330bd490_60.get()
                                    _roots.operands[-1].append(value_103)
                                    if value_103 is None:
                                        raise PortableFault(1, None)
                                    value_104 = value_103.get()
                                    _roots.operands[-1].append(value_104)
                                    value_105 = (value_104._fields[5].get() if value_104._addressed & (1 << 5) else value_104._fields[5])
                                    if value_105:
                                        def value_106():
                                            nonlocal local_t2p_l9880_354b1a1148_45
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_107 = local_t2p_l9881_1f330bd490_60.get()
                                                            _roots.operands[-1].append(value_107)
                                                            if value_107 is None:
                                                                raise PortableFault(1, None)
                                                            value_108 = value_107.get()
                                                            _roots.operands[-1].append(value_108)
                                                            value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                                                            value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                            _roots.operands[-1].append(value_110)
                                                            value_111 = _roots.keep(Type_t2p_rt_globals_ts_AccessorSlot_4451____39596c5c73(value_109, False, value_110))
                                                            local_t2p_l9885_f8fd0c17da_111 = _roots.bind(_Cell(value_111))
                                                        value_113 = _roots.keep(local_t2p_l9885_f8fd0c17da_111)
                                                        value_114 = _roots.keep(value_113)
                                                    local_t2p_l9886_95fcf452a3_114 = _roots.bind(_Cell(value_114))
                                                with _roots.heap.statement_context:
                                                    value_116 = state.global_t2p_rt_globals_ts_accessorSlots_4519____ccf8e087f3.get()
                                                    _roots.operands[-1].append(value_116)
                                                    if value_116 is None:
                                                        raise PortableFault(1, None)
                                                    value_117 = value_116.get()
                                                    _roots.operands[-1].append(value_117)
                                                    value_118 = local_t2p_l9886_95fcf452a3_114.get()
                                                    _roots.operands[-1].append(value_118)
                                                    value_119 = _roots.keep(value_117.capacity)
                                                    try:
                                                        value_117.cells.append(_Cell(value_118))
                                                        value_120 = _roots.keep(len(value_117.cells))
                                                        value_117.capacity = value_119 if value_120 <= value_119 else max(value_120, max(1, value_119 * 2))
                                                        if value_117.capacity != value_119:
                                                            value_117.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_121 = _roots.keep(None)
                                                    try:
                                                        value_123 = local_t2p_l9884_836c078954_101.get()
                                                        _roots.operands[-1].append(value_123)
                                                        if value_123 is None:
                                                            raise PortableFault(1, None)
                                                        value_124 = value_123.get()
                                                        _roots.operands[-1].append(value_124)
                                                        value_122 = value_124
                                                    except PortableFault as value_125:
                                                        value_121 = value_125
                                                        value_122 = None
                                                    value_126 = local_t2p_l9881_1f330bd490_60.get()
                                                    _roots.operands[-1].append(value_126)
                                                    value_127 = _Cell(value_126)
                                                    _roots.operands[-1].append(value_127)
                                                    value_128 = local_t2p_l9886_95fcf452a3_114.get()
                                                    _roots.operands[-1].append(value_128)
                                                    value_129 = _Cell(value_128)
                                                    _roots.operands[-1].append(value_129)
                                                    value_130 = _Cell(False)
                                                    _roots.operands[-1].append(value_130)
                                                    value_131 = fn_t2p_rt_globals_ts_accessorFunction_4718__807d54f094(state, value_127, value_129, value_130)
                                                    _roots.operands[-1].append(value_131)
                                                    if value_121 is not None:
                                                        raise value_121
                                                    value_122._cell(2).value = _storage._store_37f69ecb266d05(value_122._cell(2).value, value_131)
                                                with _roots.heap.statement_context:
                                                    value_132 = _roots.keep(None)
                                                    try:
                                                        value_134 = local_t2p_l9884_836c078954_101.get()
                                                        _roots.operands[-1].append(value_134)
                                                        if value_134 is None:
                                                            raise PortableFault(1, None)
                                                        value_135 = value_134.get()
                                                        _roots.operands[-1].append(value_135)
                                                        value_133 = value_135
                                                    except PortableFault as value_136:
                                                        value_132 = value_136
                                                        value_133 = None
                                                    value_137 = local_t2p_l9881_1f330bd490_60.get()
                                                    _roots.operands[-1].append(value_137)
                                                    value_138 = _Cell(value_137)
                                                    _roots.operands[-1].append(value_138)
                                                    value_139 = local_t2p_l9886_95fcf452a3_114.get()
                                                    _roots.operands[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _roots.operands[-1].append(value_140)
                                                    value_141 = _Cell(True)
                                                    _roots.operands[-1].append(value_141)
                                                    value_142 = fn_t2p_rt_globals_ts_accessorFunction_4718__807d54f094(state, value_138, value_140, value_141)
                                                    _roots.operands[-1].append(value_142)
                                                    if value_132 is not None:
                                                        raise value_132
                                                    value_133._cell(3).value = _storage._store_37f69ecb266d05(value_133._cell(3).value, value_142)
                                                try:
                                                    value_143 = None
                                                    try:
                                                        value_145 = local_t2p_l9884_836c078954_101.get()
                                                        if value_145 is None:
                                                            raise PortableFault(1, None)
                                                        value_146 = value_145.get()
                                                        value_144 = value_146
                                                    except PortableFault as value_147:
                                                        value_143 = value_147
                                                        value_144 = None
                                                    if value_143 is not None:
                                                        raise value_143
                                                    value_144._cell(8).value = ""
                                                finally:
                                                    _roots.heap.poll()
                                        value_106()
                                    else:
                                        def value_148():
                                            nonlocal local_t2p_l9880_354b1a1148_45
                                            with _roots.heap.statement_context:
                                                value_149 = local_t2p_l9881_1f330bd490_60.get()
                                                _roots.operands[-1].append(value_149)
                                                if value_149 is None:
                                                    raise PortableFault(1, None)
                                                value_150 = value_149.get()
                                                _roots.operands[-1].append(value_150)
                                                value_151 = (value_150._fields[1].get() if value_150._addressed & (1 << 1) else value_150._fields[1])
                                                value_152 = value_151
                                                if value_151:
                                                    value_153 = local_t2p_l9881_1f330bd490_60.get()
                                                    _roots.operands[-1].append(value_153)
                                                    if value_153 is None:
                                                        raise PortableFault(1, None)
                                                    value_154 = value_153.get()
                                                    _roots.operands[-1].append(value_154)
                                                    value_155 = (value_154._fields[0].get() if value_154._addressed & (1 << 0) else value_154._fields[0])
                                                    value_156 = value_155 == "toStringTag"
                                                    value_152 = value_156
                                                if value_152:
                                                    with _roots.heap.statement_context:
                                                        value_157 = _roots.keep(None)
                                                        try:
                                                            value_159 = local_t2p_l9884_836c078954_101.get()
                                                            _roots.operands[-1].append(value_159)
                                                            if value_159 is None:
                                                                raise PortableFault(1, None)
                                                            value_160 = value_159.get()
                                                            _roots.operands[-1].append(value_160)
                                                            value_158 = value_160
                                                        except PortableFault as value_161:
                                                            value_157 = value_161
                                                            value_158 = None
                                                        value_162 = _Cell("global")
                                                        _roots.operands[-1].append(value_162)
                                                        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_162)
                                                        _roots.operands[-1].append(value_163)
                                                        if value_157 is not None:
                                                            raise value_157
                                                        value_158._cell(1).value = _storage._store_37f69ecb266d05(value_158._cell(1).value, value_163)
                                                    try:
                                                        value_164 = None
                                                        try:
                                                            value_166 = local_t2p_l9884_836c078954_101.get()
                                                            if value_166 is None:
                                                                raise PortableFault(1, None)
                                                            value_167 = value_166.get()
                                                            value_165 = value_167
                                                        except PortableFault as value_168:
                                                            value_164 = value_168
                                                            value_165 = None
                                                        if value_164 is not None:
                                                            raise value_164
                                                        value_165._cell(8).value = ""
                                                    finally:
                                                        _roots.heap.poll()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_169 = local_t2p_l9881_1f330bd490_60.get()
                                                        _roots.operands[-1].append(value_169)
                                                        if value_169 is None:
                                                            raise PortableFault(1, None)
                                                        value_170 = value_169.get()
                                                        _roots.operands[-1].append(value_170)
                                                        value_171 = (value_170._fields[0].get() if value_170._addressed & (1 << 0) else value_170._fields[0])
                                                        value_172 = value_171 == "globalThis"
                                                        value_173 = value_172
                                                        if not value_172:
                                                            value_174 = local_t2p_l9881_1f330bd490_60.get()
                                                            _roots.operands[-1].append(value_174)
                                                            if value_174 is None:
                                                                raise PortableFault(1, None)
                                                            value_175 = value_174.get()
                                                            _roots.operands[-1].append(value_175)
                                                            value_176 = (value_175._fields[0].get() if value_175._addressed & (1 << 0) else value_175._fields[0])
                                                            value_177 = value_176 == "global"
                                                            value_173 = value_177
                                                        if value_173:
                                                            try:
                                                                value_178 = None
                                                                try:
                                                                    value_180 = local_t2p_l9884_836c078954_101.get()
                                                                    if value_180 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_181 = value_180.get()
                                                                    value_179 = value_181
                                                                except PortableFault as value_182:
                                                                    value_178 = value_182
                                                                    value_179 = None
                                                                value_183 = state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d.get()
                                                                value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                                                                if value_178 is not None:
                                                                    raise value_178
                                                                value_179._cell(1).value = _storage._store_37f69ecb266d05(value_179._cell(1).value, value_184)
                                                            finally:
                                                                _roots.heap.poll()
                                                            try:
                                                                value_185 = None
                                                                try:
                                                                    value_187 = local_t2p_l9884_836c078954_101.get()
                                                                    if value_187 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_188 = value_187.get()
                                                                    value_186 = value_188
                                                                except PortableFault as value_189:
                                                                    value_185 = value_189
                                                                    value_186 = None
                                                                if value_185 is not None:
                                                                    raise value_185
                                                                value_186._cell(8).value = ""
                                                            finally:
                                                                _roots.heap.poll()
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_190 = local_t2p_l9881_1f330bd490_60.get()
                                                                _roots.operands[-1].append(value_190)
                                                                if value_190 is None:
                                                                    raise PortableFault(1, None)
                                                                value_191 = value_190.get()
                                                                _roots.operands[-1].append(value_191)
                                                                value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
                                                                value_193 = value_192 == "undefined"
                                                                if value_193:
                                                                    try:
                                                                        value_194 = None
                                                                        try:
                                                                            value_196 = local_t2p_l9884_836c078954_101.get()
                                                                            if value_196 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_197 = value_196.get()
                                                                            value_195 = value_197
                                                                        except PortableFault as value_198:
                                                                            value_194 = value_198
                                                                            value_195 = None
                                                                        if value_194 is not None:
                                                                            raise value_194
                                                                        value_195._cell(8).value = ""
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_199 = local_t2p_l9881_1f330bd490_60.get()
                                                                        _roots.operands[-1].append(value_199)
                                                                        if value_199 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_200 = value_199.get()
                                                                        _roots.operands[-1].append(value_200)
                                                                        value_201 = (value_200._fields[0].get() if value_200._addressed & (1 << 0) else value_200._fields[0])
                                                                        value_202 = value_201 == "NaN"
                                                                        if value_202:
                                                                            with _roots.heap.statement_context:
                                                                                value_203 = _roots.keep(None)
                                                                                try:
                                                                                    value_205 = local_t2p_l9884_836c078954_101.get()
                                                                                    _roots.operands[-1].append(value_205)
                                                                                    if value_205 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_206 = value_205.get()
                                                                                    _roots.operands[-1].append(value_206)
                                                                                    value_204 = value_206
                                                                                except PortableFault as value_207:
                                                                                    value_203 = value_207
                                                                                    value_204 = None
                                                                                if 0.0 == 0.0:
                                                                                    value_208 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                                                                else:
                                                                                    value_208 = 0.0 / 0.0
                                                                                value_209 = _Cell(value_208)
                                                                                _roots.operands[-1].append(value_209)
                                                                                value_210 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_209)
                                                                                _roots.operands[-1].append(value_210)
                                                                                if value_203 is not None:
                                                                                    raise value_203
                                                                                value_204._cell(1).value = _storage._store_37f69ecb266d05(value_204._cell(1).value, value_210)
                                                                            try:
                                                                                value_211 = None
                                                                                try:
                                                                                    value_213 = local_t2p_l9884_836c078954_101.get()
                                                                                    if value_213 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_214 = value_213.get()
                                                                                    value_212 = value_214
                                                                                except PortableFault as value_215:
                                                                                    value_211 = value_215
                                                                                    value_212 = None
                                                                                if value_211 is not None:
                                                                                    raise value_211
                                                                                value_212._cell(8).value = ""
                                                                            finally:
                                                                                _roots.heap.poll()
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_216 = local_t2p_l9881_1f330bd490_60.get()
                                                                                _roots.operands[-1].append(value_216)
                                                                                if value_216 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_217 = value_216.get()
                                                                                _roots.operands[-1].append(value_217)
                                                                                value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                                                                                value_219 = value_218 == "Infinity"
                                                                                if value_219:
                                                                                    def value_220():
                                                                                        nonlocal local_t2p_l9880_354b1a1148_45
                                                                                        with _roots.heap.statement_context:
                                                                                            value_221 = _roots.keep(None)
                                                                                            try:
                                                                                                value_223 = local_t2p_l9884_836c078954_101.get()
                                                                                                _roots.operands[-1].append(value_223)
                                                                                                if value_223 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_224 = value_223.get()
                                                                                                _roots.operands[-1].append(value_224)
                                                                                                value_222 = value_224
                                                                                            except PortableFault as value_225:
                                                                                                value_221 = value_225
                                                                                                value_222 = None
                                                                                            if 0.0 == 0.0:
                                                                                                value_226 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                                                                            else:
                                                                                                value_226 = 1.0 / 0.0
                                                                                            value_227 = _Cell(value_226)
                                                                                            _roots.operands[-1].append(value_227)
                                                                                            value_228 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_227)
                                                                                            _roots.operands[-1].append(value_228)
                                                                                            if value_221 is not None:
                                                                                                raise value_221
                                                                                            value_222._cell(1).value = _storage._store_37f69ecb266d05(value_222._cell(1).value, value_228)
                                                                                        try:
                                                                                            value_229 = None
                                                                                            try:
                                                                                                value_231 = local_t2p_l9884_836c078954_101.get()
                                                                                                if value_231 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_232 = value_231.get()
                                                                                                value_230 = value_232
                                                                                            except PortableFault as value_233:
                                                                                                value_229 = value_233
                                                                                                value_230 = None
                                                                                            if value_229 is not None:
                                                                                                raise value_229
                                                                                            value_230._cell(8).value = ""
                                                                                        finally:
                                                                                            _roots.heap.poll()
                                                                                    value_220()
                                                                                else:
                                                                                    pass
                                        value_148()
                                with _roots.heap.statement_context:
                                    value_234 = local_t2p_l9878_2f29ee58d3_39.get()
                                    _roots.operands[-1].append(value_234)
                                    if value_234 is None:
                                        raise PortableFault(1, None)
                                    value_235 = value_234.get()
                                    _roots.operands[-1].append(value_235)
                                    value_236 = (value_235._fields[3].get() if value_235._addressed & (1 << 3) else value_235._fields[3])
                                    _roots.operands[-1].append(value_236)
                                    if value_236 is None:
                                        raise PortableFault(1, None)
                                    value_237 = value_236.get()
                                    _roots.operands[-1].append(value_237)
                                    value_238 = local_t2p_l9884_836c078954_101.get()
                                    _roots.operands[-1].append(value_238)
                                    value_239 = _roots.keep(value_237.capacity)
                                    try:
                                        value_237.cells.append(_Cell(value_238))
                                        value_240 = _roots.keep(len(value_237.cells))
                                        value_237.capacity = value_239 if value_240 <= value_239 else max(value_240, max(1, value_239 * 2))
                                        if value_237.capacity != value_239:
                                            value_237.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_241 = local_t2p_l9880_354b1a1148_45
                                value_242 = value_241 + 1.0
                                local_t2p_l9880_354b1a1148_45 = value_242
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_243 = state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d.get()
                value_244 = _storage._copy_37f69ecb266d05(value_243, False)
                _roots.operands[0].append(value_244)
                return value_244
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsGlobalResolve_8075___afad541921 = False
def fn_t2p_rt_globals_ts_jsGlobalResolve_8075___afad541921(state, local_t2p_l9887_c98b839df5_0, local_t2p_l9888_a679ab3a2d_1):
    "Generated function: fn_t2p_rt_globals_ts_jsGlobalResolve_8075___afad541921"
    global _linked_fn_t2p_rt_globals_ts_jsGlobalResolve_8075___afad541921, unit_232313f05355, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_globals_ts_jsGlobalResolve_8075___afad541921:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_globals_ts_jsGlobalResolve_8075___afad541921 = True
    with state._heap.frame(state, (local_t2p_l9887_c98b839df5_0, local_t2p_l9888_a679ab3a2d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l9889_ef2ff5624f_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9889_ef2ff5624f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l9887_c98b839df5_0.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_7, value_9)
                local_t2p_l9890_640a9de0c8_10 = value_10
            with _roots.heap.statement_context:
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l9887_c98b839df5_0.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l9890_640a9de0c8_10
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l9888_a679ab3a2d_1.get()
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l9889_ef2ff5624f_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(15, [value_15, value_17, value_19, value_22])
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_13, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_26)
                _roots.operands[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62 = False
def fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62(state, local_t2p_l9891_0f0c5b4150_0):
    "Generated function: fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62"
    global _linked_fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62 = True
    with state._heap.frame(state, (local_t2p_l9891_0f0c5b4150_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9891_0f0c5b4150_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l9891_0f0c5b4150_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l9892_5517ab50bb_9 = _roots.bind(_Cell(value_9))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l9892_5517ab50bb_9.get()
                            _roots.operands[-1].append(value_11)
                            value_12 = _storage._copy_798546d244897c(value_11, False)
                            _roots.operands[-1].append(value_12)
                            value_13 = value_12.tag
                            value_14 = value_13 == 15
                            if value_14:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_15 = local_t2p_l9892_5517ab50bb_9.get()
                                        _roots.operands[-1].append(value_15)
                                        if value_15.tag != 15:
                                            raise PortableFault(1, None)
                                        value_16 = value_15.cells[1].get()
                                        value_17 = _roots.keep(not (value_16))
                                        if value_17:
                                            def value_18():
                                                with _roots.heap.statement_context:
                                                    value_19 = local_t2p_l9892_5517ab50bb_9.get()
                                                    _roots.operands[-1].append(value_19)
                                                    if value_19.tag != 15:
                                                        raise PortableFault(1, None)
                                                    value_20 = value_19.cells[0].get()
                                                    value_21 = value_20 + " is not defined"
                                                    value_22 = _Cell(value_21)
                                                    _roots.operands[-1].append(value_22)
                                                    value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406(state, value_22)
                                                    _roots.operands[-1].append(value_23)
                                                    raise _Return(value_23)
                                            value_18()
                                        else:
                                            pass
                                    try:
                                        value_24 = local_t2p_l9892_5517ab50bb_9.get()
                                        if value_24.tag != 15:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.cells[3].get()
                                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                        local_t2p_l9893_b59522b482_26 = _roots.bind(_Cell(value_26))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_28 = local_t2p_l9893_b59522b482_26.get()
                                        _roots.operands[-1].append(value_28)
                                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = local_t2p_l9892_5517ab50bb_9.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31.tag != 15:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.cells[0].get()
                                        value_33 = _Cell(value_32)
                                        _roots.operands[-1].append(value_33)
                                        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_30, value_33)
                                        value_35 = _roots.keep(not (value_34))
                                        if value_35:
                                            def value_36():
                                                with _roots.heap.statement_context:
                                                    value_37 = local_t2p_l9892_5517ab50bb_9.get()
                                                    _roots.operands[-1].append(value_37)
                                                    if value_37.tag != 15:
                                                        raise PortableFault(1, None)
                                                    value_38 = value_37.cells[2].get()
                                                    if value_38:
                                                        value_40 = local_t2p_l9892_5517ab50bb_9.get()
                                                        _roots.operands[-1].append(value_40)
                                                        if value_40.tag != 15:
                                                            raise PortableFault(1, None)
                                                        value_41 = value_40.cells[0].get()
                                                        value_42 = value_41 + " is not defined"
                                                        value_43 = _Cell(value_42)
                                                        _roots.operands[-1].append(value_43)
                                                        value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406(state, value_43)
                                                        _roots.operands[-1].append(value_44)
                                                        value_39 = value_44
                                                    else:
                                                        value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _roots.operands[-1].append(value_45)
                                                        value_39 = value_45
                                                    raise _Return(value_39)
                                            value_36()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_46 = local_t2p_l9893_b59522b482_26.get()
                                        _roots.operands[-1].append(value_46)
                                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                        _roots.operands[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _roots.operands[-1].append(value_48)
                                        value_49 = local_t2p_l9892_5517ab50bb_9.get()
                                        _roots.operands[-1].append(value_49)
                                        if value_49.tag != 15:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.cells[0].get()
                                        value_51 = _Cell(value_50)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_48, value_51)
                                        _roots.operands[-1].append(value_52)
                                        _roots.operands[0].append(value_52)
                                        return value_52
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_53 = _Cell("t2p: invalid source global Reference")
                _roots.operands[-1].append(value_53)
                value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_53)
                _roots.operands[-1].append(value_54)
                _roots.operands[0].append(value_54)
                return value_54
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_9717b39280 = False
def fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_9717b39280(state, local_t2p_l9894_af4bc38dda_0, local_t2p_l9895_29db758cd6_1) -> None:
    "Generated function: fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_9717b39280"
    global _linked_fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_9717b39280, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_9717b39280:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_9717b39280 = True
    with state._heap.frame(state, (local_t2p_l9894_af4bc38dda_0, local_t2p_l9895_29db758cd6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9894_af4bc38dda_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l9894_af4bc38dda_0.get()
                            if value_6.tag != 6:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_798546d244897c(value_9, False)
                            local_t2p_l9896_894c07cb65_10 = _roots.bind(_Cell(value_10))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l9896_894c07cb65_10.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _storage._copy_798546d244897c(value_12, False)
                            _roots.operands[-1].append(value_13)
                            value_14 = value_13.tag
                            value_15 = value_14 == 15
                            if value_15:
                                with _roots.heap.scope_context:
                                    try:
                                        value_16 = local_t2p_l9896_894c07cb65_10.get()
                                        if value_16.tag != 15:
                                            raise PortableFault(1, None)
                                        value_17 = value_16.cells[3].get()
                                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                        local_t2p_l9897_2068831906_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_20 = local_t2p_l9896_894c07cb65_10.get()
                                        _roots.operands[-1].append(value_20)
                                        if value_20.tag != 15:
                                            raise PortableFault(1, None)
                                        value_21 = value_20.cells[2].get()
                                        value_22 = value_21
                                        if value_21:
                                            value_23 = local_t2p_l9897_2068831906_18.get()
                                            _roots.operands[-1].append(value_23)
                                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                            _roots.operands[-1].append(value_24)
                                            value_25 = _Cell(value_24)
                                            _roots.operands[-1].append(value_25)
                                            value_26 = local_t2p_l9896_894c07cb65_10.get()
                                            _roots.operands[-1].append(value_26)
                                            if value_26.tag != 15:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.cells[0].get()
                                            value_28 = _Cell(value_27)
                                            _roots.operands[-1].append(value_28)
                                            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_25, value_28)
                                            value_30 = _roots.keep(not (value_29))
                                            value_22 = value_30
                                        if value_22:
                                            def value_31():
                                                with _roots.heap.statement_context:
                                                    value_32 = local_t2p_l9896_894c07cb65_10.get()
                                                    _roots.operands[-1].append(value_32)
                                                    if value_32.tag != 15:
                                                        raise PortableFault(1, None)
                                                    value_33 = value_32.cells[0].get()
                                                    value_34 = value_33 + " is not defined"
                                                    value_35 = _Cell(value_34)
                                                    _roots.operands[-1].append(value_35)
                                                    value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406(state, value_35)
                                                    _roots.operands[-1].append(value_36)
                                                with _roots.heap.statement_context:
                                                    raise _Return(None)
                                            value_31()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_37 = local_t2p_l9897_2068831906_18.get()
                                        _roots.operands[-1].append(value_37)
                                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                        _roots.operands[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _roots.operands[-1].append(value_39)
                                        value_40 = local_t2p_l9896_894c07cb65_10.get()
                                        _roots.operands[-1].append(value_40)
                                        if value_40.tag != 15:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.cells[0].get()
                                        value_42 = _Cell(value_41)
                                        _roots.operands[-1].append(value_42)
                                        value_43 = local_t2p_l9895_29db758cd6_1.get()
                                        _roots.operands[-1].append(value_43)
                                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                        _roots.operands[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _roots.operands[-1].append(value_45)
                                        value_46 = local_t2p_l9896_894c07cb65_10.get()
                                        _roots.operands[-1].append(value_46)
                                        if value_46.tag != 15:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.cells[2].get()
                                        value_48 = _Cell(value_47)
                                        _roots.operands[-1].append(value_48)
                                        value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6(state, value_39, value_42, value_45, value_48)
                                    try:
                                        return None
                                    finally:
                                        _roots.heap.poll()
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = _Cell("t2p: invalid source global Reference")
                _roots.operands[-1].append(value_50)
                value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_50)
                _roots.operands[-1].append(value_51)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, local_t2p_l9898_1ca9f220d4_0, local_t2p_l9899_cd8cc8eedc_1):
    "Generated function: fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f"
    with state._heap.frame(state, (local_t2p_l9898_1ca9f220d4_0, local_t2p_l9899_cd8cc8eedc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9898_1ca9f220d4_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l9899_cd8cc8eedc_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_globals_ts_jsGlobalResolve_8075___afad541921(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsGlobalTypeof_9778____b8eb5b689c = False
def fn_t2p_rt_globals_ts_jsGlobalTypeof_9778____b8eb5b689c(state, local_t2p_l9900_a1e010fe3c_0, local_t2p_l9901_5bb2eccec0_1) -> str:
    "Generated function: fn_t2p_rt_globals_ts_jsGlobalTypeof_9778____b8eb5b689c"
    global _linked_fn_t2p_rt_globals_ts_jsGlobalTypeof_9778____b8eb5b689c, unit_4d89f1d7a209, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_globals_ts_jsGlobalTypeof_9778____b8eb5b689c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_globals_ts_jsGlobalTypeof_9778____b8eb5b689c = True
    with state._heap.frame(state, (local_t2p_l9900_a1e010fe3c_0, local_t2p_l9901_5bb2eccec0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da(state)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l9900_a1e010fe3c_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_4, value_6)
                value_8 = _roots.keep(not (value_7))
                if value_8:
                    try:
                        return "undefined"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l9900_a1e010fe3c_0.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9901_5bb2eccec0_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_10, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_14)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsGlobalDelete_9955____f069b63c03 = False
def fn_t2p_rt_globals_ts_jsGlobalDelete_9955____f069b63c03(state, local_t2p_l9902_8e0839862f_0) -> bool:
    "Generated function: fn_t2p_rt_globals_ts_jsGlobalDelete_9955____f069b63c03"
    global _linked_fn_t2p_rt_globals_ts_jsGlobalDelete_9955____f069b63c03, unit_7b3fe7ddb961, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_globals_ts_jsGlobalDelete_9955____f069b63c03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_globals_ts_jsGlobalDelete_9955____f069b63c03 = True
    with state._heap.frame(state, (local_t2p_l9902_8e0839862f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l9902_8e0839862f_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190(state, value_3, value_7, value_8)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_jsGlobalUpdate_10075___699a090039 = False
def fn_t2p_rt_globals_ts_jsGlobalUpdate_10075___699a090039(state, local_t2p_l9903_f9cfb48df1_0, local_t2p_l9904_642c0901ae_1, local_t2p_l9905_7e848ad7c0_2) -> float:
    "Generated function: fn_t2p_rt_globals_ts_jsGlobalUpdate_10075___699a090039"
    global _linked_fn_t2p_rt_globals_ts_jsGlobalUpdate_10075___699a090039, unit_232313f05355, unit_de618a50001c
    if not _linked_fn_t2p_rt_globals_ts_jsGlobalUpdate_10075___699a090039:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_globals_ts_jsGlobalUpdate_10075___699a090039 = True
    with state._heap.frame(state, (local_t2p_l9903_f9cfb48df1_0, local_t2p_l9904_642c0901ae_1, local_t2p_l9905_7e848ad7c0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9903_f9cfb48df1_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_globals_ts_jsGlobalReferenceRead__bde5747e62(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_8)
                local_t2p_l9906_608a1bc6d1_9 = value_9
            try:
                value_11 = local_t2p_l9906_608a1bc6d1_9
                value_12 = local_t2p_l9904_642c0901ae_1.get()
                value_13 = value_11 + value_12
                local_t2p_l9907_0621fc5b5b_13 = value_13
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_15 = local_t2p_l9903_f9cfb48df1_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l9907_0621fc5b5b_13
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_9717b39280(state, value_17, value_21)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l9905_7e848ad7c0_2.get()
                if value_23:
                    value_25 = local_t2p_l9906_608a1bc6d1_9
                    value_24 = value_25
                else:
                    value_26 = local_t2p_l9907_0621fc5b5b_13
                    value_24 = value_26
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_t2p_static_fn_2127____ee572a6da3(state, local_t2p_l9908_68d08041c0_0, local_t2p_l9909_14dd5f7282_1):
    "Generated function: fn_t2p_rt_globals_ts_t2p_static_fn_2127____ee572a6da3"
    with state._heap.frame(state, (local_t2p_l9908_68d08041c0_0, local_t2p_l9909_14dd5f7282_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9908_68d08041c0_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9909_14dd5f7282_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_globals_ts_jsWithIsolatedGlobal_1_ef59f419fd(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_t2p_static_fn_2676____0082d84755(state, local_t2p_l9910_46b482dd84_0, local_t2p_l9911_b9c49d7434_1):
    "Generated function: fn_t2p_rt_globals_ts_t2p_static_fn_2676____0082d84755"
    with state._heap.frame(state, (local_t2p_l9910_46b482dd84_0, local_t2p_l9911_b9c49d7434_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9910_46b482dd84_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9911_b9c49d7434_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0 = False
def fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0(state, local_t2p_l9912_e447c61a3a_0, local_t2p_l9913_31ab5b9167_1, local_t2p_l9914_3eea7f97fd_2, local_t2p_l9915_70e011af05_3, local_t2p_l9916_1925f2ffe2_4, local_t2p_l9917_f2bfdec191_5):
    "Generated function: fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0"
    global _linked_fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_globals_ts_t2p_static_fn_5118____19c9c24ea0 = True
    with state._heap.frame(state, (local_t2p_l9912_e447c61a3a_0, local_t2p_l9913_31ab5b9167_1, local_t2p_l9914_3eea7f97fd_2, local_t2p_l9915_70e011af05_3, local_t2p_l9916_1925f2ffe2_4, local_t2p_l9917_f2bfdec191_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9912_e447c61a3a_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = value_9 != "process"
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l9912_e447c61a3a_0.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                    value_15 = value_14 != "Buffer"
                    value_11 = value_15
                value_16 = value_11
                if value_11:
                    value_17 = local_t2p_l9912_e447c61a3a_0.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                    value_20 = value_19 != "performance"
                    value_16 = value_20
                if value_16:
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l9912_e447c61a3a_0.get()
                        _roots.operands[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                        value_24 = "t2p: Node global." + value_23
                        value_25 = value_24 + " needs its original lazy accessor protocol"
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l9913_31ab5b9167_1.get()
                if value_28:
                    with _roots.heap.statement_context:
                        value_29 = _roots.keep(None)
                        try:
                            value_31 = local_t2p_l9912_e447c61a3a_0.get()
                            _roots.operands[-1].append(value_31)
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            _roots.operands[-1].append(value_32)
                            value_30 = value_32
                        except PortableFault as value_33:
                            value_29 = value_33
                            value_30 = None
                        value_34 = local_t2p_l9917_f2bfdec191_5.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(0.0)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_35, value_36)
                        _roots.operands[-1].append(value_37)
                        if value_29 is not None:
                            raise value_29
                        value_30._cell(2).value = _storage._store_37f69ecb266d05(value_30._cell(2).value, value_37)
                    try:
                        value_38 = None
                        try:
                            value_40 = local_t2p_l9912_e447c61a3a_0.get()
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_39 = value_41
                        except PortableFault as value_42:
                            value_38 = value_42
                            value_39 = None
                        if value_38 is not None:
                            raise value_38
                        value_39._cell(1).value = True
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_43)
                        _roots.operands[0].append(value_43)
                        return value_43
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l9912_e447c61a3a_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = fn_t2p_rt_globals_ts_accessorValue_4564____a50e720fcb(state, value_45)
                _roots.operands[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_globals_ts_globalValue_1773___ini_ba8b264066 = False
def fn_t2p_rt_globals_ts_globalValue_1773___ini_ba8b264066(state):
    "Generated function: fn_t2p_rt_globals_ts_globalValue_1773___ini_ba8b264066"
    global _linked_fn_t2p_rt_globals_ts_globalValue_1773___ini_ba8b264066, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_globals_ts_globalValue_1773___ini_ba8b264066:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_globals_ts_globalValue_1773___ini_ba8b264066 = True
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

def fn_t2p_rt_globals_ts_browserScopes_1816___i_64183bcebb(state):
    "Generated function: fn_t2p_rt_globals_ts_browserScopes_1816___i_64183bcebb"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45840_7dc4225ad7_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45840_7dc4225ad7_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_accessorSlots_4519___i_5aaf941d6e(state):
    "Generated function: fn_t2p_rt_globals_ts_accessorSlots_4519___i_5aaf941d6e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45841_7974dd65de_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45841_7974dd65de_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_375c257c71(state):
    "Generated function: fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_375c257c71"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_globals_ts_globalValue_1773___ini_ba8b264066(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_bdbd5de692(state):
    "Generated function: fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_bdbd5de692"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_globals_ts_browserScopes_1816___i_64183bcebb(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_f37aec8a28(state):
    "Generated function: fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_f37aec8a28"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_globals_ts_accessorSlots_4519___i_5aaf941d6e(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
