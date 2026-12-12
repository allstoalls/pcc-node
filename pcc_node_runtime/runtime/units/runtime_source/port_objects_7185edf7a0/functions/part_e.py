# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821 = False
def fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821(state, local_t2p_l9593_9122a2ac70_0, local_t2p_l9594_3e23b157ef_1):
    "Generated function: fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821"
    global _linked_fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821, unit_096bfca08fbb, unit_2c36b8fe5c96, unit_425c72173048, unit_72718de1863b, unit_73e301235121, unit_8927ce87390f, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821:
        from pcc_node_runtime.runtime.units.runtime_source import dom_exception_c6b6c2cec5 as unit_096bfca08fbb
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_3 as unit_2c36b8fe5c96
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_port_objects_ts_post_5233____09cd7ca821 = True
    with state._heap.frame(state, (local_t2p_l9593_9122a2ac70_0, local_t2p_l9594_3e23b157ef_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9593_9122a2ac70_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l9595_3148ec6ae1_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9594_3e23b157ef_1.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(len(value_9.cells))
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 == 0.0
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("ERR_MISSING_ARGS")
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("Not enough arguments to MessagePort.postMessage")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_425c72173048.fn_t2p_rt_port_objects_ts_nativeError_2860__2d923e6d3a(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l9594_3e23b157ef_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(1.0)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_2c36b8fe5c96.fn_t2p_rt_port_objects_ts_transferList_4638_75131be0dd(state, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l9596_7d4a3d94f6_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l9596_7d4a3d94f6_22.get()
                _roots.operands[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _roots.operands[-1].append(value_25)
                value_26 = _roots.keep(len(value_25.cells))
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_28 != 0.0
                if value_29:
                    with _roots.heap.statement_context:
                        value_30 = _Cell("t2p: MessagePort transfers need native ownership and transfer admission")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_30)
                        _roots.operands[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l9595_3148ec6ae1_6.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = _roots.keep(0.0)
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_36 = value_33.cells[value_35].get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l9594_3e23b157ef_1.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(0.0)
                _roots.operands[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_39, value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortPost_4378___b09fa149fc(state, value_37, value_42)
                _roots.operands[-1].append(value_43)
                local_t2p_l9597_8381708be0_43 = _roots.bind(_Cell(value_43))
            with _roots.heap.statement_context:
                value_45 = local_t2p_l9597_8381708be0_43.get()
                _roots.operands[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _roots.operands[-1].append(value_46)
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                value_48 = _roots.keep(not (value_47))
                if value_48:
                    with _roots.heap.statement_context:
                        value_49 = local_t2p_l9597_8381708be0_43.get()
                        _roots.operands[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_096bfca08fbb.fn_t2p_rt_dom_exception_ts_jsDataCloneError_2fba8e0e84(state, value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_54)
                        _roots.operands[-1].append(value_55)
                        _roots.operands[0].append(value_55)
                        return value_55
                else:
                    pass
            try:
                value_56 = local_t2p_l9597_8381708be0_43.get()
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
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

_linked_fn_t2p_rt_port_objects_ts_emit_10422____9221cfd52f = False
def fn_t2p_rt_port_objects_ts_emit_10422____9221cfd52f(state, local_t2p_l9635_bd104ead70_0, local_t2p_l9636_1e30f60dc4_1, local_t2p_l9637_88d43a482c_2) -> None:
    "Generated function: fn_t2p_rt_port_objects_ts_emit_10422____9221cfd52f"
    global _linked_fn_t2p_rt_port_objects_ts_emit_10422____9221cfd52f, unit_486070e8a68f, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d967e2834616, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_emit_10422____9221cfd52f:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_emit_10422____9221cfd52f = True
    with state._heap.frame(state, (local_t2p_l9635_bd104ead70_0, local_t2p_l9636_1e30f60dc4_1, local_t2p_l9637_88d43a482c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9635_bd104ead70_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("target_hybrid")
                _roots.operands[-1].append(value_7)
                value_8 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_9)
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l9635_bd104ead70_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("port_receiving")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_put_2753____f9986b190c(state, value_13, value_14, value_16)
                    with _roots.heap.statement_context:
                        value_18 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_20 = local_t2p_l9635_bd104ead70_0.get()
                                        _roots.operands[-1].append(value_20)
                                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                        _roots.operands[-1].append(value_21)
                                        value_22 = _Cell(value_21)
                                        _roots.operands[-1].append(value_22)
                                        value_23 = _Cell("target_hybrid")
                                        _roots.operands[-1].append(value_23)
                                        value_24 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_22, value_23)
                                        _roots.operands[-1].append(value_24)
                                        local_t2p_l9638_266b00fd9c_24 = _roots.bind(_Cell(value_24))
                                    with _roots.heap.statement_context:
                                        value_26 = local_t2p_l9638_266b00fd9c_24.get()
                                        _roots.operands[-1].append(value_26)
                                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                        _roots.operands[-1].append(value_27)
                                        value_28 = _Cell(value_27)
                                        _roots.operands[-1].append(value_28)
                                        value_29 = local_t2p_l9635_bd104ead70_0.get()
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _roots.operands[-1].append(value_31)
                                        def value_32():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_33 = local_t2p_l9636_1e30f60dc4_1.get()
                                                    _roots.operands[-1].append(value_33)
                                                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                                    _roots.operands[-1].append(value_34)
                                                    value_35 = _Cell(value_34)
                                                    _roots.operands[-1].append(value_35)
                                                    value_36 = local_t2p_l9637_88d43a482c_2.get()
                                                    value_37 = _Cell(value_36)
                                                    _roots.operands[-1].append(value_37)
                                                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_37)
                                                    _roots.operands[-1].append(value_38)
                                                    value_39 = _Cell(value_38)
                                                    _roots.operands[-1].append(value_39)
                                                    value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                    _roots.operands[-1].append(value_40)
                                                    value_41 = _Cell(value_40)
                                                    _roots.operands[-1].append(value_41)
                                                    value_42 = _roots.keep(_Vector([value_35, value_39, value_41], 3))
                                                    local_t2p_l9639_1bb1ba498a_42 = _roots.bind(_Cell(value_42))
                                                value_44 = _roots.keep(local_t2p_l9639_1bb1ba498a_42)
                                                value_45 = _roots.keep(value_44)
                                            return value_45
                                        value_46 = _roots.keep(value_32())
                                        value_47 = _Cell(value_46)
                                        _roots.operands[-1].append(value_47)
                                        value_48 = _Cell("this[kHybridDispatch] is not a function")
                                        _roots.operands[-1].append(value_48)
                                        value_49 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe(state, value_28, value_31, value_47, value_48)
                                        _roots.operands[-1].append(value_49)
                            except _Thrown as value_19:
                                raise
                        except BaseException as value_19:
                            value_18 = value_19
                        if not isinstance(value_18, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_18):
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l9635_bd104ead70_0.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _Cell("port_receiving")
                                        _roots.operands[-1].append(value_53)
                                        value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _roots.operands[-1].append(value_55)
                                        value_56 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_put_2753____f9986b190c(state, value_52, value_53, value_55)
                            except BaseException as value_19:
                                value_18 = value_19
                        if value_18 is not None:
                            raise value_18
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_57 = _Cell("t2p: MessagePort fallback delivery needs its per-context MessageEvent profile")
                _roots.operands[-1].append(value_57)
                value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_57)
                _roots.operands[-1].append(value_58)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_jsNodeMessageChan_fe3d7af6bb = False
def fn_t2p_rt_port_objects_ts_jsNodeMessageChan_fe3d7af6bb(state):
    "Generated function: fn_t2p_rt_port_objects_ts_jsNodeMessageChan_fe3d7af6bb"
    global _linked_fn_t2p_rt_port_objects_ts_jsNodeMessageChan_fe3d7af6bb, unit_6f99ff2b8ed8, unit_d967e2834616
    if not _linked_fn_t2p_rt_port_objects_ts_jsNodeMessageChan_fe3d7af6bb:
        from pcc_node_runtime.runtime.units.runtime_source import node_session_f4c2cc06d6 as unit_6f99ff2b8ed8
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        _linked_fn_t2p_rt_port_objects_ts_jsNodeMessageChan_fe3d7af6bb = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_jsInstallNodeSess_4c318bb8d4(state)
            with _roots.heap.statement_context:
                value_2 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_jsMessageChannelC_148f3cefaa(state)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895(state, local_t2p_l9716_09108e29a6_0, local_t2p_l9717_d072180e87_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895, unit_72718de1863b, unit_8927ce87390f, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d967e2834616, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895:
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_147_0b3c1c2895 = True
    with state._heap.frame(state, (local_t2p_l9716_09108e29a6_0, local_t2p_l9717_d072180e87_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9717_d072180e87_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l9718_e189d08fd9_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9718_e189d08fd9_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l9716_09108e29a6_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("once")
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_16 = _Cell("close")
                                _roots.operands[-1].append(value_16)
                                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = local_t2p_l9718_e189d08fd9_6.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = _roots.keep(_Vector([value_18, value_21], 2))
                                local_t2p_l9719_49cc60a26a_22 = _roots.bind(_Cell(value_22))
                            value_24 = _roots.keep(local_t2p_l9719_49cc60a26a_22)
                            value_25 = _roots.keep(value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell("this")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_14, value_15, value_26, value_27)
                        _roots.operands[-1].append(value_28)
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l9716_09108e29a6_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, value_31)
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = _roots.keep(0.0)
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_36 = value_33.cells[value_35].get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424(state, value_37)
            with _roots.heap.statement_context:
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
