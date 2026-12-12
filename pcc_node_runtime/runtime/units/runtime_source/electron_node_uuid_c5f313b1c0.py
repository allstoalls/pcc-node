# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1 = False
def fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1(state):
    "Generated function: fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1"
    global _linked_fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_node_uuid_ts_jsElectronN_41b35d76d1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("randomUUID")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(1.0)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("function randomUUID(options) {\n  if (options !== undefined)\n    validateObject(options, 'options');\n  const {\n    disableEntropyCache = false,\n  } = options || kEmptyObject;\n\n  validateBoolean(disableEntropyCache, 'options.disableEntropyCache');\n\n  return disableEntropyCache ? getUnbufferedUUID() : getBufferedUUID();\n}")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(True)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367, invoke, clone, state._function_code(fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_1, value_2, value_3, value_4, value_5, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367 = False
def fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367(state, local_t2p_l11570_5a49186423_0, local_t2p_l11571_97a81e5489_1, local_t2p_l11572_3c3af9d15e_2, local_t2p_l11573_5bb89cc175_3):
    "Generated function: fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367"
    global _linked_fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367, unit_52c46920150d, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367:
        from pcc_js.runtime.units.compiler import secure_entropy_321df74220 as unit_52c46920150d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_node_uuid_ts_t2p_static__4eb2f65367 = True
    with state._heap.frame(state, (local_t2p_l11570_5a49186423_0, local_t2p_l11571_97a81e5489_1, local_t2p_l11572_3c3af9d15e_2, local_t2p_l11573_5bb89cc175_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11573_5bb89cc175_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l11574_9c10af1a2d_8 = _roots.bind(_Cell(value_8))
            try:
                local_t2p_l11575_ee0bb6a581_9 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l11574_9c10af1a2d_8.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 != 0
                if value_13:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l11574_9c10af1a2d_8.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                            value_16 = value_15 != 6
                            value_17 = value_16
                            if not value_16:
                                value_18 = local_t2p_l11574_9c10af1a2d_8.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_20)
                                value_17 = value_21
                            value_22 = value_17
                            if not value_17:
                                value_23 = local_t2p_l11574_9c10af1a2d_8.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_25)
                                value_22 = value_26
                            if value_22:
                                with _roots.heap.statement_context:
                                    value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                    _roots.operands[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _roots.operands[-1].append(value_28)
                                    value_29 = _Cell("ERR_INVALID_ARG_TYPE")
                                    _roots.operands[-1].append(value_29)
                                    value_30 = local_t2p_l11574_9c10af1a2d_8.get()
                                    _roots.operands[-1].append(value_30)
                                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                    _roots.operands[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _roots.operands[-1].append(value_32)
                                    value_33 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_32)
                                    value_34 = "The \"options\" argument must be of type object. Received " + value_33
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_28, value_29, value_35)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_37)
                                    _roots.operands[-1].append(value_38)
                                    _roots.operands[0].append(value_38)
                                    return value_38
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l11574_9c10af1a2d_8.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell("disableEntropyCache")
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_41, value_42)
                            _roots.operands[-1].append(value_43)
                            local_t2p_l11576_9feb9a943a_43 = _roots.bind(_Cell(value_43))
                        with _roots.heap.statement_context:
                            value_45 = local_t2p_l11576_9feb9a943a_43.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _storage._read_tag_37f69ecb266d05(value_45, _roots.operands[-1])
                            value_47 = value_46 == 2
                            if value_47:
                                try:
                                    value_48 = local_t2p_l11576_9feb9a943a_43.get()
                                    if value_48.tag != 2:
                                        raise PortableFault(1, None)
                                    value_49 = value_48._read(0)
                                    local_t2p_l11575_ee0bb6a581_9 = value_49
                                finally:
                                    _roots.heap.poll()
                            else:
                                with _roots.heap.statement_context:
                                    value_50 = local_t2p_l11576_9feb9a943a_43.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _storage._read_tag_37f69ecb266d05(value_50, _roots.operands[-1])
                                    value_52 = value_51 != 0
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l11575_ee0bb6a581_9
                                            with _roots.heap.statement_context:
                                                value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                                _roots.operands[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _roots.operands[-1].append(value_55)
                                                value_56 = _Cell("ERR_INVALID_ARG_TYPE")
                                                _roots.operands[-1].append(value_56)
                                                value_57 = local_t2p_l11576_9feb9a943a_43.get()
                                                _roots.operands[-1].append(value_57)
                                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                                _roots.operands[-1].append(value_58)
                                                value_59 = _Cell(value_58)
                                                _roots.operands[-1].append(value_59)
                                                value_60 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_59)
                                                value_61 = "The \"options.disableEntropyCache\" property must be of type boolean. Received " + value_60
                                                value_62 = _Cell(value_61)
                                                _roots.operands[-1].append(value_62)
                                                value_63 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_55, value_56, value_62)
                                                _roots.operands[-1].append(value_63)
                                                value_64 = _Cell(value_63)
                                                _roots.operands[-1].append(value_64)
                                                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_64)
                                                _roots.operands[-1].append(value_65)
                                                raise _Return(value_65)
                                        value_53()
                                    else:
                                        pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l11575_ee0bb6a581_9
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_52c46920150d.fn_t2p_rt_portable_uuid_v4___t2_uuid_v4____a9f50362cb(state, value_67)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_69)
                _roots.operands[-1].append(value_70)
                _roots.operands[0].append(value_70)
                return value_70
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
