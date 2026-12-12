# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_event_values_ts_accessor_7539____c09245cade = False
def fn_t2p_rt_event_values_ts_accessor_7539____c09245cade(state, local_t2p_l8769_02b681d60d_0, local_t2p_l8770_c028cf8748_1, local_t2p_l8771_a8ad6c7763_2, local_t2p_l8772_edab25611b_3, local_t2p_l8773_0b09336c51_4) -> None:
    "Generated function: fn_t2p_rt_event_values_ts_accessor_7539____c09245cade"
    global _linked_fn_t2p_rt_event_values_ts_accessor_7539____c09245cade, unit_49f9072a3d15, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_event_values_ts_accessor_7539____c09245cade:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_3 as unit_49f9072a3d15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_event_values_ts_accessor_7539____c09245cade = True
    with state._heap.frame(state, (local_t2p_l8769_02b681d60d_0, local_t2p_l8770_c028cf8748_1, local_t2p_l8771_a8ad6c7763_2, local_t2p_l8772_edab25611b_3, local_t2p_l8773_0b09336c51_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8769_02b681d60d_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l8771_a8ad6c7763_2.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l8770_c028cf8748_1.get()
                value_13 = value_12 + "."
                value_14 = local_t2p_l8771_a8ad6c7763_2.get()
                value_15 = value_13 + value_14
                value_16 = value_15 + ":get"
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l8772_edab25611b_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_method_6795____f701b55d87(state, value_17, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l8773_0b09336c51_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058(state, value_7, value_11, value_21, value_24, value_25)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9 = False
def fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9(state, local_t2p_l8915_4367186418_0, local_t2p_l8916_5d24e50c84_1):
    "Generated function: fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9"
    global _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9, unit_2850828febfe, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9:
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_b as unit_2850828febfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_event_values_ts_t2p_static_fn_207_b70f1889d9 = True
    with state._heap.frame(state, (local_t2p_l8915_4367186418_0, local_t2p_l8916_5d24e50c84_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l8915_4367186418_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_2850828febfe.fn_t2p_rt_event_values_ts_messageView_4868__f1411572cc(state, value_5)
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                local_t2p_l8917_b15abe6ca4_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l8917_b15abe6ca4_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3(state, value_13)
            try:
                value_15 = local_t2p_l8917_b15abe6ca4_9.get()
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[0].append(value_16)
                return value_16
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
