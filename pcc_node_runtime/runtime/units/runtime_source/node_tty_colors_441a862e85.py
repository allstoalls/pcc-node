# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_tty_colors_ts_ColorState_558_2704e113c4(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356637343734373935663633366636633666373237333566373437335f73343336663663366637323533373436313734363535663335333533383333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_process_19ed40bf62(self):
        return self._cell(0)

    @property
    def _slot_os_840a8dcfea(self):
        return self._cell(1)

    @property
    def _slot_warned_da0e6487d4(self):
        return self._cell(2)

    @property
    def _slot_release_a4d451ec23(self):
        return self._cell(3)

    @property
    def _slot_terminals_eaeb27dedf(self):
        return self._cell(4)

_linked_fn_t2p_rt_node_tty_colors_ts_ordinary_5711__3e3529df60 = False
def fn_t2p_rt_node_tty_colors_ts_ordinary_5711__3e3529df60(state, local_t2p_l15377_c2d877dec1_0, local_t2p_l15378_4764cbce28_1, local_t2p_l15379_913dfc5da5_2):
    "Generated function: fn_t2p_rt_node_tty_colors_ts_ordinary_5711__3e3529df60"
    global _linked_fn_t2p_rt_node_tty_colors_ts_ordinary_5711__3e3529df60, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_tty_colors_ts_ordinary_5711__3e3529df60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_tty_colors_ts_ordinary_5711__3e3529df60 = True
    with state._heap.frame(state, (local_t2p_l15377_c2d877dec1_0, local_t2p_l15378_4764cbce28_1, local_t2p_l15379_913dfc5da5_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15377_c2d877dec1_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l15378_4764cbce28_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l15379_913dfc5da5_2.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15379_913dfc5da5_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l15377_c2d877dec1_0.get()
                value_13 = value_12 == "getColorDepth"
                if value_13:
                    value_15 = state.global_t2p_rt_node_tty_colors_ts_getColorDepthS_f0dc0883a0.get()
                    value_14 = value_15
                else:
                    value_16 = state.global_t2p_rt_node_tty_colors_ts_hasColorsSourc_d679b7d81e.get()
                    value_14 = value_16
                value_17 = _Cell(value_14)
                _roots.operands[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_5, value_7, value_9, value_11, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l15380_c68cfda43b_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_20)
                local_t2p_l15381_dc9c17b269_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l15380_c68cfda43b_18.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 != 6
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l15381_dc9c17b269_20.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                    value_28 = value_27 != 6
                    value_25 = value_28
                if value_25:
                    with _roots.heap.statement_context:
                        value_29 = _Cell("t2p: missing Node color function")
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
                        _roots.operands[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
                else:
                    pass
            with _roots.heap.statement_context:
                value_31 = local_t2p_l15380_c68cfda43b_18.get()
                _roots.operands[-1].append(value_31)
                if value_31.tag != 6:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("prototype")
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l15381_dc9c17b269_20.get()
                _roots.operands[-1].append(value_35)
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(True)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(False)
                _roots.operands[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_33, value_34, value_37, value_38, value_39, value_40)
            with _roots.heap.statement_context:
                value_42 = local_t2p_l15381_dc9c17b269_20.get()
                _roots.operands[-1].append(value_42)
                if value_42.tag != 6:
                    raise PortableFault(1, None)
                value_43 = value_42._read(0)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("constructor")
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l15380_c68cfda43b_18.get()
                _roots.operands[-1].append(value_46)
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(True)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(True)
                _roots.operands[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_44, value_45, value_48, value_49, value_50, value_51)
            try:
                value_53 = local_t2p_l15380_c68cfda43b_18.get()
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, local_t2p_l15382_bfe3ea9f5e_0, local_t2p_l15383_eb87a5dc71_1) -> bool:
    "Generated function: fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l15382_bfe3ea9f5e_0.get()
            value_4 = _storage._read_tag_37f69ecb266d05(value_3, None)
            value_5 = value_4 == 4
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l15382_bfe3ea9f5e_0.get()
                if value_7.tag != 4:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                value_9 = local_t2p_l15383_eb87a5dc71_1.get()
                value_10 = value_8 == value_9
                value_6 = value_10
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l15382_bfe3ea9f5e_0, local_t2p_l15383_eb87a5dc71_1, _leaf_result))

