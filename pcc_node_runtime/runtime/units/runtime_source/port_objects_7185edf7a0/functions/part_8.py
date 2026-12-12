# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
_linked_fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9 = False
def fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9(state, local_t2p_l9552_3f7940f449_0):
    "Generated function: fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9"
    global _linked_fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9, unit_a812dd484344, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9:
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_port_objects_ts_backing_2988____5c5a483ee9 = True
    with state._heap.frame(state, (local_t2p_l9552_3f7940f449_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9552_3f7940f449_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = state.global_t2p_rt_port_objects_ts_ports_1951____19c1882aaf.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = local_t2p_l9552_3f7940f449_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _roots.operands[-1].append(value_8)
                    if not isinstance(value_6, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_6.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                    value_9 = id(value_8) in value_6.entries
                    value_5 = value_9
                if value_5:
                    with _roots.heap.statement_context:
                        value_10 = state.global_t2p_rt_port_objects_ts_ports_1951____19c1882aaf.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l9552_3f7940f449_0.get()
                        _roots.operands[-1].append(value_11)
                        if value_11.tag != 6:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _roots.operands[-1].append(value_12)
                        value_13 = state.global_t2p_rt_port_objects_ts_noPorts_2012____608c1f5d63.get()
                        _roots.operands[-1].append(value_13)
                        if not isinstance(value_10, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_10.check(state._heap, value_12, 1, "t2p: invalid weak-table handle")
                        value_14 = _roots.keep(value_10.entries.get(id(value_12)))
                        if value_14 is None:
                            value_15 = value_13
                        else:
                            value_15 = value_14[1]
                        value_16 = _roots.keep(value_15)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_17)
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_17)
                _roots.operands[-1].append(value_18)
            try:
                value_19 = state.global_t2p_rt_port_objects_ts_noPorts_2012____608c1f5d63.get()
                _roots.operands[0].append(value_19)
                return value_19
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_setHandler_6885___b704474a64 = False
def fn_t2p_rt_port_objects_ts_setHandler_6885___b704474a64(state, local_t2p_l9605_54236a7fdb_0, local_t2p_l9606_a66965ca24_1, local_t2p_l9607_397345a6f1_2):
    "Generated function: fn_t2p_rt_port_objects_ts_setHandler_6885___b704474a64"
    global _linked_fn_t2p_rt_port_objects_ts_setHandler_6885___b704474a64, unit_232313f05355, unit_425c72173048, unit_486070e8a68f, unit_8bbb157562b1, unit_98e4eb1ed938, unit_a0fc78906119, unit_a298ed1acb5f, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5b759cbee62, unit_c5fed1039dd5, unit_cd8d29bd7b3f, unit_d967e2834616, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_port_objects_ts_setHandler_6885___b704474a64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_1 as unit_425c72173048
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_a as unit_98e4eb1ed938
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_c as unit_a0fc78906119
        from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_f as unit_cd8d29bd7b3f
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_port_objects_ts_setHandler_6885___b704474a64 = True
    with state._heap.frame(state, (local_t2p_l9605_54236a7fdb_0, local_t2p_l9606_a66965ca24_1, local_t2p_l9607_397345a6f1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9605_54236a7fdb_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_425c72173048.fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854(state, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l9608_bc1ec22ebd_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l9608_bc1ec22ebd_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9606_a66965ca24_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_jsNodeHandlerWrapp_ef7d50bc71(state, value_10, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l9609_aaec7a472a_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l9609_aaec7a472a_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 != 0
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l9609_aaec7a472a_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("handler")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_23)
                        if value_24:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_25 = local_t2p_l9605_54236a7fdb_0.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                    _roots.operands[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _roots.operands[-1].append(value_27)
                                    value_28 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsEventTargetStat_e2e1d0944f(state, value_27)
                                    _roots.operands[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _roots.operands[-1].append(value_29)
                                    value_30 = local_t2p_l9606_a66965ca24_1.get()
                                    value_31 = _Cell(value_30)
                                    _roots.operands[-1].append(value_31)
                                    value_32 = _Cell(False)
                                    _roots.operands[-1].append(value_32)
                                    value_33 = unit_cd8d29bd7b3f.fn_t2p_rt_node_events_ts_jsNodeAdjustHandle_4704b9f0e5(state, value_29, value_31, value_32)
                                    local_t2p_l9610_d38d0c3ff0_33 = value_33
                                with _roots.heap.statement_context:
                                    value_35 = local_t2p_l9605_54236a7fdb_0.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _Cell("target_remove")
                                    _roots.operands[-1].append(value_38)
                                    value_39 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_37, value_38)
                                    _roots.operands[-1].append(value_39)
                                    local_t2p_l9611_bb662f658c_39 = _roots.bind(_Cell(value_39))
                                with _roots.heap.statement_context:
                                    value_41 = local_t2p_l9609_aaec7a472a_13.get()
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                    _roots.operands[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _roots.operands[-1].append(value_43)
                                    value_44 = _Cell("handler")
                                    _roots.operands[-1].append(value_44)
                                    value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_43, value_44)
                                    _roots.operands[-1].append(value_45)
                                    local_t2p_l9612_c6e149142f_45 = _roots.bind(_Cell(value_45))
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l9611_bb662f658c_39.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = local_t2p_l9605_54236a7fdb_0.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _roots.operands[-1].append(value_52)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_53 = local_t2p_l9610_d38d0c3ff0_33
                                            value_54 = _Cell(value_53)
                                            _roots.operands[-1].append(value_54)
                                            value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_54)
                                            _roots.operands[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _roots.operands[-1].append(value_56)
                                            value_57 = local_t2p_l9606_a66965ca24_1.get()
                                            value_58 = _Cell(value_57)
                                            _roots.operands[-1].append(value_58)
                                            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_58)
                                            _roots.operands[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _roots.operands[-1].append(value_60)
                                            value_61 = local_t2p_l9612_c6e149142f_45.get()
                                            _roots.operands[-1].append(value_61)
                                            value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                            _roots.operands[-1].append(value_62)
                                            value_63 = _Cell(value_62)
                                            _roots.operands[-1].append(value_63)
                                            value_64 = _Cell(False)
                                            _roots.operands[-1].append(value_64)
                                            value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_64)
                                            _roots.operands[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _roots.operands[-1].append(value_66)
                                            value_67 = _roots.keep(_Vector([value_56, value_60, value_63, value_66], 4))
                                            local_t2p_l9613_0199ed4b1b_67 = _roots.bind(_Cell(value_67))
                                        value_69 = _roots.keep(local_t2p_l9613_0199ed4b1b_67)
                                        value_70 = _roots.keep(value_69)
                                    value_71 = _Cell(value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell("this[kRemoveListener] is not a function")
                                    _roots.operands[-1].append(value_72)
                                    value_73 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe(state, value_49, value_52, value_71, value_72)
                                    _roots.operands[-1].append(value_73)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_74 = local_t2p_l9609_aaec7a472a_13.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell("handler")
                        _roots.operands[-1].append(value_77)
                        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        value_80 = local_t2p_l9607_397345a6f1_2.get()
                        _roots.operands[-1].append(value_80)
                        value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(True)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_76, value_79, value_82, value_83)
                    with _roots.heap.statement_context:
                        value_85 = local_t2p_l9609_aaec7a472a_13.get()
                        _roots.operands[-1].append(value_85)
                        value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell("handler")
                        _roots.operands[-1].append(value_88)
                        value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_87, value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_90)
                        if value_91:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_92 = local_t2p_l9605_54236a7fdb_0.get()
                                    _roots.operands[-1].append(value_92)
                                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                    _roots.operands[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _roots.operands[-1].append(value_94)
                                    value_95 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_jsEventTargetStat_e2e1d0944f(state, value_94)
                                    _roots.operands[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _roots.operands[-1].append(value_96)
                                    value_97 = local_t2p_l9606_a66965ca24_1.get()
                                    value_98 = _Cell(value_97)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _Cell(True)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = unit_cd8d29bd7b3f.fn_t2p_rt_node_events_ts_jsNodeAdjustHandle_4704b9f0e5(state, value_96, value_98, value_99)
                                    local_t2p_l9614_753bbb1d1f_100 = value_100
                                with _roots.heap.statement_context:
                                    value_102 = local_t2p_l9605_54236a7fdb_0.get()
                                    _roots.operands[-1].append(value_102)
                                    value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _Cell("target_new")
                                    _roots.operands[-1].append(value_105)
                                    value_106 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_104, value_105)
                                    _roots.operands[-1].append(value_106)
                                    local_t2p_l9615_ffe7761819_106 = _roots.bind(_Cell(value_106))
                                with _roots.heap.statement_context:
                                    value_108 = local_t2p_l9615_ffe7761819_106.get()
                                    _roots.operands[-1].append(value_108)
                                    value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                    _roots.operands[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _roots.operands[-1].append(value_110)
                                    value_111 = local_t2p_l9605_54236a7fdb_0.get()
                                    _roots.operands[-1].append(value_111)
                                    value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                    _roots.operands[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _roots.operands[-1].append(value_113)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_114 = []
                                            value_115 = local_t2p_l9614_753bbb1d1f_100
                                            value_116 = _Cell(value_115)
                                            _roots.operands[-1].append(value_116)
                                            value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_116)
                                            _roots.operands[-1].append(value_117)
                                            value_118 = _Cell(value_117)
                                            _roots.operands[-1].append(value_118)
                                            value_114.append(value_118)
                                            value_119 = local_t2p_l9606_a66965ca24_1.get()
                                            value_120 = _Cell(value_119)
                                            _roots.operands[-1].append(value_120)
                                            value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_120)
                                            _roots.operands[-1].append(value_121)
                                            value_122 = _Cell(value_121)
                                            _roots.operands[-1].append(value_122)
                                            value_114.append(value_122)
                                            value_123 = local_t2p_l9607_397345a6f1_2.get()
                                            _roots.operands[-1].append(value_123)
                                            value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                                            _roots.operands[-1].append(value_124)
                                            value_125 = _Cell(value_124)
                                            _roots.operands[-1].append(value_125)
                                            value_114.append(value_125)
                                            for value_126 in (
                                                (False,),
                                                (False,),
                                                (False,),
                                                (False,),
                                            ):
                                                value_127 = _Cell(value_126[0])
                                                _roots.operands[-1].append(value_127)
                                                value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_127)
                                                _roots.operands[-1].append(value_128)
                                                value_129 = _Cell(value_128)
                                                _roots.operands[-1].append(value_129)
                                                value_114.append(value_129)
                                            value_130 = _roots.keep(_Vector(value_114, 7))
                                            local_t2p_l9616_09dcd09e8b_130 = _roots.bind(_Cell(value_130))
                                        value_132 = _roots.keep(local_t2p_l9616_09dcd09e8b_130)
                                        value_133 = _roots.keep(value_132)
                                    value_134 = _Cell(value_133)
                                    _roots.operands[-1].append(value_134)
                                    value_135 = _Cell("this[kNewListener] is not a function")
                                    _roots.operands[-1].append(value_135)
                                    value_136 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe(state, value_110, value_113, value_134, value_135)
                                    _roots.operands[-1].append(value_136)
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_137 = local_t2p_l9607_397345a6f1_2.get()
                        _roots.operands[-1].append(value_137)
                        value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                        _roots.operands[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _roots.operands[-1].append(value_139)
                        value_140 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_wrapper_6381____8c818176c7(state, value_139)
                        _roots.operands[-1].append(value_140)
                        local_t2p_l9609_aaec7a472a_13.value = _storage._store_37f69ecb266d05(local_t2p_l9609_aaec7a472a_13.value, value_140)
                    with _roots.heap.statement_context:
                        value_141 = local_t2p_l9605_54236a7fdb_0.get()
                        _roots.operands[-1].append(value_141)
                        value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                        _roots.operands[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _roots.operands[-1].append(value_143)
                        value_144 = _Cell("addEventListener")
                        _roots.operands[-1].append(value_144)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_145 = local_t2p_l9606_a66965ca24_1.get()
                                value_146 = _Cell(value_145)
                                _roots.operands[-1].append(value_146)
                                value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_146)
                                _roots.operands[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                value_149 = local_t2p_l9609_aaec7a472a_13.get()
                                _roots.operands[-1].append(value_149)
                                value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                                _roots.operands[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
                                value_152 = _roots.keep(_Vector([value_148, value_151], 2))
                                local_t2p_l9617_f809325e2a_152 = _roots.bind(_Cell(value_152))
                            value_154 = _roots.keep(local_t2p_l9617_f809325e2a_152)
                            value_155 = _roots.keep(value_154)
                        value_156 = _Cell(value_155)
                        _roots.operands[-1].append(value_156)
                        value_157 = _Cell("this")
                        _roots.operands[-1].append(value_157)
                        value_158 = unit_d967e2834616.fn_t2p_rt_port_objects_ts_invoke_3214____10b04681a6(state, value_143, value_144, value_156, value_157)
                        _roots.operands[-1].append(value_158)
            with _roots.heap.statement_context:
                value_159 = local_t2p_l9605_54236a7fdb_0.get()
                _roots.operands[-1].append(value_159)
                value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                _roots.operands[-1].append(value_160)
                value_161 = _Cell(value_160)
                _roots.operands[-1].append(value_161)
                value_162 = unit_425c72173048.fn_t2p_rt_port_objects_ts_handlerState_5728_cd58aed854(state, value_161)
                _roots.operands[-1].append(value_162)
            with _roots.heap.statement_context:
                value_163 = local_t2p_l9608_bc1ec22ebd_7.get()
                _roots.operands[-1].append(value_163)
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                value_165 = local_t2p_l9606_a66965ca24_1.get()
                value_166 = _Cell(value_165)
                _roots.operands[-1].append(value_166)
                value_167 = local_t2p_l9609_aaec7a472a_13.get()
                _roots.operands[-1].append(value_167)
                value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(value_168)
                _roots.operands[-1].append(value_169)
                value_170 = unit_98e4eb1ed938.fn_t2p_rt_node_events_ts_jsNodeStoreHandler_51a426a7cc(state, value_164, value_166, value_169)
            with _roots.heap.statement_context:
                value_171 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_171)
                _roots.operands[0].append(value_171)
                return value_171
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_allocate_11048____9a6308da13 = False
def fn_t2p_rt_port_objects_ts_allocate_11048____9a6308da13(state, local_t2p_l9640_04cbc1d247_0):
    "Generated function: fn_t2p_rt_port_objects_ts_allocate_11048____9a6308da13"
    global _linked_fn_t2p_rt_port_objects_ts_allocate_11048____9a6308da13, unit_185e9c8d77cf, unit_232313f05355, unit_486070e8a68f, unit_72718de1863b, unit_73e301235121, unit_a812dd484344, unit_d79bc5f7d0bd, unit_d967e2834616, unit_ecda88bc8b37, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_port_objects_ts_allocate_11048____9a6308da13:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_a as unit_185e9c8d77cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        from pcc_node_runtime.runtime.units.runtime_source import message_port_b893b736e7 as unit_72718de1863b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import port_objects_7185edf7a0 as unit_a812dd484344
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_9 as unit_d967e2834616
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_7 as unit_ecda88bc8b37
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_port_objects_ts_allocate_11048____9a6308da13 = True
    with state._heap.frame(state, (local_t2p_l9640_04cbc1d247_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(13, [])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l9641_86c12bef86_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l9641_86c12bef86_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 != 6
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = _Cell("t2p: missing MessagePort object")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                        _roots.operands[-1].append(value_16)
                        raise _Return(value_16)
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = state.global_t2p_rt_port_objects_ts_ports_1951____19c1882aaf.get()
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l9641_86c12bef86_10.get()
                _roots.operands[-1].append(value_18)
                if value_18.tag != 6:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _roots.operands[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = local_t2p_l9640_04cbc1d247_0.get()
                        value_21 = _Cell(value_20)
                        value_22 = _Vector([value_21], 1)
                        local_t2p_l9642_db9d99bce9_22 = _roots.bind(_Cell(value_22))
                    finally:
                        _roots.heap.poll()
                    value_24 = _roots.keep(local_t2p_l9642_db9d99bce9_22)
                    value_25 = _roots.keep(value_24)
                if not isinstance(value_17, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
                value_17.set_entry(value_19, value_25)
            try:
                value_26 = state.global_t2p_rt_port_objects_ts_outstanding_2550__9a43631abb.get()
                value_27 = value_26 + 1.0
                state.global_t2p_rt_port_objects_ts_outstanding_2550__9a43631abb.value = value_27
            finally:
                _roots.heap.poll()
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l9640_04cbc1d247_0.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_29 = value_33
                except PortableFault as value_34:
                    value_28 = value_34
                    value_29 = None
                value_35 = local_t2p_l9641_86c12bef86_10.get()
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                if value_28 is not None:
                    raise value_28
                value_29._cell(6).value = _storage._store_37f69ecb266d05(value_29._cell(6).value, value_36)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_37 = _roots.keep(None)
                try:
                    value_39 = local_t2p_l9640_04cbc1d247_0.get()
                    _roots.operands[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _roots.operands[-1].append(value_40)
                    value_38 = value_40
                except PortableFault as value_41:
                    value_37 = value_41
                    value_38 = None
                def value_42():
                    def invoke():
                        return unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b(state)
                    def clone():
                        return value_42()
                    return _Function(unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b, invoke, clone, state._function_code(unit_d967e2834616.fn_t2p_rt_port_objects_ts_t2p_static_fn_113_43cd1c7d2b), (state, ))
                value_43 = _roots.keep(value_42())
                if value_37 is not None:
                    raise value_37
                value_38._cell(11).value = value_43
            with _roots.heap.statement_context:
                value_44 = _roots.keep(None)
                try:
                    value_46 = local_t2p_l9640_04cbc1d247_0.get()
                    _roots.operands[-1].append(value_46)
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _roots.operands[-1].append(value_47)
                    value_45 = value_47
                except PortableFault as value_48:
                    value_44 = value_48
                    value_45 = None
                value_49 = local_t2p_l9641_86c12bef86_10.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                def value_52(capture0):
                    def invoke(argument1):
                        return unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2(state, capture0, _Cell(argument1))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _storage._copy_37f69ecb266d05(value_53, True)
                        value_55 = _Cell(value_54)
                        return value_52(value_55)
                    return _Function(unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2, invoke, clone, state._function_code(unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_113_8dd090cbd2), (state, capture0,))
                value_56 = _roots.keep(value_52(value_51))
                if value_44 is not None:
                    raise value_44
                value_45._cell(8).value = value_56
            with _roots.heap.statement_context:
                value_57 = _roots.keep(None)
                try:
                    value_59 = local_t2p_l9640_04cbc1d247_0.get()
                    _roots.operands[-1].append(value_59)
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    _roots.operands[-1].append(value_60)
                    value_58 = value_60
                except PortableFault as value_61:
                    value_57 = value_61
                    value_58 = None
                value_62 = local_t2p_l9641_86c12bef86_10.get()
                _roots.operands[-1].append(value_62)
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                def value_65(capture0):
                    def invoke(argument1):
                        return unit_185e9c8d77cf.fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6(state, capture0, _Cell(argument1))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _storage._copy_37f69ecb266d05(value_66, True)
                        value_68 = _Cell(value_67)
                        return value_65(value_68)
                    return _Function(unit_185e9c8d77cf.fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6, invoke, clone, state._function_code(unit_185e9c8d77cf.fn_t2p_rt_port_objects_ts_t2p_static_fn_114_85073d2bc6), (state, capture0,))
                value_69 = _roots.keep(value_65(value_64))
                if value_57 is not None:
                    raise value_57
                value_58._cell(9).value = value_69
            with _roots.heap.statement_context:
                value_70 = _roots.keep(None)
                try:
                    value_72 = local_t2p_l9640_04cbc1d247_0.get()
                    _roots.operands[-1].append(value_72)
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72.get()
                    _roots.operands[-1].append(value_73)
                    value_71 = value_73
                except PortableFault as value_74:
                    value_70 = value_74
                    value_71 = None
                value_75 = local_t2p_l9641_86c12bef86_10.get()
                _roots.operands[-1].append(value_75)
                value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                def value_78(capture0):
                    def invoke():
                        return unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64(state, capture0)
                    def clone():
                        value_79 = capture0.get()
                        value_80 = _storage._copy_37f69ecb266d05(value_79, True)
                        value_81 = _Cell(value_80)
                        return value_78(value_81)
                    return _Function(unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64, invoke, clone, state._function_code(unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_static_fn_115_268b294d64), (state, capture0,))
                value_82 = _roots.keep(value_78(value_77))
                if value_70 is not None:
                    raise value_70
                value_71._cell(10).value = value_82
            with _roots.heap.statement_context:
                value_83 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_85 = local_t2p_l9641_86c12bef86_10.get()
                                _roots.operands[-1].append(value_85)
                                value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                _roots.operands[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _roots.operands[-1].append(value_87)
                                value_88 = _Cell("port_init")
                                _roots.operands[-1].append(value_88)
                                value_89 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_field_2663____139b9c8164(state, value_87, value_88)
                                _roots.operands[-1].append(value_89)
                                local_t2p_l9643_6a5918ef8d_89 = _roots.bind(_Cell(value_89))
                            with _roots.heap.statement_context:
                                value_91 = local_t2p_l9643_6a5918ef8d_89.get()
                                _roots.operands[-1].append(value_91)
                                value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                                _roots.operands[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _roots.operands[-1].append(value_93)
                                value_94 = local_t2p_l9641_86c12bef86_10.get()
                                _roots.operands[-1].append(value_94)
                                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                _roots.operands[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _roots.operands[-1].append(value_96)
                                with _roots.heap.scope_context:
                                    try:
                                        value_97 = _Vector([], 0)
                                        local_t2p_l9644_206fa57414_97 = _roots.bind(_Cell(value_97))
                                    finally:
                                        _roots.heap.poll()
                                    value_99 = _roots.keep(local_t2p_l9644_206fa57414_97)
                                    value_100 = _roots.keep(value_99)
                                value_101 = _Cell(value_100)
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell("MessagePort init hook is not a function")
                                _roots.operands[-1].append(value_102)
                                value_103 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_callSelected_3464_41f5dbddbe(state, value_93, value_96, value_101, value_102)
                                _roots.operands[-1].append(value_103)
                    except _Thrown as value_84:
                        if value_84.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l9645_aba464ef52_103 = _roots.bind(_Cell(value_84.value))
                                with _roots.heap.statement_context:
                                    value_105 = local_t2p_l9640_04cbc1d247_0.get()
                                    _roots.operands[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _roots.operands[-1].append(value_106)
                                    value_107 = unit_72718de1863b.fn_t2p_rt_message_port_ts_jsPortClose_6611__f8d3072424(state, value_106)
                                with _roots.heap.statement_context:
                                    value_108 = local_t2p_l9645_aba464ef52_103.get()
                                    _roots.operands[-1].append(value_108)
                                    value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                    _roots.operands[-1].append(value_109)
                                    raise _Thrown("_exception_37f69ecb266d05", value_109, True)
                        else:
                            raise
                except BaseException as value_84:
                    value_83 = value_84
                if not isinstance(value_83, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_83):
                            pass
                    except BaseException as value_84:
                        value_83 = value_84
                if value_83 is not None:
                    raise value_83
            with _roots.heap.statement_context:
                value_110 = local_t2p_l9641_86c12bef86_10.get()
                _roots.operands[-1].append(value_110)
                value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                _roots.operands[-1].append(value_111)
                raise _Return(value_111)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9 = False
def fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9(state, local_t2p_l9705_f6e4c01756_0, local_t2p_l9706_79d154d85b_1):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9, unit_a3f5c78ce292, unit_f644a50f4ecd
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_d as unit_f644a50f4ecd
        _linked_fn_t2p_rt_port_objects_ts_t2p_static_fn_140_dd08ddc9a9 = True
    with state._heap.frame(state, (local_t2p_l9705_f6e4c01756_0, local_t2p_l9706_79d154d85b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9705_f6e4c01756_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("close")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l9707_6cffbf627f_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l9707_6cffbf627f_9)
                    value_12 = _roots.keep(value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_f644a50f4ecd.fn_t2p_rt_event_values_ts_jsEventInitialize_853819965b(state, value_5, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_channelPrototype__320ffafcdc = False
def fn_t2p_rt_port_objects_ts_channelPrototype__320ffafcdc(state):
    "Generated function: fn_t2p_rt_port_objects_ts_channelPrototype__320ffafcdc"
    global _linked_fn_t2p_rt_port_objects_ts_channelPrototype__320ffafcdc, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_port_objects_ts_channelPrototype__320ffafcdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_port_objects_ts_channelPrototype__320ffafcdc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_port_objects_ts_closeConstructor__aabaa22e6a = False
def fn_t2p_rt_port_objects_ts_closeConstructor__aabaa22e6a(state):
    "Generated function: fn_t2p_rt_port_objects_ts_closeConstructor__aabaa22e6a"
    global _linked_fn_t2p_rt_port_objects_ts_closeConstructor__aabaa22e6a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_port_objects_ts_closeConstructor__aabaa22e6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_port_objects_ts_closeConstructor__aabaa22e6a = True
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

_linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_aff8b93aa6 = False
def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_aff8b93aa6(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_aff8b93aa6"
    global _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_aff8b93aa6, unit_486070e8a68f
    if not _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_aff8b93aa6:
        from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
        _linked_fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_aff8b93aa6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_originalCreateEve_1c5f5b8d1f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f4d3f00b34(state):
    "Generated function: fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f4d3f00b34"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_port_objects_ts_closeConstructor__aabaa22e6a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
