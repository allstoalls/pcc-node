# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583(state, local_t2p_l9714_4094e9e605_0, local_t2p_l9715_81875d1ff7_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583, unit_72718de1863b, unit_8927ce87390f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_146_0a0bc39583 = True
    with state._heap.frame(state, (local_t2p_l9714_4094e9e605_0, local_t2p_l9715_81875d1ff7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9714_4094e9e605_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(0.0)
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_10 = value_7.cells[value_9].get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortHasRef_3805_208288b776(state, value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b(state, local_t2p_l9732_9997e04384_0, local_t2p_l9733_71af90a1df_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b, unit_486070e8a68f, unit_5beee6dedeb2, unit_8bbb157562b1, unit_978244ecfe9e, unit_a812dd484344, unit_d967e2834616
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_9 as unit_5beee6dedeb2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_156_cd2982722b = True
    with state._heap.frame(state, (local_t2p_l9732_9997e04384_0, local_t2p_l9733_71af90a1df_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9733_71af90a1df_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(1.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l9734_20abaf145d_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9734_20abaf145d_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 4
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l9734_20abaf145d_6.get()
                    _roots.operands[-1].append(value_12)
                    if value_12.tag != 4:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = value_13 != "message"
                    value_15 = value_14
                    if value_14:
                        value_16 = local_t2p_l9734_20abaf145d_6.get()
                        _roots.operands[-1].append(value_16)
                        if value_16.tag != 4:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        value_18 = value_17 != "messageerror"
                        value_15 = value_18
                    value_11 = value_15
                if value_11:
                    with _roots.heap.statement_context:
                        value_19 = state.global_t2p_rt_port_objects_ts_originalCreateEve_e686e34e2e.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l9732_9997e04384_0.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l9733_71af90a1df_1.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_21, value_24, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l9732_9997e04384_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell("port_receiving")
                _roots.operands[-1].append(value_31)
                value_32 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_30, value_31)
                _roots.operands[-1].append(value_32)
                local_t2p_l9735_17c59889e0_32 = _roots.bind(_Cell(value_32))
            with _roots.heap.statement_context:
                value_34 = local_t2p_l9732_9997e04384_0.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("port_receiving")
                _roots.operands[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_put_2753____f9986b190c(state, value_36, value_37, value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l9733_71af90a1df_1.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(0.0)
                _roots.operands[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_42, value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l9734_20abaf145d_6.get()
                _roots.operands[-1].append(value_46)
                if value_46.tag != 4:
                    raise PortableFault(1, None)
                value_47 = value_46._read(0)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l9735_17c59889e0_32.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_5beee6dedeb2.fn_t2p_rt_event_values_ts_jsPortMessageEven_430074456a(state, value_45, value_48, value_51)
                _roots.operands[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _roots.operands[-1].append(value_53)
                value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