_linked_fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b = False
def fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b(state, local_t2p_l15384_83ca1faf28_0, local_t2p_l15385_f5bc59d5a6_1) -> bool:
    "Generated function: fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b"
    global _linked_fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b, unit_4fb770ef35bb, unit_881de94e997a, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b = True
    with state._heap.frame(state, (local_t2p_l15384_83ca1faf28_0, local_t2p_l15385_f5bc59d5a6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15384_83ca1faf28_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("")
                _roots.operands[-1].append(value_5)
                value_6 = unit_881de94e997a.fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l15386_38ef7a628a_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l15386_38ef7a628a_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l15385_f5bc59d5a6_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_13)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469(state, value_10, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = value_16.tag
                value_18 = value_17 != 1
                return value_18
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d = False
def fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d(state, local_t2p_l15387_c827ac3db6_0, local_t2p_l15388_3bb548e1d1_1) -> None:
    "Generated function: fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d"
    global _linked_fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d, unit_8bbb157562b1, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d = True
    with state._heap.frame(state, (local_t2p_l15387_c827ac3db6_0, local_t2p_l15388_3bb548e1d1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15387_c827ac3db6_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                local_t2p_l15389_3db6cb78dd_5 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15388_3bb548e1d1_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("NODE_DISABLE_COLORS")
                _roots.operands[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 != 0
                if value_13:
                    try:
                        local_t2p_l15389_3db6cb78dd_5 = "NODE_DISABLE_COLORS"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l15388_3bb548e1d1_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("NO_COLOR")
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = value_18.tag
                value_20 = value_19 != 0
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l15389_3db6cb78dd_5
                        value_22 = value_21 != ""
                        if value_22:
                            try:
                                value_23 = local_t2p_l15389_3db6cb78dd_5
                                value_24 = value_23 + "' and '"
                                local_t2p_l15389_3db6cb78dd_5 = value_24
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    try:
                        value_25 = local_t2p_l15389_3db6cb78dd_5
                        value_26 = value_25 + "NO_COLOR"
                        local_t2p_l15389_3db6cb78dd_5 = value_26
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l15389_3db6cb78dd_5
                value_28 = value_27 != ""
                if value_28:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_29 = local_t2p_l15387_c827ac3db6_0.get()
                            _roots.operands[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                            _roots.operands[-1].append(value_31)
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.invoke()
                            _roots.operands[-1].append(value_32)
                            local_t2p_l15390_988456a71c_32 = _roots.bind(_Cell(value_32))
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l15390_988456a71c_32.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell("emitWarning")
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_36, value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = local_t2p_l15390_988456a71c_32.get()
                            _roots.operands[-1].append(value_40)
                            value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("emitWarning")
                            _roots.operands[-1].append(value_43)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l15389_3db6cb78dd_5
                                    value_45 = "The '" + value_44
                                    value_46 = value_45 + "' env is ignored due to the 'FORCE_COLOR' env being set."
                                    value_47 = _Cell(value_46)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell("Warning")
                                    _roots.operands[-1].append(value_50)
                                    value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _roots.keep(_Vector([value_49, value_52], 2))
                                    local_t2p_l15391_b4892895ee_53 = _roots.bind(_Cell(value_53))
                                value_55 = _roots.keep(local_t2p_l15391_b4892895ee_53)
                                value_56 = _roots.keep(value_55)
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_39, value_42, value_43, value_57)
                            _roots.operands[-1].append(value_58)
                        try:
                            value_59 = None
                            try:
                                value_61 = local_t2p_l15387_c827ac3db6_0.get()
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                value_60 = value_62
                            except PortableFault as value_63:
                                value_59 = value_63
                                value_60 = None
                            if value_59 is not None:
                                raise value_59
                            value_60._cell(2).value = True
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_colors_ts_depth_7251____91485554c4 = False
def fn_t2p_rt_node_tty_colors_ts_depth_7251____91485554c4(state, local_t2p_l15392_3ce430487c_0, local_t2p_l15393_c03c7c2ceb_1):
    "Generated function: fn_t2p_rt_node_tty_colors_ts_depth_7251____91485554c4"
    global _linked_fn_t2p_rt_node_tty_colors_ts_depth_7251____91485554c4, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_tty_colors_ts_depth_7251____91485554c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_tty_colors_ts_depth_7251____91485554c4 = True
    with state._heap.frame(state, (local_t2p_l15392_3ce430487c_0, local_t2p_l15393_c03c7c2ceb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l15393_c03c7c2ceb_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    value_7 = local_t2p_l15392_3ce430487c_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.invoke()
                    _roots.operands[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell("env")
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                    _roots.operands[-1].append(value_13)
                    value_6 = value_13
                else:
                    value_14 = local_t2p_l15393_c03c7c2ceb_1.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_6 = value_15
                local_t2p_l15394_d9b486ca2e_15 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("FORCE_COLOR")
                _roots.operands[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = value_21.tag
                value_23 = value_22 != 0
                if value_23:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_24 = local_t2p_l15394_d9b486ca2e_15.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell("FORCE_COLOR")
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_26, value_27)
                            _roots.operands[-1].append(value_28)
                            local_t2p_l15395_eef6f64842_28 = _roots.bind(_Cell(value_28))
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l15395_eef6f64842_28.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("")
                            _roots.operands[-1].append(value_33)
                            value_34 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_32, value_33)
                            value_35 = value_34
                            if not value_34:
                                value_36 = local_t2p_l15395_eef6f64842_28.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell("1")
                                _roots.operands[-1].append(value_39)
                                value_40 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_38, value_39)
                                value_35 = value_40
                            value_41 = value_35
                            if not value_35:
                                value_42 = local_t2p_l15395_eef6f64842_28.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell("true")
                                _roots.operands[-1].append(value_45)
                                value_46 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_44, value_45)
                                value_41 = value_46
                            if value_41:
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l15392_3ce430487c_0.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = local_t2p_l15394_d9b486ca2e_15.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d(state, value_48, value_51)
                                with _roots.heap.statement_context:
                                    value_53 = _Cell(4.0)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_53)
                                    _roots.operands[-1].append(value_54)
                                    _roots.operands[0].append(value_54)
                                    return value_54
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_55 = local_t2p_l15395_eef6f64842_28.get()
                            _roots.operands[-1].append(value_55)
                            value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                            _roots.operands[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = _Cell("2")
                            _roots.operands[-1].append(value_58)
                            value_59 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_57, value_58)
                            if value_59:
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l15392_3ce430487c_0.get()
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = local_t2p_l15394_d9b486ca2e_15.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d(state, value_61, value_64)
                                with _roots.heap.statement_context:
                                    value_66 = _Cell(8.0)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_66)
                                    _roots.operands[-1].append(value_67)
                                    _roots.operands[0].append(value_67)
                                    return value_67
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_68 = local_t2p_l15395_eef6f64842_28.get()
                            _roots.operands[-1].append(value_68)
                            value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                            _roots.operands[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell("3")
                            _roots.operands[-1].append(value_71)
                            value_72 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_70, value_71)
                            if value_72:
                                with _roots.heap.statement_context:
                                    value_73 = local_t2p_l15392_3ce430487c_0.get()
                                    _roots.operands[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = local_t2p_l15394_d9b486ca2e_15.get()
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _roots.operands[-1].append(value_77)
                                    value_78 = fn_t2p_rt_node_tty_colors_ts_warnOnDeactiva_89e96ed48d(state, value_74, value_77)
                                with _roots.heap.statement_context:
                                    value_79 = _Cell(24.0)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_79)
                                    _roots.operands[-1].append(value_80)
                                    _roots.operands[0].append(value_80)
                                    return value_80
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_81 = _Cell(1.0)
                            _roots.operands[-1].append(value_81)
                            value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_81)
                            _roots.operands[-1].append(value_82)
                            _roots.operands[0].append(value_82)
                            return value_82
                else:
                    pass
            with _roots.heap.statement_context:
                value_83 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_83)
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = _Cell("NODE_DISABLE_COLORS")
                _roots.operands[-1].append(value_86)
                value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_85, value_86)
                _roots.operands[-1].append(value_87)
                value_88 = value_87.tag
                value_89 = value_88 != 0
                value_90 = value_89
                if not value_89:
                    value_91 = local_t2p_l15394_d9b486ca2e_15.get()
                    _roots.operands[-1].append(value_91)
                    value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                    _roots.operands[-1].append(value_92)
                    value_93 = _Cell(value_92)
                    _roots.operands[-1].append(value_93)
                    value_94 = _Cell("NO_COLOR")
                    _roots.operands[-1].append(value_94)
                    value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_93, value_94)
                    _roots.operands[-1].append(value_95)
                    value_96 = value_95.tag
                    value_97 = value_96 != 0
                    value_90 = value_97
                value_98 = value_90
                if not value_90:
                    value_99 = local_t2p_l15394_d9b486ca2e_15.get()
                    _roots.operands[-1].append(value_99)
                    value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                    _roots.operands[-1].append(value_100)
                    value_101 = _Cell(value_100)
                    _roots.operands[-1].append(value_101)
                    value_102 = _Cell("TERM")
                    _roots.operands[-1].append(value_102)
                    value_103 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_101, value_102)
                    _roots.operands[-1].append(value_103)
                    value_104 = _Cell(value_103)
                    _roots.operands[-1].append(value_104)
                    value_105 = _Cell("dumb")
                    _roots.operands[-1].append(value_105)
                    value_106 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_104, value_105)
                    value_98 = value_106
                if value_98:
                    with _roots.heap.statement_context:
                        value_107 = _Cell(1.0)
                        _roots.operands[-1].append(value_107)
                        value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_107)
                        _roots.operands[-1].append(value_108)
                        _roots.operands[0].append(value_108)
                        return value_108
                else:
                    pass
            with _roots.heap.statement_context:
                value_109 = local_t2p_l15392_3ce430487c_0.get()
                _roots.operands[-1].append(value_109)
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _roots.operands[-1].append(value_110)
                value_111 = (value_110._fields[0].get() if value_110._addressed & (1 << 0) else value_110._fields[0])
                _roots.operands[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.invoke()
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = _Cell("platform")
                _roots.operands[-1].append(value_114)
                value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_113, value_114)
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell("win32")
                _roots.operands[-1].append(value_117)
                value_118 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_116, value_117)
                if value_118:
                    with _roots.heap.statement_context:
                        value_119 = local_t2p_l15392_3ce430487c_0.get()
                        _roots.operands[-1].append(value_119)
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119.get()
                        _roots.operands[-1].append(value_120)
                        value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                        _roots.operands[-1].append(value_121)
                        value_122 = _storage._read_tag_37f69ecb266d05(value_121, _roots.operands[-1])
                        value_123 = value_122 == 0
                        if value_123:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_124 = local_t2p_l15392_3ce430487c_0.get()
                                    _roots.operands[-1].append(value_124)
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    _roots.operands[-1].append(value_125)
                                    value_126 = (value_125._fields[1].get() if value_125._addressed & (1 << 1) else value_125._fields[1])
                                    _roots.operands[-1].append(value_126)
                                    if value_126 is None:
                                        raise PortableFault(1, None)
                                    value_127 = value_126.invoke()
                                    _roots.operands[-1].append(value_127)
                                    local_t2p_l15396_a852095083_127 = _roots.bind(_Cell(value_127))
                                with _roots.heap.statement_context:
                                    value_129 = local_t2p_l15396_a852095083_127.get()
                                    _roots.operands[-1].append(value_129)
                                    value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                                    _roots.operands[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _roots.operands[-1].append(value_131)
                                    value_132 = _Cell("release")
                                    _roots.operands[-1].append(value_132)
                                    value_133 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_131, value_132)
                                    _roots.operands[-1].append(value_133)
                                    local_t2p_l15397_a97e22b88e_133 = _roots.bind(_Cell(value_133))
                                with _roots.heap.statement_context:
                                    value_135 = local_t2p_l15397_a97e22b88e_133.get()
                                    _roots.operands[-1].append(value_135)
                                    value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                    _roots.operands[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _roots.operands[-1].append(value_137)
                                    value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _roots.operands[-1].append(value_139)
                                    value_140 = _Cell("release")
                                    _roots.operands[-1].append(value_140)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_141 = _Vector([], 0)
                                            local_t2p_l15398_fd278d605b_141 = _roots.bind(_Cell(value_141))
                                        finally:
                                            _roots.heap.poll()
                                        value_143 = _roots.keep(local_t2p_l15398_fd278d605b_141)
                                        value_144 = _roots.keep(value_143)
                                    value_145 = _Cell(value_144)
                                    _roots.operands[-1].append(value_145)
                                    value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_137, value_139, value_140, value_145)
                                    _roots.operands[-1].append(value_146)
                                    local_t2p_l15399_5d7eb88e77_146 = _roots.bind(_Cell(value_146))
                                with _roots.heap.statement_context:
                                    value_148 = _roots.keep(None)
                                    try:
                                        value_150 = local_t2p_l15392_3ce430487c_0.get()
                                        _roots.operands[-1].append(value_150)
                                        if value_150 is None:
                                            raise PortableFault(1, None)
                                        value_151 = value_150.get()
                                        _roots.operands[-1].append(value_151)
                                        value_149 = value_151
                                    except PortableFault as value_152:
                                        value_148 = value_152
                                        value_149 = None
                                    value_153 = local_t2p_l15399_5d7eb88e77_146.get()
                                    _roots.operands[-1].append(value_153)
                                    value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                                    _roots.operands[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _roots.operands[-1].append(value_155)
                                    value_156 = _Cell(".")
                                    _roots.operands[-1].append(value_156)
                                    value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_156)
                                    _roots.operands[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _roots.operands[-1].append(value_158)
                                    value_159 = _Cell(3.0)
                                    _roots.operands[-1].append(value_159)
                                    value_160 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_159)
                                    _roots.operands[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _roots.operands[-1].append(value_161)
                                    value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStringSplitBuiltin_1353_63e78e1c50(state, value_155, value_158, value_161)
                                    _roots.operands[-1].append(value_162)
                                    if value_148 is not None:
                                        raise value_148
                                    value_149._cell(3).value = _storage._store_37f69ecb266d05(value_149._cell(3).value, value_162)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_163 = local_t2p_l15392_3ce430487c_0.get()
                        _roots.operands[-1].append(value_163)
                        if value_163 is None:
                            raise PortableFault(1, None)
                        value_164 = value_163.get()
                        _roots.operands[-1].append(value_164)
                        value_165 = (value_164._fields[3].get() if value_164._addressed & (1 << 3) else value_164._fields[3])
                        _roots.operands[-1].append(value_165)
                        value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                        _roots.operands[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _roots.operands[-1].append(value_167)
                        value_168 = _Cell("0")
                        _roots.operands[-1].append(value_168)
                        value_169 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_167, value_168)
                        _roots.operands[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        value_171 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_170)
                        value_172 = value_171 >= 10.0
                        if value_172:
                            with _roots.heap.statement_context:
                                value_173 = local_t2p_l15392_3ce430487c_0.get()
                                _roots.operands[-1].append(value_173)
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                _roots.operands[-1].append(value_174)
                                value_175 = (value_174._fields[3].get() if value_174._addressed & (1 << 3) else value_174._fields[3])
                                _roots.operands[-1].append(value_175)
                                value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                                _roots.operands[-1].append(value_176)
                                value_177 = _Cell(value_176)
                                _roots.operands[-1].append(value_177)
                                value_178 = _Cell("2")
                                _roots.operands[-1].append(value_178)
                                value_179 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_177, value_178)
                                _roots.operands[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _roots.operands[-1].append(value_180)
                                value_181 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_180)
                                local_t2p_l15400_a589b9f908_181 = value_181
                            with _roots.heap.statement_context:
                                value_183 = local_t2p_l15400_a589b9f908_181
                                value_184 = value_183 >= 14931.0
                                if value_184:
                                    with _roots.heap.statement_context:
                                        value_185 = _Cell(24.0)
                                        _roots.operands[-1].append(value_185)
                                        value_186 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_185)
                                        _roots.operands[-1].append(value_186)
                                        _roots.operands[0].append(value_186)
                                        return value_186
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_187 = local_t2p_l15400_a589b9f908_181
                                value_188 = value_187 >= 10586.0
                                if value_188:
                                    with _roots.heap.statement_context:
                                        value_189 = _Cell(8.0)
                                        _roots.operands[-1].append(value_189)
                                        value_190 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_189)
                                        _roots.operands[-1].append(value_190)
                                        _roots.operands[0].append(value_190)
                                        return value_190
                                else:
                                    pass
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_191 = _Cell(4.0)
                        _roots.operands[-1].append(value_191)
                        value_192 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_191)
                        _roots.operands[-1].append(value_192)
                        _roots.operands[0].append(value_192)
                        return value_192
                else:
                    pass
            with _roots.heap.statement_context:
                value_193 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_193)
                value_194 = _storage._copy_37f69ecb266d05(value_193, False)
                _roots.operands[-1].append(value_194)
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                value_196 = _Cell("TMUX")
                _roots.operands[-1].append(value_196)
                value_197 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_195, value_196)
                _roots.operands[-1].append(value_197)
                value_198 = _Cell(value_197)
                _roots.operands[-1].append(value_198)
                value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_198)
                if value_199:
                    with _roots.heap.statement_context:
                        value_200 = _Cell(24.0)
                        _roots.operands[-1].append(value_200)
                        value_201 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_200)
                        _roots.operands[-1].append(value_201)
                        _roots.operands[0].append(value_201)
                        return value_201
                else:
                    pass
            with _roots.heap.statement_context:
                value_202 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_202)
                value_203 = _storage._copy_37f69ecb266d05(value_202, False)
                _roots.operands[-1].append(value_203)
                value_204 = _Cell(value_203)
                _roots.operands[-1].append(value_204)
                value_205 = _Cell("TF_BUILD")
                _roots.operands[-1].append(value_205)
                value_206 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_204, value_205)
                value_207 = value_206
                if value_206:
                    value_208 = local_t2p_l15394_d9b486ca2e_15.get()
                    _roots.operands[-1].append(value_208)
                    value_209 = _storage._copy_37f69ecb266d05(value_208, False)
                    _roots.operands[-1].append(value_209)
                    value_210 = _Cell(value_209)
                    _roots.operands[-1].append(value_210)
                    value_211 = _Cell("AGENT_NAME")
                    _roots.operands[-1].append(value_211)
                    value_212 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_210, value_211)
                    value_207 = value_212
                if value_207:
                    with _roots.heap.statement_context:
                        value_213 = _Cell(4.0)
                        _roots.operands[-1].append(value_213)
                        value_214 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_213)
                        _roots.operands[-1].append(value_214)
                        _roots.operands[0].append(value_214)
                        return value_214
                else:
                    pass
            with _roots.heap.statement_context:
                value_215 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_215)
                value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                _roots.operands[-1].append(value_216)
                value_217 = _Cell(value_216)
                _roots.operands[-1].append(value_217)
                value_218 = _Cell("CI")
                _roots.operands[-1].append(value_218)
                value_219 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_217, value_218)
                if value_219:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_220 = [_Cell(item) for item in ("APPVEYOR", "BUILDKITE", "CIRCLECI", "DRONE", "GITEA_ACTIONS", "GITHUB_ACTIONS", "GITLAB_CI", "TRAVIS",)]
                                    value_221 = _Vector(value_220, 8)
                                    local_t2p_l15401_66b84b54db_221 = _roots.bind(_Cell(value_221))
                                finally:
                                    _roots.heap.poll()
                                value_223 = _roots.keep(local_t2p_l15401_66b84b54db_221)
                                value_224 = _roots.keep(value_223)
                            local_t2p_l15402_6cd5f857a0_224 = _roots.bind(_Cell(value_224))
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_226 = [_Cell(item) for item in (8.0, 8.0, 24.0, 8.0, 24.0, 24.0, 8.0, 8.0,)]
                                    value_227 = _Vector(value_226, 8)
                                    local_t2p_l15403_871f0ebe49_227 = _roots.bind(_Cell(value_227))
                                finally:
                                    _roots.heap.poll()
                                value_229 = _roots.keep(local_t2p_l15403_871f0ebe49_227)
                                value_230 = _roots.keep(value_229)
                            local_t2p_l15404_9c8623fb13_230 = _roots.bind(_Cell(value_230))
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l15405_ea212a3798_231 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_233 = local_t2p_l15405_ea212a3798_231
                                        value_234 = local_t2p_l15402_6cd5f857a0_224.get()
                                        if value_234 is None:
                                            raise PortableFault(1, None)
                                        value_235 = value_234.get()
                                        value_236 = len(value_235.cells)
                                        value_237 = int(value_236) & ((1 << 64) - 1)
                                        value_238 = float(value_237)
                                        value_239 = value_233 < value_238
                                        value_240 = value_239
                                    finally:
                                        _roots.heap.poll()
                                    if not value_240:
                                        break
                                    try:
                                        def value_241():
                                            nonlocal local_t2p_l15405_ea212a3798_231
                                            with _roots.heap.statement_context:
                                                value_242 = local_t2p_l15394_d9b486ca2e_15.get()
                                                _roots.operands[-1].append(value_242)
                                                value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                                                _roots.operands[-1].append(value_243)
                                                value_244 = _Cell(value_243)
                                                _roots.operands[-1].append(value_244)
                                                value_245 = local_t2p_l15402_6cd5f857a0_224.get()
                                                _roots.operands[-1].append(value_245)
                                                if value_245 is None:
                                                    raise PortableFault(1, None)
                                                value_246 = value_245.get()
                                                _roots.operands[-1].append(value_246)
                                                value_247 = local_t2p_l15405_ea212a3798_231
                                                value_248 = _roots.keep(value_247)
                                                if math.isnan(value_248):
                                                    value_248 = 0
                                                elif math.isinf(value_248):
                                                    value_248 = ((1 << 64) - 1) if value_248 > 0 else 0
                                                else:
                                                    value_248 = int(value_248)
                                                value_249 = int(value_248) & ((1 << 64) - 1)
                                                if value_249 < 0 or value_249 >= len(value_246.cells):
                                                    raise PortableFault(1, None)
                                                value_250 = value_246.cells[value_249].get()
                                                value_251 = _Cell(value_250)
                                                _roots.operands[-1].append(value_251)
                                                value_252 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_244, value_251)
                                                if value_252:
                                                    with _roots.heap.statement_context:
                                                        value_253 = local_t2p_l15404_9c8623fb13_230.get()
                                                        _roots.operands[-1].append(value_253)
                                                        if value_253 is None:
                                                            raise PortableFault(1, None)
                                                        value_254 = value_253.get()
                                                        _roots.operands[-1].append(value_254)
                                                        value_255 = local_t2p_l15405_ea212a3798_231
                                                        value_256 = _roots.keep(value_255)
                                                        if math.isnan(value_256):
                                                            value_256 = 0
                                                        elif math.isinf(value_256):
                                                            value_256 = ((1 << 64) - 1) if value_256 > 0 else 0
                                                        else:
                                                            value_256 = int(value_256)
                                                        value_257 = int(value_256) & ((1 << 64) - 1)
                                                        if value_257 < 0 or value_257 >= len(value_254.cells):
                                                            raise PortableFault(1, None)
                                                        value_258 = value_254.cells[value_257].get()
                                                        value_259 = _Cell(value_258)
                                                        _roots.operands[-1].append(value_259)
                                                        value_260 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_259)
                                                        _roots.operands[-1].append(value_260)
                                                        raise _Return(value_260)
                                                else:
                                                    pass
                                        value_241()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_261():
                                            nonlocal local_t2p_l15405_ea212a3798_231
                                            try:
                                                value_262 = local_t2p_l15405_ea212a3798_231
                                                value_263 = value_262 + 1.0
                                                local_t2p_l15405_ea212a3798_231 = value_263
                                            finally:
                                                _roots.heap.poll()
                                        value_261()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_264 = local_t2p_l15394_d9b486ca2e_15.get()
                            _roots.operands[-1].append(value_264)
                            value_265 = _storage._copy_37f69ecb266d05(value_264, False)
                            _roots.operands[-1].append(value_265)
                            value_266 = _Cell(value_265)
                            _roots.operands[-1].append(value_266)
                            value_267 = _Cell("CI_NAME")
                            _roots.operands[-1].append(value_267)
                            value_268 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_266, value_267)
                            _roots.operands[-1].append(value_268)
                            value_269 = _Cell(value_268)
                            _roots.operands[-1].append(value_269)
                            value_270 = _Cell("codeship")
                            _roots.operands[-1].append(value_270)
                            value_271 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_269, value_270)
                            if value_271:
                                value_272 = 8.0
                            else:
                                value_272 = 1.0
                            value_273 = _Cell(value_272)
                            _roots.operands[-1].append(value_273)
                            value_274 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_273)
                            _roots.operands[-1].append(value_274)
                            _roots.operands[0].append(value_274)
                            return value_274
                else:
                    pass
            with _roots.heap.statement_context:
                value_275 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_275)
                value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                _roots.operands[-1].append(value_276)
                value_277 = _Cell(value_276)
                _roots.operands[-1].append(value_277)
                value_278 = _Cell("TEAMCITY_VERSION")
                _roots.operands[-1].append(value_278)
                value_279 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_278)
                _roots.operands[-1].append(value_279)
                value_280 = _Cell(value_279)
                _roots.operands[-1].append(value_280)
                value_281 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_277, value_280)
                if value_281:
                    with _roots.heap.statement_context:
                        value_282 = _Cell("^(9\\.(0*[1-9]\\d*)\\.|\\d{2,}\\.)")
                        _roots.operands[-1].append(value_282)
                        value_283 = local_t2p_l15394_d9b486ca2e_15.get()
                        _roots.operands[-1].append(value_283)
                        value_284 = _storage._copy_37f69ecb266d05(value_283, False)
                        _roots.operands[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _roots.operands[-1].append(value_285)
                        value_286 = _Cell("TEAMCITY_VERSION")
                        _roots.operands[-1].append(value_286)
                        value_287 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_285, value_286)
                        _roots.operands[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _roots.operands[-1].append(value_288)
                        value_289 = fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b(state, value_282, value_288)
                        if value_289:
                            value_290 = 4.0
                        else:
                            value_290 = 1.0
                        value_291 = _Cell(value_290)
                        _roots.operands[-1].append(value_291)
                        value_292 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_291)
                        _roots.operands[-1].append(value_292)
                        _roots.operands[0].append(value_292)
                        return value_292
                else:
                    pass
            with _roots.heap.statement_context:
                value_293 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_293)
                value_294 = _storage._copy_37f69ecb266d05(value_293, False)
                _roots.operands[-1].append(value_294)
                value_295 = _Cell(value_294)
                _roots.operands[-1].append(value_295)
                value_296 = _Cell("TERM_PROGRAM")
                _roots.operands[-1].append(value_296)
                value_297 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_295, value_296)
                _roots.operands[-1].append(value_297)
                local_t2p_l15406_64611777b1_297 = _roots.bind(_Cell(value_297))
            with _roots.heap.statement_context:
                value_299 = local_t2p_l15406_64611777b1_297.get()
                _roots.operands[-1].append(value_299)
                value_300 = _storage._copy_37f69ecb266d05(value_299, False)
                _roots.operands[-1].append(value_300)
                value_301 = _Cell(value_300)
                _roots.operands[-1].append(value_301)
                value_302 = _Cell("iTerm.app")
                _roots.operands[-1].append(value_302)
                value_303 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_301, value_302)
                if value_303:
                    with _roots.heap.statement_context:
                        value_304 = local_t2p_l15394_d9b486ca2e_15.get()
                        _roots.operands[-1].append(value_304)
                        value_305 = _storage._copy_37f69ecb266d05(value_304, False)
                        _roots.operands[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _roots.operands[-1].append(value_306)
                        value_307 = _Cell("TERM_PROGRAM_VERSION")
                        _roots.operands[-1].append(value_307)
                        value_308 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_306, value_307)
                        _roots.operands[-1].append(value_308)
                        value_309 = _Cell(value_308)
                        _roots.operands[-1].append(value_309)
                        value_310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_309)
                        value_311 = _roots.keep(not (value_310))
                        value_312 = value_311
                        if not value_311:
                            value_313 = _Cell("^[0-2]\\.")
                            _roots.operands[-1].append(value_313)
                            value_314 = local_t2p_l15394_d9b486ca2e_15.get()
                            _roots.operands[-1].append(value_314)
                            value_315 = _storage._copy_37f69ecb266d05(value_314, False)
                            _roots.operands[-1].append(value_315)
                            value_316 = _Cell(value_315)
                            _roots.operands[-1].append(value_316)
                            value_317 = _Cell("TERM_PROGRAM_VERSION")
                            _roots.operands[-1].append(value_317)
                            value_318 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_316, value_317)
                            _roots.operands[-1].append(value_318)
                            value_319 = _Cell(value_318)
                            _roots.operands[-1].append(value_319)
                            value_320 = fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b(state, value_313, value_319)
                            value_312 = value_320
                        if value_312:
                            with _roots.heap.statement_context:
                                value_321 = _Cell(8.0)
                                _roots.operands[-1].append(value_321)
                                value_322 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_321)
                                _roots.operands[-1].append(value_322)
                                _roots.operands[0].append(value_322)
                                return value_322
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_323 = _Cell(24.0)
                        _roots.operands[-1].append(value_323)
                        value_324 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_323)
                        _roots.operands[-1].append(value_324)
                        _roots.operands[0].append(value_324)
                        return value_324
                else:
                    pass
            with _roots.heap.statement_context:
                value_325 = local_t2p_l15406_64611777b1_297.get()
                _roots.operands[-1].append(value_325)
                value_326 = _storage._copy_37f69ecb266d05(value_325, False)
                _roots.operands[-1].append(value_326)
                value_327 = _Cell(value_326)
                _roots.operands[-1].append(value_327)
                value_328 = _Cell("HyperTerm")
                _roots.operands[-1].append(value_328)
                value_329 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_327, value_328)
                value_330 = value_329
                if not value_329:
                    value_331 = local_t2p_l15406_64611777b1_297.get()
                    _roots.operands[-1].append(value_331)
                    value_332 = _storage._copy_37f69ecb266d05(value_331, False)
                    _roots.operands[-1].append(value_332)
                    value_333 = _Cell(value_332)
                    _roots.operands[-1].append(value_333)
                    value_334 = _Cell("MacTerm")
                    _roots.operands[-1].append(value_334)
                    value_335 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_333, value_334)
                    value_330 = value_335
                if value_330:
                    with _roots.heap.statement_context:
                        value_336 = _Cell(24.0)
                        _roots.operands[-1].append(value_336)
                        value_337 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_336)
                        _roots.operands[-1].append(value_337)
                        _roots.operands[0].append(value_337)
                        return value_337
                else:
                    pass
            with _roots.heap.statement_context:
                value_338 = local_t2p_l15406_64611777b1_297.get()
                _roots.operands[-1].append(value_338)
                value_339 = _storage._copy_37f69ecb266d05(value_338, False)
                _roots.operands[-1].append(value_339)
                value_340 = _Cell(value_339)
                _roots.operands[-1].append(value_340)
                value_341 = _Cell("Apple_Terminal")
                _roots.operands[-1].append(value_341)
                value_342 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_340, value_341)
                if value_342:
                    with _roots.heap.statement_context:
                        value_343 = _Cell(8.0)
                        _roots.operands[-1].append(value_343)
                        value_344 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_343)
                        _roots.operands[-1].append(value_344)
                        _roots.operands[0].append(value_344)
                        return value_344
                else:
                    pass
            with _roots.heap.statement_context:
                value_345 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_345)
                value_346 = _storage._copy_37f69ecb266d05(value_345, False)
                _roots.operands[-1].append(value_346)
                value_347 = _Cell(value_346)
                _roots.operands[-1].append(value_347)
                value_348 = _Cell("COLORTERM")
                _roots.operands[-1].append(value_348)
                value_349 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_347, value_348)
                _roots.operands[-1].append(value_349)
                value_350 = _Cell(value_349)
                _roots.operands[-1].append(value_350)
                value_351 = _Cell("truecolor")
                _roots.operands[-1].append(value_351)
                value_352 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_350, value_351)
                value_353 = value_352
                if not value_352:
                    value_354 = local_t2p_l15394_d9b486ca2e_15.get()
                    _roots.operands[-1].append(value_354)
                    value_355 = _storage._copy_37f69ecb266d05(value_354, False)
                    _roots.operands[-1].append(value_355)
                    value_356 = _Cell(value_355)
                    _roots.operands[-1].append(value_356)
                    value_357 = _Cell("COLORTERM")
                    _roots.operands[-1].append(value_357)
                    value_358 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_356, value_357)
                    _roots.operands[-1].append(value_358)
                    value_359 = _Cell(value_358)
                    _roots.operands[-1].append(value_359)
                    value_360 = _Cell("24bit")
                    _roots.operands[-1].append(value_360)
                    value_361 = fn_t2p_rt_node_tty_colors_ts_equalText_6217_409db4d729(state, value_359, value_360)
                    value_353 = value_361
                if value_353:
                    with _roots.heap.statement_context:
                        value_362 = _Cell(24.0)
                        _roots.operands[-1].append(value_362)
                        value_363 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_362)
                        _roots.operands[-1].append(value_363)
                        _roots.operands[0].append(value_363)
                        return value_363
                else:
                    pass
            with _roots.heap.statement_context:
                value_364 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_364)
                value_365 = _storage._copy_37f69ecb266d05(value_364, False)
                _roots.operands[-1].append(value_365)
                value_366 = _Cell(value_365)
                _roots.operands[-1].append(value_366)
                value_367 = _Cell("TERM")
                _roots.operands[-1].append(value_367)
                value_368 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_366, value_367)
                _roots.operands[-1].append(value_368)
                value_369 = _Cell(value_368)
                _roots.operands[-1].append(value_369)
                value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_369)
                if value_370:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_371 = _Cell("truecolor")
                            _roots.operands[-1].append(value_371)
                            value_372 = local_t2p_l15394_d9b486ca2e_15.get()
                            _roots.operands[-1].append(value_372)
                            value_373 = _storage._copy_37f69ecb266d05(value_372, False)
                            _roots.operands[-1].append(value_373)
                            value_374 = _Cell(value_373)
                            _roots.operands[-1].append(value_374)
                            value_375 = _Cell("TERM")
                            _roots.operands[-1].append(value_375)
                            value_376 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_374, value_375)
                            _roots.operands[-1].append(value_376)
                            value_377 = _Cell(value_376)
                            _roots.operands[-1].append(value_377)
                            value_378 = fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b(state, value_371, value_377)
                            if value_378:
                                with _roots.heap.statement_context:
                                    value_379 = _Cell(24.0)
                                    _roots.operands[-1].append(value_379)
                                    value_380 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_379)
                                    _roots.operands[-1].append(value_380)
                                    _roots.operands[0].append(value_380)
                                    return value_380
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_381 = _Cell("^xterm-256")
                            _roots.operands[-1].append(value_381)
                            value_382 = local_t2p_l15394_d9b486ca2e_15.get()
                            _roots.operands[-1].append(value_382)
                            value_383 = _storage._copy_37f69ecb266d05(value_382, False)
                            _roots.operands[-1].append(value_383)
                            value_384 = _Cell(value_383)
                            _roots.operands[-1].append(value_384)
                            value_385 = _Cell("TERM")
                            _roots.operands[-1].append(value_385)
                            value_386 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_384, value_385)
                            _roots.operands[-1].append(value_386)
                            value_387 = _Cell(value_386)
                            _roots.operands[-1].append(value_387)
                            value_388 = fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b(state, value_381, value_387)
                            if value_388:
                                with _roots.heap.statement_context:
                                    value_389 = _Cell(8.0)
                                    _roots.operands[-1].append(value_389)
                                    value_390 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_389)
                                    _roots.operands[-1].append(value_390)
                                    _roots.operands[0].append(value_390)
                                    return value_390
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_391 = local_t2p_l15394_d9b486ca2e_15.get()
                            _roots.operands[-1].append(value_391)
                            value_392 = _storage._copy_37f69ecb266d05(value_391, False)
                            _roots.operands[-1].append(value_392)
                            value_393 = _Cell(value_392)
                            _roots.operands[-1].append(value_393)
                            value_394 = _Cell("TERM")
                            _roots.operands[-1].append(value_394)
                            value_395 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_393, value_394)
                            _roots.operands[-1].append(value_395)
                            value_396 = _Cell(value_395)
                            _roots.operands[-1].append(value_396)
                            value_397 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__d72d29aaf5(state, value_396)
                            _roots.operands[-1].append(value_397)
                            local_t2p_l15407_b80e375dc1_397 = _roots.bind(_Cell(value_397))
                        with _roots.heap.statement_context:
                            value_399 = local_t2p_l15407_b80e375dc1_397.get()
                            _roots.operands[-1].append(value_399)
                            value_400 = _storage._copy_37f69ecb266d05(value_399, False)
                            _roots.operands[-1].append(value_400)
                            value_401 = _Cell(value_400)
                            _roots.operands[-1].append(value_401)
                            value_402 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_401)
                            local_t2p_l15408_516cf43e9e_402 = value_402
                        with _roots.heap.statement_context:
                            value_404 = local_t2p_l15392_3ce430487c_0.get()
                            _roots.operands[-1].append(value_404)
                            if value_404 is None:
                                raise PortableFault(1, None)
                            value_405 = value_404.get()
                            _roots.operands[-1].append(value_405)
                            value_406 = (value_405._fields[4].get() if value_405._addressed & (1 << 4) else value_405._fields[4])
                            _roots.operands[-1].append(value_406)
                            value_407 = _storage._copy_37f69ecb266d05(value_406, False)
                            _roots.operands[-1].append(value_407)
                            value_408 = _Cell(value_407)
                            _roots.operands[-1].append(value_408)
                            value_409 = local_t2p_l15408_516cf43e9e_402
                            value_410 = _Cell(value_409)
                            _roots.operands[-1].append(value_410)
                            value_411 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_408, value_410)
                            _roots.operands[-1].append(value_411)
                            value_412 = _Cell(value_411)
                            _roots.operands[-1].append(value_412)
                            value_413 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_412)
                            if value_413:
                                with _roots.heap.statement_context:
                                    value_414 = local_t2p_l15392_3ce430487c_0.get()
                                    _roots.operands[-1].append(value_414)
                                    if value_414 is None:
                                        raise PortableFault(1, None)
                                    value_415 = value_414.get()
                                    _roots.operands[-1].append(value_415)
                                    value_416 = (value_415._fields[4].get() if value_415._addressed & (1 << 4) else value_415._fields[4])
                                    _roots.operands[-1].append(value_416)
                                    value_417 = _storage._copy_37f69ecb266d05(value_416, False)
                                    _roots.operands[-1].append(value_417)
                                    value_418 = _Cell(value_417)
                                    _roots.operands[-1].append(value_418)
                                    value_419 = local_t2p_l15408_516cf43e9e_402
                                    value_420 = _Cell(value_419)
                                    _roots.operands[-1].append(value_420)
                                    value_421 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_418, value_420)
                                    _roots.operands[-1].append(value_421)
                                    _roots.operands[0].append(value_421)
                                    return value_421
                            else:
                                pass
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_422 = [_Cell(item) for item in ("ansi", "color", "linux", "direct", "^con[0-9]*x[0-9]", "^rxvt", "^screen", "^xterm", "^vt100", "^vt220",)]
                                    value_423 = _Vector(value_422, 10)
                                    local_t2p_l15409_2b114605ec_423 = _roots.bind(_Cell(value_423))
                                finally:
                                    _roots.heap.poll()
                                value_425 = _roots.keep(local_t2p_l15409_2b114605ec_423)
                                value_426 = _roots.keep(value_425)
                            local_t2p_l15410_bab912d1cf_426 = _roots.bind(_Cell(value_426))
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l15411_eeab3b5d93_427 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_429 = local_t2p_l15411_eeab3b5d93_427
                                        value_430 = local_t2p_l15410_bab912d1cf_426.get()
                                        if value_430 is None:
                                            raise PortableFault(1, None)
                                        value_431 = value_430.get()
                                        value_432 = len(value_431.cells)
                                        value_433 = int(value_432) & ((1 << 64) - 1)
                                        value_434 = float(value_433)
                                        value_435 = value_429 < value_434
                                        value_436 = value_435
                                    finally:
                                        _roots.heap.poll()
                                    if not value_436:
                                        break
                                    try:
                                        def value_437():
                                            nonlocal local_t2p_l15408_516cf43e9e_402, local_t2p_l15411_eeab3b5d93_427
                                            with _roots.heap.statement_context:
                                                value_438 = local_t2p_l15410_bab912d1cf_426.get()
                                                _roots.operands[-1].append(value_438)
                                                if value_438 is None:
                                                    raise PortableFault(1, None)
                                                value_439 = value_438.get()
                                                _roots.operands[-1].append(value_439)
                                                value_440 = local_t2p_l15411_eeab3b5d93_427
                                                value_441 = _roots.keep(value_440)
                                                if math.isnan(value_441):
                                                    value_441 = 0
                                                elif math.isinf(value_441):
                                                    value_441 = ((1 << 64) - 1) if value_441 > 0 else 0
                                                else:
                                                    value_441 = int(value_441)
                                                value_442 = int(value_441) & ((1 << 64) - 1)
                                                if value_442 < 0 or value_442 >= len(value_439.cells):
                                                    raise PortableFault(1, None)
                                                value_443 = value_439.cells[value_442].get()
                                                value_444 = _Cell(value_443)
                                                _roots.operands[-1].append(value_444)
                                                value_445 = local_t2p_l15407_b80e375dc1_397.get()
                                                _roots.operands[-1].append(value_445)
                                                value_446 = _storage._copy_37f69ecb266d05(value_445, False)
                                                _roots.operands[-1].append(value_446)
                                                value_447 = _Cell(value_446)
                                                _roots.operands[-1].append(value_447)
                                                value_448 = fn_t2p_rt_node_tty_colors_ts_matches_6337___8c4c5a620b(state, value_444, value_447)
                                                if value_448:
                                                    with _roots.heap.statement_context:
                                                        value_449 = _Cell(4.0)
                                                        _roots.operands[-1].append(value_449)
                                                        value_450 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_449)
                                                        _roots.operands[-1].append(value_450)
                                                        raise _Return(value_450)
                                                else:
                                                    pass
                                        value_437()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_451():
                                            nonlocal local_t2p_l15408_516cf43e9e_402, local_t2p_l15411_eeab3b5d93_427
                                            try:
                                                value_452 = local_t2p_l15411_eeab3b5d93_427
                                                value_453 = value_452 + 1.0
                                                local_t2p_l15411_eeab3b5d93_427 = value_453
                                            finally:
                                                _roots.heap.poll()
                                        value_451()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            with _roots.heap.statement_context:
                value_454 = local_t2p_l15394_d9b486ca2e_15.get()
                _roots.operands[-1].append(value_454)
                value_455 = _storage._copy_37f69ecb266d05(value_454, False)
                _roots.operands[-1].append(value_455)
                value_456 = _Cell(value_455)
                _roots.operands[-1].append(value_456)
                value_457 = _Cell("COLORTERM")
                _roots.operands[-1].append(value_457)
                value_458 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_456, value_457)
                _roots.operands[-1].append(value_458)
                value_459 = _Cell(value_458)
                _roots.operands[-1].append(value_459)
                value_460 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_459)
                if value_460:
                    with _roots.heap.statement_context:
                        value_461 = _Cell(4.0)
                        _roots.operands[-1].append(value_461)
                        value_462 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_461)
                        _roots.operands[-1].append(value_462)
                        _roots.operands[0].append(value_462)
                        return value_462
                else:
                    pass
            with _roots.heap.statement_context:
                value_463 = _Cell(1.0)
                _roots.operands[-1].append(value_463)
                value_464 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_463)
                _roots.operands[-1].append(value_464)
                _roots.operands[0].append(value_464)
                return value_464
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_colors_ts_colorPower_106_2bb131d850 = False
def fn_t2p_rt_node_tty_colors_ts_colorPower_106_2bb131d850(state, local_t2p_l15412_cbf917e30b_0) -> float:
    "Generated function: fn_t2p_rt_node_tty_colors_ts_colorPower_106_2bb131d850"
    global _linked_fn_t2p_rt_node_tty_colors_ts_colorPower_106_2bb131d850, unit_73e301235121, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_tty_colors_ts_colorPower_106_2bb131d850:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_tty_colors_ts_colorPower_106_2bb131d850 = True
    with state._heap.frame(state, (local_t2p_l15412_cbf917e30b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l15412_cbf917e30b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_4)
                local_t2p_l15413_352c2818c6_5 = value_5
            with _roots.heap.statement_context:
                value_7 = local_t2p_l15413_352c2818c6_5
                value_8 = local_t2p_l15413_352c2818c6_5
                value_9 = value_7 != value_8
                if value_9:
                    try:
                        value_10 = local_t2p_l15413_352c2818c6_5
                        return value_10
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l15413_352c2818c6_5
                value_12 = value_11 >= 1024.0
                if value_12:
                    try:
                        if 0.0 == 0.0:
                            value_13 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                        else:
                            value_13 = 1.0 / 0.0
                        return value_13
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l15413_352c2818c6_5
                value_15 = _roots.keep(-(1075.0))
                value_16 = value_14 <= value_15
                if value_16:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l15413_352c2818c6_5
                if 1.0 == 0.0:
                    value_18 = float('nan')
                else:
                    try:
                        value_18 = math.fmod(value_17, 1.0)
                    except ValueError:
                        value_18 = float('nan')
                value_19 = value_18 != 0.0
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = _Cell("t2p: fractional Node color depth requires shared floating exponentiation")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                        _roots.operands[-1].append(value_21)
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                local_t2p_l15414_3bdca1b409_21 = 1.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_23 = local_t2p_l15413_352c2818c6_5
                value_24 = value_23 >= 0.0
                if value_24:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l15415_9af8756010_24 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_26 = local_t2p_l15415_9af8756010_24
                                    value_27 = local_t2p_l15413_352c2818c6_5
                                    value_28 = value_26 < value_27
                                    value_29 = value_28
                                finally:
                                    _roots.heap.poll()
                                if not value_29:
                                    break
                                try:
                                    try:
                                        value_30 = local_t2p_l15414_3bdca1b409_21
                                        value_31 = value_30 * 2.0
                                        local_t2p_l15414_3bdca1b409_21 = value_31
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_32 = local_t2p_l15415_9af8756010_24
                                        value_33 = value_32 + 1.0
                                        local_t2p_l15415_9af8756010_24 = value_33
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l15416_aa803264d5_33 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_35 = local_t2p_l15416_aa803264d5_33
                                    value_36 = local_t2p_l15413_352c2818c6_5
                                    value_37 = value_35 > value_36
                                    value_38 = value_37
                                finally:
                                    _roots.heap.poll()
                                if not value_38:
                                    break
                                try:
                                    try:
                                        value_39 = local_t2p_l15414_3bdca1b409_21
                                        if 2.0 == 0.0:
                                            value_40 = float('nan') if value_39 == 0.0 or math.isnan(value_39) else math.copysign(float('inf'), value_39 * math.copysign(1.0, 2.0))
                                        else:
                                            value_40 = value_39 / 2.0
                                        local_t2p_l15414_3bdca1b409_21 = value_40
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_41 = local_t2p_l15416_aa803264d5_33
                                        value_42 = value_41 - 1.0
                                        local_t2p_l15416_aa803264d5_33 = value_42
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
            try:
                value_43 = local_t2p_l15414_3bdca1b409_21
                return value_43
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_colors_ts_jsNodeTtyColor_cf07069344 = False
def fn_t2p_rt_node_tty_colors_ts_jsNodeTtyColor_cf07069344(state, local_t2p_l15417_6cf0e5592f_0, local_t2p_l15418_66b9b46e22_1):
    "Generated function: fn_t2p_rt_node_tty_colors_ts_jsNodeTtyColor_cf07069344"
    global _linked_fn_t2p_rt_node_tty_colors_ts_jsNodeTtyColor_cf07069344, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_node_tty_colors_ts_jsNodeTtyColor_cf07069344:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_node_tty_colors_ts_jsNodeTtyColor_cf07069344 = True
    with state._heap.frame(state, (local_t2p_l15417_6cf0e5592f_0, local_t2p_l15418_66b9b46e22_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l15419_e1af4b777e_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_5 = [_Cell(item) for item in ("eterm", "cons25", "console", "cygwin", "dtterm", "gnome", "hurd", "jfbterm", "konsole", "kterm", "mlterm", "mosh", "putty", "st", "rxvt-unicode-24bit", "terminator", "xterm-kitty",)]
                        value_6 = _Vector(value_5, 17)
                        local_t2p_l15420_6603de0cb4_6 = _roots.bind(_Cell(value_6))
                    finally:
                        _roots.heap.poll()
                    value_8 = _roots.keep(local_t2p_l15420_6603de0cb4_6)
                    value_9 = _roots.keep(value_8)
                local_t2p_l15421_53d95a245f_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_11 = [_Cell(item) for item in (4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 24.0, 4.0, 4.0, 24.0, 24.0, 24.0,)]
                        value_12 = _Vector(value_11, 17)
                        local_t2p_l15422_2a44e701cf_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l15422_2a44e701cf_12)
                    value_15 = _roots.keep(value_14)
                local_t2p_l15423_09bb0bf149_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l15424_3d693251e3_16 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_18 = local_t2p_l15424_3d693251e3_16
                            value_19 = local_t2p_l15421_53d95a245f_9.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_18 < value_23
                            value_25 = value_24
                        finally:
                            _roots.heap.poll()
                        if not value_25:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_26 = local_t2p_l15419_e1af4b777e_3.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l15421_53d95a245f_9.get()
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = local_t2p_l15424_3d693251e3_16
                                value_32 = _roots.keep(value_31)
                                if math.isnan(value_32):
                                    value_32 = 0
                                elif math.isinf(value_32):
                                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                else:
                                    value_32 = int(value_32)
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                if value_33 < 0 or value_33 >= len(value_30.cells):
                                    raise PortableFault(1, None)
                                value_34 = value_30.cells[value_33].get()
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = local_t2p_l15423_09bb0bf149_15.get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = local_t2p_l15424_3d693251e3_16
                                value_39 = _roots.keep(value_38)
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_37.cells[value_40].get()
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_28, value_35, value_44)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_46 = local_t2p_l15424_3d693251e3_16
                                value_47 = value_46 + 1.0
                                local_t2p_l15424_3d693251e3_16 = value_47
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l15417_6cf0e5592f_0.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = local_t2p_l15418_66b9b46e22_1.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_50)
                        value_51 = local_t2p_l15419_e1af4b777e_3.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        _roots.operands[-1].append(value_52)
                        value_53 = _roots.keep(Type_t2p_rt_node_tty_colors_ts_ColorState_558_2704e113c4(value_48, value_49, False, value_50, value_52))
                        local_t2p_l15425_630e1da1d6_53 = _roots.bind(_Cell(value_53))
                    value_55 = _roots.keep(local_t2p_l15425_630e1da1d6_53)
                    value_56 = _roots.keep(value_55)
                local_t2p_l15426_6e5af8493c_56 = _roots.bind(_Cell(value_56))
            with _roots.heap.statement_context:
                value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_58)
                local_t2p_l15427_c9097e01f3_58 = _roots.bind(_Cell(value_58))
            with _roots.heap.statement_context:
                value_60 = local_t2p_l15427_c9097e01f3_58.get()
                _roots.operands[-1].append(value_60)
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell("getColorDepth")
                _roots.operands[-1].append(value_63)
                value_64 = _Cell("getColorDepth")
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(0.0)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l15426_6e5af8493c_56.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                def value_68(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _Cell(value_69)
                        return value_68(value_70)
                    return _Function(fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03, invoke, clone, state._function_code(fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03), (state, capture0,))
                value_71 = _roots.keep(value_68(value_67))
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = fn_t2p_rt_node_tty_colors_ts_ordinary_5711__3e3529df60(state, value_64, value_65, value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_62, value_63, value_74)
            with _roots.heap.statement_context:
                value_76 = local_t2p_l15427_c9097e01f3_58.get()
                _roots.operands[-1].append(value_76)
                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell("hasColors")
                _roots.operands[-1].append(value_79)
                value_80 = _Cell("hasColors")
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(2.0)
                _roots.operands[-1].append(value_81)
                value_82 = local_t2p_l15426_6e5af8493c_56.get()
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                def value_84(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _Cell(value_85)
                        return value_84(value_86)
                    return _Function(fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217, invoke, clone, state._function_code(fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217), (state, capture0,))
                value_87 = _roots.keep(value_84(value_83))
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = fn_t2p_rt_node_tty_colors_ts_ordinary_5711__3e3529df60(state, value_80, value_81, value_88)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_78, value_79, value_90)
            try:
                value_92 = local_t2p_l15427_c9097e01f3_58.get()
                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03 = False
def fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03(state, local_t2p_l15428_d7e44be5f5_0, local_t2p_l15429_04235118a0_1, local_t2p_l15430_b289c09f65_2):
    "Generated function: fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03"
    global _linked_fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__40dc779c03 = True
    with state._heap.frame(state, (local_t2p_l15428_d7e44be5f5_0, local_t2p_l15429_04235118a0_1, local_t2p_l15430_b289c09f65_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15428_d7e44be5f5_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l15430_b289c09f65_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_node_tty_colors_ts_depth_7251____91485554c4(state, value_5, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217 = False
def fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217(state, local_t2p_l15431_3cb7216c9f_0, local_t2p_l15432_4340912eab_1, local_t2p_l15433_b1f3e1c572_2):
    "Generated function: fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217"
    global _linked_fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_b469c5e5fcf3, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_tty_colors_ts_t2p_static_fn__e57e665217 = True
    with state._heap.frame(state, (local_t2p_l15431_3cb7216c9f_0, local_t2p_l15432_4340912eab_1, local_t2p_l15433_b1f3e1c572_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l15433_b1f3e1c572_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l15434_b3b74512d0_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l15433_b1f3e1c572_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(1.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l15435_2beb69ccfc_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l15435_2beb69ccfc_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 == 0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l15434_b3b74512d0_7.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                    value_20 = value_19 == 0
                    value_21 = value_20
                    if not value_20:
                        value_22 = local_t2p_l15434_b3b74512d0_7.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_24)
                        value_26 = value_25 == "object"
                        value_27 = value_26
                        if value_26:
                            value_28 = local_t2p_l15434_b3b74512d0_7.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                            value_30 = value_29 != 1
                            value_27 = value_30
                        value_21 = value_27
                    value_17 = value_21
                if value_17:
                    try:
                        value_31 = local_t2p_l15434_b3b74512d0_7.get()
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        local_t2p_l15435_2beb69ccfc_12.value = _storage._store_37f69ecb266d05(local_t2p_l15435_2beb69ccfc_12.value, value_32)
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_33 = _Cell(16.0)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_33)
                        _roots.operands[-1].append(value_34)
                        local_t2p_l15434_b3b74512d0_7.value = _storage._store_37f69ecb266d05(local_t2p_l15434_b3b74512d0_7.value, value_34)
                else:
                    with _roots.heap.statement_context:
                        value_35 = local_t2p_l15434_b3b74512d0_7.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("count")
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(2.0)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(9007199254740991.0)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeValidateInte_1093284a45(state, value_37, value_38, value_39, value_40)
            with _roots.heap.statement_context:
                value_42 = local_t2p_l15431_3cb7216c9f_0.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l15435_2beb69ccfc_12.get()
                _roots.operands[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = fn_t2p_rt_node_tty_colors_ts_depth_7251____91485554c4(state, value_43, value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = fn_t2p_rt_node_tty_colors_ts_colorPower_106_2bb131d850(state, value_48)
                local_t2p_l15436_dce40482a8_49 = value_49
            with _roots.heap.statement_context:
                value_51 = local_t2p_l15434_b3b74512d0_7.get()
                _roots.operands[-1].append(value_51)
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_53)
                value_55 = local_t2p_l15436_dce40482a8_49
                value_56 = value_54 <= value_55
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_57)
                _roots.operands[-1].append(value_58)
                _roots.operands[0].append(value_58)
                return value_58
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tty_colors_ts_getColorDepthS_8eb77ecd34(state) -> str:
    "Generated function: fn_t2p_rt_node_tty_colors_ts_getColorDepthS_8eb77ecd34"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function getColorDepth(env = process.env) {\n  // Use level 0-3 to support the same levels as `chalk` does. This is done for\n  // consistency throughout the ecosystem.\n  if (env.FORCE_COLOR !== undefined) {\n    switch (env.FORCE_COLOR) {\n      case '':\n      case '1':\n      case 'true':\n        warnOnDeactivatedColors(env);\n        return COLORS_16;\n      case '2':\n        warnOnDeactivatedColors(env);\n        return COLORS_256;\n      case '3':\n        warnOnDeactivatedColors(env);\n        return COLORS_16m;\n      default:\n        return COLORS_2;\n    }\n  }\n\n  if (env.NODE_DISABLE_COLORS !== undefined ||\n      // See https://no-color.org/\n      env.NO_COLOR !== undefined ||\n      // The \"dumb\" special terminal, as defined by terminfo, doesn't support\n      // ANSI color control codes.\n      // See https://invisible-island.net/ncurses/terminfo.ti.html#toc-_Specials\n      env.TERM === 'dumb') {\n    return COLORS_2;\n  }\n\n  if (process.platform === 'win32') {\n    // Lazy load for startup performance.\n    if (OSRelease === undefined) {\n      const { release } = require('os');\n      OSRelease = StringPrototypeSplit(release(), '.', 3);\n    }\n    // Windows 10 build 10586 is the first Windows release that supports 256\n    // colors. Windows 10 build 14931 is the first release that supports\n    // 16m/TrueColor.\n    if (+OSRelease[0] >= 10) {\n      const build = +OSRelease[2];\n      if (build >= 14931)\n        return COLORS_16m;\n      if (build >= 10586)\n        return COLORS_256;\n    }\n\n    return COLORS_16;\n  }\n\n  if (env.TMUX) {\n    return COLORS_16m;\n  }\n\n  // Azure DevOps\n  if (hasOwn(env, 'TF_BUILD') && hasOwn(env, 'AGENT_NAME')) {\n    return COLORS_16;\n  }\n\n  if (hasOwn(env, 'CI')) {\n    for (const { 0: envName, 1: colors } of CI_ENVS_MAP) {\n      if (hasOwn(env, envName)) {\n        return colors;\n      }\n    }\n    if (env.CI_NAME === 'codeship') {\n      return COLORS_256;\n    }\n    return COLORS_2;\n  }\n\n  if ('TEAMCITY_VERSION' in env) {\n    return RegExpPrototypeExec(/^(9\\.(0*[1-9]\\d*)\\.|\\d{2,}\\.)/, env.TEAMCITY_VERSION) !== null ?\n      COLORS_16 : COLORS_2;\n  }\n\n  switch (env.TERM_PROGRAM) {\n    case 'iTerm.app':\n      if (!env.TERM_PROGRAM_VERSION ||\n        RegExpPrototypeExec(/^[0-2]\\./, env.TERM_PROGRAM_VERSION) !== null\n      ) {\n        return COLORS_256;\n      }\n      return COLORS_16m;\n    case 'HyperTerm':\n    case 'MacTerm':\n      return COLORS_16m;\n    case 'Apple_Terminal':\n      return COLORS_256;\n  }\n\n  if (env.COLORTERM === 'truecolor' || env.COLORTERM === '24bit') {\n    return COLORS_16m;\n  }\n\n  if (env.TERM) {\n    if (RegExpPrototypeExec(/truecolor/, env.TERM) !== null) {\n      return COLORS_16m;\n    }\n\n    if (RegExpPrototypeExec(/^xterm-256/, env.TERM) !== null) {\n      return COLORS_256;\n    }\n\n    const termEnv = StringPrototypeToLowerCase(env.TERM);\n\n    if (TERM_ENVS[termEnv]) {\n      return TERM_ENVS[termEnv];\n    }\n    if (ArrayPrototypeSome(TERM_ENVS_REG_EXP,\n                           (term) => RegExpPrototypeExec(term, termEnv) !== null)) {\n      return COLORS_16;\n    }\n  }\n  // Move 16 color COLORTERM below 16m and 256\n  if (env.COLORTERM) {\n    return COLORS_16;\n  }\n  return COLORS_2;\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tty_colors_ts_hasColorsSourc_b973e7d958(state) -> str:
    "Generated function: fn_t2p_rt_node_tty_colors_ts_hasColorsSourc_b973e7d958"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function hasColors(count, env) {\n  if (env === undefined &&\n      (count === undefined || (typeof count === 'object' && count !== null))) {\n    env = count;\n    count = 16;\n  } else {\n    validateInteger(count, 'count', 2);\n  }\n\n  return count <= 2 ** getColorDepth(env);\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_tty_colors_ts_t2p_u7432705f7_8ca3a1f954(state) -> str:
    "Generated function: fn_t2p_rt_node_tty_colors_ts_t2p_u7432705f7_8ca3a1f954"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tty_colors_ts_getColorDepthS_8eb77ecd34(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_tty_colors_ts_t2p_u7432705f7_e93a59709d(state) -> str:
    "Generated function: fn_t2p_rt_node_tty_colors_ts_t2p_u7432705f7_e93a59709d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_tty_colors_ts_hasColorsSourc_b973e7d958(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
